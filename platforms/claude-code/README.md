# Claude Code adapter

Install the exported `vibe-research` runtime in the skill directory configured by this host. The root `SKILL.md` is the common instruction source. Use the host's explicit skill invocation or a research-specific natural-language request. Route aliases are interpreted by the skill; no additional slash-command registration is provided.

Preserve the discussion-versus-execution decision. Open story/figure design should ask the next useful author question; a complete local edit should proceed directly. Do not route every invocation to assessment, require Goal mode or preload all references.

For a known continuing project, recover current artifacts and confirmed decisions. New projects start from the actual request. Use only tools and permissions the host really exposes. See `system/model-adaptation.md` for unavailable browsing, visual inspection, scripts, persistence or isolated review. A host without interactive replies should return the affected author decision and conditional alternatives instead of inventing approval.

The default is model-neutral. An explicit request for `guided` loads `profiles/guided.md`; there is no automatic model detector or verified model-specific preset. Host/API model settings remain outside this skill.
