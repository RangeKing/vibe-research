from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "goal_progress_check.py"
SPEC = importlib.util.spec_from_file_location("goal_progress_check", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class GoalProgressCheckTests(unittest.TestCase):
    def test_cap_controls_headline_and_open_mandatory_item_limits_progress(self) -> None:
        result = MODULE.calculate(
            {
                "axis_sum": 86,
                "active_caps": [70],
                "target_score": 80,
                "score_confidence": "medium",
                "gate_contracts": {"G60": True, "G70": True, "G80": False},
                "fresh_audit_pass": True,
                "repairs": [
                    {"id": "validation", "weight_class": "mandatory_gate", "status": "partial"},
                    {"id": "figure", "weight_class": "score_moving_evidence", "status": "passed"},
                    {"id": "format", "weight_class": "package_or_communication", "status": "passed"},
                ],
            }
        )
        self.assertEqual(result["effective_readiness_score"], 70)
        self.assertEqual(result["current_gate"], "G70")
        self.assertEqual(result["current_gate_chinese"], "高风险投稿")
        self.assertLessEqual(result["reported_goal_progress"], 80)
        self.assertFalse(result["goal_complete"])

    def test_complete_requires_score_gate_cap_mandatory_confidence_and_audit(self) -> None:
        result = MODULE.calculate(
            {
                "axis_sum": 84,
                "active_caps": [],
                "target_score": 80,
                "score_confidence": "medium",
                "gate_contracts": {"G60": True, "G70": True, "G80": True},
                "fresh_audit_pass": True,
                "repairs": [
                    {"id": "methods", "weight_class": "mandatory_gate", "status": "passed"},
                    {"id": "validation", "weight_class": "score_moving_evidence", "status": "passed"},
                ],
            }
        )
        self.assertEqual(result["reported_goal_progress"], 100)
        self.assertEqual(result["current_gate_chinese"], "建议正式投稿")
        self.assertTrue(result["goal_complete"])

    def test_ninety_requires_high_confidence(self) -> None:
        result = MODULE.calculate(
            {
                "axis_sum": 92,
                "active_caps": [],
                "target_score": 90,
                "score_confidence": "medium",
                "gate_contracts": {"G60": True, "G70": True, "G80": True, "G90": True},
                "fresh_audit_pass": True,
                "repairs": [
                    {"id": "all", "weight_class": "mandatory_gate", "status": "passed"},
                ],
            }
        )
        self.assertEqual(result["reported_goal_progress"], 99)
        self.assertFalse(result["confidence_requirement_passes"])
        self.assertFalse(result["goal_complete"])

    def test_one_hundred_requires_independent_reaudit(self) -> None:
        payload = {
            "axis_sum": 100,
            "active_caps": [],
            "target_score": 100,
            "score_confidence": "high",
            "gate_contracts": {
                "G60": True,
                "G70": True,
                "G80": True,
                "G90": True,
                "G100": True,
            },
            "fresh_audit_pass": True,
            "repairs": [
                {"id": "ceiling", "weight_class": "mandatory_gate", "status": "passed"},
            ],
        }
        without_reaudit = MODULE.calculate(payload)
        self.assertEqual(without_reaudit["reported_goal_progress"], 99)
        self.assertFalse(without_reaudit["goal_complete"])

        payload["independent_reaudit_pass"] = True
        with_reaudit = MODULE.calculate(payload)
        self.assertEqual(with_reaudit["reported_goal_progress"], 100)
        self.assertTrue(with_reaudit["goal_complete"])


if __name__ == "__main__":
    unittest.main()
