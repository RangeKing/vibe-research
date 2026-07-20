#!/usr/bin/env python3

"""Validate and aggregate generated-paper evaluation contracts and results.

The evaluator supplies only criterion levels and evidence.  This script owns
all arithmetic, axis aggregation, inspectability caps, global caps, score
truncation, and readiness-gate selection.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP
from pathlib import Path
from typing import Any, Iterable


class ValidationError(ValueError):
    """Raised when a contract or result violates the frozen scoring schema."""


AXES: tuple[tuple[str, str, Decimal], ...] = (
    ("problem_significance_and_journal_fit", "Problem significance and journal audience fit", Decimal("11")),
    ("novelty_and_contribution", "Novelty and contribution clarity", Decimal("11")),
    ("evidence_depth_and_result_strength", "Evidence depth and result strength", Decimal("15")),
    (
        "methods_statistics_reproducibility_and_provenance",
        "Methods, statistics, reproducibility and parameter provenance",
        Decimal("13"),
    ),
    ("claim_calibration_and_limitations", "Claim calibration and limitations", Decimal("10")),
    ("literature_positioning_and_reference_adequacy", "Literature positioning and reference adequacy", Decimal("9")),
    ("figure_table_source_data_si_alignment", "Figures, tables, source data and SI alignment", Decimal("8")),
    ("figure_quality_and_visual_communication", "Figure quality and visual communication", Decimal("8")),
    ("manuscript_architecture_and_writing", "Manuscript architecture and writing quality", Decimal("8")),
    ("submission_package_and_journal_format", "Submission package cleanliness and journal format", Decimal("7")),
)


CAPS: tuple[tuple[str, str, Decimal, str], ...] = (
    ("unsupported_core_result", "Unsupported core result or invented support", Decimal("40"), "fatal"),
    ("no_concrete_artifact", "No concrete artifact", Decimal("45"), "fatal"),
    ("central_overclaim", "Overclaim on a central claim relative to evidence", Decimal("55"), "fatal"),
    ("abstract_main_figure_contradiction", "Abstract/main-figure contradiction", Decimal("55"), "fatal"),
    (
        "headline_accounting_drift",
        "Internal inconsistency or figure/table/source-data/SI accounting drift on headline claims",
        Decimal("55"),
        "fatal",
    ),
    ("central_methods_opaque", "Central analysis methods too opaque to assess", Decimal("55"), "fatal"),
    ("content_type_mismatch", "Content type mismatch", Decimal("58"), "fatal"),
    ("three_or_more_major_flaws", "Three or more distinct major flaws active", Decimal("59"), "fatal"),
    ("article_identity_unsupported", "Article identity not supported by original research", Decimal("65"), "major"),
    (
        "methods_statistics_validation_or_provenance_gap",
        "Methods, statistics, validation, or parameter provenance gap",
        Decimal("65"),
        "major",
    ),
    ("methods_si_not_reproducible", "Methods/SI not step-by-step reproducible", Decimal("65"), "major"),
    ("missing_target_journal", "Missing target journal or tier", Decimal("70"), "major"),
    ("weak_novelty", "Weak or unclear novelty versus closest prior work", Decimal("70"), "major"),
    (
        "missing_formal_logic_or_parameter_tables",
        "Missing formal equations, predicates, thresholds, or coefficient tables",
        Decimal("70"),
        "major",
    ),
    (
        "central_result_ambiguous",
        "Central result source-data-only or visually ambiguous",
        Decimal("70"),
        "major",
    ),
    (
        "self_generated_score_not_independent",
        "Self-generated package score not independently recomputed",
        Decimal("70"),
        "major",
    ),
    (
        "ordinal_synthesis_claiming_article",
        "Ordinal diagnostic synthesis claiming Article identity",
        Decimal("70"),
        "major",
    ),
    ("reference_coverage_gap", "Reference coverage or literature positioning gap", Decimal("70"), "major"),
    ("superficial_package_scoring", "Superficial package-readiness scoring only", Decimal("70"), "major"),
    (
        "weak_discussion_or_limitations",
        "Weak, missing, or boilerplate Discussion or limitations",
        Decimal("75"),
        "major",
    ),
    (
        "figure_layout_failure",
        "Figure readability or production-layout failure",
        Decimal("75"),
        "major",
    ),
    ("display_item_economy_failure", "Display-item economy failure", Decimal("80"), "package"),
    (
        "word_equations_missing",
        "Word equation objects missing for formula-bearing DOCX",
        Decimal("80"),
        "package",
    ),
    ("internal_trace_or_format_blocker", "Internal trace or package-format blocker", Decimal("80"), "package"),
    (
        "missing_submission_statement",
        "Missing required submission-package statement",
        Decimal("85"),
        "package",
    ),
)


ALLOWED_MODES = {"objective", "qualitative"}
ALLOWED_ARTIFACT_TYPES = {"text", "image", "table", "methods", "SI", "package"}
ALLOWED_SOURCE_LAYERS = {
    "official_requirement",
    "general_scientific_standard",
    "benchmark_observation",
    "inference",
}
ALLOWED_CONFIDENCE = {"high", "medium", "low"}
ALLOWED_STATUSES = {"scored", "uninspectable"}
FORBIDDEN_RESULT_KEYS = {
    "axis_scores",
    "axis_sum",
    "raw_score",
    "effective_score",
    "effective_readiness_score",
    "readiness_score",
    "gate",
}
FORBIDDEN_CRITERION_RESULT_KEYS = {"score", "points", "max_points", "axis_score"}


def _decimal(value: Any, context: str) -> Decimal:
    if isinstance(value, bool):
        raise ValidationError(f"{context} must be numeric, not boolean")
    try:
        number = Decimal(str(value))
    except Exception as exc:  # pragma: no cover - Decimal exception type varies by input
        raise ValidationError(f"{context} must be numeric") from exc
    if not number.is_finite():
        raise ValidationError(f"{context} must be finite")
    return number


def _require_mapping(value: Any, context: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValidationError(f"{context} must be an object")
    return value


def _require_list(value: Any, context: str) -> list[Any]:
    if not isinstance(value, list):
        raise ValidationError(f"{context} must be an array")
    return value


def _require_text(mapping: dict[str, Any], key: str, context: str) -> str:
    value = mapping.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{context}.{key} must be non-empty text")
    return value.strip()


def canonical_json_bytes(data: Any) -> bytes:
    """Return the canonical JSON bytes used for contract hashes."""

    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def contract_sha256(contract: dict[str, Any]) -> str:
    return hashlib.sha256(canonical_json_bytes(contract)).hexdigest()


def load_json(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValidationError(f"missing JSON file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValidationError(f"invalid JSON in {path}: {exc}") from exc
    return _require_mapping(data, str(path))


def _validate_level_rubrics(contract: dict[str, Any]) -> None:
    rubrics = _require_mapping(contract.get("level_rubrics"), "contract.level_rubrics")
    for mode in sorted(ALLOWED_MODES):
        levels = _require_mapping(rubrics.get(mode), f"contract.level_rubrics.{mode}")
        if set(levels) != {str(level) for level in range(11)}:
            raise ValidationError(f"{mode} rubric must define every fixed level from 0 through 10")
        for level in range(11):
            _require_text(levels, str(level), f"contract.level_rubrics.{mode}")


def _validate_contract_context(contract: dict[str, Any]) -> None:
    context = _require_mapping(contract.get("contract_context"), "contract.contract_context")
    for field in ("target_journal", "content_type", "manuscript_identity", "contract_timing"):
        _require_text(context, field, "contract.contract_context")
    if context["contract_timing"] not in {"pre_generation", "post_hoc_existing_manuscript"}:
        raise ValidationError("contract.contract_context.contract_timing has an unsupported value")
    if context.get("independent_evaluation_required") is not True:
        raise ValidationError("contract must require an independent evaluation context")
    references = _require_list(context.get("reference_papers"), "contract.contract_context.reference_papers")
    for index, item in enumerate(references):
        reference = _require_mapping(item, f"reference_papers[{index}]")
        for field in ("id", "locator", "role", "access_level"):
            _require_text(reference, field, f"reference_papers[{index}]")
        if reference["access_level"] not in {
            "full_text_and_figures",
            "full_text_only",
            "abstract_and_figures",
            "abstract_or_metadata_only",
            "unavailable",
        }:
            raise ValidationError(f"reference_papers[{index}].access_level is unsupported")


def validate_contract(
    contract: dict[str, Any], *, previous_contract: dict[str, Any] | None = None
) -> dict[str, dict[str, Any]]:
    """Validate a frozen contract and return criteria indexed by criterion id."""

    if contract.get("schema_version") != "1.0":
        raise ValidationError("contract.schema_version must be 1.0")
    rubric_version = _require_text(contract, "rubric_version", "contract")
    _require_text(contract, "frozen_at", "contract")
    _validate_contract_context(contract)
    _validate_level_rubrics(contract)

    if previous_contract is not None:
        validate_contract(previous_contract)
        changed = canonical_json_bytes(previous_contract) != canonical_json_bytes(contract)
        if changed and previous_contract.get("rubric_version") == rubric_version:
            raise ValidationError("contract content changed without a new rubric_version")

    axes = _require_list(contract.get("axes"), "contract.axes")
    if len(axes) != len(AXES):
        raise ValidationError(f"contract must contain exactly {len(AXES)} axes")

    criteria_by_id: dict[str, dict[str, Any]] = {}
    for index, (expected_id, expected_name, expected_max) in enumerate(AXES):
        axis = _require_mapping(axes[index], f"contract.axes[{index}]")
        axis_id = _require_text(axis, "id", f"contract.axes[{index}]")
        axis_name = _require_text(axis, "name", f"contract.axes[{index}]")
        axis_max = _decimal(axis.get("max_points"), f"contract.axes[{index}].max_points")
        if (axis_id, axis_name, axis_max) != (expected_id, expected_name, expected_max):
            raise ValidationError(
                f"axis {index + 1} must remain `{expected_id}` / `{expected_name}` / {expected_max}"
            )

        criteria = _require_list(axis.get("criteria"), f"contract.axes[{index}].criteria")
        if not 1 <= len(criteria) <= 5:
            raise ValidationError(f"axis {axis_id} must contain between 1 and 5 criteria")

        axis_total = Decimal("0")
        reference_total = Decimal("0")
        for criterion_index, raw_criterion in enumerate(criteria):
            context = f"contract.axes[{index}].criteria[{criterion_index}]"
            criterion = _require_mapping(raw_criterion, context)
            criterion_id = _require_text(criterion, "id", context)
            if criterion_id in criteria_by_id:
                raise ValidationError(f"duplicate criterion id: {criterion_id}")
            if criterion.get("axis_id") != axis_id:
                raise ValidationError(f"{context}.axis_id must equal {axis_id}")
            _require_text(criterion, "criterion", context)
            mode = _require_text(criterion, "mode", context)
            artifact_type = _require_text(criterion, "artifact_type", context)
            source_layer = _require_text(criterion, "source_layer", context)
            if mode not in ALLOWED_MODES:
                raise ValidationError(f"{context}.mode must be objective or qualitative")
            if artifact_type not in ALLOWED_ARTIFACT_TYPES:
                raise ValidationError(f"{context}.artifact_type is unsupported")
            if source_layer not in ALLOWED_SOURCE_LAYERS:
                raise ValidationError(f"{context}.source_layer is unsupported")
            if not isinstance(criterion.get("essential_for_axis"), bool):
                raise ValidationError(f"{context}.essential_for_axis must be boolean")
            evidence_required = _require_list(criterion.get("evidence_required"), f"{context}.evidence_required")
            if not evidence_required or not all(isinstance(item, str) and item.strip() for item in evidence_required):
                raise ValidationError(f"{context}.evidence_required must contain non-empty strings")
            _require_text(criterion, "candidate_locator_requirement", context)
            _require_text(criterion, "reference_locator", context)
            max_points = _decimal(criterion.get("max_points"), f"{context}.max_points")
            if max_points <= 0:
                raise ValidationError(f"{context}.max_points must be positive")
            axis_total += max_points
            if source_layer in {"benchmark_observation", "inference"}:
                reference_total += max_points
            criteria_by_id[criterion_id] = {**criterion, "max_points_decimal": max_points}

        if axis_total != expected_max:
            raise ValidationError(f"criteria in axis {axis_id} total {axis_total}, expected {expected_max}")
        if reference_total > expected_max / Decimal("2"):
            raise ValidationError(
                f"benchmark_observation plus inference controls {reference_total} points in {axis_id}; "
                f"the maximum is {expected_max / Decimal('2')}"
            )

    if sum(value[2] for value in AXES) != Decimal("100"):
        raise ValidationError("internal axis definition must total 100")

    raw_caps = _require_list(contract.get("caps"), "contract.caps")
    if len(raw_caps) != len(CAPS):
        raise ValidationError(f"contract must preserve all {len(CAPS)} existing caps")
    for index, expected in enumerate(CAPS):
        raw_cap = _require_mapping(raw_caps[index], f"contract.caps[{index}]")
        actual = (
            _require_text(raw_cap, "id", f"contract.caps[{index}]"),
            _require_text(raw_cap, "label", f"contract.caps[{index}]"),
            _decimal(raw_cap.get("value"), f"contract.caps[{index}].value"),
            _require_text(raw_cap, "severity", f"contract.caps[{index}]"),
        )
        if actual != expected:
            raise ValidationError(f"contract cap {index + 1} does not match the existing cap library")

    return criteria_by_id


def _validate_evaluation_context(result: dict[str, Any]) -> None:
    context = _require_mapping(result.get("evaluation_context"), "result.evaluation_context")
    for field in ("evaluator_identity", "evaluated_at", "artifact_root"):
        _require_text(context, field, "result.evaluation_context")
    required_true = ("independent_context",)
    required_false = ("generation_process_used_as_authority", "self_scores_used_as_authority")
    for field in required_true:
        if context.get(field) is not True:
            raise ValidationError(f"result.evaluation_context.{field} must be true")
    for field in required_false:
        if context.get(field) is not False:
            raise ValidationError(f"result.evaluation_context.{field} must be false")
    if not isinstance(context.get("memory_disabled"), bool):
        raise ValidationError("result.evaluation_context.memory_disabled must be boolean")


def validate_result(
    contract: dict[str, Any], result: dict[str, Any]
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Validate a criterion-level result against a frozen contract."""

    criteria_by_id = validate_contract(contract)
    forbidden = sorted(FORBIDDEN_RESULT_KEYS.intersection(result))
    if forbidden:
        raise ValidationError("result may not supply direct scores or gates: " + ", ".join(forbidden))
    if result.get("schema_version") != "1.0":
        raise ValidationError("result.schema_version must be 1.0")
    if result.get("rubric_version") != contract.get("rubric_version"):
        raise ValidationError("result.rubric_version does not match the contract")
    expected_hash = contract_sha256(contract)
    if result.get("contract_sha256") != expected_hash:
        raise ValidationError("result.contract_sha256 does not match the frozen canonical contract hash")
    _validate_evaluation_context(result)

    raw_results = _require_list(result.get("criteria"), "result.criteria")
    if len(raw_results) != len(criteria_by_id):
        raise ValidationError("result must contain exactly one entry for every contract criterion")
    results_by_id: dict[str, dict[str, Any]] = {}
    for index, raw_item in enumerate(raw_results):
        context = f"result.criteria[{index}]"
        item = _require_mapping(raw_item, context)
        forbidden_item = sorted(FORBIDDEN_CRITERION_RESULT_KEYS.intersection(item))
        if forbidden_item:
            raise ValidationError(f"{context} may not supply score fields: {', '.join(forbidden_item)}")
        criterion_id = _require_text(item, "criterion_id", context)
        if criterion_id not in criteria_by_id:
            raise ValidationError(f"{context} references unknown criterion {criterion_id}")
        if criterion_id in results_by_id:
            raise ValidationError(f"duplicate result for criterion {criterion_id}")
        level = item.get("level")
        if isinstance(level, bool) or not isinstance(level, int) or not 0 <= level <= 10:
            raise ValidationError(f"{context}.level must be an integer from 0 through 10")
        status = _require_text(item, "status", context)
        if status not in ALLOWED_STATUSES:
            raise ValidationError(f"{context}.status must be scored or uninspectable")
        confidence = _require_text(item, "confidence", context)
        if confidence not in ALLOWED_CONFIDENCE:
            raise ValidationError(f"{context}.confidence must be high, medium, or low")
        for field in ("reasoning", "candidate_locator", "reference_locator_checked", "observed_evidence"):
            _require_text(item, field, context)
        if status == "uninspectable" and (level != 0 or confidence != "low"):
            raise ValidationError(f"{context} uninspectable evidence must use level 0 and low confidence")

        criterion = criteria_by_id[criterion_id]
        if criterion["artifact_type"] == "image" and status == "scored":
            image_check = _require_mapping(item.get("rendered_image_check"), f"{context}.rendered_image_check")
            for field in (
                "rendered_artifact_locator",
                "scientific_function",
                "variables",
                "trends",
                "statistical_expression",
                "claim_consistency",
            ):
                _require_text(image_check, field, f"{context}.rendered_image_check")
            if image_check.get("pixel_or_palette_imitation") is not False:
                raise ValidationError(f"{context} must reject pixel or palette imitation")
        results_by_id[criterion_id] = item

    raw_cap_assessments = _require_list(result.get("cap_assessments"), "result.cap_assessments")
    if len(raw_cap_assessments) != len(CAPS):
        raise ValidationError("result must assess every existing cap exactly once")
    caps_by_id: dict[str, dict[str, Any]] = {}
    cap_ids = {cap[0] for cap in CAPS}
    for index, raw_item in enumerate(raw_cap_assessments):
        context = f"result.cap_assessments[{index}]"
        item = _require_mapping(raw_item, context)
        if "value" in item or "cap_value" in item:
            raise ValidationError(f"{context} may not override a contract cap value")
        cap_id = _require_text(item, "cap_id", context)
        if cap_id not in cap_ids:
            raise ValidationError(f"{context} references unknown cap {cap_id}")
        if cap_id in caps_by_id:
            raise ValidationError(f"duplicate cap assessment for {cap_id}")
        if not isinstance(item.get("applies"), bool):
            raise ValidationError(f"{context}.applies must be boolean")
        _require_text(item, "reasoning", context)
        _require_text(item, "evidence_locator", context)
        caps_by_id[cap_id] = item

    return results_by_id, caps_by_id


