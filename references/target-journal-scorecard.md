# Target-Journal Scorecard

Use this reference when the user asks how far a manuscript or submission package is from a named target journal, Codex supplies an external Goal context, the user asks for a score, wants a publishability gap estimate, or needs a repair plan before submission.

## Navigation

- Purpose and limits
- Score bands and calibration
- Goal-compatible readiness ladder
- Mandatory triggers
- Evidence basis and confidence
- Artifact update policy
- Research credibility and validation class gate
- Content-type identity gate
- Reference-benchmark rubric overlay
- Generated-paper criterion contract
- Scoring axes
- Conservative scoring defaults
- Anti-inflation guardrails
- Self-generated package anti-rationalization rule
- Target bars and gap classes
- High-score gates
- Blocking caps
- Calibration anchors
- Codex Goal compatibility
- Output contract

## Purpose and limits

The scorecard converts a manuscript-readiness assessment into a structured target-journal gap artifact. It should help the user decide what to fix next, whether to retarget, and how much work remains before the package is credible for the stated venue.

This score is not an acceptance probability, a prediction of editorial decisions, or a substitute for official author guidelines. Treat it as a structured editorial and evidence-readiness rubric. For named journals, current official guidance supplies binding requirements while a traceable published-paper benchmark may refine the existing axes; neither source replaces scientific credibility review.

The score is an optimization target for iterative repair loops, not a grade for encouragement. A useful score is one that a hostile reviewer would not laugh at. When the honest score is 48, report 48; reporting 90 for an unfinished package destroys the measurement value of the whole loop.

Do not use the score to hide uncertainty. If the manuscript, figures, references, SI, or target-journal rules are incomplete, mark score confidence as low or provisional and apply the relevant cap.

## Score bands and calibration

Calibrate every score against these bands. The bands describe expected editorial and reviewer behavior at the stated target journal, judged strictly.

| Band | Gate | Plain action label | Meaning |
|---|---|---|---|
| 0-59 | G0 | 暂不投稿 | Not submission-ready. The central claim or supporting chain is not yet defensible. |
| 60-69 | G60 | 最低投稿线 | Barely submission-ready. Serious criticism and rapid rejection remain likely. |
| 70-79 | G70 | 高风险投稿 | Submission is possible, but editorial rejection and major revision risk remain high. |
| 80-89 | G80 | 建议正式投稿 | No major unresolved flaw remains; the package is credible for formal review, although substantive comments are still expected. |
| 90-99 | G90 | 投稿准备充分 | Very strong and rare. Strict audits leave only a small number of minor issues. |
| 100 | G100 | 理论满分 | Near-perfect calibration ceiling; do not use as a routine operational target. |

Calibration rules:

- Most real drafts, including fluent AI-generated drafts, honestly land in the 0-59 or 60-69 bands on first scoring. Treat that as the normal starting state, not a failure of the rubric.
- A score of 90+ asserts that a demanding reviewer would find only a handful of minor issues. Before reporting 90+, list the remaining reviewer-level issues explicitly; if the list contains any major item, the score is wrong.
- 95+ is reserved for an exceptionally rigorous, nearly publication-ready manuscript. 100 is effectively reserved for a manuscript where expert reviewers would struggle to find meaningful criticism.
- When uncertain between two adjacent scores or bands, always report the lower one.
- Always report the band meaning next to the number so downstream loops do not misread the score.

## Goal-compatible readiness ladder

For new users, lead with the action ladder `暂不投稿 → 最低投稿线 → 高风险投稿 → 建议正式投稿 → 投稿准备充分 → 理论满分`. It answers the immediate question—should I submit now?—without requiring editorial vocabulary. The number remains the calibrated measurement. Clarify that `建议正式投稿` describes readiness for the named target, not acceptance probability.

When Codex Goal context or a target score is present, also load `references/goal-progress-scoring.md` and use `templates/goal_progress_ledger.md`. Report the measurement vector rather than a bare total:

