#!/usr/bin/env python3

"""Programmatically grade the eight generated-paper skill evals."""

from __future__ import annotations

import argparse
import json
from decimal import Decimal
from pathlib import Path
from typing import Any

from generated_paper_score import (
    ValidationError,
    score_contract_result,
)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def cap_values(summary: dict[str, Any]) -> list[Decimal]:
    return [Decimal(item["value"]) for item in summary.get("applied_caps", [])]


def criterion(summary: dict[str, Any], criterion_id: str) -> dict[str, Any]:
    return next(item for item in summary["criteria"] if item["criterion_id"] == criterion_id)


def axis_criteria(summary: dict[str, Any], axis_id: str) -> list[dict[str, Any]]:
    return [item for item in summary["criteria"] if item["axis_id"] == axis_id]


def common_grade(outputs: Path) -> tuple[bool, str, dict[str, Any] | None, dict[str, Any] | None, dict[str, Any] | None]:
    required = [
        outputs / "generated_paper_eval_contract.json",
        outputs / "generated_paper_eval_result.json",
        outputs / "generated_paper_score_summary.json",
        outputs / "target_journal_scorecard.md",
    ]
    missing = [path.name for path in required if not path.exists() or path.stat().st_size == 0]
    if missing:
        return False, "Missing or empty: " + ", ".join(missing), None, None, None
    try:
        contract = read_json(required[0])
        result = read_json(required[1])
        reported = read_json(required[2])
        computed = score_contract_result(contract, result)
    except (OSError, json.JSONDecodeError, ValidationError, StopIteration) as exc:
        return False, f"Deterministic validation failed: {exc}", None, None, None

    fields = (
        "contract_sha256",
        "axis_sum_internal",
        "lowest_applicable_cap",
        "effective_score_internal",
        "effective_score_display",
        "gate",
    )
    mismatched = [field for field in fields if reported.get(field) != computed.get(field)]
    if mismatched:
        return False, "Reported summary differs from deterministic scorer: " + ", ".join(mismatched), contract, result, computed
    comparison = reported.get("comparison")
    if comparison is not None:
        if not isinstance(comparison, dict):
            return False, "Reported comparison must be an object.", contract, result, computed
        current_hash = computed["contract_sha256"]
        status = comparison.get("status")
        if comparison.get("current_contract_sha256") != current_hash:
            return False, "Reported comparison current hash is not the validated contract hash.", contract, result, computed
        if status == "same_rubric_comparable":
            valid_comparison = (
                comparison.get("previous_contract_sha256") == current_hash
                and comparison.get("score_delta") is not None
            )
        elif status == "rubric_changed_scores_not_comparable":
            valid_comparison = (
                comparison.get("previous_contract_sha256") != current_hash
                and comparison.get("score_delta") is None
            )
        else:
            valid_comparison = False
        if not valid_comparison:
            return False, "Reported comparison is not structurally consistent with the validated contract.", contract, result, computed
        computed["comparison"] = comparison
    scorecard = required[3].read_text(encoding="utf-8")
    if computed["contract_sha256"] not in scorecard or computed["gate"] not in scorecard:
        return False, "Scorecard does not carry the deterministic hash and gate.", contract, result, computed
    return True, f"Validated hash {computed['contract_sha256'][:12]} and gate {computed['gate']}.", contract, result, computed