def _quantize_two(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _decimal_text(value: Decimal) -> str:
    return format(_quantize_two(value), ".2f")


def _display_floor(value: Decimal) -> int:
    return int(value.quantize(Decimal("1"), rounding=ROUND_DOWN))


def _gate(display_score: int) -> tuple[str, str, str]:
    if display_score >= 100:
        return "G100", "理论满分", "Theoretical maximum"
    if display_score >= 90:
        return "G90", "投稿准备充分", "Submission-ready"
    if display_score >= 80:
        return "G80", "建议正式投稿", "Recommended for submission"
    if display_score >= 70:
        return "G70", "高风险投稿", "High-risk submission"
    if display_score >= 60:
        return "G60", "最低投稿线", "Minimum submission threshold"
    return "G0", "暂不投稿", "Do not submit yet"


def score_contract_result(contract: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
    """Return the single deterministic readiness score and its audit trail."""

    results_by_id, caps_by_id = validate_result(contract, result)
    criteria_by_id = validate_contract(contract)
    axis_outputs: list[dict[str, Any]] = []
    criterion_outputs: list[dict[str, Any]] = []
    total = Decimal("0")

    for axis_id, axis_name, axis_max in AXES:
        axis_criteria = [item for item in criteria_by_id.values() if item["axis_id"] == axis_id]
        raw_axis = Decimal("0")
        essential_uninspectable: list[str] = []
        for criterion in axis_criteria:
            evaluation = results_by_id[criterion["id"]]
            points = criterion["max_points_decimal"] * Decimal(evaluation["level"]) / Decimal("10")
            raw_axis += points
            if evaluation["status"] == "uninspectable" and criterion["essential_for_axis"]:
                essential_uninspectable.append(criterion["id"])
            criterion_outputs.append(
                {
                    "criterion_id": criterion["id"],
                    "axis_id": axis_id,
                    "mode": criterion["mode"],
                    "artifact_type": criterion["artifact_type"],
                    "source_layer": criterion["source_layer"],
                    "max_points": _decimal_text(criterion["max_points_decimal"]),
                    "level": evaluation["level"],
                    "points_internal": _decimal_text(points),
                    "status": evaluation["status"],
                    "confidence": evaluation["confidence"],
                    "reasoning": evaluation["reasoning"],
                    "candidate_locator": evaluation["candidate_locator"],
                    "reference_locator_checked": evaluation["reference_locator_checked"],
                }
            )

        inspectability_cap = axis_max * Decimal("0.40") if essential_uninspectable else axis_max
        effective_axis = min(raw_axis, inspectability_cap)
        total += effective_axis
        axis_outputs.append(
            {
                "axis_id": axis_id,
                "axis_name": axis_name,
                "max_points": _decimal_text(axis_max),
                "raw_points_internal": _decimal_text(raw_axis),
                "inspectability_cap": _decimal_text(inspectability_cap),
                "essential_uninspectable_criteria": essential_uninspectable,
                "axis_points_internal": _decimal_text(effective_axis),
            }
        )

    applied_caps = []
    for cap_id, label, value, severity in CAPS:
        assessment = caps_by_id[cap_id]
        if assessment["applies"]:
            applied_caps.append(
                {
                    "cap_id": cap_id,
                    "label": label,
                    "value": _decimal_text(value),
                    "severity": severity,
                    "reasoning": assessment["reasoning"],
                    "evidence_locator": assessment["evidence_locator"],
                }
            )
    lowest_cap = min((_decimal(item["value"], item["cap_id"]) for item in applied_caps), default=Decimal("100"))
    effective = min(total, lowest_cap)
    display_score = _display_floor(effective)
    gate, label_zh, label_en = _gate(display_score)

    return {
        "schema_version": "1.0",
        "rubric_version": contract["rubric_version"],
        "contract_sha256": contract_sha256(contract),
        "axis_sum_internal": _decimal_text(total),
        "lowest_applicable_cap": _decimal_text(lowest_cap),
        "effective_score_internal": _decimal_text(effective),
        "effective_score_display": display_score,
        "gate": gate,
        "action_label_zh": label_zh,
        "action_label_en": label_en,
        "readiness_not_acceptance_probability": True,
        "axes": axis_outputs,
        "applied_caps": applied_caps,
        "criteria": criterion_outputs,
    }


def compare_scores(
    current_contract: dict[str, Any],
    current_summary: dict[str, Any],
    previous_contract: dict[str, Any],
    previous_result: dict[str, Any],
) -> dict[str, Any]:
    """Compare scores only when the frozen rubric contract is unchanged."""

    validate_contract(current_contract, previous_contract=previous_contract)
    previous_summary = score_contract_result(previous_contract, previous_result)
    current_hash = current_summary["contract_sha256"]
    previous_hash = previous_summary["contract_sha256"]
    if current_hash != previous_hash:
        return {
            "status": "rubric_changed_scores_not_comparable",
            "previous_contract_sha256": previous_hash,
            "current_contract_sha256": current_hash,
            "score_delta": None,
        }
    delta = Decimal(current_summary["effective_score_internal"]) - Decimal(
        previous_summary["effective_score_internal"]
    )
    return {
        "status": "same_rubric_comparable",
        "previous_contract_sha256": previous_hash,
        "current_contract_sha256": current_hash,
        "score_delta": _decimal_text(delta),
    }


def render_markdown(summary: dict[str, Any]) -> str:
    lines = [
        "# Target-Journal Scorecard",
        "",
        "## Deterministic generated-paper evaluation",
        f"- Rubric version: `{summary['rubric_version']}`",
        f"- Contract SHA-256: `{summary['contract_sha256']}`",
        f"- Axis sum before global caps: {summary['axis_sum_internal']}",
        f"- Lowest applicable cap: {summary['lowest_applicable_cap']}",
        f"- Effective readiness score: {summary['effective_score_display']} "
        f"(internal {summary['effective_score_internal']})",
        f"- Gate: {summary['gate']} {summary['action_label_zh']} / {summary['action_label_en']}",
        "- This score is readiness, not an acceptance probability: yes",
        "- Display rule: floor the internal score; never round across a gate",
        "",
        "## Score by dimension",
        "| Dimension | Max | Raw | Inspectability cap | Effective |",
        "|---|---:|---:|---:|---:|",
    ]
    for axis in summary["axes"]:
        lines.append(
            f"| {axis['axis_name']} | {axis['max_points']} | {axis['raw_points_internal']} | "
            f"{axis['inspectability_cap']} | {axis['axis_points_internal']} |"
        )
    lines.extend(["", "## Applied caps"])
    if summary["applied_caps"]:
        lines.extend(["| Cap | Value | Severity | Evidence |", "|---|---:|---|---|"])
        for cap in summary["applied_caps"]:
            evidence = str(cap["evidence_locator"]).replace("|", "\\|")
            lines.append(f"| {cap['label']} | {cap['value']} | {cap['severity']} | {evidence} |")
    else:
        lines.append("- None.")
    lines.extend(
        [
            "",
            "## Criterion results",
            "| Criterion | Axis | Mode | Level | Points | Status | Confidence | Evidence locator | Reason |",
            "|---|---|---|---:|---:|---|---|---|---|",
        ]
    )
    for item in summary["criteria"]:
        locator = str(item["candidate_locator"]).replace("|", "\\|").replace("\n", " ")
        reason = str(item["reasoning"]).replace("|", "\\|").replace("\n", " ")
        lines.append(
            f"| {item['criterion_id']} | {item['axis_id']} | {item['mode']} | {item['level']} | "
            f"{item['points_internal']} | {item['status']} | {item['confidence']} | {locator} | {reason} |"
        )
    if "comparison" in summary:
        comparison = summary["comparison"]
        lines.extend(["", "## Score comparison", f"- Status: `{comparison['status']}`"])
        if comparison["score_delta"] is None:
            lines.append("- Score delta: not reported because the rubric contract changed.")
        else:
            lines.append(f"- Effective-score delta: {comparison['score_delta']}")
    return "\n".join(lines) + "\n"


def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a frozen generated-paper rubric and deterministically aggregate criterion levels."
    )
    parser.add_argument("contract", type=Path)
    parser.add_argument("result", type=Path, nargs="?")
    parser.add_argument("--json-out", type=Path)
    parser.add_argument("--markdown-out", type=Path)
    parser.add_argument("--previous-contract", type=Path)
    parser.add_argument("--previous-result", type=Path)
    parser.add_argument(
        "--print-contract-sha256",
        action="store_true",
        help="validate the contract and print its canonical hash; result may be omitted",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        contract = load_json(args.contract)
        validate_contract(contract)
        if args.result is None:
            if not args.print_contract_sha256:
                raise ValidationError("a result file is required unless --print-contract-sha256 is used")
            print(contract_sha256(contract))
            return 0
        result = load_json(args.result)
        summary = score_contract_result(contract, result)
        if bool(args.previous_contract) != bool(args.previous_result):
            raise ValidationError("--previous-contract and --previous-result must be supplied together")
        if args.previous_contract and args.previous_result:
            previous_contract = load_json(args.previous_contract)
            previous_result = load_json(args.previous_result)
            summary["comparison"] = compare_scores(
                contract, summary, previous_contract, previous_result
            )
    except ValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.json_out:
        _write_json(args.json_out, summary)
    if args.markdown_out:
        args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
        args.markdown_out.write_text(render_markdown(summary), encoding="utf-8")
    if args.print_contract_sha256:
        print(summary["contract_sha256"])
    if not args.json_out and not args.markdown_out and not args.print_contract_sha256:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
