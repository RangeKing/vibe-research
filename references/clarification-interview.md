# Clarification Interview

Use this gate when missing detail would materially change the scientific meaning, evidence boundary, route, or deliverable. The goal is shared understanding before consequential work, not a long intake questionnaire.

## Classify the unknown first

Separate unknowns before asking the user:

| Unknown type | Default action |
|---|---|
| Discoverable fact | Inspect the workspace, supplied artifacts, checkpoint, task packet, journal guidance, or other available source. Do not ask the user to repeat it. |
| Author-only fact or missing evidence | Ask for the exact artifact, provenance, result, constraint, or commitment needed. Do not invent it. |
| User decision | Ask the user and wait. Do not silently choose on their behalf. |
| Low-impact reversible preference | Apply the safest project convention, state the assumption briefly, and continue. |

A user decision is material when different answers would change one or more of these:

- the central claim, claim strength, population, denominator, causal boundary, or interpretation
- the canonical source artifact or which conflicting version governs
- the target journal, content type, submission strategy, or reviewer-response position
- the work scope, requested deliverable, modification authority, or definition of done
- whether the author will add an analysis, experiment, dataset, citation search, or validation step
- whether a missing parameter or assumption has defensible provenance

## Dependency-ordered interview

1. Inspect existing evidence before asking anything. Read the active instruction file, latest artifact, task packet, checkpoint, and user-provided sources that could settle the issue.
2. Build the unresolved decision tree internally. Ask the highest-impact upstream question first because its answer may eliminate downstream questions.
3. Ask exactly one question per turn. A list of simultaneous questions hides dependencies and makes partial answers hard to interpret.
4. Make the question concrete. State the decision being made, give the recommended answer, and explain the consequence in one short block.
5. Wait for the user's answer. Do not answer a user decision yourself or continue into work whose correctness depends on that answer.
6. Record the answer in the task packet or checkpoint when the task is multi-stage, high-stakes, or likely to continue across sessions.
7. Recompute the remaining decision tree after each answer. Do not mechanically ask questions that the new answer made irrelevant.

Use the user's language. A concise Chinese form is:

```text
需要确认：[one decision-critical question]
建议：[recommended answer]
影响：[what changes under the alternatives]
```

The recommendation reduces user effort, but it is not permission to decide for them.

## Confirmation gate

For one narrow decision, the user's direct answer is enough confirmation. For several linked decisions or a high-impact manuscript/package change, summarize the shared understanding in a compact form before editing:

- canonical artifact
- target and content type
- scientific claim boundary
- scope and excluded work
- deliverable and acceptance condition
- remaining assumptions or unavailable evidence

Ask the user to confirm that summary before consequential execution. Do not require this ceremony for a tiny, reversible edit.

## What may continue before an answer

Continue only work that cannot prejudge the unresolved decision, such as locating files, comparing versions, building an evidence inventory, checking official requirements, or preparing clearly separated options.

Pause canonical manuscript edits, final scoring, claim strengthening, irreversible package changes, or reviewer commitments when they depend on the unanswered decision.

A provisional v0 is appropriate only when the assumption is low-impact and reversible, or when the user explicitly accepts a provisional branch. Label the assumption and never present the branch as the confirmed author position.

## Avoid both failure modes

- **Silent assumption:** the agent chooses a target, source version, claim boundary, parameter, or author commitment and hides the choice inside polished output.
- **Question dumping:** the agent asks for facts it could inspect, bundles unrelated questions, or delays useful work for preferences that do not affect correctness.

The desired behavior is narrow and adaptive: inspect facts, surface material decisions, ask one recommended question, wait, then continue from the confirmed answer.
