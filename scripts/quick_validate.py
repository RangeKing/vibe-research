#!/usr/bin/env python3

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path


EXPECTED_FILES = [
    "SKILL.md",
    "agents/openai.yaml",
    "system/coordinator.md",
    "system/routing.md",
    "system/guardrails.md",
    "references/high-journal-expression.md",
    "references/clarification-interview.md",
    "references/goal-progress-scoring.md",
    "references/generated-paper-evaluation.md",
    "references/reference-adequacy-audit.md",
    "references/reference-benchmark-scorecard.md",
    "references/target-journal-scorecard.md",
    "references/research-credibility-story-kernel.md",
    "references/claim_figure_truth_table.md",
    "references/claim_language_boundary.md",
    "references/nature-climate-change-editorial-gate.md",
    "references/sentence-level-writing-audit.md",
    "templates/research_task_packet.md",
    "templates/goal_progress_ledger.md",
    "templates/target_reference_benchmark.md",
    "templates/target_journal_scorecard.md",
    "templates/generated_paper_eval_contract.json",
    "templates/generated_paper_eval_result.json",
    "templates/claim_boundary_card.md",
    "templates/credibility_validation_ladder.md",
    "templates/story_spine.md",
    "templates/figure_table_claim_gate.md",
    "templates/reviewer_red_team_matrix.md",
    "templates/score_cap_card.md",
    "templates/claim_figure_truth_table.tsv",
    "templates/abstract_claim_boundary.tsv",
    "templates/display_item_budget.md",
    "templates/figure_scientific_scores.tsv",
    "templates/reviewer_panel_card.md",
    "templates/ncc_desk_rejection_memo.md",
    "templates/score_caps.md",
    "templates/high_impact_audit_manifest.md",
    "templates/reference_coverage_map.md",
    "templates/campaign_checkpoint.md",
    "templates/research_memory.md",
    "templates/polish_pass.md",
    "templates/writing_quality_review.md",
    "scripts/svg_layout_smoke_check.py",
    "scripts/docx_equation_smoke_check.py",
    "scripts/figure_whitespace_smoke_check.py",
    "scripts/figure_code_smoke_check.py",
    "scripts/figure_legend_overlap_check.py",
    "scripts/figure_scale_smoke_check.py",
    "scripts/goal_progress_check.py",
    "scripts/high_impact_submission_gate.py",
    "scripts/generated_paper_score.py",
    "scripts/run_generated_paper_skill_evals.py",
    "scripts/grade_generated_paper_evals.py",
    "scripts/stage_generated_paper_review.py",
]


SOURCE_ONLY_DOCS = [
    "README.md",
    "README_CN.md",
    "platforms/codex/README.md",
    "platforms/claude-code/README.md",
    "platforms/openclaw/README.md",
]

RESOURCE_PATH_RE = re.compile(
    r"`((?:agents|platforms|references|roles|scripts|system|templates)/[^`]+)`"
)


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_text(path: Path) -> str:
    if not path.exists():
        fail(f"missing required file: {path}")
    return path.read_text(encoding="utf-8")


def parse_frontmatter(skill_path: Path) -> dict:
    text = load_text(skill_path)
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not match:
        fail(f"{skill_path} is missing YAML frontmatter")
    data = parse_simple_yaml_map(match.group(1), context=f"{skill_path} frontmatter")
    if not isinstance(data, dict):
        fail(f"{skill_path} frontmatter must be a mapping")
    return data


def strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def parse_simple_yaml_map(text: str, *, context: str) -> dict:
    result: dict[str, object] = {}
    stack: list[tuple[int, dict[str, object]]] = [(-1, result)]

    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue

        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = raw_line.strip()
        if ":" not in line:
            fail(f"{context} has unsupported YAML syntax on line {lineno}: {raw_line}")

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]

        if not value:
            child: dict[str, object] = {}
            parent[key] = child
            stack.append((indent, child))
            continue

        parent[key] = strip_quotes(value)

    return result


def validate_skill_md(root: Path) -> None:
    data = parse_frontmatter(root / "SKILL.md")
    if list(data.keys()) != ["name", "description"]:
        fail("SKILL.md frontmatter must contain only `name` and `description` in that order")

    name = data["name"]
    description = data["description"]
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        fail("SKILL.md `name` must match ^[a-z0-9-]{1,64}$")
    if name != root.name:
        fail(f"SKILL.md name `{name}` does not match folder name `{root.name}`")
    if not isinstance(description, str) or not description.strip():
        fail("SKILL.md `description` must be a non-empty string")
    if not description.startswith("Use when "):
        fail("SKILL.md `description` must start with `Use when ` per skill-creator guidance")
    if len(description) > 500:
        fail("SKILL.md `description` should stay at or below 500 characters")
    if len(load_text(root / "SKILL.md").splitlines()) >= 500:
        fail("SKILL.md must stay below 500 lines; move detail into load-on-demand references")


