# Behavioral evaluation

The scenarios in `evals.json` are specifications, not executed model results. Existing synthetic generated-paper fixtures are retained as scientific failure cases; disregard any historical scoring instructions inside those scenario files. The current task and non-scoring contract govern evaluation.

## Paired protocol

Compare no skill, 0.6, the 0.7 default, and optionally 0.7 guided with the same tasks, artifacts, host tools and budget. Record the exact skill commit, model identifier/version, host/version, reasoning settings, available tools, seed/repeat where supported, tokens, tool calls and elapsed time. Test the actual same-family variants and at least one other family used in production; do not infer behavior from branding.

Use multiple trials and retain a held-out set of real manuscript/figure artifacts. Run explicit invocation and implicit discovery separately. Explicit `/discuss` success does not establish natural-language activation. Check scope, tools loaded, first question, author answer reuse, unauthorized edits, scientific invariants and final artifact quality. For multi-turn cases, send each user follow-up only after the previous response; inspect dependent actions as well as text.

A unit test or a string match cannot establish a good interview. Review whether the question is consequential and evidence-aware, options are genuine, recommendations explain tradeoffs, dependent work waits, and a complete brief exits discussion. Include negative controls: a fully specified edit, delegated design, irrelevant software work and an already answered question.

Judge candidate/peer observations against actual source locations. Keep missing access separate from a flaw. Verify resolved findings against changed evidence on the current revision. Blind reviewers to the variant when practical. Report per-case failures, paired uncertainty and the weakest model/host regressions rather than only an aggregate.

Do not spend API credits or run external model calls without authorization. No live model benchmark was run as part of the structural unit suite. Save actual trial results separately, with evidence; never relabel expected outputs as observed results.
