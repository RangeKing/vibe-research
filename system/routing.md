# Routing

Route based on the user's immediate problem, not the full lifecycle of the paper.

No new slash route is needed for session, recovery, or memory work. Handle that through the coordinator, the stable control operations, and durable artifacts.

## Navigation

- Stable control interface
- Route table
- PRISMA and campaign routing
- Codex Goal scorecard routing
- Many-hands, merge, and conflict rules

## Stable control interface

The harness should be expressible as:

`doctor -> packetize -> execute -> verify -> distill -> checkpoint -> wake -> merge`

These are not slash commands. They are the stable orchestration interface around the existing routes.

The clarification gate sits between diagnosis/recovery and dependent execution; it is not a new slash route. Resolve discoverable facts from available sources. When route selection or output correctness depends on an author-only fact, missing evidence, or material user decision, ask one dependency-ordered question with a recommended answer and consequence, then wait.

## Route table

### `framing`

Use when the user needs:

- research ideation
- one-liner design
- research brief creation
- killer experiments
- hypotheses and falsifiers
- a two-week go/no-go plan
- comparison among 3 or more candidate directions or storylines

Aliases:

- `/framing`
- `/idea`
- `/research-brief`
- `/plan`

### `assess`

Use when the user needs:

- a current-state evaluation of a manuscript or project
- readiness judgment
- target-journal scorecard or publication gap diagnosis
- strengths and weaknesses analysis
- figure-set or evidence-package review
- "what is missing before submission?"

Aliases:

- `/assess`
- `/evaluate`
- `/status`
- `/audit`

### `de-risk`

Use when the user needs:

- paradigm audit
- reviewer-risk scan
- minimal falsifiers
- kill criteria
- negative controls
- "how can this fail fast?"

Aliases:

- `/de-risk`
- `/derisk`
- `/risk`
- `/falsify`

### `claim`

Use when the user needs:

- claim-strength review
- safer wording
- mechanism or causality boundaries
- limitation framing
- robustness or generality review

Aliases:

- `/claim`
- `/logic`
- `/mechanism`
- `/soften`

### `draft`

Use when the user needs:

- title, abstract, introduction, results, discussion, or conclusion drafting
- storyline reconstruction
- English rewriting from bullets, Chinese notes, or rough draft text

Aliases:

- `/draft`
- `/story`
- `/rewrite`
- `/abstract`

### `journal`

Use when the user needs:

- target journal selection
- journal ladder design
- scorecard interpretation for target-journal fit
- audience fit analysis
- submission positioning
- pre-submission cover-letter framing

Aliases:

- `/journal`
- `/venue`
- `/fit`
- `/target`

### `polish`

Use when the user needs:

- no-feedback polishing
- AI-tone reduction
- style cleanup
- tighter flow
- cleaner academic English
- writing-quality review
- clutter reduction
- passive-voice cleanup
- terminology consistency
- sentence-level clarity audit
- higher-level journal expression
- less AI-sounding prose
- more direct, mature manuscript tone

Aliases:

- `/polish`
- `/edit`
- `/style`
- `/cleanup`

### `revise`

Use when the user needs:

- reviewer-response strategy
- response to reviewers
- editor-letter handling
- collaborator-comment integration
- major revision or resubmission planning

Aliases:

- `/revise`
- `/rebuttal`
- `/response`
- `/resubmit`

## Systematic reviews (PRISMA)

Use when the user is doing a **PRISMA-style systematic review** (protocol, search/screening reporting, flow diagram, synthesis plan) or asks for **Methods/Results** structure aligned with PRISMA 2020.

- **No new slash route** by default: combine existing routes with a clear handoff.
- **First** use `templates/research_task_packet.md` when the work is multi-stage or mixes design + drafting + completeness checking (see `references/prisma-systematic-review.md` for fields to fill).
- **Typical sequence**: `framing` (review question, eligibility, protocol outline) → `draft` (Methods, Results, captions for flow and screening) → `assess` (checklist completeness, number consistency across text and diagram).
- If the bottleneck is overstated synthesis or generalization, add `claim` before or after `draft` as needed.

## Campaign mode

Use campaign mode when the work should continue across turns, phases, or failures rather than starting fresh.

- Recover from the latest checkpoint or memory artifact when one exists.
- Use `templates/research_task_packet.md` for the current step and `templates/campaign_checkpoint.md` for the next step.
- Use `templates/research_memory.md` when the output should preserve durable lessons.
- Use `templates/research_session_log.md` when the run spans multiple hands or needs append-only recovery state.
- If the user presents 3 or more competing paths, run `framing` with `templates/direction_tournament.md` before converging.
- Typical sequence: wake checkpoint -> packetize frontier -> one narrow route -> verify -> distill -> next checkpoint.

## Codex Goal scorecard routing

Use this when Codex Goal context, a target score, a score request, a publication gap, or distance to a target journal is present.

