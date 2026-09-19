# Vibe Research

[中文说明](README_CN.md)

A research-manuscript skill for discussing scientific choices, assessing current evidence, comparing published peers, designing figures and revising text. One thin entry routes to focused modules. It works without Goal mode or a manuscript point target.

## What changed in 0.7

**Current-state assessment replaces the 100-point system.** Findings describe supported aspects, located problems, unknowns, justified differences and verified repairs. A same-journal comparison explains what a relevant published paper actually does, how your draft differs, whether that matters, and the concrete acceptance check for an improvement.

**Discussion is a first-class route.** An open storyline or figure-design question triggers a conversation even when the agent could choose a plausible default. It asks one useful decision at a time, offers concrete alternatives and a recommendation, waits for the answer, and reuses confirmed decisions. Fully specified tasks still execute directly.

**Common scientific contracts stay model-neutral.** A `guided` overlay is optional and explicitly selected; it is not assigned by model brand. File, browsing, visual, code and isolated-review capabilities are handled separately from model identity. Cross-model behavior must be measured; this release does not claim a model-specific improvement.

## Examples

```text
Use vibe-research to discuss this paper's central story before drafting.
Use vibe-research /figure: I have these results, but haven't decided what the main figure should communicate.
Use vibe-research /assess to explain the current draft's scientific strengths and remaining gaps.
Use vibe-research /compare to compare this draft with closely related published papers in the same journal.
Use vibe-research /polish only this abstract. Preserve all values and uncertainty; return the revision and three change notes.
Use vibe-research /revise for these actual reviewer comments.
```

In Codex, the explicit skill invocation is `$vibe-research`; hosts may expose other invocation forms. `/discuss`, `/grill`, `/figure`, `/assess`, `/compare` and other route aliases are text understood by the skill, not separate registered commands.

## Useful outputs, only when needed

A small task can finish entirely in chat. Substantial work can use `manuscript_state.md`, `journal_comparison.md`, `research_decisions.md`, `figure_brief.md` and a compact checkpoint. Templates live in `templates/`. An optional `research_state.json` supports structural validation; it is not mandatory paperwork for ordinary editing.

Published-peer comparisons preserve source identity, access limits and exact locations on both sides. Official journal requirements, peer practice and scientific inference remain separate. No aggregate points, acceptance probability or cosmetic imitation target is generated.

## Install a clean runtime

Python 3.10+ is needed only for the provided scripts. From the repository:

```bash
python scripts/quick_validate.py .
python scripts/export_skill.py /path/to/your/skills/vibe-research
```

Use the destination configured by your host. The destination must be new and named `vibe-research`; the exporter never overwrites an existing installation. Replace old installations through your host's normal update process after backing up local modifications. The explicit `runtime-files.json` manifest excludes source-only docs, tests and evaluation fixtures.

Optional figure utilities are retained. Their dependencies vary: inspect each script's usage and provide the necessary plotting/image libraries. Passing a layout or equation smoke check does not establish scientific correctness.

## Develop and evaluate

```bash
python -m unittest discover -s tests -p 'test_*.py'
python scripts/quick_validate.py .
python scripts/validate_research_state.py templates/research_state.example.json
```

The state checker verifies structural consistency, not source truth or manuscript quality. The unit suite includes existing figure checks and new state/export checks; visual tests need their existing dependencies. Behavioral prompts, multi-turn discussion cases and a cross-model protocol are in `evals/`. Static validation cannot demonstrate that a model will ask the right question.

See [migration notes](docs/migration-0.7.md), [design sources](docs/design-evidence.md) and [evaluation protocol](evals/README.md).

## Scope and layout

The skill supports the research-decision and manuscript chain. It does not implement a background agent runtime, guarantee publication, generate missing experiments, or replace domain judgment. Long-running tasks use evidence and decision checkpoints without target-score loops.

`SKILL.md` owns routing; `roles/` owns task outputs; `references/` contains scoped scientific guidance; `system/` owns coordination and portability; `templates/` defines optional artifacts; `scripts/` contains executable checks. All prompt and code changes in this release are authored for this project. Conceptual inspirations are credited in the design sources.
