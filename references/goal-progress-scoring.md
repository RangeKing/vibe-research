# Goal-Compatible Readiness Scoring

Use this reference with `references/target-journal-scorecard.md` whenever Codex supplies an external Goal context, the user names a target score, or the work will be iterated across multiple repair and rescore cycles.

## Navigation

- Why one number is insufficient
- Memorable readiness ladder
- Required measurement vector
- Gate contracts
- Goal repair ledger
- Progress calculation
- Baseline and rescore discipline
- Stop conditions
- User-facing output

## Why one number is insufficient

The 100-point score remains useful for calibrated editorial judgment, but it is a poor standalone progress controller:

- nearby points can require radically different effort because a hard cap may block the next point;
- task completion can increase while manuscript readiness remains unchanged;
- a cosmetic repair can look numerically similar to a new validation result even though their scientific value differs;
- new users remember thresholds but not what evidence each threshold represents;
- a target of 100 encourages optimization toward an effectively unreachable calibration ceiling.

Do not replace the readiness score. Pair it with named gates and verified repair progress so each number answers one question:

- `effective_readiness_score`: how strong is the manuscript now?
- `current_gate`: what state has it actually reached?
- `goal_progress`: how much of the defined next-gate repair plan has passed acceptance checks?

## Memorable readiness ladder

Use these short labels in every user-facing score report:

| Threshold | Gate | Plain action label | What it tells the user |
|---:|---|---|---|
| <60 | G0 | 暂不投稿 | 核心证据链尚未站稳，先解决致命问题。 |
| 60 | G60 | 最低投稿线 | 勉强达到投稿底线，但严重问题仍可能导致快速退稿。 |
| 70 | G70 | 高风险投稿 | 可以尝试投稿，但编辑拒稿和重大修改风险仍高。 |
| 80 | G80 | 建议正式投稿 | 已无重大未决缺陷，投稿包具备正式外审条件。 |
| 90 | G90 | 投稿准备充分 | 严格审计后只剩少量小问题，投稿准备较充分。 |
| 100 | G100 | 理论满分 | 仅作校准上限，不作为常规优化承诺。 |

The plain-language ladder is `暂不投稿 → 最低投稿线 → 高风险投稿 → 建议正式投稿 → 投稿准备充分 → 理论满分`. These labels describe readiness for the named target, not acceptance probability. Treat G100 as a calibration ceiling, not the default operational target. A user request for 100 becomes an audit objective—clear all identified substantive criticism and pass independent re-audit—not a promise that routine polishing can reach 100.

## Required measurement vector

Never report only a total when Goal context is active. Report:

1. `axis_sum`: the uncapped sum of the ten inspected axes.
2. `effective_readiness_score`: the lower of `axis_sum` and every active cap.
3. `current_gate`: the highest gate whose numeric threshold and gate contract both pass.
4. `next_gate`: the next named threshold or the user-defined score inside the current gate.
5. `distance_vector`:
   - point gap to target;
   - active cap and cap gap;
   - fatal blocker count;
   - major blocker count;
   - mandatory next-gate checks passed / total;
   - score confidence.
6. `goal_progress`: weighted acceptance-check closure for the frozen repair ledger.

Use `effective_readiness_score`, not `axis_sum`, as the headline number. If the axes sum to 86 but an active cap is 70, report `70 effective (86 raw; capped by ...)`, never 86 as current readiness.

Use integers by default. Decimal precision does not make editorial judgment more objective. If a deterministic external calculation produces decimals, round down for the headline readiness score and retain the original value only as provenance.

## Gate contracts

A threshold is necessary but not sufficient. The gate contract must also pass.

### G60 最低投稿线 / Minimum submission threshold

- a concrete artifact was inspected;
- no fatal flaw remains;
- the central claim is bounded to available evidence;
- central methods are assessable at least in outline;
- abstract, main result, figure/table, and source basis do not materially contradict each other.

### G70 高风险投稿 / High-risk submission

- G60 passes;
- target journal and content type are explicit;
- contribution versus closest prior work is identifiable;
- the story, methods, main figures, references, and limitations form a complete inspectable manuscript chain;
- the central result is visible rather than recoverable only from hidden source data or prose reconstruction;
- no active cap below 70 remains.

### G80 建议正式投稿 / Recommended for submission

- G70 passes;
- no fatal or major unresolved flaw remains;
- Methods and SI support step-by-step reviewer reproduction at the level required by the work;
- headline claims, main figures, legends, source data, equations, and SI use the same accounting basis;
- reference coverage, uncertainty, robustness, and figure readability are adequate for formal review;
- no active cap below 80 remains.

### G90 投稿准备充分 / Submission-ready

