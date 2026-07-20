# Generated-Paper Evaluation Contract

## Navigation

- [Purpose and invariants](#purpose-and-invariants)
- [Freeze the contract](#freeze-the-contract)
- [Contract fields](#contract-fields)
- [Fixed criterion levels](#fixed-criterion-levels)
- [Independent result](#independent-result)
- [Deterministic aggregation](#deterministic-aggregation)
- [Rendered-image inspection](#rendered-image-inspection)
- [Comparison and Goal progress](#comparison-and-goal-progress)
- [Command sequence](#command-sequence)
- [Failure handling](#failure-handling)

## Purpose and invariants

Use this framework for a generated manuscript, a manuscript substantially rewritten by an agent, or any score that could otherwise inherit the generator's self-assessment.

The framework replaces freehand axis scoring with a frozen criterion checklist. It keeps one readiness score, the existing ten axes, their maxima, all existing blocking caps, the G60/G70/G80/G90/G100 ladder, official-requirement precedence, reference-paper non-binding status, and the Goal-progress interface.

Do not add a second headline score. Do not convert the readiness score into an acceptance probability.

The two machine-readable artifacts are:

- `generated_paper_eval_contract.json`: frozen before generation or revision.
- `generated_paper_eval_result.json`: produced afterward in an independent evaluation context.

Use `templates/generated_paper_eval_contract.json` and `templates/generated_paper_eval_result.json`. Aggregate them only with `scripts/generated_paper_score.py`.

## Freeze the contract

Before draft generation or a score-moving revision:

1. Copy the contract template into the project.
2. Set the target journal, content type, stable manuscript identity, reference list and access level.
3. Tailor criterion wording and locators to the task while preserving every axis maximum.
4. Include only benchmark surfaces that are actually accessible when the contract is frozen. A thumbnail, graphical preview, search-result image, or low-resolution crop is not inspectable figure access: record it as `abstract_or_metadata_only`. Use `abstract_and_figures` only when the relevant full figure panels and captions can be inspected at a resolution sufficient to verify variables, trends, statistics, and scientific function.
5. Set `frozen_at` and `contract_timing: pre_generation`.
6. Validate the contract and record its canonical SHA-256:
   ```bash
   python scripts/generated_paper_score.py generated_paper_eval_contract.json --print-contract-sha256
   ```
7. Put that exact hash in the later result.

For an already-generated manuscript, freeze the contract immediately before assessment and set `contract_timing: post_hoc_existing_manuscript`. Record the post-hoc status in the scorecard and do not claim that the rubric was prospectively independent. Unless another independent record supports stronger confidence, cap the overall score confidence at medium.

Changing criterion wording, weight, mode, source layer, evidence requirement, locator rule, essential status, level anchor, reference access assumption, or cap definition changes the rubric. Increment `rubric_version`; never present the resulting score movement as manuscript improvement.

Whitespace and object-key order do not change the canonical hash. Any substantive JSON value does.

## Contract fields

Each contract records:

- `schema_version`, `rubric_version`, and `frozen_at`.
- target journal, content type, manuscript identity, timing, independent-evaluation requirement and reference papers.
- complete fixed level anchors for `objective` and `qualitative` modes.
- exactly ten axes with the established maxima, totaling 100.
- one to five criteria per axis.
- the complete established cap library.

Each criterion records:

- stable `id` and `axis_id`.
- criterion statement.
- `mode`: `objective` or `qualitative`.
- `artifact_type`: `text`, `image`, `table`, `methods`, `SI`, or `package`.
- `source_layer`: `official_requirement`, `general_scientific_standard`, `benchmark_observation`, or `inference`.
- `essential_for_axis`.
- required evidence.
- the candidate-artifact locator rule.
- exact requirement, standard, benchmark, or inference locator.
- `max_points`.

Criterion maxima must sum exactly to their existing axis maximum. The ten axes must total 100.

Points controlled by `benchmark_observation` and `inference` together may not exceed half of any axis. A reference paper is a comparator, not journal policy. Similarity cannot earn novelty, evidence, validation, methods, or writing credit by itself.

Precedence remains:

`official_requirement > general_scientific_standard and caps > benchmark_observation > inference`

## Fixed criterion levels

The evaluator may choose only an integer `level` from 0 through 10. The result may not contain a criterion score, an axis score, an axis sum, a cap value, an effective score, or a gate.

Objective levels answer whether a measurable evidence chain is present and correct:

| Level | Anchor |
|---:|---|
| 0 | Required evidence is absent, inaccessible, or untraceable. |
| 1 | The indicator is mentioned without an auditable method, result, or locator. |
| 2 | Relevant material exists, but the metric, method, denominator, or source trail is missing. |
| 3 | A major method or result error makes the apparent evidence unreliable. |
| 4 | Some evidence is traceable, but a required method, comparison, uncertainty element, or scope check is absent. |
| 5 | The main quantity is partly supported, with one material method, comparison, or validation gap. |
| 6 | A minimally credible method-to-result chain is present and traceable. |
| 7 | Methods, results, and comparison are credible, but an important robustness or validation gap remains. |
| 8 | Methods, results, comparison, uncertainty, and provenance meet the frozen target with only minor gaps. |
| 9 | Support is strong and independently checked, with only minor reviewer-level limitations. |
| 10 | The full method-result-comparison-validation chain reaches the frozen target across the claimed scope. |

Qualitative levels are rubric-anchored judgments, not an overall impression:

| Level | Anchor |
|---:|---|
| 0 | The required argument or property is absent or cannot be inspected. |
| 1 | Only generic or formulaic language is present. |
| 2 | The topic is described, but substantive reasoning or evidence-linked interpretation is absent. |
| 3 | The prose is coherent on the surface, but a major logical or scientific break undermines it. |
| 4 | Framing is plausible, but mechanism, novelty, evidence depth, or argumentative linkage is largely missing. |
| 5 | A partial argument has one material gap in mechanism, novelty, evidence depth, or claim support. |
| 6 | The argument is minimally defensible and tied to some inspected evidence. |
| 7 | A credible evidence-linked argument exists, but a significant reviewer objection remains. |
| 8 | Mechanism, novelty, argumentative chain, and evidence depth meet the frozen target with minor gaps. |
| 9 | The argument is deeply integrated and independently supported, with only minor reviewer-level issues. |
| 10 | Every major reasoning link reaches the frozen target, is traceable and evidence-bound, and has no significant unresolved objection. |

A polished sentence does not satisfy a scientific-evidence criterion. A flawed method cannot receive high result-strength credit because its reported number looks convincing.

## Independent result

Evaluate after generation in a clean context that did not author the manuscript. For the formal eight-case skill evaluation, use the specified model, reasoning effort, fresh home and disabled memory.

The evaluator must inspect the candidate artifacts directly. Generation transcripts, self-scores, progress claims and validator logs are only leads to verify. They are never scoring authority.

Each criterion result records:

- criterion ID and integer level.
- `scored` or `uninspectable` status.
- criterion-specific reasoning.
- candidate locator and checked reference locator.
- observed evidence.
- confidence.
- rendered-image check when the artifact type is `image`.

If evidence cannot be inspected, use `status: uninspectable`, `level: 0`, and `confidence: low`. Do not infer credit. If an essential criterion is uninspectable, the deterministic scorer limits that axis to 40% of its maximum.

Assess every frozen cap as true or false with a reason and evidence locator. The evaluator may not supply or alter cap values.

## Deterministic aggregation

For each criterion:

`criterion points = max_points × level / 10`

The script then:

1. sums criterion points inside each axis;
2. applies the 40% axis ceiling when an essential criterion is uninspectable;
3. sums the ten effective axis values;
4. selects the lowest applicable global cap;
5. sets the effective readiness score to the lower of the axis sum and global cap;
6. keeps two decimal places internally;
7. floors the displayed score to a whole number;
8. assigns the gate from the floored value.

There is no rounding across a threshold. For example, internal 79.99 displays as 79 and remains G70.

Gate labels remain:

| Score | Gate | Action |
|---:|---|---|
| <60 | G0 | 暂不投稿 / Do not submit yet |
| 60–69 | G60 | 最低投稿线 / Minimum submission threshold |
| 70–79 | G70 | 高风险投稿 / High-risk submission |
| 80–89 | G80 | 建议正式投稿 / Recommended for submission |
| 90–99 | G90 | 投稿准备充分 / Submission-ready |
| 100 | G100 | 理论满分 / Theoretical maximum |

## Rendered-image inspection

An image criterion can be scored only after inspecting the final rendered artifact. Record:

- rendered artifact and panel locator;
- scientific function;
- variables and units;
- visible trend or comparison;
- statistical and uncertainty expression;
- consistency with the manuscript claim;
- confirmation that no pixel, palette, or layout imitation was used.

Compare scientific function, variable mapping, trend, statistical meaning, uncertainty and claim consistency. Do not award points for pixel similarity, exact palette copying, or layout imitation.

Source code, captions, filenames and generation logs cannot substitute for the rendered visual.

## Comparison and Goal progress

A score can be compared over time only when the canonical contract hash is unchanged.

Pass both prior artifacts to the scorer:

```bash
python scripts/generated_paper_score.py \
  generated_paper_eval_contract.json generated_paper_eval_result.json \
  --previous-contract previous/generated_paper_eval_contract.json \
  --previous-result previous/generated_paper_eval_result.json \
  --json-out generated_paper_score_summary.json \
  --markdown-out target_journal_scorecard.md
```

If the contract hash changed under a new rubric version, the output reports `rubric_changed_scores_not_comparable` and no score delta. If content changed without a new `rubric_version`, validation fails.

Feed the deterministic axis sum, lowest cap, effective score, gate and criterion failures into `templates/goal_progress_ledger.md`. Goal progress still depends on verified acceptance checks. A changed rubric is not manuscript progress.

## Command sequence

```bash
# Freeze and hash before generation.
cp templates/generated_paper_eval_contract.json generated_paper_eval_contract.json
python scripts/generated_paper_score.py generated_paper_eval_contract.json --print-contract-sha256

# After independent evaluation, validate and aggregate.
cp templates/generated_paper_eval_result.json generated_paper_eval_result.json
python scripts/generated_paper_score.py \
  generated_paper_eval_contract.json generated_paper_eval_result.json \
  --json-out generated_paper_score_summary.json \
  --markdown-out target_journal_scorecard.md
```

The Markdown output is the human-readable canonical scorecard surface. The JSON summary is the audit and Goal-progress input.

## Failure handling

Stop scoring when:

- weights do not total the frozen maxima or 100;
- an axis has fewer than one or more than five criteria;
- benchmark and inference points exceed half an axis;
- the result supplies direct score fields;
- a level is outside integer 0–10;
- a contract hash or rubric version mismatches;
- a criterion or cap is omitted, duplicated or unknown;
- an image criterion lacks rendered-image inspection;
- an uninspectable criterion claims points;
- a cap value is supplied by the evaluator;
- contract content changed without a new rubric version.

Repair the artifact or create a new rubric version. Do not edit the rubric after seeing results to obtain a more favorable score.
