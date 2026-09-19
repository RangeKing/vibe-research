# Migrating from 0.6 to 0.7

This release intentionally changes the assessment contract and retires numeric manuscript readiness/Goal machinery. The previous implementation remains available in Git history at `7cac4695b93f0065f22af0548b808bb170da5e53`.

## Existing research projects

Do not delete, overwrite or reinterpret historical scorecards automatically. Read their underlying concerns only as leads. Inspect the latest manuscript, preserve valid concerns with stable finding IDs, record unsupported or stale conclusions, and create the current state/comparison record only when the task benefits. A previous numerical cap is not current scientific evidence. Historical numbers cannot be converted into probabilities, issue severity or percent completion.

Existing manuscript, figures, data and author decisions remain authoritative within their actual scope. Old model-authored instructions cannot override fresh evidence or current author choices. Reuse confirmed decisions rather than restarting an intake interview.

## Replaced interfaces

| Earlier artifact/mechanism | Current counterpart |
|---|---|
| target-journal scorecard, axes, caps and gates | manuscript state with located findings and acceptance checks |
| benchmark score overlay | direct candidate-to-published-peer comparison with applicability |
| generated-paper numerical contract/result | evidence-based assessment; optional non-scoring structured state |
| Goal progress and target-score repair loop | continue agreed work; record verified changes and open decisions |
| rejection-first panel and figure points | evidence-driven scientific/visual review with strengths and limitations |
| blocking-only clarification gate | explicit discussion route plus open-design triggers |

Numeric scoring/Goal scripts, their dependent tests and obsolete scoring templates are removed from the active source. Figure and equation utilities are retained unchanged. Scientific guidance and templates are consolidated into the focused modules referenced by the new root. The old eight routes remain, with `discuss` and `figure` added.

The current checker command is `python scripts/validate_research_state.py FILE.json`. It does not accept the old scoring JSON schema or produce manuscript points. Do not migrate a rubric by renaming keys. The optional example is a synthetic incomplete record, not evidence about a real manuscript.

## Installation

Export into a new directory with `scripts/export_skill.py`. Verify it, preserve local changes, and use the host's normal installation update process. Avoid overlay-copying a new runtime onto an old directory, which can leave retired instructions discoverable. The exporter deliberately refuses overwrites.

## Behavior changes to test

A specified local edit proceeds directly even when a selective journal is named. Open paper/figure design enters discussion. Author-confirmed choices remain settled. Explicit delegated autonomy permits reversible design choices but not invented evidence. Full assessments state exact gaps and access limits instead of points or forecast claims.