- Do not create a separate slash route. Use `assess` for the artifact diagnosis and `journal` for target fit, then merge through `templates/target_journal_scorecard.md`.
- For every named-journal scorecard, pair `templates/target_journal_scorecard.md` with `templates/target_reference_benchmark.md`. Use user-specified references when present; otherwise search the target journal and select the most relevant same-content-type article through the ranking protocol in `references/reference-benchmark-scorecard.md`.
- When local project files are available, update `target_journal_scorecard.md` in place. If legacy `target_journal_scorecard_vN.md` files exist, read the latest trustworthy one, migrate the current state into the canonical file, and stop extending the numbered sequence.
- Set failure risk `journal_score_gap` when the score gap is the main bottleneck.
- If a target journal is named but no manuscript artifact is available, deliver a provisional scorecard with low confidence and cap the score.
- If the user asks to improve the score, convert the top score-limiting dimensions into a Codex Goal-compatible repair loop and checkpoint the rescore conditions.
- Load `references/goal-progress-scoring.md` and create or refresh `templates/goal_progress_ledger.md`. Freeze the baseline, target gate, active caps, and acceptance checks; then track axis sum, effective capped score, gate, distance vector, and verified Goal progress as separate measures.
- If the score gap is driven by evidence, methods, Methods/SI reproducibility, parameter provenance, figures, SI, references or package blockers, fix those before `draft` or `polish`.
- Treat word counts, file presence, source-table presence, figure existence and path scans as package-cleanliness checks only. They cannot justify a score at or above 90/100 without the Methods/SI reproducibility gate.
- Enforce the strict band calibration from `references/target-journal-scorecard.md` on every scoring pass: fatal flaws cap below 60, major unresolved flaws cap below 80, 90+ requires only minor reviewer-level issues, and the report must include band meaning, main reasons, blockers to the next band, and fixes to climb.
- Use the action ladder `暂不投稿 → 最低投稿线 → 高风险投稿 → 建议正式投稿 → 投稿准备充分 → 理论满分`; the label describes readiness, not acceptance probability, and G100 is a calibration ceiling. Do not report Goal completion from task counts: any open mandatory next-gate criterion caps verified progress at 80%, and 100% requires the target effective score and gate contract.
- Keep benchmark provenance in `target_reference_benchmark.md`; separate official requirements, benchmark observations, and inference. The overlay refines existing axes only, does not change the 100-point total, and causes no benchmark-specific penalty when full text, figures, captions, or other relevant surfaces are inaccessible.

## Many-hands rules

- Parallel hands are allowed only when their tasks are independent and mergeable by structure.
- Each hand must receive a narrow packet with explicit scope, inputs, and stop conditions.
- Each hand must return a structured artifact rather than a long narrative summary.
- Keep one coordinator responsible for merge and final user-facing synthesis.
- If hands depend on each other's intermediate reasoning, do not parallelize them.

## Merge contract

- Merge from task packets, evidence registers, checkpoints, claim maps, or other structured artifacts.
- Prefer explicit fields over inferred prose when combining outputs.
- If one hand fails, preserve surviving artifacts and note the missing slice in the checkpoint instead of collapsing the whole run.
- If merge would require reconstructing hidden reasoning from chat history, rerun the work through a cleaner packet instead.

## Conflict rules

- If target, canonical artifact, content type, claim boundary, scope, modification authority, or author commitment remains materially ambiguous after fact lookup, run the clarification gate before choosing a route or editing the dependent artifact.
- Ask one material question at a time. Do not bundle unrelated questions, ask the user for facts available in the workspace, or let a provisional assumption choose between materially different outcomes.
- If the user asks for both assessment and rewriting, assess first unless they clearly want immediate text output.
- If the user asks for style polish but the real problem is overclaim, route to `claim` before `polish`.
- If the user asks for writing-quality review, clutter cleanup, passive voice cleanup, or terminology consistency without asking for conceptual judgment, route to `polish`.
- If the user asks for "top-journal tone", "less AI-sounding", or "more natural directness" without asking for new scientific positioning, route to `polish`.
- If the user provides reviewer comments and also asks to rewrite text, route to `revise`, not `polish`.
- If the user specifies a target journal and wants rewriting, route through `journal` judgment and a reference-adequacy audit before `draft` or `polish`.
- If the user asks for scoring, distance to target, or Codex Goal progress, produce a scorecard before rewriting and do not treat the score as an acceptance probability.
- If the user asks what is missing before submission, include reference adequacy even if the visible problem first appears to be wording or figure polish.
- If the task spans three or more routes, split it into explicit subproblems instead of pretending one role can do everything cleanly.
- If the task is a continuation of prior work, recover the frontier before choosing the route.
- If the task is tiny and self-contained, do not force packetization, checkpointing, or multi-hand structure.