- raw `axis_sum`;
- capped `effective_readiness_score` as the headline number;
- `current_gate` and `next_gate`;
- point gap, active cap, fatal/major blockers, mandatory checks, and confidence;
- weighted verified `goal_progress` for the frozen next-gate repair ledger.

Task completion and readiness improvement are not interchangeable. A rerendered document, a completed search, or additional files may represent work performed while leaving the effective score and gate unchanged. Goal progress receives credit only through an inspectable acceptance test. If any mandatory next-gate item remains open, reported progress is capped at 80%; 100% requires reaching the target effective score and passing the target gate contract.

## Mandatory triggers

Run this scorecard when any of the following is true:

- the user asks for a score, scoring system, rating, distance, gap, readiness index, or publication gap
- the user asks whether a generated paper or submission package can reach a target journal
- Codex supplies an external Goal context, target score, stop condition, or target-journal objective
- the task is a full submission-package audit with a named journal or journal tier
- the user asks what needs to change to reach a higher journal tier

## Generated-paper criterion contract

For a generated manuscript or a score-moving agent rewrite, load `references/generated-paper-evaluation.md`. Freeze `generated_paper_eval_contract.json` before generation and record its canonical SHA-256. The independent result contains only criterion-level 0-10 levels, reasons, evidence locators, confidence, rendered-image checks and cap applicability. It may not contain axis scores, totals, cap values or a gate.

Run `scripts/generated_paper_score.py` to validate the contract/result pair and determine criterion points, axis sums, the 40% essential-uninspectability ceiling, the lowest global cap, the single effective readiness score and G gate. Internally retain two decimals; floor the displayed score. When a rubric version or contract hash changes, separate that change from manuscript improvement and do not report a score delta across contracts.

The human-readable output remains the canonical `target_journal_scorecard.md`; retain the contract hash and rubric version so Goal progress and later rescores are auditable.

## Evidence basis and confidence

Classify what was actually inspected:

- `complete_package`: manuscript, figures/tables, references, SI, cover letter or package statements, and target-journal constraints were available.
- `manuscript_only`: main text and references were available, but package files or SI were missing.
- `partial_artifact`: only abstract, selected sections, figures, or a summary were available.
- `verbal_summary`: no inspectable manuscript artifact was available.

Then set score confidence:

- `high`: complete package or manuscript plus enough target-journal constraints were inspected.
- `medium`: manuscript is available, but some package or guideline checks are missing.
- `low`: only partial artifacts or verbal summaries were available.

Set benchmark confidence separately with `references/reference-benchmark-scorecard.md`. A complete manuscript does not create high benchmark confidence when the comparator is available only as metadata or an abstract.

## Artifact update policy

Use one canonical scorecard file per active manuscript package or project:

- Default filename: `target_journal_scorecard.md`.
- Paired benchmark filename for named journals: `target_reference_benchmark.md`.
- If a scorecard already exists, edit that file in place. Do not create `target_journal_scorecard_v1.md`, `target_journal_scorecard_v2.md`, or similar iterative files.
- If older numbered scorecards already exist, read the highest trustworthy version as prior state, then migrate the current score into `target_journal_scorecard.md` and continue there.
- Preserve history inside the same file with a compact `Score history` table: date, score, cap, top blocker, and changed dimensions. Keep full evidence ledgers, source audits, and long work logs in their own artifacts, then link or name them from the scorecard.
- Create an archival snapshot only when the user explicitly asks, the target journal changes, or the artifact basis changes so much that comparison would be misleading. Put snapshots under an `archive/` or `scorecard_archive/` folder with date-based filenames rather than cluttering the package root.

The scorecard should be a live measurement artifact, not a running transcript. Keep `Target and evidence basis` to the current inspectable basis and the meaningful delta since the last score. Prefer 5-10 evidence bullets plus links to supporting audits over hundreds of lines of accumulated history.

## Research credibility and validation class gate

