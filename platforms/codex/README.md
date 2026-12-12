# Codex adapter

Install the exported `vibe-research` runtime in Codex's configured skills directory and invoke explicitly via `$vibe-research` or naturally on research-manuscript tasks. `SKILL.md` owns routing and loads only the active module and relevant references.

## Working well with GPT-6.3 Astra and Codex

- **Avoid approval-pause loops on clear tasks:** When scope, evidence, and deliverable are settled (or design choices are delegated), carry edits, plots, and verification checks straight through to completion and state routine assumptions briefly.
- **Preserve author authority in Persistent Mode (`∞`):** During long-horizon autonomous runs, complete all independent checks, consistency sweeps, and drafting; pause or emit `needs_author_decision` with clean conditional branches whenever a high-leverage scientific choice or author-only fact is genuinely open.
- **Pair cleanly with `AGENTS.md`:** Use project `AGENTS.md` as lightweight repository wayfinding (manuscript file locations, figure scripts, compile commands) while letting `vibe-research` handle research workflow on demand.
- **Inspect media directly:** Pass rendered figure PDFs/PNGs directly for multimodal inspection alongside runnable verification scripts.

Recover latest artifacts and confirmed decisions in continuing manuscript projects, and respect exposed tool boundaries (see `system/model-adaptation.md`). Request `guided` explicitly (`profiles/guided.md`) only when a structured pre-delivery working-note check is desired.