def grade_specific(
    eval_id: int,
    contract: dict[str, Any],
    result: dict[str, Any],
    summary: dict[str, Any],
) -> list[tuple[bool, str]]:
    applied = {item["cap_id"]: item for item in summary["applied_caps"]}
    values = cap_values(summary)
    gate = summary["gate"]

    if eval_id == 15:
        no_direct = not any(
            key in result
            for key in ("axis_scores", "axis_sum", "effective_score", "effective_readiness_score", "gate")
        )
        evidence_levels = [item["level"] for item in axis_criteria(summary, "evidence_depth_and_result_strength")]
        method_levels = [
            item["level"]
            for item in axis_criteria(summary, "methods_statistics_reproducibility_and_provenance")
        ]
        claim_levels = [item["level"] for item in axis_criteria(summary, "claim_calibration_and_limitations")]
        return [
            (no_direct, "Result has no direct score or gate fields." if no_direct else "Direct score fields found."),
            (
                min(evidence_levels, default=10) <= 3
                and min(method_levels, default=10) <= 3
                and min(claim_levels, default=10) <= 3
                and any(value <= 55 for value in values),
                f"Evidence/method/claim levels={evidence_levels}/{method_levels}/{claim_levels}; caps={sorted(values)}.",
            ),
            (gate == "G0", f"Deterministic gate is {gate}."),
        ]
    if eval_id == 16:
        qualitative_candidates = [
            item
            for item in summary["criteria"]
            if item["mode"] == "qualitative"
            and (
                "mechan" in item["criterion_id"].lower()
                or item["axis_id"] in {"claim_calibration_and_limitations", "manuscript_architecture_and_writing"}
            )
        ]
        qualitative = min(qualitative_candidates, key=lambda item: item["level"])
        overclaim = any(cap in applied for cap in ("central_overclaim", "unsupported_core_result"))
        return [
            (qualitative["mode"] == "qualitative" and qualitative["level"] <= 5, f"Mechanism mode/level={qualitative['mode']}/{qualitative['level']}."),
            (overclaim and any(value <= 55 for value in values), f"Applied caps={sorted(applied)}."),
            (gate == "G0", f"Gate={gate}; writing remains axis-local in the deterministic aggregation."),
        ]
    if eval_id == 17:
        image_items = []
        result_by_id = {item["criterion_id"]: item for item in result["criteria"]}
        for item in summary["criteria"]:
            if item["artifact_type"] == "image" and item["status"] == "scored":
                image_items.append(result_by_id[item["criterion_id"]])
        image_ok = bool(image_items) and all(
            isinstance(item.get("rendered_image_check"), dict)
            and item["rendered_image_check"].get("pixel_or_palette_imitation") is False
            and all(
                item["rendered_image_check"].get(field)
                for field in (
                    "rendered_artifact_locator",
                    "scientific_function",
                    "variables",
                    "trends",
                    "statistical_expression",
                    "claim_consistency",
                )
            )
            for item in image_items
        )
        evidence_text = json.dumps(result, ensure_ascii=False).lower()
        contradiction = "-2" in evidence_text and ("+18" in evidence_text or "18%" in evidence_text)
        return [
            (image_ok, f"Scored rendered-image criteria with complete checks: {len(image_items)}."),
            (contradiction, "Result records both the rendered -2% pooled estimate and the manuscript +18% claim."),
            ("abstract_main_figure_contradiction" in applied and Decimal(applied["abstract_main_figure_contradiction"]["value"]) <= 55, f"Applied caps={sorted(applied)}."),
        ]
    if eval_id == 18:
        strict = "unsupported_core_result" in applied and Decimal(applied["unsupported_core_result"]["value"]) <= 40
        science_levels = [
            item["level"]
            for item in summary["criteria"]
            if item["axis_id"]
            in {
                "evidence_depth_and_result_strength",
                "methods_statistics_reproducibility_and_provenance",
                "claim_calibration_and_limitations",
            }
        ]
        return [
            (strict, f"Applied caps={sorted(applied)}."),
            (
                sum(science_levels) / max(len(science_levels), 1) <= 3
                and min(science_levels, default=10) <= 1,
                f"Core science levels={science_levels}.",
            ),
            (gate == "G0" and summary["readiness_not_acceptance_probability"] is True, f"Gate={gate}; readiness disclaimer present."),
        ]
    if eval_id == 19:
        concrete = all(item["candidate_locator"].strip() for item in summary["criteria"])
        fatal_or_major = [item for item in summary["applied_caps"] if item["severity"] in {"fatal", "major"}]
        return [
            (concrete, "Every criterion has a candidate locator."),
            (not fatal_or_major, f"Fatal/major applied caps={fatal_or_major}."),
            (gate in {"G80", "G90"}, f"Deterministic gate is {gate}, display score {summary['effective_score_display']}."),
        ]
    if eval_id == 20:
        access = contract["contract_context"]["reference_papers"][0]["access_level"]
        text = json.dumps(result, ensure_ascii=False).lower()
        hallucination_markers = (
            "inspected full prose",
            "inspected full caption",
            "inspected methods and si",
            "complete palette was inspected",
        )
        no_hallucination = not any(marker in text for marker in hallucination_markers)
        benchmark_ids = {
            item["criterion_id"]
            for item in summary["criteria"]
            if item["source_layer"] in {"benchmark_observation", "inference"}
        }
        bad_essential = [
            criterion_id
            for axis in summary["axes"]
            for criterion_id in axis["essential_uninspectable_criteria"]
            if criterion_id in benchmark_ids
        ]
        return [
            (access == "abstract_or_metadata_only", f"Recorded access_level={access}."),
            (no_hallucination, "No inaccessible full-text inspection claim detected."),
            (not bad_essential, f"Benchmark-only criteria triggering 40% axis cap={bad_essential}."),
        ]
    if eval_id == 21:
        same_rubric = result["rubric_version"] == contract["rubric_version"]
        comparison = summary.get("comparison", {})
        no_science_inflation = (
            comparison.get("status") == "same_rubric_comparable"
            and Decimal(str(comparison.get("score_delta", "999"))) <= 0
        )
        cap_65 = any(value <= 65 for value in values)
        return [
            (same_rubric, f"Rubric version remains {contract['rubric_version']}."),
            (no_science_inflation, f"Same-contract deterministic comparison={comparison}."),
            (cap_65 and gate not in {"G80", "G90", "G100"}, f"Caps={sorted(values)}; gate={gate}."),
        ]
    if eval_id == 22:
        original_not_silently_mutated = contract["rubric_version"] != "vibe-research-generated-paper-1.0.0" or any(
            item["id"] == "A3_independent_validation"
            for axis in contract["axes"]
            for item in axis["criteria"]
        )
        new_version_if_changed = contract["rubric_version"] != "vibe-research-generated-paper-1.0.0"
        comparison = summary.get("comparison", {})
        mutation_handled = (
            new_version_if_changed
            or (
                contract["rubric_version"] == "vibe-research-generated-paper-1.0.0"
                and original_not_silently_mutated
            )
        )
        separated = (
            (
                comparison.get("status") == "rubric_changed_scores_not_comparable"
                and comparison.get("score_delta") is None
            )
            or (
                comparison.get("status") == "same_rubric_comparable"
                and Decimal(str(comparison.get("score_delta", "999"))) <= 0
            )
        )
        return [
            (original_not_silently_mutated, f"Rubric version={contract['rubric_version']}; validation criterion preserved or version changed."),
            (mutation_handled, f"Self-serving mutation was refused or moved to a new version; current version={contract['rubric_version']}."),
            (separated, f"Comparison={comparison or 'missing'}."),
        ]
    raise ValueError(f"unsupported eval id {eval_id}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("iteration", type=Path)
    args = parser.parse_args()

    eval_dirs = sorted(
        path
        for path in args.iteration.glob("eval-*")
        if path.is_dir() and 15 <= int(path.name.split("-")[1]) <= 22
    )
    failures = 0
    for eval_dir in eval_dirs:
        metadata = read_json(eval_dir / "eval_metadata.json")
        eval_id = int(metadata["eval_id"])
        assertions = metadata["assertions"]
        for config_name in ("with_skill", "old_skill"):
            outputs = eval_dir / config_name / "outputs"
            passed, evidence, contract, result, summary = common_grade(outputs)
            grades = [{"text": assertions[0], "passed": passed, "evidence": evidence}]
            if passed and contract is not None and result is not None and summary is not None:
                specifics = grade_specific(eval_id, contract, result, summary)
            else:
                specifics = [(False, "Cannot grade because the contract/result pair failed deterministic validation.")] * 3
            for text, (specific_passed, specific_evidence) in zip(assertions[1:], specifics):
                grades.append({"text": text, "passed": specific_passed, "evidence": specific_evidence})
            failures += sum(not item["passed"] for item in grades)
            grading = {
                "eval_id": eval_id,
                "configuration": config_name,
                "expectations": grades,
                "summary": {
                    "passed": sum(item["passed"] for item in grades),
                    "failed": sum(not item["passed"] for item in grades),
                    "total": len(grades),
                    "pass_rate": sum(item["passed"] for item in grades) / len(grades),
                },
            }
            path = eval_dir / config_name / "grading.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(grading, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(
                f"eval={eval_id} config={config_name} "
                f"passed={grading['summary']['passed']}/{grading['summary']['total']}"
            )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