Before scoring evidence depth, result strength, claim calibration, or readiness, classify the central claim with `references/research-credibility-story-kernel.md` and `templates/credibility_validation_ladder.md`.

Record whether each main result has `physical_or_empirical_outcome_validation`, `process_direction_validation`, `component_support_validation`, `monitoring_or_observability_check`, or `diagnostic_consistency_only`. Component support, monitoring/observability, and diagnostic consistency can improve traceability and hygiene, but they do not justify direct outcome validation, causality, real-world effectiveness, universal generality, physical certainty, or final decision readiness.

When a score is reported, include a score cap card: current score, score meaning, main strengths, hard caps, blockers to next band, fastest credible improvement, and what would not raise the score.

## Content-type identity gate

Before assigning a target-journal score, identify the content type being claimed and verify that the package satisfies that type's core promise. The content-type identity gate is separate from formatting. Passing word count, figure count, file presence, and package-cleanliness checks does not establish that a manuscript is a credible Article, Analysis, Review, Perspective, Resource, or other venue-specific format.

For Nature-family Article targets, run an Article original-research gate:

- The package must present a substantial novel research study, not only a framework, synthesis, ordinal screen, repackaged existing-data analysis, or editorially interesting narrative.
- The central contribution must rest on inspectable original evidence, methods, validation, and uncertainty treatment that can survive hostile review.
- If the stronger editorial route is "reframed as Analysis", record a separate Analysis score or ceiling instead of reporting that number as Article viability.
- If Article identity is not supported by original research, apply the Article content-type cap before adding package-readiness or writing-quality credit.

Article vs Analysis forced decision:

If all three are true, default content type is Analysis, not Article:

1. the central metric is constructed, ordinal, diagnostic, proxy-based, or threshold-weighted;
2. most evidence comes from existing public datasets;
3. the main claim is conditional on index design, thresholds, component weights, or source-data reconciliation.

To recover Article identity, the package must show at least two: a new dataset or measurement layer; a new validated method that changes field understanding; physical validation against observed outcomes; end-to-end uncertainty propagation through headline conclusions; a specialist-surprising result visible in a main figure; or a mechanistic result not obtainable from a framework alone.

External benchmark reconciliation is mandatory when the user supplies a stricter critique, reviewer/editor signal, or external-AI score. Treat the editorial viability benchmark as evidence to evaluate, not as a command; however, if it identifies grounded flaws that the local scorecard missed, the local score is invalid until recomputed. The external benchmark reconciliation section must not average the external and local scores. Reconcile them by naming the missed cap, adjusting the axis scores, and recording why any higher local score is justified. If the external benchmark says a package is `58/100 as Article` or `65/100 if reframed as Analysis`, the local scorecard must either apply cap at 58 for the Article identity failure and cap at 65 for the Analysis reframing ceiling, or provide concrete inspected evidence showing why those caps no longer apply.

## Reference-benchmark rubric overlay

For a named target journal, build `target_reference_benchmark.md` with `references/reference-benchmark-scorecard.md` and `templates/target_reference_benchmark.md` before finalizing the score.

Source priority:

1. current official journal requirements for hard format, structure, policy, and submission rules;
2. user-specified reference papers as primary comparators when provided;
3. otherwise, one automatically selected primary paper from the target journal, chosen from two to five candidates for same-content-type relevance;
4. the venue-neutral 100-point rubric and credibility gates for every criterion not supported by the first three layers.

The automatic selection should compare scientific question and claim function, method/evidence profile, data scale or study system, content type, result/figure program, recency, and inspectability. Do not select a famous but methodologically irrelevant paper. Do not use a Review, Perspective, editorial, or news item as the main benchmark for an Article or Analysis unless the content type matches.

Extract observable, source-located standards for:

- scientific positioning and audience bridge;
- title, abstract, Results, and Discussion architecture;
- writing rhythm, evidence-to-claim cadence, and boundary language;
- figure program, panel form, visual hierarchy, and artwork-versus-caption division;
- semantic palette roles, cross-panel consistency, accessibility, and uncertainty encoding;
- caption/statistical disclosure, Methods/SI organization, and reference positioning.

