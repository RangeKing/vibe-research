# Sentence-level writing audit

Load when the user requests an editorial review or prose tightening focused on clarity, voice, sentence structure, terminology, or numerical consistency. Match depth to scope: a targeted fix edits only the named issue, a section review stays within that section, and a full prose audit samples relevant editorial dimensions without drifting into a full-manuscript scientific audit.

For abstract-specific structure load `references/abstract-workflow.md`; for journal expression, zh-to-en transfer, or anti-slop cleanup load `references/high-journal-expression.md`.

## Five editorial checks

1. **Clutter and economy:** cut empty openers, redundant modifiers, wordy bridges, and sentences that merely restate the preceding sentence. Retain every detail that qualifies or supports the claim.
2. **Voice and verbs:** use active voice when the actor matters and replace nominalized verbs (`conducted an analysis of` -> `analysed`). Keep passive voice where Methods convention or object focus reads more cleanly.
3. **Sentence architecture:** keep the grammatical subject close to the main verb; untangle prepositional stacks, overloaded clauses, and dangling modifiers; vary sentence length according to conceptual load.
4. **Terminology and interval precision:** keep entities, variables, assays, abbreviations, spelling variety (US vs. UK), and units uniform. Check technical distinctions such as `confidence interval` (parameter) versus `prediction interval` (observation).
5. **Numbers and cross-references:** preserve values, sample sizes, precision, units, and uncertainty; flag any conflict with supplied tables, figures, or citations rather than smoothing over it.

## Delivery

Follow the user's requested format. For direct edits, lead with revised text and concise notes only where helpful. For reviews, locate each editorial issue with its reader impact, proposed edit, and any scientific meaning at risk — labeling prose observations as editorial so they stay distinct from scientific findings in `manuscript_state.md`. Calibrate obvious local overclaims directly; escalate only genuinely unresolved scientific choices.
