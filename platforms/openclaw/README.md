# OpenClaw adapter

Install the exported `vibe-research` runtime in OpenClaw's configured skills directory. `SKILL.md` provides one focused entry point and loads only the active role and needed references; route aliases are interpreted in context rather than registered as separate host slash commands.

## Execution and capability notes

- **Match effort to task complexity at the host layer:** Use your host's native model/thinking controls (e.g., Gemini 4 Neon `medium`/`high`/`xhigh`, Gemini 4 Carbon for deep multi-file synthesis, or equivalent frontier reasoning settings) rather than adding redundant reasoning boilerplate to prompts.
- **Leverage prefix stability:** Keep static workspace instructions stable at the top and feed variable manuscript sections or reviewer packets afterward to preserve prompt caching and avoid rule conflicts.
- **Handle interactive vs. unattended runs cleanly:** Interactive sessions enter `discuss` for open paper/figure design and execute clear local edits directly. Unattended or scheduled jobs emit `needs_author_decision` with conditional branches for author-owned choices while completing independent inspection and verification.

Use only the tools and permissions OpenClaw actually exposes (see `system/model-adaptation.md`), recover latest artifacts and confirmed decisions in continuing projects, and request `guided` explicitly (`profiles/guided.md`) when an explicit pre-delivery working-note pass helps.
