# Design evidence and attribution

Sources checked on 2026-12-11 (earlier sources checked 2026-09-19). These inform design choices rather than claiming measured cross-model benchmark gains.

## Skill architecture and frontier model guidance

- [Agent Skills specification](https://agentskills.io/specification): concise metadata, thin entry point, and progressive disclosure of references on demand. `runtime-files.json`, the decision ledger, and the optional `guided` overlay are Vibe Research conventions.
- [Google Gemini 4 prompting and architecture guidance (Neon / Carbon)](https://ai.google.dev/gemini-api/docs): tunable `thinking_level` (`low`/`medium`/`high`/`xhigh`), implicit prefix caching (keep static instructions clean and front-loaded), lean system prompts with modular skills, and positive judgment cues over conflicting defensive rules.
- [Anthropic Claude Opus 5.5 & Fable 5.2 prompting best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): control reasoning via programmatic `effort` instead of "think hard" boilerplate; deliver complete artifacts directly when scoped; replace blanket negative bans with scope and rationale (avoiding literal over-compliance); define explicit Definition of Done checks to prevent premature termination or report-only stops.
- [OpenAI GPT-6.3 Astra & "Rethinking skills and prompts for GPT-6 Astra"](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra): trim skill bloat and legacy procedural checklists; specify outcomes and verifiable acceptance criteria ("context over control"); define clear autonomy boundaries to prevent approval-pause loops while keeping author-owned decisions explicit during Persistent Mode.

## Research workflow and scientific craft inspirations

- [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills): conceptual inspiration for substantive scientific manuscript craft — main-text discipline and anti-revision-accretion, evidence-calibrated Discussion modality, preventive terminology ledgers and mechanical consistency sweeps, multi-panel figure evidence architecture and printed-size QA, forensic numerical/statistical failure-mode checks, independent multi-lens pre-submission review, and reviewer-response action/status separation with mutual-blindness hygiene. All instructions and verification scripts in Vibe Research are independently authored for this repository's journal-agnostic, evidence-first architecture.
- [Matt Pocock's grilling primitive](https://github.com/mattpocock/skills/blob/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/productivity/grilling/SKILL.md): dependency-aware design discussion separating inspectable facts from author decisions. Vibe Research independently implements one high-leverage scientific/figure decision at a time with explicit exit into execution.

## Evaluation scope

Structural tests validate runtime manifests, link integrity, JSON state schemas, figure checks, and mechanical consistency rules. Evaluating real judgment (asking the right design question, catching subtle scientific errors, or crafting strong prose) requires paired multi-turn, multi-model trials as described in `evals/README.md`.
