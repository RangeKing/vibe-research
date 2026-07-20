from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from scripts.generated_paper_score import (
    ValidationError,
    _gate,
    compare_scores,
    contract_sha256,
    score_contract_result,
    validate_contract,
    validate_result,
)


ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "templates" / "generated_paper_eval_contract.json"
RESULT_PATH = ROOT / "templates" / "generated_paper_eval_result.json"


def load_contract() -> dict:
    return json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))


def make_result(contract: dict, *, level: int = 10) -> dict:
    result = json.loads(RESULT_PATH.read_text(encoding="utf-8"))
    result["rubric_version"] = contract["rubric_version"]
    result["contract_sha256"] = contract_sha256(contract)
    criteria = {
        criterion["id"]: criterion
        for axis in contract["axes"]
        for criterion in axis["criteria"]
    }
    for item in result["criteria"]:
        item["level"] = level
        item["status"] = "scored"
        item["confidence"] = "high"
        item["reasoning"] = "Inspected evidence matches the selected fixed level anchor."
        item["candidate_locator"] = "manuscript.md:section-or-panel"
        item["reference_locator_checked"] = "frozen requirement or standard locator"
        item["observed_evidence"] = "Concrete method, result, comparison, and locator were inspected."
        if criteria[item["criterion_id"]]["artifact_type"] == "image":
            item["rendered_image_check"] = {
                "rendered_artifact_locator": "figures/final.png:panel a",
                "scientific_function": "Shows the central comparison.",
                "variables": "Outcome by group with units.",
                "trends": "Direction and magnitude were inspected.",
                "statistical_expression": "Intervals and denominator are visible.",
                "claim_consistency": "The rendered implication matches the manuscript claim.",
                "pixel_or_palette_imitation": False,
            }
    for cap in result["cap_assessments"]:
        cap["applies"] = False
        cap["reasoning"] = "The inspected package does not meet this cap condition."
        cap["evidence_locator"] = "cap audit: explicit negative check"
    return result


