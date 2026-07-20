# Goal Progress Ledger

## Frozen baseline
- External Codex Goal context / user target:
- Target journal:
- Target content type:
- Target score:
- Target gate: G60 最低投稿线 / G70 高风险投稿 / G80 建议正式投稿 / G90 投稿准备充分 / G100 理论满分
- Artifact identity and date/hash:
- Rubric / scorecard version:
- Generated-paper contract SHA-256:
- Contract timing: pre_generation / post_hoc_existing_manuscript / not applicable
- Reference benchmark:
- Baseline axis sum:
- Baseline effective readiness score:
- Baseline active cap:
- Baseline current gate:
- Baseline score confidence:
- Baseline date:

## Current readiness card
- Axis sum:
- Effective readiness score: min(axis sum, active caps)
- Current gate and label:
- Target score and gate:
- Point gap:
- Active cap and cap gap:
- Fatal blockers:
- Major blockers:
- Mandatory next-gate checks passed / total:
- Score confidence:
- Verified Goal progress:
- Next proof:

## Readiness ladder
| Gate | Label | Meaning | Current status |
|---|---|---|---|
| G0 | 暂不投稿 | The central claim is not yet defensible; resolve fatal problems first. | current / passed |
| G60 | 最低投稿线 | Barely ready to submit; serious criticism and rapid rejection remain likely. | current / passed / blocked |
| G70 | 高风险投稿 | Submission is possible, but rejection or major revision risk remains high. | current / passed / blocked |
| G80 | 建议正式投稿 | No major unresolved flaw remains; the package is credible for formal review. | current / passed / blocked |
| G90 | 投稿准备充分 | Strict audits leave only a small number of minor issues. | current / passed / blocked |
| G100 | 理论满分 | Calibration ceiling; not a routine optimization promise. | calibration ceiling |

## Target-gate contract
| Mandatory criterion | Status | Evidence | Verification | Blocking reason |
|---|---|---|---|---|
|  | unverified / partial / passed |  |  |  |

## Weighted repair ledger
| ID | Repair criterion | Affected axis / cap | Weight class | Weight | Acceptance test | Status value | Evidence / artifact | Verification | Rescore condition |
|---|---|---|---|---:|---|---:|---|---|---|
| R1 |  |  | mandatory_gate | 5 |  | 0 / 0.5 / 1 |  |  |  |
| R2 |  |  | score_moving_evidence | 3 |  | 0 / 0.5 / 1 |  |  |  |
| R3 |  |  | package_or_communication | 1 |  | 0 / 0.5 / 1 |  |  |  |

## Progress calculation
- Weighted numerator: sum(weight * status) =
- Weight denominator: sum(weight) =
- Raw weighted closure:
- Mandatory item still open: Yes / No
- 80% mandatory-blocker ceiling applied: Yes / No
- Target score and gate reached: Yes / No
- 99% pre-gate ceiling applied: Yes / No
- Reported verified Goal progress:
- Progress is not acceptance probability: yes

## Iteration history
| Date | Axis sum | Effective score | Active cap | Gate | Score delta | Cap delta | Gate delta | Goal progress | Verified changes | New blockers |
|---|---:|---:|---|---|---:|---:|---|---:|---|---|
|  |  |  |  |  |  |  |  |  |  |  |

- Cross-iteration contract hash unchanged: Yes / No / Not applicable
- If no, score delta suppressed as rubric-changed: Yes / No / Not applicable

## Stop-condition audit
- Effective readiness score >= target score: Pass / Fail
- Target gate contract passes: Pass / Fail
- No active cap below target: Pass / Fail
- All mandatory_gate items pass: Pass / Fail
- Confidence requirement passes: Pass / Fail
- Required fresh / independent audit passes: Pass / Fail / Not applicable
- Goal status: active / complete / honest plateau
- Plateau reason, if any:
- Next evidence acquisition, claim narrowing, content-type change, or retargeting action:
