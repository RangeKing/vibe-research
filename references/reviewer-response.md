# Reviewer response and revision package craft

Load when planning, drafting, auditing, or finalizing responses to actual reviewer, editor, or collaborator comments. Keep local edits to a single reply bounded; apply the full package workflow when building a complete revision strategy or point-by-point response set.

## Intake, partial-comment extrapolation, and structural triage

Extract manuscript metadata, decision type (`Minor Revision`, `Major Revision`, `Revise & Resubmit`, `Transfer`, `Collaborator / Advisor Review`, or `Appeal-like`), editor instructions (`E.1`, ...), and reviewer or inline margin comments (`R1.1`, `MC9`, `SC1`, ...) from supplied letters or annotated `.docx`/PDF drafts (filtering out automated tool markup when isolating human reviewer/co-author comments). Ask whether a journal decision is Major or Minor only when it governs a full package strategy and cannot be read from the letter. Treat appeal-like challenges to a rejection as a separate task governed by the journal's appeal rules.

Before planning edits, test whether comments represent **exhaustively marked local items** or **partial-sample signals of systemic defects**:
- **Extrapolate partial annotations across the entire package:** co-authors, advisors, and referees frequently stop annotating repetitive issues partway through a manuscript or SI (often signaling *"check the whole text for formula definitions and flow; I won't mark the rest"* or *"statements like this are unnecessary"*). Group comments into underlying **defect classes** (e.g., front-loaded Introduction mechanics, coined pipeline jargon, inverted unit definitions across SI notes, undefined equation symbols, QA/checksum audit-log prose, or missing pseudo-table aliases) and audit **all unannotated sections** (such as later Results, Methods, and SI Notes) for every instance of those classes.
- **Escalate from point-patching to structural reorganization when architecture is at fault:** do not reduce genre mismatch, dependency inversion, or front-loaded framing to a "minimal local patch list" that inserts defensive explanation sentences onto a broken structure. Reorder sections/SI notes into a unidirectional flow, unify terminology across the whole manuscript, and replace repository audit logs cleanly while preserving local surgical edits for genuinely isolated issues.

## Separate action from verification status

Track **what scientific response is planned** separately from **whether the artifact change is verified**:

- **Action:** `accept_text`, `accept_analysis`, `accept_experiment`, `accept_figure`, `clarify_existing`, `add_citation`, `soften_claim`, `partial`, `disagree`, `out_of_scope`, `needs_author_input`.
- **Work status:**
  - `verified_done`: matched directly to an inspectable revised passage, analysis output, figure, or repository record.
  - `reported_done_unverified`: author reports completion, but the revised artifact has not been inspected yet.
  - `todo`: concrete text, analysis, or experimental work still pending.
  - `needs_author_decision`: depends on an author commitment, missing factual detail, or approval to disagree.
  - `not_feasible`: outside study design/scope, paired with a bounded rationale and claim/limitation adjustment.

Derive package readiness directly from per-item status (`ready_to_submit`, `draft_with_placeholders`, `needs_author_input`, or `blocked`), keeping unperformed work visibly marked with placeholders (`AUTHOR_INPUT_NEEDED`).

## Mutual-blindness hygiene

When multiple reviewers raise repeated or conflicting requests:
- Coordinate the single scientifically coherent manuscript decision inside an internal/editor strategy summary.
- Write each reviewer-facing response as a standalone document explaining the manuscript change directly to that reviewer, without citing another reviewer's comments, IDs, or replies.

## Constructive response patterns

Keep tone cooperative, evidence-forward, and concise for rapid editorial auditing:

- **Reviewer missed existing material (clarity-signal reframing):** treat the miss as a sign that visibility or signposting fell short. Answer directly, tighten wording or cross-references in the manuscript, and cite the updated location rather than writing that the reviewer misunderstood or that it was already stated.
- **Evidence-forward disagreement:** acknowledge the concern, narrow the exact disputed point, ground the argument in manuscript evidence, external literature, or estimand scope, and add a small manuscript clarification where the original phrasing invited confusion.
- **Out-of-scope or infeasible experiment:** acknowledge scientific value, ground the boundary in study design or claim scope (not time, funding, or convenience), offer existing/alternative evidence, and narrow the claim or add an explicit limitation in Discussion.

## Anti-accretion and package synchronization

Answer each reviewer completely in the response letter while keeping manuscript main-text edits tight: prefer replacement or compression over appending, and route non-central robustness checks to SI unless they change the central interpretation (see `references/writing.md`).

Every manuscript edit can invalidate quoted excerpts, line/page numbers, and clean-versus-marked agreement. After editing the manuscript alongside a response letter, re-verify:
1. every quoted revised excerpt matches the final manuscript verbatim;
2. clean and marked manuscripts agree once revision markup is stripped;
3. section, figure, table, and SI pointers resolve cleanly;
4. `scripts/manuscript_consistency_check.py` passes cleanly on updated Markdown, LaTeX, or `.docx` files.