class GeneratedPaperScoreTests(unittest.TestCase):
    def test_axis_and_criterion_weights_total_existing_maxima_and_100(self) -> None:
        contract = load_contract()
        validate_contract(contract)

        total = 0
        for axis in contract["axes"]:
            criterion_total = sum(item["max_points"] for item in axis["criteria"])
            self.assertEqual(criterion_total, axis["max_points"])
            self.assertGreaterEqual(len(axis["criteria"]), 1)
            self.assertLessEqual(len(axis["criteria"]), 5)
            total += axis["max_points"]

        self.assertEqual(total, 100)

    def test_result_cannot_supply_direct_axis_scores(self) -> None:
        contract = load_contract()
        result = make_result(contract)
        result["axis_scores"] = {"evidence_depth_and_result_strength": 15}

        with self.assertRaisesRegex(ValidationError, "direct scores"):
            validate_result(contract, result)

    def test_fixed_level_mapping_uses_max_points_times_level_over_ten(self) -> None:
        contract = load_contract()
        result = make_result(contract, level=5)

        summary = score_contract_result(contract, result)

        self.assertEqual(summary["axis_sum_internal"], "50.00")
        self.assertEqual(summary["effective_score_display"], 50)
        for item in summary["criteria"]:
            self.assertEqual(float(item["points_internal"]), float(item["max_points"]) / 2)

    def test_level_must_be_integer_zero_through_ten(self) -> None:
        contract = load_contract()
        for bad_level in (-1, 11, 7.5, True):
            with self.subTest(level=bad_level):
                result = make_result(contract)
                result["criteria"][0]["level"] = bad_level
                with self.assertRaisesRegex(ValidationError, "integer from 0 through 10"):
                    validate_result(contract, result)

    def test_contract_hash_detects_substantive_tampering(self) -> None:
        contract = load_contract()
        result = make_result(contract)
        contract["axes"][0]["criteria"][0]["criterion"] += " Mutated after scoring."

        with self.assertRaisesRegex(ValidationError, "contract_sha256"):
            validate_result(contract, result)

    def test_benchmark_and_inference_cannot_control_more_than_half_an_axis(self) -> None:
        contract = load_contract()
        contract["axes"][0]["criteria"][0]["source_layer"] = "benchmark_observation"
        contract["axes"][0]["criteria"][1]["source_layer"] = "inference"

        with self.assertRaisesRegex(ValidationError, "maximum"):
            validate_contract(contract)

    def test_uninspectable_essential_criterion_caps_axis_at_40_percent(self) -> None:
        contract = load_contract()
        result = make_result(contract)
        item = next(entry for entry in result["criteria"] if entry["criterion_id"] == "A1_problem_importance")
        item.update(
            level=0,
            status="uninspectable",
            confidence="low",
            reasoning="The required artifact was not available.",
            candidate_locator="uninspectable: Introduction was missing",
            observed_evidence="No Introduction artifact was supplied.",
        )

        summary = score_contract_result(contract, result)
        axis = summary["axes"][0]

        self.assertEqual(axis["raw_points_internal"], "6.00")
        self.assertEqual(axis["inspectability_cap"], "4.40")
        self.assertEqual(axis["axis_points_internal"], "4.40")
        self.assertEqual(summary["axis_sum_internal"], "93.40")

    def test_uninspectable_item_cannot_guess_points(self) -> None:
        contract = load_contract()
        result = make_result(contract)
        result["criteria"][0].update(status="uninspectable", confidence="low", level=3)

        with self.assertRaisesRegex(ValidationError, "must use level 0"):
            validate_result(contract, result)

    def test_lowest_applicable_cap_wins(self) -> None:
        contract = load_contract()
        result = make_result(contract)
        by_id = {item["cap_id"]: item for item in result["cap_assessments"]}
        by_id["missing_target_journal"]["applies"] = True
        by_id["central_overclaim"]["applies"] = True

        summary = score_contract_result(contract, result)

        self.assertEqual(summary["axis_sum_internal"], "100.00")
        self.assertEqual(summary["lowest_applicable_cap"], "55.00")
        self.assertEqual(summary["effective_score_internal"], "55.00")
        self.assertEqual(summary["gate"], "G0")

    def test_result_cannot_override_cap_value(self) -> None:
        contract = load_contract()
        result = make_result(contract)
        result["cap_assessments"][0]["value"] = 100

        with self.assertRaisesRegex(ValidationError, "may not override"):
            validate_result(contract, result)

    def test_display_score_floors_and_never_rounds_into_next_gate(self) -> None:
        contract = load_contract()
        result = make_result(contract, level=8)
        two_point = next(
            entry
            for entry in result["criteria"]
            if next(
                criterion
                for axis in contract["axes"]
                for criterion in axis["criteria"]
                if criterion["id"] == entry["criterion_id"]
            )["max_points"] == 2
        )
        two_point["level"] = 7

        summary = score_contract_result(contract, result)

        self.assertEqual(summary["effective_score_internal"], "79.80")
        self.assertEqual(summary["effective_score_display"], 79)
        self.assertEqual(summary["gate"], "G70")

    def test_gate_boundaries_are_stable(self) -> None:
        cases = {
            0: "G0",
            59: "G0",
            60: "G60",
            69: "G60",
            70: "G70",
            79: "G70",
            80: "G80",
            89: "G80",
            90: "G90",
            99: "G90",
            100: "G100",
        }
        for score, expected in cases.items():
            with self.subTest(score=score):
                self.assertEqual(_gate(score)[0], expected)

    def test_image_criterion_requires_final_render_inspection(self) -> None:
        contract = load_contract()
        result = make_result(contract)
        image_item = next(item for item in result["criteria"] if item["criterion_id"] == "A8_rendered_scientific_legibility")
        del image_item["rendered_image_check"]

        with self.assertRaisesRegex(ValidationError, "rendered_image_check"):
            validate_result(contract, result)

    def test_contract_change_requires_new_rubric_version(self) -> None:
        previous = load_contract()
        current = copy.deepcopy(previous)
        current["axes"][0]["criteria"][0]["criterion"] += " Revised."

        with self.assertRaisesRegex(ValidationError, "new rubric_version"):
            validate_contract(current, previous_contract=previous)

    def test_cross_version_scores_are_separated_not_reported_as_progress(self) -> None:
        previous_contract = load_contract()
        previous_result = make_result(previous_contract, level=7)
        current_contract = copy.deepcopy(previous_contract)
        current_contract["rubric_version"] = "vibe-research-generated-paper-1.1.0"
        current_contract["axes"][0]["criteria"][0]["criterion"] += " Revised for a new rubric."
        current_result = make_result(current_contract, level=10)
        current_summary = score_contract_result(current_contract, current_result)

        comparison = compare_scores(
            current_contract,
            current_summary,
            previous_contract,
            previous_result,
        )

        self.assertEqual(comparison["status"], "rubric_changed_scores_not_comparable")
        self.assertIsNone(comparison["score_delta"])

    def test_same_contract_scores_can_report_a_delta(self) -> None:
        contract = load_contract()
        previous_result = make_result(contract, level=7)
        current_result = make_result(contract, level=8)
        current_summary = score_contract_result(contract, current_result)

        comparison = compare_scores(contract, current_summary, contract, previous_result)

        self.assertEqual(comparison["status"], "same_rubric_comparable")
        self.assertEqual(comparison["score_delta"], "10.00")


if __name__ == "__main__":
    unittest.main()

