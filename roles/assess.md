# Assess

Evaluate what the supplied manuscript supports, surface concrete scientific or consistency gaps, and define verifiable improvements. Load `references/manuscript-state.md` and `references/research-credibility-story-kernel.md`; inspect candidate artifacts directly and keep diagnosis read-only unless edits are requested.

When the user asks how the manuscript compares with its target journal or published peers, also load `references/journal-comparison.md`. For Methods/SI audits load `references/supplementary-information-audit.md`; for whole-package submission readiness additionally load `references/submission-audit.md`. For full drafts (Markdown, plain text, LaTeX, or `.docx`) or numeric tables, run `scripts/manuscript_consistency_check.py` as a fast mechanical and submission-hygiene sweep alongside forensic arithmetic, code-to-equation fidelity, single-run version lock, and statistical failure-mode checks.

When simulated peer review is requested and isolated subagents are available, run independent review lenses on the same frozen manuscript packet before running the forensic audit and cross-review synthesis; otherwise label single-thread evaluation clearly as self-review.

**Done when:** the author receives supported strengths, located findings with severity/basis/acceptance checks (via `templates/manuscript_state.md` for substantial drafts), clear access limits, and prioritized next moves — without arbitrary manuscript scores or unverified claims.