- G80 passes;
- score confidence is high;
- zero fatal and zero major unresolved flaws remain;
- the Methods/SI reproducibility gate passes;
- every headline claim is traceable to a visible result and inspectable evidence;
- hostile specialist review, content-type identity, desk-rejection, and package audits leave only a small enumerated set of minor issues;
- no active cap below 90 remains.

### G100 理论满分 / Theoretical maximum

- G90 passes;
- an independent fresh re-audit finds no meaningful scientific, methodological, reporting, visual, or package criticism;
- no unresolved issue has substantive reviewer value;
- the score is rechecked because any computed 100 is more likely to indicate a missed criticism than perfection.

## Goal repair ledger

Freeze a ledger for the next target gate with `templates/goal_progress_ledger.md`. Each repair item needs:

- one concrete blocker or criterion;
- affected axis and active cap, if any;
- required evidence or author input;
- an observable acceptance test;
- a verification method;
- weight;
- status;
- evidence link or artifact;
- rescore condition.

Use only three weights:

- `5 mandatory_gate`: a condition that must pass to enter the target gate or lift a cap below it;
- `3 score_moving_evidence`: a verified scientific, methodological, claim, figure, reference, or reproducibility repair that can move an existing axis;
- `1 package_or_communication`: a necessary package, formatting, or communication repair that cannot substitute for science.

Do not assign weight from estimated ease, token use, file count, or how much work the agent performed. Weights represent target-gate consequence.

Use these status values:

- `0 unverified`: no inspectable evidence that the acceptance test is met;
- `0.5 partial`: an inspectable intermediate artifact exists, but the acceptance test is not yet met;
- `1 passed`: the acceptance test passed and the relevant artifact was rechecked.

Effort is not evidence. A completed search that finds no usable validation data may close an operational task, but the readiness repair stays `0 unverified` unless its scientific acceptance test passes.

## Progress calculation

Calculate weighted closure:

`weighted_closure = 100 * sum(weight * status) / sum(weight)`

Then apply progress guards:

- if any `mandatory_gate` item is not `passed`, reported `goal_progress` is at most 80%;
- if the target effective score or target gate contract is not yet met, reported progress is at most 99%;
- report 100% only when the effective score reaches the target, the target gate contract passes, no cap blocks the target, all mandatory items pass, and the confidence requirement is met;
- cosmetic or package task counts cannot inflate progress unless they are defined ledger items with acceptance evidence;
- if new evidence reveals a new mandatory blocker, add it transparently, recompute the denominator, and explain any downward progress revision.

Progress measures closure of the frozen next-gate plan, not acceptance probability and not percentage of all possible future work.

## Baseline and rescore discipline

Freeze before the first repair cycle:

- target journal and content type;
- target score and target gate;
- artifact identity and date/hash where practical;
- rubric version and benchmark paper;
- generated-paper evaluation contract SHA-256 when the manuscript or score-moving revision was agent-generated;
- baseline axis sum, effective score, active caps, gate, and confidence;
- repair ledger and acceptance tests.

At each iteration:

1. verify ledger items against artifacts;
2. update statuses from evidence, not narrative claims;
3. rescore only affected axes unless manuscript architecture or evidence basis changed globally;
4. recompute active caps before reporting any lift;
5. record `score_delta`, `cap_delta`, `gate_delta`, and `goal_progress_delta` separately;
6. distinguish manuscript improvement from rubric, benchmark, target-journal, or content-type changes.

For generated-paper scoring, take `axis_sum`, `effective_readiness_score`, the active cap, gate and failed criteria only from `scripts/generated_paper_score.py`. A contract-hash change makes the old and new scores non-comparable; it is a rubric change, not verified Goal progress.

Do not claim progress from a cleaner DOCX, more files, more tests, or a longer audit unless a defined acceptance check closes. Do not lift a score because the same evidence was described more confidently.

## Stop conditions

Codex Goal context is complete only when all are true:

- `effective_readiness_score >= target_score`;
- the target gate contract passes;
- no active cap is below the target;
- every `mandatory_gate` ledger item passes;
- score confidence is at least medium for targets below 90 and high for targets at or above 90;
- required fresh or independent audits have passed.

If the work cannot meet these conditions with available evidence, report an honest plateau, preserve the active blocker, and recommend evidence acquisition, claim narrowing, content-type change, or retargeting. Do not mark the Goal complete by changing labels or removing the blocker from the ledger.

## User-facing output

Lead with a compact card:

```text
Current: 74 effective (79 raw; cap 74) — G70 高风险投稿
Target: 80 — G80 建议正式投稿
Distance: 6 points; 1 major blocker; mandatory checks 2/3
Verified Goal progress: 58%
Next proof: [one acceptance test that most directly lifts the cap]
```

Then show the evidence behind the score, the active cap, the next-gate contract, the weighted ledger, and the rescore condition. A new user should understand the state from the card without memorizing the full rubric.