def validate_generated_paper_evaluation_surface(root: Path) -> None:
    """Exercise the frozen criterion contract and deterministic scorer in memory."""

    required_terms = {
        "SKILL.md": [
            "references/generated-paper-evaluation.md",
            "generated_paper_eval_contract.json",
            "generated_paper_eval_result.json",
            "scripts/generated_paper_score.py",
            "fixed criterion levels 0-10",
            "Floor the displayed score",
        ],
        "roles/assess.md": [
            "independent context",
            "generated_paper_eval_result.json",
            "direct axis scores",
            "final rendered artifact",
        ],
        "roles/draft.md": [
            "freeze `generated_paper_eval_contract.json` before drafting",
            "independent context",
        ],
        "references/generated-paper-evaluation.md": [
            "Purpose and invariants",
            "Freeze the contract",
            "Fixed criterion levels",
            "Independent result",
            "Deterministic aggregation",
            "Rendered-image inspection",
            "rubric_changed_scores_not_comparable",
            "A thumbnail, graphical preview, search-result image, or low-resolution crop is not inspectable figure access",
        ],
        "templates/target_journal_scorecard.md": [
            "Generated-paper evaluation provenance",
            "Contract SHA-256",
            "Direct axis-level scoring absent",
        ],
        "templates/goal_progress_ledger.md": [
            "Generated-paper contract SHA-256",
            "score delta suppressed as rubric-changed",
        ],
    }
    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing generated-paper evaluation terms: {', '.join(missing)}")

    module_path = root / "scripts/generated_paper_score.py"
    spec = importlib.util.spec_from_file_location("_vibe_generated_paper_score", module_path)
    if spec is None or spec.loader is None:
        fail(f"cannot load generated-paper scorer: {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    contract = json.loads(load_text(root / "templates/generated_paper_eval_contract.json"))
    result = json.loads(load_text(root / "templates/generated_paper_eval_result.json"))
    criteria = module.validate_contract(contract)
    if len(criteria) < 10:
        fail("generated-paper contract must use criterion-level scoring across all axes")
    result["contract_sha256"] = module.contract_sha256(contract)
    summary = module.score_contract_result(contract, result)
    if summary["axis_sum_internal"] != "0.00" or summary["effective_score_display"] != 0:
        fail("blank generated-paper result template must deterministically score zero")
    if summary["gate"] != "G0":
        fail("blank generated-paper result template must remain below G60")

    eval_data = json.loads(load_text(root / "evals/evals.json"))
    evals = eval_data.get("evals", [])
    generated_evals = [item for item in evals if item.get("id") in range(15, 23)]
    if [item.get("id") for item in generated_evals] != list(range(15, 23)):
        fail("evals/evals.json must contain generated-paper scoring evals 15 through 22")
    for item in generated_evals:
        expectations = item.get("expectations")
        if not isinstance(expectations, list) or len(expectations) < 4:
            fail(f"generated-paper eval {item.get('id')} needs at least four formal expectations")
        for rel in item.get("files", []):
            if not (root / rel).exists():
                fail(f"generated-paper eval {item.get('id')} references missing fixture: {rel}")


def validate_openai_yaml(root: Path) -> None:
    path = root / "agents/openai.yaml"
    data = parse_simple_yaml_map(load_text(path), context=str(path))
    if not isinstance(data, dict):
        fail("agents/openai.yaml must be a mapping")

    interface = data.get("interface")
    if not isinstance(interface, dict):
        fail("agents/openai.yaml must contain an `interface` mapping")

    required = ["display_name", "short_description", "default_prompt"]
    missing = [key for key in required if not isinstance(interface.get(key), str) or not interface[key].strip()]
    if missing:
        fail(f"agents/openai.yaml is missing non-empty interface fields: {', '.join(missing)}")

    short_description = interface["short_description"]
    if not 25 <= len(short_description) <= 64:
        fail("agents/openai.yaml interface.short_description must be 25-64 characters")

    default_prompt = interface["default_prompt"]
    skill_name = parse_frontmatter(root / "SKILL.md")["name"]
    if f"${skill_name}" not in default_prompt:
        fail(f"agents/openai.yaml interface.default_prompt must mention `${skill_name}`")


def validate_required_files(root: Path) -> None:
    missing = [rel for rel in EXPECTED_FILES if not (root / rel).exists()]
    if missing:
        fail(f"missing required repository files: {', '.join(missing)}")


def validate_referenced_paths(root: Path) -> None:
    skill_text = load_text(root / "SKILL.md")
    missing: list[str] = []
    for match in RESOURCE_PATH_RE.finditer(skill_text):
        rel = match.group(1)
        if not (root / rel).exists():
            missing.append(rel)
    if missing:
        fail(f"SKILL.md references missing resource paths: {', '.join(sorted(set(missing)))}")


def validate_long_markdown_navigation(root: Path) -> None:
    missing: list[str] = []
    for base in ["references", "system"]:
        for path in (root / base).glob("*.md"):
            text = load_text(path)
            if len(text.splitlines()) > 100 and "## Navigation" not in text[:1000]:
                missing.append(str(path.relative_to(root)))
    if missing:
        fail(f"long reference/system files need early `## Navigation` sections: {', '.join(missing)}")


def validate_source_packaging_note(root: Path) -> None:
    existing = [rel for rel in SOURCE_ONLY_DOCS if (root / rel).exists()]
    if not existing:
        return

    skill_text = load_text(root / "SKILL.md")
    if "runtime installation/export should omit source-only documentation" not in skill_text:
        fail("source README files are allowed, but SKILL.md must document that runtime installs omit source-only docs")

    print("NOTE: README/platform docs are source-only; runtime install/export should omit them.")


def validate_managed_harness_surface(root: Path) -> None:
    skill_text = load_text(root / "SKILL.md")
    required_terms = [
        "doctor",
        "packetize",
        "execute",
        "verify",
        "distill",
        "checkpoint",
        "wake",
        "merge",
        "reference-adequacy",
    ]
    missing = [term for term in required_terms if term not in skill_text]
    if missing:
        fail(f"SKILL.md is missing managed-harness or Chinese-entry terms: {', '.join(missing)}")

    chinese_triggers = [
        "评估这篇稿子",
        "继续这个项目",
        "重写摘要",
        "回复审稿意见",
    ]
    if not any(term in skill_text for term in chinese_triggers):
        fail("SKILL.md is missing Chinese trigger phrases")

    if skill_text.count("- failure risks such as") != 1:
        fail("SKILL.md must contain one consolidated `failure risks such as` bullet")

    packet_text = load_text(root / "templates/research_task_packet.md")
    for field in ["session_state", "frontier", "inputs", "recovery_mode", "merge_target", "stop_conditions", "reference_state", "citation_plan"]:
        if field not in packet_text:
            fail(f"templates/research_task_packet.md is missing `{field}`")

    coverage_text = load_text(root / "templates/reference_coverage_map.md")
    for field in ["Reference state", "Claim buckets", "Priority insertion plan", "Sequence and formatting checks", "Stop condition before polish"]:
        if field not in coverage_text:
            fail(f"templates/reference_coverage_map.md is missing `{field}`")

    checkpoint_text = load_text(root / "templates/campaign_checkpoint.md")
    for field in ["Last trustworthy state", "Active frontier", "Open loops", "Blocked on", "Next wake instruction"]:
        if field not in checkpoint_text:
            fail(f"templates/campaign_checkpoint.md is missing `{field}`")

    memory_text = load_text(root / "templates/research_memory.md")
    for field in ["Reusable heuristics", "Decision rules", "Killed patterns", "Do not repeat"]:
        if field not in memory_text:
            fail(f"templates/research_memory.md is missing `{field}`")


def validate_clarification_interview_surface(root: Path) -> None:
    """Keep material-ambiguity handling explicit across the runtime surface."""
    required_terms = {
        "SKILL.md": [
            "references/clarification-interview.md",
            "discoverable facts",
            "one highest-impact question",
            "recommended answer",
            "wait for the user's answer",
            "low-impact, reversible details",
            "material_ambiguity",
            "silent_author_decision",
        ],
        "system/coordinator.md": [
            "Clarification gate",
            "Separate facts from decisions",
            "ask exactly one highest-impact question at a time",
            "recommended answer",
            "Wait for the answer before dependent manuscript edits",
            "shared understanding",
        ],
        "system/routing.md": [
            "clarification gate",
            "one dependency-ordered question",
            "material user decision",
        ],
        "system/guardrails.md": [
            "Material user decisions require an explicit answer before dependent work",
            "Discoverable facts should be inspected",
        ],
        "references/clarification-interview.md": [
            "Classify the unknown first",
            "Discoverable fact",
            "User decision",
            "Ask exactly one question per turn",
            "recommended answer",
            "Confirmation gate",
            "provisional v0",
            "Silent assumption",
            "Question dumping",
        ],
        "templates/research_task_packet.md": [
            "clarification:",
            "material_unknowns",
            "recommended_answer",
            "resolved_decisions",
            "shared_understanding_confirmed",
        ],
        "agents/openai.yaml": [
            "Resolve discoverable facts",
            "ask one recommended question at a time",
            "wait before dependent work",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing clarification-interview terms: {', '.join(missing)}")


def validate_parameter_provenance_surface(root: Path) -> None:
    required_terms = {
        "SKILL.md": [
            "parameter provenance",
            "parameter_guessing",
            "parameter_provenance_gap",
        ],
        "system/guardrails.md": [
            "parameters, coefficients, thresholds, conversion factors, priors, scenario assumptions",
        ],
        "references/reference-adequacy-audit.md": [
            "Parameter provenance",
            "Do not use self-estimated values",
        ],
        "roles/assess.md": [
            "parameter provenance",
        ],
        "roles/claim.md": [
            "parameter provenance",
        ],
        "roles/draft.md": [
            "parameter provenance",
        ],
        "templates/claims_evidence_map.md": [
            "parameter_provenance",
        ],
        "templates/reference_coverage_map.md": [
            "Parameter and assumption support",
        ],
        "templates/evidence_register.md": [
            "Parameter / assumption",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing parameter provenance terms: {', '.join(missing)}")


def validate_target_journal_scorecard_surface(root: Path) -> None:
    required_terms = {
        "SKILL.md": [
            "target-journal scorecard",
            "Codex Goal context",
            "journal_score_gap",
            "Methods/SI reproducibility gate",
        ],
        "system/coordinator.md": [
            "Codex Goal context",
            "target-journal scorecard",
            "Do not create a separate internal goal mode",
        ],
        "system/routing.md": [
            "scorecard",
            "journal_score_gap",
            "Codex Goal",
        ],
        "roles/assess.md": [
            "target-journal scorecard",
        ],
        "roles/journal.md": [
            "target-journal scorecard",
        ],
        "references/target-journal-scorecard.md": [
            "This score is not an acceptance probability",
            "Blocking caps",
            "Codex Goal compatibility",
            "Artifact update policy",
            "target_journal_scorecard.md",
            "Figure quality and visual communication",
            "High-score gates",
            "Methods and SI are too thin",
        ],
        "templates/target_journal_scorecard.md": [
            "Artifact update",
            "Overall score",
            "Score history",
            "Gap to target",
            "Blocking caps",
            "Figure readability or production-layout failure",
            "Codex Goal next actions",
            "Methods/SI reproducibility gate",
            "Word equation objects missing",
        ],
        "templates/research_task_packet.md": [
            "codex_goal_context",
            "scorecard_plan",
        ],
        "templates/journal_fit_report.md": [
            "Target-journal scorecard",
        ],
        "templates/research_assessment.md": [
            "Target-journal scorecard",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing target-journal scorecard terms: {', '.join(missing)}")

    forbidden_terms = [
        "goal_mode",
        "goal-mode",
        "Goal mode is active",
        "In Goal mode",
        "Goal-mode loop",
        "Goal-mode next actions",
    ]
    forbidden_hits: list[str] = []
    for rel in [
        "SKILL.md",
        "agents/openai.yaml",
        "system/coordinator.md",
        "system/routing.md",
        "roles/assess.md",
        "roles/journal.md",
        "roles/draft.md",
        "roles/polish.md",
        "roles/revise.md",
        "references/target-journal-scorecard.md",
        "templates/target_journal_scorecard.md",
        "templates/research_task_packet.md",
    ]:
        text = load_text(root / rel)
        for term in forbidden_terms:
            if term in text:
                forbidden_hits.append(f"{rel}: {term}")
    if forbidden_hits:
        fail("target-journal scorecard must not define an internal goal mode: " + "; ".join(forbidden_hits))


def validate_reference_benchmark_surface(root: Path) -> None:
    """Ensure named-journal scoring carries a traceable paper-derived rubric overlay."""
    required_terms = {
        "SKILL.md": [
            "target_reference_benchmark.md",
            "user supplies reference papers",
            "most relevant same-content-type paper",
            "no more than half of any axis",
            "reference_benchmark_missing",
        ],
        "system/routing.md": [
            "templates/target_reference_benchmark.md",
            "references/reference-benchmark-scorecard.md",
            "official requirements, benchmark observations, and inference",
        ],
        "system/coordinator.md": [
            "target_reference_benchmark.md",
            "most relevant same-content-type paper",
            "reference_benchmark_missing",
            "reference_benchmark_mismatch",
        ],
        "roles/assess.md": [
            "target_reference_benchmark.md",
            "rank two to five candidates",
            "palette semantics",
            "intentional divergence",
        ],
        "roles/journal.md": [
            "target_reference_benchmark.md",
            "rank two to five same-type candidates",
            "published-paper patterns as descriptive",
            "semantic palette roles",
        ],
        "references/reference-benchmark-scorecard.md": [
            "Purpose and precedence",
            "User-specified reference",
            "Automatically selected reference",
            "Automatic benchmark selection",
            "Scientific question and claim function",
            "Method and evidence profile",
            "Figure and visual profile",
            "official_requirement",
            "benchmark_observation",
            "inference",
            "No more than half of any axis",
            "Similarity to the benchmark cannot earn novelty",
            "benchmark_status: unavailable",
        ],
        "references/target-journal-scorecard.md": [
            "Reference-benchmark rubric overlay",
            "target_reference_benchmark.md",
            "two to five candidates",
            "intentional_divergence",
            "apply no benchmark-specific penalty",
        ],
        "templates/target_reference_benchmark.md": [
            "Candidate selection log",
            "Question / claim (30)",
            "Method / evidence (25)",
            "Palette / visual grammar",
            "Score integration audit",
            "No benchmark bonus or eleventh axis",
            "Intentional divergences documented",
        ],
        "templates/target_journal_scorecard.md": [
            "Reference benchmark mode",
            "Reference-benchmark rubric overlay",
            "Benchmark-derived functional criterion",
            "No more than half of any axis",
            "Inaccessible or low-confidence surfaces caused no benchmark-specific penalty",
            "Benchmark refinement and provenance",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing reference-benchmark terms: {', '.join(missing)}")

    benchmark_reference = load_text(root / "references/reference-benchmark-scorecard.md")
    selection_weights = [int(value) for value in re.findall(r"\| [^\n|]+ \| (\d+) \|", benchmark_reference)]
    if selection_weights[:6] != [30, 25, 15, 15, 10, 5]:
        fail(
            "references/reference-benchmark-scorecard.md relevance weights must be "
            "30,25,15,15,10,5 in that order"
        )
    if sum(selection_weights[:6]) != 100:
        fail("reference-benchmark relevance weights must sum to 100")


def validate_goal_progress_scoring_surface(root: Path) -> None:
    """Keep readiness, gate state, and verified repair progress distinct and auditable."""
    required_terms = {
        "SKILL.md": [
            "暂不投稿 / Do not submit yet",
            "最低投稿线 / Minimum submission threshold",
            "高风险投稿 / High-risk submission",
            "建议正式投稿 / Recommended for submission",
            "投稿准备充分 / Submission-ready",
            "理论满分 / Theoretical maximum",
            "effective_readiness_score",
            "templates/goal_progress_ledger.md",
            "score_progress_conflation",
            "goal_progress_gaming",
            "caps reported progress at 80%",
        ],
        "references/goal-progress-scoring.md": [
            "Why one number is insufficient",
            "Memorable readiness ladder",
            "暂不投稿 → 最低投稿线 → 高风险投稿 → 建议正式投稿 → 投稿准备充分 → 理论满分",
            "Required measurement vector",
            "effective_readiness_score",
            "distance_vector",
            "Goal repair ledger",
            "5 mandatory_gate",
            "3 score_moving_evidence",
            "1 package_or_communication",
            "0.5 partial",
            "weighted_closure = 100 * sum(weight * status) / sum(weight)",
            "reported `goal_progress` is at most 80%",
            "Effort is not evidence",
            "Stop conditions",
        ],
        "references/target-journal-scorecard.md": [
            "Goal-compatible readiness ladder",
            "最低投稿线",
            "高风险投稿",
            "建议正式投稿",
            "投稿准备充分",
            "理论满分",
            "axis_sum",
            "effective_readiness_score",
            "verified `goal_progress`",
            "5 mandatory_gate",
            "completed task list cannot complete the Goal",
        ],
        "templates/goal_progress_ledger.md": [
            "Frozen baseline",
            "Current readiness card",
            "Target-gate contract",
            "Weighted repair ledger",
            "mandatory_gate",
            "score_moving_evidence",
            "package_or_communication",
            "80% mandatory-blocker ceiling applied",
            "Stop-condition audit",
            "honest plateau",
        ],
        "scripts/goal_progress_check.py": [
            "effective_readiness_score",
            "mandatory_gate",
            "score_moving_evidence",
            "package_or_communication",
            "reported_goal_progress",
            "independent_reaudit_pass",
            "goal_complete",
        ],
        "templates/target_journal_scorecard.md": [
            "Axis sum before caps",
            "Effective readiness score after caps",
            "Plain action label",
            "Readiness ladder",
            "Verified Goal progress",
            "Goal completion guard",
        ],
        "system/coordinator.md": [
            "G60 最低投稿线",
            "templates/goal_progress_ledger.md",
            "effective capped score",
            "5 mandatory_gate",
            "score_progress_conflation",
            "goal_progress_gaming",
        ],
        "system/routing.md": [
            "references/goal-progress-scoring.md",
            "templates/goal_progress_ledger.md",
            "暂不投稿 → 最低投稿线 → 高风险投稿 → 建议正式投稿 → 投稿准备充分 → 理论满分",
            "caps verified progress at 80%",
        ],
        "roles/assess.md": [
            "最低投稿线",
            "references/goal-progress-scoring.md",
            "Open mandatory items cap progress at 80%",
        ],
        "roles/journal.md": [
            "G60 最低投稿线",
            "references/goal-progress-scoring.md",
            "acceptance-based progress",
        ],
        "templates/research_task_packet.md": [
            "axis_sum",
            "effective_readiness_score",
            "verified_goal_progress",
            "goal_progress_ledger",
            "next_gate_acceptance_tests",
        ],
        "templates/campaign_checkpoint.md": [
            "Readiness and verified progress",
            "effective_readiness_score",
            "distance_vector",
            "next_proof",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing Goal-progress scoring terms: {', '.join(missing)}")

    goal_text = load_text(root / "references/goal-progress-scoring.md")
    for threshold in ["| 60 |", "| 70 |", "| 80 |", "| 90 |", "| 100 |"]:
        if threshold not in goal_text:
            fail(f"references/goal-progress-scoring.md is missing readiness threshold {threshold}")


def validate_score_calibration_surface(root: Path) -> None:
    """Check that the strict score-band calibration is present and consistent everywhere."""
    band_tokens = ["0-59", "60-69", "70-79", "80-89", "90-99"]

    required_terms = {
        "references/target-journal-scorecard.md": [
            "## Score bands and calibration",
            "## Conservative scoring defaults",
            "## Anti-inflation guardrails",
            "## Calibration anchors",
            "Not submission-ready",
            "Barely submission-ready",
            "Fluent writing alone never raises the score",
            "Any fatal flaw caps the total below 60",
            "Any major unresolved flaw caps the total below 80",
            "Strong sections do not compensate for fatal flaws",
            "must not score above 60",
            "must not score above 70",
            "must not score above 80",
            "must not score above 90",
            "95+ is possible only",
            "100 is effectively reserved",
            "report the lower one",
            "Blockers to the next band",
            "Path to higher bands",
            "Main reasons for the score",
            "Score band meaning",
        ],
        "templates/target_journal_scorecard.md": [
            "Score band meaning",
            "Main reasons for the score",
            "Anti-inflation check",
            "Blockers to the next band",
            "Path to higher bands",
            "To reach 60",
            "To reach 70",
            "To reach 80",
            "To reach 90",
            "To reach 100",
        ],
        "SKILL.md": [
            "0-59 not submission-ready",
            "90-99 very strong and rare",
            "fatal flaw caps the total below 60",
            "major unresolved flaw caps it below 80",
            "blockers to the next band",
        ],
        "roles/assess.md": [
            "strict band calibration",
            "anti-inflation guardrails",
            "blockers preventing the next band",
        ],
        "roles/journal.md": [
            "strict band calibration",
            "blockers to the next band",
        ],
        "system/coordinator.md": [
            "0-59 not submission-ready",
            "uncertain scores round down",
        ],
        "system/routing.md": [
            "strict band calibration",
            "fatal flaws cap below 60",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing strict score-calibration terms: {', '.join(missing)}")

    for rel in ["references/target-journal-scorecard.md", "templates/target_journal_scorecard.md"]:
        text = load_text(root / rel)
        missing_bands = [band for band in band_tokens if band not in text]
        if missing_bands:
            fail(f"{rel} is missing score-band tokens: {', '.join(missing_bands)}")

    # Cap values in the template must respect band semantics:
    # fatal < 60, major < 80, package-level < 90.
    severity_limits = {"Fatal": 60, "Major": 80, "Package": 90}
    template_text = load_text(root / "templates/target_journal_scorecard.md")
    cap_rows = 0
    for line in template_text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[1] in severity_limits and cells[2].isdigit():
            cap_rows += 1
            cap_value = int(cells[2])
            limit = severity_limits[cells[1]]
            if cap_value >= limit:
                fail(
                    f"templates/target_journal_scorecard.md cap `{cells[0]}` has severity "
                    f"{cells[1]} but cap value {cap_value} >= {limit}"
                )
    if cap_rows < 10:
        fail(
            "templates/target_journal_scorecard.md blocking-caps table must classify caps as "
            f"Fatal/Major/Package with numeric cap values, found only {cap_rows} classified rows"
        )

    # Lenient scoring language must never come back.
    forbidden_terms = [
        "score generously",
        "be generous with the score",
        "round the score up",
        "default to a high score",
        "90 = good",
        "95 = excellent",
        "99 = almost ready",
        "almost ready to submit, score",
        "reward fluent writing",
    ]
    forbidden_hits: list[str] = []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = load_text(path)
        for term in forbidden_terms:
            if term in text:
                forbidden_hits.append(f"{path.relative_to(root)}: {term}")
    if forbidden_hits:
        fail("inflated-scoring language found: " + "; ".join(forbidden_hits))


def validate_editorial_viability_surface(root: Path) -> None:
    """Prevent Article-vs-Analysis content-type mismatches from scoring as high readiness."""
    required_terms = {
        "SKILL.md": [
            "content-type identity",
            "editorial viability benchmark",
            "Article original-research gate",
        ],
        "system/coordinator.md": [
            "content-type identity",
            "editorial viability benchmark",
        ],
        "roles/assess.md": [
            "Article original-research gate",
            "editorial viability benchmark",
        ],
        "roles/journal.md": [
            "content-type identity",
            "editorial viability benchmark",
        ],
        "references/target-journal-scorecard.md": [
            "Content-type identity gate",
            "Article original-research gate",
            "editorial viability benchmark",
            "external benchmark reconciliation",
            "reframed as Analysis",
            "cap at 58",
            "cap at 65",
        ],
        "templates/target_journal_scorecard.md": [
            "Content-type identity gate",
            "Article original-research gate",
            "Editorial viability benchmark",
            "External benchmark reconciliation",
            "Content type mismatch",
            "Article identity not supported by original research",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing editorial-viability calibration terms: {', '.join(missing)}")


def validate_target_journal_scorecard_points(root: Path) -> None:
    for rel in ["references/target-journal-scorecard.md", "templates/target_journal_scorecard.md"]:
        text = load_text(root / rel)
        points: list[int] = []
        in_dimension_table = False
        for line in text.splitlines():
            if line.startswith("| Axis | Points |") or line.startswith("| Dimension | Max |"):
                in_dimension_table = True
                continue
            if in_dimension_table and not line.startswith("|"):
                break
            if not in_dimension_table:
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) < 2 or cells[1] in {"Points", "Max", "---:"}:
                continue
            if cells[1].isdigit():
                points.append(int(cells[1]))
        if sum(points) != 100:
            fail(f"{rel} scorecard dimension points must sum to 100, got {sum(points)}")


def validate_figure_layout_surface(root: Path) -> None:
    required_terms = {
        "SKILL.md": [
            "production-layout",
            "text wrapping",
            "rendered PNG/SVG whitespace balance",
            "map aspect",
            "color-scale/data-range fit",
            "footer collision",
            "rendered legibility",
            "journal_figure_text_drift",
            "embedded global title",
            "caption-like footer",
            "separate figure legend",
            "legend-data non-occlusion",
            "loc=\"best\"",
            "scripts/figure_legend_overlap_check.py",
        ],
        "references/figure-storytelling.md": [
            "Journal-artwork text contract",
            "Production layout contract",
            "hard text boundary",
            "wrap_text",
            "scripts/svg_layout_smoke_check.py",
            "scripts/figure_whitespace_smoke_check.py",
            "scripts/figure_code_smoke_check.py",
            "scripts/figure_scale_smoke_check.py",
            "Render the final figure",
            "content bounding-box imbalance",
            "--check-bottom-text",
            "Geospatial Panels And Color Scales",
            "aspect=\"auto\"",
            "unused green legend",
            "caption-like footer",
            "graphical abstract",
            "separate caption",
            "Legend non-occlusion contract",
            "loc=\"best\"",
            "legend-data geometry",
            "scripts/figure_legend_overlap_check.py",
        ],
        "scripts/svg_layout_smoke_check.py": [
            "long unwrapped text",
            "horizontal canvas bounds",
            "possible text overlap",
            "panel bounds",
        ],
        "scripts/figure_whitespace_smoke_check.py": [
            "content_bbox",
            "large {side} whitespace margin",
            "content occupies only",
            "check-bottom-text",
        ],
        "scripts/figure_code_smoke_check.py": [
            "global lon-lat imshow",
            "fixed 1-5 green-yellow-red risk scale",
            "low fig.text",
            "aspect=aspect",
            "embedded figure title",
            "embedded caption-like footer",
            "allow-embedded-title",
            "legend may cover curves",
            "loc='best' alone is not proof",
            "allow-unverified-inaxes-legend",
        ],
        "scripts/figure_legend_overlap_check.py": [
            "legend-data overlap detected after final layout",
            "legend_overlap_report",
            "assert_no_legend_data_overlap",
            "loc='best' alone is not proof",
        ],
        "scripts/figure_scale_smoke_check.py": [
            "unused_low",
            "low-color semantics",
            "observed values use only",
        ],
        "roles/assess.md": [
            "figure_whitespace_smoke_check.py",
            "figure_code_smoke_check.py",
            "figure_scale_smoke_check.py",
            "delivered figure is raster",
            "embedded global figure title",
            "caption-like footer",
            "separate figure legend",
            "figure_legend_overlap_check.py",
            "loc=\"best\"",
        ],
        "roles/draft.md": [
            "content bounding-box balance",
            "third of the canvas blank",
            "semantic palettes",
            "fig.text",
            "global figure title",
            "caption-like footer",
            "separate manuscript legend",
            "figure_legend_overlap_check.py",
            "legend occlusion",
        ],
        "references/target-journal-scorecard.md": [
            "large rendered whitespace imbalance",
            "distorted map aspect",
            "misleading unused semantic colorbar segments",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing figure layout terms: {', '.join(missing)}")


def validate_methods_si_reproducibility_surface(root: Path) -> None:
    required_terms = {
        "references/supplementary-information-audit.md": [
            "Reviewer-Reproducible Methods Gate",
            "Data inputs",
            "Preprocessing",
            "Notation",
            "Equations",
            "Output crosswalk",
            "scripts/docx_equation_smoke_check.py",
        ],
        "references/journal-structure-audit.md": [
            "zero Office Math objects",
            "scripts/docx_equation_smoke_check.py",
        ],
        "references/manuscript-heuristics.md": [
            "zero Office Math objects",
            "references/supplementary-information-audit.md",
        ],
        "roles/assess.md": [
            "package-cleanliness checks",
            "Office Math objects",
        ],
        "roles/draft.md": [
            "formal equations/predicates",
            "Office Math",
        ],
        "roles/journal.md": [
            "Methods/SI reproducibility gate",
            "thin Methods",
        ],
        "scripts/docx_equation_smoke_check.py": [
            "oMath",
            "formula_like_hits",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing Methods/SI reproducibility terms: {', '.join(missing)}")


def validate_high_impact_adversarial_surface(root: Path) -> None:
    required_terms = {
        "SKILL.md": [
            "High-impact journal adversarial mode",
            "default verdict is rejection",
            "claim-figure-source-data truth table",
            "Self-generated package anti-rationalization",
            "scripts/high_impact_submission_gate.py",
        ],
        "roles/assess.md": [
            "High-impact assessment output contract",
            "Desk-rejection verdict",
            "Central claim versus main-figure audit",
            "rendered visual",
            "harshest unresolved specialist objection",
        ],
        "roles/draft.md": [
            "references/claim_language_boundary.md",
            "Do not improve rhetorical force by dropping qualifiers",
            "source_data_only",
            "contradicted_by_figure",
        ],
        "roles/claim.md": [
            "references/claim_language_boundary.md",
            "rendered main figure",
            "ordinal diagnostic ranks",
        ],
        "roles/journal.md": [
            "references/nature-climate-change-editorial-gate.md",
            "Article vs Analysis forced decision",
            "display-item budget",
        ],
        "references/target-journal-scorecard.md": [
            "Self-generated package anti-rationalization rule",
            "Article vs Analysis forced decision",
            "Abstract/main-figure contradiction",
            "Central result source-data-only",
            "Display-item economy",
            "scripts/high_impact_submission_gate.py",
        ],
        "templates/target_journal_scorecard.md": [
            "High-impact adversarial audit",
            "Claim-figure-source-data truth table",
            "Self-generated package anti-rationalization rule applied",
            "Abstract/main-figure contradiction",
            "Central result source-data-only or visually ambiguous",
            "Display-item economy failure",
        ],
        "references/figure-storytelling.md": [
            "High-impact figure argument gate",
            "Main-figure scoring rubric",
            "Any central figure <80 blocks a manuscript score >=90",
            "A figure cannot pass only by being visually clean",
        ],
        "references/claim_figure_truth_table.md": [
            "Claim-Figure-Source-Data Truth Table",
            "contradicted_by_figure",
            "source_data_only",
            "Article cap 55",
            "Article cap 70",
        ],
        "references/claim_language_boundary.md": [
            "Claim Language Boundary",
            "ordinal diagnostic rank",
            "forbidden verbs",
        ],
        "references/nature-climate-change-editorial-gate.md": [
            "Desk-Rejection First",
            "Article vs Analysis Forced Decision",
            "Reviewer Panel Rule",
            "Display-Item Economy",
        ],
        "templates/reviewer_panel_card.md": [
            "carbon-cycle / global carbon budget",
            "figure editor",
            "Severity: fatal / major / moderate / minor",
        ],
        "templates/display_item_budget.md": [
            "Display Item Budget",
            "A six-figure package must not contain more than one provenance figure",
        ],
        "templates/ncc_desk_rejection_memo.md": [
            "Content-type identity verdict:",
            "Article vs Analysis decision:",
            "What the rendered figure visually implies",
        ],
        "templates/high_impact_audit_manifest.md": [
            "audits/claim_figure_truth_table.tsv",
            "audits/figure_scientific_scores.tsv",
            "scripts/high_impact_submission_gate.py",
        ],
        "scripts/high_impact_submission_gate.py": [
            "claim_figure_truth_table.tsv",
            "figure_scientific_scores.tsv",
            "major_issue_count",
            "contradicted_by_figure",
            "active cap",
        ],
        "platforms/codex/README.md": [
            "High-impact package generation note",
            "claim-figure truth table",
            "desk-rejection memo",
            "The audit must be allowed to lower the readiness score",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing high-impact adversarial terms: {', '.join(missing)}")


def validate_research_credibility_kernel_surface(root: Path) -> None:
    required_terms = {
        "SKILL.md": [
            "Research credibility and story kernel",
            "physical_or_empirical_outcome_validation",
            "process_direction_validation",
            "component_support_validation",
            "monitoring_or_observability_check",
            "diagnostic_consistency_only",
            "five-second central-result test",
            "story spine",
            "score cap reasons",
            "validation_class_confusion",
            "claim_boundary_gap",
            "uncertainty_propagation_gap",
            "figure_table_claim_gap",
        ],
        "references/research-credibility-story-kernel.md": [
            "Claim-level credibility validation",
            "Evidence-to-claim boundary discipline",
            "Result credibility gates",
            "Story-spine reconstruction",
            "Central-result figure/table gate",
            "Red-team reviewer simulation",
            "Score discipline",
            "Anti-overclaim rewrite checks",
            "Minimum useful output",
        ],
        "roles/assess.md": [
            "Central claim and credibility status",
            "Validation class and uncertainty boundary",
            "templates/claim_boundary_card.md",
            "templates/reviewer_red_team_matrix.md",
            "five-second central-result test",
            "score cap card",
        ],
        "roles/claim.md": [
            "Claim boundary card",
            "Validation class",
            "unit of claim",
            "physical_or_empirical_outcome_validation",
            "diagnostic_consistency_only",
            "component support as whole-system validation",
        ],
        "roles/draft.md": [
            "templates/story_spine.md",
            "anti-overclaim check",
            "effect size, denominator, uncertainty",
            "five-second central-result test",
        ],
        "roles/de-risk.md": [
            "Weakest inference link",
            "Validation upgrade plan",
            "Reviewer red-team matrix",
            "templates/credibility_validation_ladder.md",
        ],
        "roles/revise.md": [
            "Claim-boundary consequences",
            "templates/reviewer_red_team_matrix.md",
            "evidence gap, framing gap, methods gap, citation gap, communication issue, or reviewer overreach",
        ],
        "roles/journal.md": [
            "central claim is credible at the claim level",
            "templates/score_cap_card.md",
            "heuristic gap diagnosis",
        ],
        "references/figure-storytelling.md": [
            "Five-second central-result test",
            "templates/figure_table_claim_gate.md",
            "claim boundary",
        ],
        "references/target-journal-scorecard.md": [
            "Research credibility and validation class gate",
            "templates/credibility_validation_ladder.md",
            "score cap card",
        ],
        "templates/claim_boundary_card.md": [
            "Supported wording",
            "Unsupported wording",
            "Failure/contradiction trigger",
        ],
        "templates/credibility_validation_ladder.md": [
            "physical_or_empirical_outcome_validation",
            "component_support_validation",
            "diagnostic_consistency_only",
        ],
        "templates/story_spine.md": [
            "Misleading default",
            "Central answer",
            "Credibility check",
            "Boundary again",
        ],
        "templates/figure_table_claim_gate.md": [
            "one_sentence_message",
            "effect_size",
            "denominator",
            "visual_or_structural_failure",
        ],
        "templates/reviewer_red_team_matrix.md": [
            "Gatekeeper reader",
            "Methods/statistics reviewer",
            "Application/decision reviewer",
        ],
        "templates/score_cap_card.md": [
            "Hard caps",
            "Blockers to next band",
            "What would not raise the score",
        ],
        "templates/research_assessment.md": [
            "Central claim and credibility status",
            "Story spine diagnosis",
            "Score cap card",
        ],
        "templates/claim_audit.md": [
            "Claim boundary card",
            "Validation class",
            "Failure/contradiction trigger",
        ],
        "templates/claims_evidence_map.md": [
            "unit_of_claim",
            "validation_class",
            "five_second_central_result_test",
        ],
        "templates/evidence_register.md": [
            "Validation class",
            "Uncertainty excluded",
            "Scope boundary",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing research credibility kernel terms: {', '.join(missing)}")


def validate_contribution_first_narrative_surface(root: Path) -> None:
    """Ensure uncertainty supports the strongest defensible story instead of replacing it."""
    required_terms = {
        "SKILL.md": [
            "strongest defensible scientific product",
            "confidence architecture",
            "limitation triage",
            "direct observation, model prediction, sensitivity analysis, extrapolation",
            "historical samples and modern variables",
        ],
        "references/research-credibility-story-kernel.md": [
            "Contribution-first narrative",
            "Core result product",
            "confidence architecture",
            "Limitation triage",
            "Model, scenario, and spatial story rules",
            "historical samples and modern variables",
            "Editor pull test",
            "Reviewer attack test",
        ],
        "roles/assess.md": [
            "strongest defensible scientific product",
            "confidence architecture",
            "limitation triage",
        ],
        "roles/draft.md": [
            "strongest defensible scientific product",
            "confidence architecture",
            "direct observation, model prediction, sensitivity analysis, extrapolation",
        ],
        "roles/framing.md": [
            "Core result product",
            "confidence architecture",
        ],
        "templates/story_spine.md": [
            "Strongest defensible scientific product",
            "Confidence architecture",
            "Direct observation / model prediction / sensitivity / extrapolation boundary",
        ],
    }

    for rel, terms in required_terms.items():
        text = load_text(root / rel)
        missing = [term for term in terms if term not in text]
        if missing:
            fail(f"{rel} is missing contribution-first narrative terms: {', '.join(missing)}")


def main() -> None:
    root = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
    if not root.exists() or not root.is_dir():
        fail(f"skill path does not exist: {root}")

    validate_required_files(root)
    validate_skill_md(root)
    validate_openai_yaml(root)
    validate_referenced_paths(root)
    validate_long_markdown_navigation(root)
    validate_source_packaging_note(root)
    validate_managed_harness_surface(root)
    validate_clarification_interview_surface(root)
    validate_parameter_provenance_surface(root)
    validate_target_journal_scorecard_surface(root)
    validate_target_journal_scorecard_points(root)
    validate_reference_benchmark_surface(root)
    validate_generated_paper_evaluation_surface(root)
    validate_goal_progress_scoring_surface(root)
    validate_score_calibration_surface(root)
    validate_editorial_viability_surface(root)
    validate_figure_layout_surface(root)
    validate_methods_si_reproducibility_surface(root)
    validate_high_impact_adversarial_surface(root)
    validate_research_credibility_kernel_surface(root)
    validate_contribution_first_narrative_surface(root)
    print(f"OK: {root}")


if __name__ == "__main__":
    main()