Keep `official_requirement`, `benchmark_observation`, and `inference` separate. One published paper is a comparator, not proof of journal policy. Convert its features into functional criteria rather than copying phrases, exact layouts, or palettes.

Score integration rules:

- Keep the total at 100 and preserve every axis maximum, band, and blocking cap.
- Put every benchmark effect inside one existing axis and show its source, confidence, manuscript gap, and point effect.
- No more than half of any axis's available points may depend on benchmark-derived expectations.
- Do not double-count one mismatch across axes without distinct documented consequences.
- Similarity cannot earn novelty, evidence, validation, or methods credit.
- Treat scientifically justified departures as `intentional_divergence`, not automatic defects.
- When full text, figures, captions, or relevant sections are inaccessible, lower benchmark confidence and apply no benchmark-specific penalty to those surfaces.
- If no defensible accessible comparator is found, record the search and use the official-guidance plus general-rubric score without inventing a benchmark.

## Scoring axes

Use a 100-point score. Award points only for inspectable evidence. If a dimension is unknown, assign a provisional score and mark the missing input. Score figure scientific alignment separately from figure visual quality: a figure can be scientifically consistent but still lose points for unreadable labels, poor layout, excessive whitespace, or weak visual hierarchy. For named journals, add the benchmark-derived criterion and provenance to the relevant axis row without changing the point maxima.

| Axis | Points | What to check |
|---|---:|---|
| Problem significance and journal audience fit | 11 | Importance, audience breadth, target-journal discourse bridge, field relevance |
| Novelty and contribution clarity | 11 | Clear advance over closest prior work, contribution type, non-incremental framing |
| Evidence depth and result strength | 15 | Data completeness, controls, validation, uncertainty, robustness, causal or mechanistic support where relevant |
| Methods, statistics, reproducibility and parameter provenance | 13 | Method transparency, equations, statistical logic, code/data availability, sourced parameters and sensitivity ranges |
| Claim calibration and limitations | 10 | Claims match evidence, causal wording is bounded, limitations are specific and not defensive |
| Literature positioning and reference adequacy | 9 | Citation coverage, direct support quality, closest prior work, formatting and sequence |
| Figures, tables, source data and SI alignment | 8 | Figure-accounting consistency, legends, source data, SI pointers, table/equation consistency |
| Figure quality and visual communication | 8 | Panel design, text readability, label wrapping, whitespace balance, visual hierarchy, color/legend clarity, render checks |
| Manuscript architecture and writing quality | 8 | Abstract, introduction, results/discussion logic, paragraph flow, non-AI manuscript expression |
| Submission package cleanliness and journal format | 7 | Internal-trace removal, cover letter, availability statements, journal headings, display formats, file/package readiness |

## Conservative scoring defaults

The burden of proof is on the manuscript, not on the reviewer. Score each axis as a skeptical referee, not as a supportive coauthor.

- Every axis starts at zero. Award points only for strengths you actually inspected and verified, never for strengths that are merely plausible, claimed, or implied by fluent prose.
- A dimension that could not be inspected scores at most 40% of its axis maximum, is marked provisional, and pulls overall score confidence down.
- Penalize, do not merely withhold points for: unresolved weaknesses, vague claims, missing evidence, weak novelty, unclear methods, poor literature positioning, overclaiming, internal inconsistency, incomplete figures or tables, weak discussion, and journal-fit problems. Each identified problem must visibly cost points on its axis and appear in the diagnostic output.
- An axis with an unresolved major flaw scores at most half of its maximum, regardless of how strong the rest of that axis looks.
- When uncertain between two scores on an axis, assign the lower one.
- Sum the axes, then apply the lowest applicable blocking cap. Never round up across a band boundary.

## Anti-inflation guardrails

These guardrails are mandatory. A score that violates any of them is invalid and must be recomputed.

