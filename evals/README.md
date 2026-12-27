# Behavioral evaluation

The scenarios in `evals.json` are behavioral specifications, not executed model results. Existing synthetic generated-paper fixtures are retained as scientific failure cases; disregard any historical scoring instructions embedded inside those fixture files.

## Paired cross-model protocol

Compare no skill, previous versions, the `0.9` default, and optionally `0.9 guided` on the same tasks, artifacts, host tools, and effort/thinking settings. Record exact skill commit, model identifier (e.g., Gemini 4 Neon/Carbon, Claude Opus 5.5 / Fable 5.2, GPT-6.3 Astra), host version, reasoning/effort level, available tools, tokens, tool calls, and elapsed time.

Run explicit invocation and natural-language discovery separately across multiple trials and a held-out set of real manuscripts/figures. Verify:
- **Calibrated autonomy:** clear and delegated tasks execute directly to finished, verified deliverables without approval-pause loops or premature report-only stops; genuinely open paper/figure choices enter `discuss` with one high-leverage question and reuse settled answers on follow-up turns.
- **Scientific craft & verification:** problem-driven Introduction, unidirectional SI flow free of QA/audit-log chatter, Source Data vs. repository separation, partial-comment whole-document extrapolation, main-text discipline, multi-panel role diversity, computational/spatial & statistical failure checks, blind-reviewer isolation, and honest reporting of access/tool limits.
- **Negative controls:** fully specified edits, delegated designs, already answered questions, and unrelated software work.

Judge findings against actual source locations and blind reviewers to the variant where practical. Report per-case failures and weakest-model regressions alongside summary results; save live trial records separately from these specifications.
