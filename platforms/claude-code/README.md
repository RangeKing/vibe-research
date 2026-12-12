# Claude Code adapter

Install the exported `vibe-research` runtime in Claude Code's configured skills directory. `SKILL.md` serves as the single entry point and loads only the active role and on-demand references; route aliases (`/discuss`, `/assess`, `/figure`, etc.) are interpreted in context rather than registered as separate host commands.

## Working well with Claude Opus 5.5 and Fable 5.2

- **Calibrate via `effort`, not prompt hacks:** Use Claude Code's effort settings (`medium` for routine edits/polishing; `high` / `max` for full-manuscript audits, multi-panel figure builds, or deep framing) instead of adding "think carefully" instructions to `CLAUDE.md`.
- **Keep `CLAUDE.md` lean:** Let `vibe-research` own manuscript workflow rules; keep project `CLAUDE.md` focused on repo paths, build commands, and manuscript-specific conventions so layered rules never conflict.
- **Finish authorized work end-to-end:** For clear edits or plotting tasks, deliver the finished file and run applicable verification scripts before concluding rather than stopping at diagnosis.
- **Isolated review via subagents:** When running pre-submission critique on a substantial draft, you may dispatch isolated subagent contexts on the same frozen manuscript packet for genuine multi-lens independence; otherwise label single-thread critique as self-review.

Keep open paper or figure design interactive via `discuss`, recover latest artifacts and confirmed decisions in continuing manuscript projects, and adapt honestly to exposed tools (see `system/model-adaptation.md`). Use `guided` explicitly (`profiles/guided.md`) only when a structured pre-delivery working-note check is desired.
