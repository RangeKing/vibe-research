# Model and host portability

Scientific standards, co-design decision rights, and deliverable quality stay constant across models. Adapt execution detail and tool use to the active model's behavior and the host's actual capabilities.

## Frontier execution principles

The default contract-first instructions are tuned for modern frontier reasoning models — including **Gemini 4 (Neon / Carbon)**, **Claude (Opus 5.5 / Fable 5.2)**, and **GPT-6.3 Astra** — whose official guidance converges on five operating habits:

1. **Leave reasoning depth to runtime controls.** Frontier models calibrate internal reasoning natively via host/API settings (`thinking_level` in Gemini 4, `effort` in Claude 5, extended/persistent reasoning in GPT-6.3 Astra). Match effort to task complexity at the host level rather than adding "think hard" or step-by-step prompt boilerplate.
2. **Drive toward finished, verified deliverables.** When scope is settled, produce the requested artifact directly (rather than unnecessary intermediate outlines) and complete authorized edits plus verification scripts before ending the turn — avoiding both unnecessary scaffolding and premature report-only stops.
3. **Separate clear autonomy from author-owned choices.** Carry routine, reversible decisions through execution and state key assumptions briefly (preventing approval-pause loops on clear tasks). Reserve pauses for genuinely open high-leverage scientific/figure choices or author-only facts — including during long-horizon or persistent autonomous runs.
4. **Inspect visual and dense inputs directly.** When vision or file tools are available, examine rendered figures, PDFs, tables, and schematics directly at target scale rather than reasoning solely from plotting scripts or text summaries.
5. **Keep context lean and prefix-stable.** Load only the active role and relevant references. Keep static skill instructions clean at the front and pass dynamic manuscript material after them so prompt-prefix caching works efficiently and layered rules stay free of conflicts.

## Default and optional `guided` overlay

Use the root contract and active role by default for any model. Check actual exposed tools rather than inferring capabilities or selecting presets from a model's brand name.

When the user or host explicitly requests a structured self-check pass (for example, “使用 guided 执行方式” or on smaller models that benefit from explicit scratchpad verification), additionally load `profiles/guided.md`.

## Capability degradation

Use the tools actually exposed by the host and state real limits concisely when they affect a conclusion:

| Unavailable capability | Operating behavior |
|---|---|
| Browsing / full-text access | Assess supplied manuscript evidence; mark peer comparisons or current journal rules unverified |
| Visual inspection | Audit data, scripts, and captions; mark rendered-figure appearance unknown |
| Code execution | Supply reproducible inspection commands or findings; leave runtime checks unverified |
| Isolated subagent context | Perform a labeled single-thread self-review rather than claiming blind independence |
| Persistent file writes | Keep compact state, decisions, and handoff notes inline in chat |
| Interactive user replies (batch / persistent run) | Emit `needs_author_decision` with clean conditional branches for blocked items; finish all independent work |

## Measuring future model adapters

Only introduce a model-specific override after verifying an empirical failure mode. Record exact model ID, host, reasoning/effort setting, failing cases, one isolated change, held-out results, and test date; re-test after model upgrades and prune obsolete overrides. Keep evidence standards intact and avoid injecting artificial urgency, hidden-CoT directives, or fixed review quotas.