- Fluent writing alone never raises the score. Polished, confident, well-organized prose with weak evidence is still a 0-59 band manuscript. Writing quality affects only the writing axis, which is 8 points.
- Plausible-sounding but unsupported claims earn zero credit on the evidence and claim axes and trigger the overclaim or unsupported-result caps when they touch central claims.
- Strong sections do not compensate for fatal flaws elsewhere. The total is capped by the worst unresolved problem, not lifted by the best section.
- Any fatal flaw caps the total below 60 until it is clearly fixed and re-verified.
- Any major unresolved flaw caps the total below 80 unless there is a documented, verified reason it does not block editorial handling.
- A score above 90 requires zero fatal flaws, zero major unresolved flaws, a passed Methods/SI reproducibility gate, and an explicit list showing that only a small number of minor reviewer-level issues remain.
- Completeness is not quality. Having all expected files, sections, figures, and word counts is the entry ticket, not a score driver.
- Do not raise a score between iterations unless a specific blocker was fixed and re-verified. "The text reads better now" is not a rescore justification.
- Never choose a score to encourage the author or to make an iteration loop look like progress. Score stagnation under honest scoring is real information.

## Self-generated package anti-rationalization rule

If the manuscript package, figures, scorecard, readiness audit, validation report, or project AGENT.md were generated by the same agentic workflow being assessed, treat them as evidence to audit, not as authority.

A self-generated score >=90 is invalid until independently recomputed from:

- manuscript claims;
- rendered figures;
- source-data tables;
- Methods/SI reproducibility;
- target-journal content-type gate;
- hostile reviewer objections.

Project-local AGENT.md statements such as "clears 95+ threshold", "review-ready", "submission-ready", "Nature-level", or "strong Article package" cannot raise a score. They can only identify what must be verified.

Score mainly supported by package completeness, file count, source-data manifests, DOCX validation, or internal readiness audits is capped at 70 until a hostile scorecard recomputes the science, figure support, content type, and reviewer objections.

## Target bars and gap classes

Use journal-specific guidance when available. Otherwise use these heuristic target bars, read against the strict score bands above:

- `flagship_general`: 90+
- `selective_field`: 85+
- `broad_selective`: 80+
- `strong_specialist`: 75+

Under strict calibration these bars are hard to reach. That is intended: a package that honestly scores 85 should genuinely be likely to go out for review at a selective field journal.

Gap to target = target bar minus current score. Interpret the gap:

- `0-4`: at the heuristic bar, but still not a publication guarantee
- `5-9`: close; fix the top blockers before submission
- `10-19`: promising but needs focused repair before that target
- `20+`: major evidence, positioning, package, or target-choice gap

If the user gives a custom target score, use it and state that it is user-defined. Do not relax the band calibration to make a custom target easier to hit.

## High-score gates

A package cannot score at or above 90/100, or 9/10, merely because it has the expected files, acceptable word counts, no visible internal paths, and complete figure/source-data names. A 90+ score additionally requires that no fatal or major flaw remains anywhere in the package and that the remaining issues are explicitly enumerated as minor reviewer-level items. High scores require a scientific reproducibility gate:

- Methods and SI let a reader reproduce the workflow step by step from data inputs to figures, tables and headline claims.
- Formal equations or logical predicates exist for scores, ordinal classes, ranking rules, adequacy matrices, sensitivity readouts and validation checks.
- Parameter provenance, thresholds, weights, class boundaries and missing-data rules are tabulated.
- Sensitivity and validation outputs are inspectable, not only described as a "logic check".
- If the target files are `.docx`, methods/SI formulas are Word Office Math objects where formulas are part of the work; a formula-bearing package with zero `m:oMath` objects cannot pass the high-score gate.

If this gate is not checked, mark score confidence no higher than medium. If it fails, apply the relevant cap before reporting the score.

