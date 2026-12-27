# Evidence-based manuscript state

## Purpose

Establish what the current manuscript actually supports, which concrete defects or gaps remain, and what evidence will verify each improvement. Use inline findings for local tasks, `templates/manuscript_state.md` for substantial assessments or ongoing projects, and an optional `research_state.json` when machine-checked structure helps.

## Establish scope and inspected surfaces

Record manuscript identity/revision, requested scope, settled target/content type (if any), inspected surfaces, and access limits. Tailor applicable dimensions to the study design: question and contribution; claim-to-evidence alignment; design and controls; statistical validity; uncertainty and generality; figures and tables; internal numerical/terminology consistency; argument and prose; references and provenance; Methods/SI reproducibility; and submission readiness.

## Evidence-linked findings

Assign each substantial finding a stable ID and state:

| State | Meaning |
|---|---|
| `supported` | Inspected material supports this aspect within its stated scope |
| `action_needed` | A located, applicable defect or improvement need has been demonstrated |
| `unknown` | Evidence or access is insufficient to judge |
| `not_applicable` | Criterion falls outside this study or task (explain briefly) |
| `resolved` | A prior issue passed its acceptance check on the current revision |

For `action_needed`, classify severity by impact on the manuscript's case: **critical** (central claim unsupported or contradicted), **major** (substantive validity, interpretability, or reproducibility gap), or **minor** (localized presentation or production fix). Keep inaccessible evidence in `unknown` with severity `none`.

Each finding records: exact candidate location and observation, scientific consequence, criterion basis (`scientific_standard`, `official_requirement`, `peer_observation`, or `inference`), inspected peer comparison if relevant, recommended action, and a concrete acceptance check. Capture strengths and justified divergences alongside defects, and prioritize next moves by impact on the central claim, dependency, and effort.

Example of a concrete finding: *“Abstract claims population prevalence, whereas Methods samples volunteers (`Methods, para 2`); either establish a weighting/sampling basis or narrow the estimand. Acceptance check: matching population and denominator across Abstract, Methods, figures, and source data.”*

## Forensic consistency and numerical audit

For full drafts, tables, or pre-submission checks, run a deterministic consistency pass before finalizing prose:

1. **Mechanical and hygiene sweep first:** run `scripts/manuscript_consistency_check.py` on manuscript Markdown, plain text, LaTeX, or `.docx` files (adding `--term-group` for key methods, cohorts, or variables) to surface terminology, precision, and equivalent-unit drift plus leaked QA-log phrases, binary archive filenames, and pseudo-`Source Data` aliases; inspect every flagged context before editing.
2. **Single-run canonical lock & post-recalculation sweep:** confirm every unit count, summary metric, embedded figure, SI table, and citation-check ledger belongs to **one canonical pipeline run** (catching mixed numbers from earlier vs. corrected runs). After any upstream recalculation, re-verify universal quantifiers (`all`, `100%`, `zero`, `none`, `feasible`) and dynamic validator bounds so near-boundary shifts (e.g., `100%` -> `99.8%`, or `feasible` -> `infeasible`) are updated everywhere.
3. **Arithmetic, bounds, and code-to-prose fidelity:** verify subgroup sums against cohort totals, deltas (`mean - baseline`), retention ratios, percentage/probability bounds (`[0, 100]` / `[0, 1]`), metric identities, and whether equations/spatial operations in prose match actual executed code order, projections, boundary inclusion (`<` vs. `<=` on quantized grids), and fallback assignment branches.
4. **Prose versus displays:** check every superlative (`highest`, `always`, `across all`), rank-order claim, aggregated-versus-subtype bar label, and overlapping error-bar comparison against its source table and rendered figure; verify internal summaries agree across Abstract, Results, Discussion, and Conclusion.
5. **Inferential unit and provenance:** verify the unit of analysis, train/validation/test isolation, administrative/spatial boundary provenance, and dispersion plausibility (e.g., near-zero variance in one group, identical rows after filtering).
6. **Reproducibility-first gate:** when planning new experiments or recalculations, confirm existing code and artifacts reproduce baseline numbers first and trace any numerical discrepancy to its upstream shared input table before patching downstream functions.

Classify forensic anomalies carefully: distinguish a **confirmed internal error** (arithmetically proved from supplied material) from **aggregation ambiguity** (undefined denominator/aggregation), **provenance gap**, or **not assessable** until raw data or author clarification confirms it.

## Independent multi-lens pre-submission review

When the user asks for simulated peer review or pre-submission critique on a substantial draft and the host supports isolated subagents:
- Freeze one immutable review packet (supplied manuscript, verified anchors, assessment boundary) without injecting suspected conclusions.
- Run distinct emphasis lenses independently in separate contexts and freeze each report before comparing them, preserving genuine agreement or divergence.
- Run the forensic consistency audit as a separate editorial pass, then synthesize consensus blocking concerns, single-lens concerns, and forensic findings visibly apart.

When isolated contexts are unavailable, run a single-thread multi-lens assessment labeled clearly as self-review.

## Reassessment and structured validation

On revision, keep stable IDs and mark an issue `resolved` only after verifying its acceptance check against the current revision. A wording fix can resolve an overclaim while leaving an underlying validation gap open. Treat a changed comparator set or criterion as a changed assessment basis rather than manuscript improvement.

If historical scored reports exist in a project, read their substantive concerns only as leads against the latest artifacts without auto-converting old points or modifying historical files.

When maintaining `research_state.json` (see `templates/research_state.example.json`), validate structure with `scripts/validate_research_state.py` — structural validity verifies schema consistency, not scientific truth.
