# Design evidence and attribution

Sources checked on 2026-09-19. These motivate design choices; they do not establish this project's measured performance.

- [Agent Skills specification](https://agentskills.io/specification): metadata, a focused entry and resources loaded when needed. `runtime-files.json`, our decision ledger and execution profiles are project conventions, not fields defined by that specification.
- [OpenAI: Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra): revisit accumulated procedural instructions and keep multi-workflow entries focused. This motivates a thin router, not a claim that one prompt is optimal across all models.
- [Anthropic: Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): match specificity to task fragility and test all intended models. This motivates the common contract plus an explicitly selected, unvalidated guided overlay.
- [Matt Pocock's grilling primitive, pinned source](https://github.com/mattpocock/skills/blob/c55ee46073ed923f86ce59a5eb3b6d895095d1b7/skills/productivity/grilling/SKILL.md): dependency-aware design discussion and separation of discoverable facts from user decisions. The inspected version asks questions in rounds. Vibe Research independently implements one high-leverage decision at a time, scientific evidence boundaries, scoped completion and persistence of confirmed choices; it does not copy that prompt or depend on its tools.

The previous repository implementation supplies this project's research-integrity requirements and retained figure/equation utilities. New instructions and code are authored for Vibe Research. No external prompt or implementation is vendored in this change.

## Evaluation limits

Structural unit tests can detect malformed evidence references, stale closure records, unsafe export paths and missing runtime dependencies. They cannot show that a model has inspected a paper honestly, selected the best peer, identified a scientific flaw, or asked a good design question. Those require artifact/trajectory review and held-out multi-turn, multi-model evaluation. No live cross-model performance claim accompanies this refactor.