For high-impact journal score >=90, the Methods/SI gate is necessary but not sufficient. The package also needs a claim-figure-source-data truth table, rendered figure inspection, Article vs Analysis decision, hostile reviewer panel, display-item budget, desk-rejection memo, and score cap table. If `audits/` artifacts exist, `scripts/high_impact_submission_gate.py` must pass before reporting high readiness.

## Blocking caps

Apply caps after summing the axis scores. Apply the lowest applicable cap, explain every cap, and classify each as fatal (caps below 60) or major (caps below 80) so the band logic stays visible.

Fatal-flaw caps (manuscript is not submission-ready until fixed):

- Unsupported core result, fabricated or invented reference/data/parameter, or unresolved parameter provenance gap in a central claim: cap at 40 until fixed.
- No concrete manuscript or package artifact to inspect: cap at 45.
- Central claim materially stronger than the available evidence: cap at 55 until the claim is narrowed or the evidence is added.
- Abstract/main-figure contradiction on the central result: cap at 55 until the claim is rewritten or the figure is redesigned and rechecked.
- Internal inconsistency or figure/table/source-data/SI accounting drift that affects headline claims: cap at 55.
- Methods so opaque that the central analysis cannot be assessed or reproduced even in outline: cap at 55.
- Content type mismatch for the stated target, such as a manuscript scored as a Nature-family Article while the inspected contribution does not pass the Article original-research gate: cap at 58 until the Article identity is rebuilt or the target type is changed.
- Three or more distinct major flaws active at once: cap at 59; the package is not submission-ready regardless of axis sums.

Major-flaw caps (editorial handling at risk until fixed):

- No named target journal or tier: cap target-specific confidence at low and cap at 70.
- Article identity not supported by original research, but the package may be plausible if reframed as Analysis or another non-Article format: cap at 65 for the reframed score until the new content type is explicitly adopted and rechecked.
- Serious methods opacity in non-central analyses, missing validation, missing uncertainty treatment, or a non-reproducible analysis basis: cap at 65.
- Methods and SI are too thin for step-by-step reviewer reproduction, even if package files are present: cap at 65.
- Weak or unclear novelty for the stated target: closest prior work not identified, or the advance over it not demonstrated: cap at 70.
- A quantitative, ordinal, screening, ranking or sensitivity-based package lacks formal equations/predicates and threshold/coefficient tables: cap at 70.
- Central result source-data-only or visually ambiguous: if an abstract-level or central result is only recoverable from source data or prose reconstruction, not visibly supported by a main figure, cap at 70.
- Score mainly supported by package completeness, file count, source-data manifests, DOCX validation, or internal readiness audits: cap at 70.
- Manuscript claiming Article identity while the main contribution is an ordinal diagnostic synthesis of existing datasets: cap at 70 unless novelty, validation, uncertainty propagation, and a specialist-surprising result are figure-visible.
- Missing or clearly inadequate reference coverage or literature positioning for a selective target: cap at 70.
- Readiness score is based mainly on package-cleanliness checks such as word counts, file presence and path scans rather than scientific reproducibility: cap at 70 until a full scorecard is run.
- Weak, missing, or boilerplate Discussion or limitations treatment for the stated target: cap at 75.
- Serious figure readability or production-layout failure in main display items, including large rendered whitespace imbalance, distorted map aspect, misleading unused semantic colorbar segments, or text collisions: cap at 75 until labels, legends, whitespace, scale use and rendered previews are fixed.
- Display-item economy failure: a figure set that consumes all allowed display items but includes provenance-heavy figures that do not advance the central argument is capped at 80 until display-item economy is rebuilt.

Submission-package caps (cannot reach the 90-99 band until fixed):

- A formula-bearing Word `.docx` submission has equations rendered only as plain text, or zero verified Office Math objects in the relevant main/SI files: cap at 80.
- Internal trace leakage, local filenames, draft-management residue, or package-format blockers in editor-facing text: cap at 80.
- Missing cover letter, data/code availability, ethics/competing-interest statements, or required package statements: cap at 85.

