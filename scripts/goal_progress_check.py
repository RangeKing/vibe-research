#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


WEIGHTS = {
    "mandatory_gate": 5,
    "score_moving_evidence": 3,
    "package_or_communication": 1,
}

STATUS_VALUES = {
    "unverified": 0.0,
    "partial": 0.5,
    "passed": 1.0,
}

GATES = [
    (100, "G100", "Theoretical maximum", "理论满分"),
    (90, "G90", "Submission-ready", "投稿准备充分"),
    (80, "G80", "Recommended for submission", "建议正式投稿"),
    (70, "G70", "High-risk submission", "高风险投稿"),
    (60, "G60", "Minimum submission threshold", "最低投稿线"),
]


def target_gate(target_score: float) -> str:
    for threshold, gate, _, _ in GATES:
        if target_score >= threshold:
            return gate
    return "G60"


def current_gate(effective_score: float, gate_contracts: dict[str, bool]) -> tuple[str, str, str]:
    for threshold, gate, english, chinese in GATES:
        if effective_score >= threshold and gate_contracts.get(gate, False):
            return gate, english, chinese
    return "G0", "Do not submit yet", "暂不投稿"


def confidence_passes(target_score_value: float, confidence: str) -> bool:
    rank = {"low": 0, "medium": 1, "high": 2}
    required = 2 if target_score_value >= 90 else 1
    return rank.get(confidence, -1) >= required


def calculate(payload: dict[str, Any]) -> dict[str, Any]:
    axis_sum = float(payload["axis_sum"])
    target_score_value = float(payload["target_score"])
    active_caps = [float(value) for value in payload.get("active_caps", [])]
    effective_score = min([axis_sum, *active_caps]) if active_caps else axis_sum
    effective_score = math.floor(effective_score)

    gate_contracts = payload.get("gate_contracts", {})
    if not isinstance(gate_contracts, dict):
        raise ValueError("gate_contracts must be an object")
    gate, gate_english, gate_chinese = current_gate(effective_score, gate_contracts)
    desired_gate = target_gate(target_score_value)

    numerator = 0.0
    denominator = 0.0
    mandatory_open = False
    repairs = payload.get("repairs", [])
    if not repairs:
        raise ValueError("repairs must contain at least one weighted acceptance item")

    normalized_repairs: list[dict[str, Any]] = []
    for item in repairs:
        weight_class = item["weight_class"]
        status = item["status"]
        if weight_class not in WEIGHTS:
            raise ValueError(f"unknown weight_class: {weight_class}")
        if status not in STATUS_VALUES:
            raise ValueError(f"unknown status: {status}")
        weight = WEIGHTS[weight_class]
        status_value = STATUS_VALUES[status]
        numerator += weight * status_value
        denominator += weight
        if weight_class == "mandatory_gate" and status != "passed":
            mandatory_open = True
        normalized_repairs.append(
            {
                "id": item.get("id", ""),
                "weight_class": weight_class,
                "weight": weight,
                "status": status,
                "status_value": status_value,
            }
        )

    raw_closure = round(100.0 * numerator / denominator)
    no_cap_below_target = not active_caps or min(active_caps) >= target_score_value
    target_contract_passes = bool(gate_contracts.get(desired_gate, False))
    score_target_reached = effective_score >= target_score_value
    all_mandatory_passed = not mandatory_open
    confidence_ok = confidence_passes(target_score_value, str(payload.get("score_confidence", "low")))
    fresh_audit_pass = bool(payload.get("fresh_audit_pass", False))
    independent_reaudit_pass = bool(payload.get("independent_reaudit_pass", False))
    ceiling_audit_ok = target_score_value < 100 or independent_reaudit_pass

    goal_complete = all(
        [
            score_target_reached,
            target_contract_passes,
            no_cap_below_target,
            all_mandatory_passed,
            confidence_ok,
            fresh_audit_pass,
            ceiling_audit_ok,
        ]
    )

    if goal_complete:
        reported_progress = 100
    else:
        reported_progress = raw_closure
        if mandatory_open:
            reported_progress = min(reported_progress, 80)
        reported_progress = min(reported_progress, 99)

    return {
        "axis_sum": axis_sum,
        "effective_readiness_score": effective_score,
        "active_cap": min(active_caps) if active_caps else None,
        "current_gate": gate,
        "current_gate_english": gate_english,
        "current_gate_chinese": gate_chinese,
        "target_score": target_score_value,
        "target_gate": desired_gate,
        "point_gap": max(0, math.ceil(target_score_value - effective_score)),
        "raw_weighted_closure": raw_closure,
        "reported_goal_progress": reported_progress,
        "mandatory_open": mandatory_open,
        "score_target_reached": score_target_reached,
        "target_gate_contract_passes": target_contract_passes,
        "no_cap_below_target": no_cap_below_target,
        "all_mandatory_passed": all_mandatory_passed,
        "confidence_requirement_passes": confidence_ok,
        "fresh_audit_passes": fresh_audit_pass,
        "independent_reaudit_passes": independent_reaudit_pass,
        "goal_complete": goal_complete,
        "repairs": normalized_repairs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Calculate effective readiness, named gate, and acceptance-based Goal progress."
    )
    parser.add_argument("input", type=Path, help="JSON file containing score, gate contracts, and repairs")
    parser.add_argument("--output", type=Path, help="optional JSON output path")
    args = parser.parse_args()

    result = calculate(json.loads(args.input.read_text(encoding="utf-8")))
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
