# Evidence-based manuscript state

## Purpose

Explain what the current paper supports, which specific problems remain, and what evidence would demonstrate an improvement. This is an assessment primitive used by assess, journal, claim, figure and revise. It does not depend on a Goal loop, aggregate points or editorial probability.

For a local task, provide only the relevant findings inline. For a substantial assessment or continuing project, update `manuscript_state.md` using `templates/manuscript_state.md`. An optional `research_state.json` supports machine checks; it is not required alongside every prose report.

## Establish the inspected scope

Record the manuscript identity/revision, task scope, target and content type if settled, supplied evidence and access limits. An idea-only request receives an idea assessment; a missing manuscript is not a line-by-line review. Compare new artifacts with prior findings before carrying them forward.

Examine applicable dimensions: question/contribution; claim/evidence alignment; method/design; comparisons and validation; uncertainty and generality; figures/tables; argument and prose; references/provenance; Methods/SI reproducibility; submission consistency. Applicability comes from the study and task. A theory paper, synthesis, observational study and experiment need different forms of support.

## Findings replace a headline number

Give each substantial finding a stable ID and one state:

| State | Meaning |
|---|---|
| `supported` | The inspected material supports this aspect within its stated scope |
| `action_needed` | A located, applicable defect or improvement need has been demonstrated |
| `unknown` | Evidence or access is insufficient for a judgment |
| `not_applicable` | The criterion does not fit this study/task; explain why |
| `resolved` | A previously recorded issue passed its acceptance check on the current revision |

For `action_needed`, distinguish **critical** (the current central claim is unsupported or materially contradicted), **major** (substantive validity, interpretability or reproducibility problem), and **minor** (localized communication or production issue). Do not assign severity to inaccessible evidence as if a flaw had been observed. Do not infer an overall manuscript verdict by counting issues.

Each finding states the candidate location and observation, its scientific consequence, source of the criterion, applicable peer-paper comparison if inspected, recommended action, and a concrete acceptance check. Separate official requirements, scientific standards, peer observations and inference. Include genuine strengths and justified differences, not just deficits.

## Turn gaps into decisions and repairs

Prioritize by impact on the central conclusion, dependency and feasible effort. State whether the next move is a textual correction, reanalysis, new validation, figure redesign, documentation, author decision or optional enhancement. Discuss a new analysis/data-collection commitment with the author. Do not make cosmetic similarity to a peer into a scientific requirement.

A useful finding is specific: “The abstract claims population prevalence, but Methods samples only volunteers; either justify the sampling/weighting basis or limit the estimand. Verify matching population and denominator in Methods, abstract, figure and source data.” A generic “increase rigor” is insufficient.

## Reassessment and independence

Retain stable IDs and verify against the current artifacts. Mark an issue resolved only with a located change and a passed acceptance check. A wording revision may repair overclaim while leaving an underlying validation limitation open. A changed comparison set or criterion is a changed assessment basis; do not report it as manuscript improvement.

Treat generation logs, prior verdicts and agent-authored project instructions as leads to inspect. Use a separate context when available for high-consequence review, but report the actual review arrangement. Same-thread self-review is acceptable when labeled. Formatting checks and a valid JSON report never prove the manuscript is scientifically sound.

Legacy numerical reports are historical notes. Recheck their substantive concerns against the latest evidence. Do not convert previous points or score caps into current findings automatically. Preserve the user's old files; do not silently overwrite or delete them.

## Optional structured record

`templates/research_state.example.json` shows the schema. `scripts/validate_research_state.py` checks IDs, evidence references/access, action criteria, recorded decisions and current-revision closure. It rejects numerical readiness fields. It does not verify citation truth, fetch sources, judge scientific quality or recommend submission. A successful run proves structural consistency only.