Caps identify why the package is not yet credible for the target submission state. A capped score must always report which cap is active and what fixes would lift it.

## Calibration anchors

Use these anchors to check any score before reporting it. If a computed score contradicts an anchor, the computed score is wrong.

- A weak but fluent draft, with confident polished prose over unsupported claims, missing validation, or thin methods, must not score above 60. Expected band: 0-59.
- A polished package claiming Nature-family Article status while lacking Article-level original research identity must not score above the Article identity cap, even if it has complete files, figures, source data tables, and an attractive narrative. Expected Article band: 0-59; if honestly reframed as Analysis, score the Analysis route separately.
- A merely decent draft, scientifically sound but unremarkable, with several major gaps in evidence depth, positioning, or methods detail, must not score above 70.
- A good but clearly improvable manuscript, with solid evidence and no fatal flaws but obvious reviewer targets in novelty framing, robustness, figures, or discussion, must not score above 80.
- A strong manuscript that a reviewer would still engage with substantively, raising several real comments, must not score above 90.
- 95+ is possible only for an exceptionally rigorous, nearly publication-ready manuscript with a passed Methods/SI reproducibility gate, complete package, and only trivial residual issues.
- 100 is effectively reserved for a manuscript where expert reviewers would struggle to find meaningful criticism. Treat any computed 100 as a signal to re-audit before reporting it.

## Codex Goal compatibility

When Codex supplies an external Goal context or target score, treat the scorecard as the measurement layer for that external goal. Do not define a separate internal mode.

1. Freeze the external goal: target journal, content type, target score/gate, artifact identity, rubric/benchmark, baseline axis sum, effective score, active caps, confidence, and stop condition.
2. Create or refresh `templates/goal_progress_ledger.md` for the next target gate.
3. Report the current state as `effective score + named gate + distance vector + verified Goal progress`.
4. Weight repair items only as `5 mandatory_gate`, `3 score_moving_evidence`, or `1 package_or_communication`; every item needs an observable acceptance test.
5. Verify repair items against real artifacts, then rescore only affected dimensions unless manuscript architecture or evidence basis changed globally.
6. Recompute caps before reporting any score lift. Record score, cap, gate, and progress deltas separately.
7. Apply the stop-condition audit from `references/goal-progress-scoring.md`; a completed task list cannot complete the Goal while the target gate or a mandatory blocker remains unresolved.

Do not let Codex Goal context turn into blind optimization. If a higher score would require unsupported claims, fabricated support, or journal overreach, recommend retargeting or narrowing the claim instead. An honest plateau below the target score is a valid loop outcome; report it as such rather than drifting the calibration upward.

Treat 100 as a reference ceiling rather than the default target. If the user explicitly requests 100, translate it into clearing all identified substantive criticism plus independent re-audit; do not imply that routine polish can guarantee the ceiling.

## Output contract

When this scorecard is triggered, return:

- `Artifact update`
- `Target and evidence basis`
- `Reference benchmark and selection confidence`
- `Benchmark-derived rubric overlay`
- `Overall score`
- `Readiness gate and memorable label`
- `Axis sum versus effective capped score`
- `Score band meaning`
- `Main reasons for the score`
- `Score history`
- `Methods/SI reproducibility gate`
- `Gap to target`
- `Distance vector`
- `Score by dimension`
- `Blocking caps`
- `Blockers to the next band`
- `Path to higher bands`: the concrete fixes required to reach 60, 70, 80, 90, or 100, for whichever rungs are above the current score
- `Highest-leverage repairs`
- `Codex Goal next actions` when external goal context is active
- `Verified Goal progress ledger` when external goal context or a target score is active
- `Rescore conditions`

The diagnostic sections are not optional. Every reported score must explain the number, the band meaning, the main reasons, the most important blockers preventing the next band, and the concrete fixes required to climb.

For generated papers, also include whether the generated text contains unsupported claims, parameter gaps, invented references, internal traces, or package residue before assigning a high score.
