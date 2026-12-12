<p align="center">
  <img src="assets/readme-banner-en.jpg" alt="Vibe Research — Evidence-First Agent Skill for Research Manuscripts" width="100%">
</p>

# Vibe Research

[中文说明](README_CN.md)

A research-manuscript skill for scientific co-design discussion, evidence-based assessment, published-peer comparison, multi-panel figure design, drafting, polishing, and reviewer responses. One thin entry point routes to focused task modules and loads deep references only on demand.

## What's new in 0.8

- **Positive, outcome-driven execution:** Core contracts prioritize clear Deliverables and Definition of Done criteria over defensive prohibitions. Clear or delegated tasks execute straight through verification; genuinely open high-leverage scientific or figure-design choices trigger co-design in `discuss`.
- **Tuned for 2026 frontier models:** Portability guidance (`system/model-adaptation.md`) aligns with official guidance for Gemini 4 (Neon / Carbon), Claude (Opus 5.5 / Fable 5.2), and GPT-6.3 Astra — leaving reasoning depth to native host effort controls, avoiding approval-pause loops on routine work, inspecting rendered figures directly, and keeping context lean and prefix-stable.
- **Deeper scientific writing & revision craft:** Main-text discipline and anti-revision-accretion, paper-type lenses, reverse-funnel Discussion with evidence-calibrated modality, preventive terminology ledgers, Chinese-to-English structural transfer repairs, and bilingual anti-slop cleanup.
- **Multi-panel figure architecture & printed-size QA:** Complementary inferential panel roles, four portable evidence-chain archetypes, panel necessity tests, printed glyph-size floors, plot-area alignment, paired-difference views, and legend statistics/image-integrity minimums.
- **Forensic consistency & statistical audit:** High-impact statistical failure modes (pseudoreplication, interaction fallacy, multiplicity, interval conflation), Data/Code Availability route checks, optional isolated multi-lens pre-submission review, and a zero-dependency `scripts/manuscript_consistency_check.py` utility.
- **Structured reviewer responses:** Dedicated `references/reviewer-response.md` separating response action from verified work status, enforcing mutual-blindness isolation across reviewers, reframing missed points as clarity signals, and synchronizing quotes and pointers across revised packages.

## Examples

```text
Use vibe-research to discuss this paper's central story before drafting.
Use vibe-research /figure: I have these results, but haven't decided what the main figure should communicate.
Use vibe-research /assess to evaluate current evidence, run consistency checks, and locate priority gaps.
Use vibe-research /compare to compare this draft with closely related published papers in the same journal.
Use vibe-research /polish only this abstract. Preserve all values and uncertainty; return the revision and three change notes.
Use vibe-research /revise for these actual reviewer comments.
```

In Codex, invoke explicitly with `$vibe-research`; other hosts expose their native skill triggers. Route aliases (`/discuss`, `/assess`, `/compare`, `/figure`, `/polish`, `/revise`, etc.) are interpreted by the skill rather than registered as separate host commands.

## Useful outputs, only when needed

Local tasks finish cleanly in chat. Substantial or continuing projects can save optional artifacts using `templates/` (`manuscript_state.md`, `journal_comparison.md`, `research_decisions.md`, `figure_brief.md`, `review_reply.md`, `campaign_checkpoint.md`, and optional `research_state.json`).

## Installation

No Python is required to install or use this skill — Python 3.10+ is only needed if you run the optional validation or verification scripts.

### Option 1: Automatic installation via AI agent (Claude Code / Codex / Antigravity)

Send this prompt directly to **Claude Code**, **Codex**, **Antigravity**, or any shell-capable agent (no Python required):

```text
Install the vibe-research skill from https://github.com/RangeKing/vibe-research.git into my skills directory (e.g. ~/.agents/skills/vibe-research, ~/.claude/skills/vibe-research, or ~/.codex/skills/vibe-research), or update it if already installed.
```

Or install in one command with the `skills` CLI (Node.js 18+, no Python required):

```bash
npx skills add RangeKing/vibe-research
```

### Option 2: Simple manual install (no Python required)

Clone directly into your skills directory:

```bash
git clone https://github.com/RangeKing/vibe-research.git ~/.agents/skills/vibe-research
```

Update later with:

```bash
git -C ~/.agents/skills/vibe-research pull
```

Replace `~/.agents/skills/vibe-research` with your host's preferred path if needed:

| Host / Agent | Global skills directory | Project-local directory |
|---|---|---|
| Shared cross-agent (recommended) | `~/.agents/skills/vibe-research` | `.agents/skills/vibe-research` |
| Antigravity | `~/.agents/skills/vibe-research` or `~/.gemini/config/skills/vibe-research` | `.agents/skills/vibe-research` |
| Claude Code | `~/.claude/skills/vibe-research` | `.claude/skills/vibe-research` |
| Codex | `~/.codex/skills/vibe-research` | `.agents/skills/vibe-research` |

### Option 3 (Optional): Export a minimal runtime only (Python 3.10+)

If you want a runtime-only directory containing just the files in `runtime-files.json` (excluding `tests/`, `evals/`, `docs/`, and `.git/`):

```bash
git clone https://github.com/RangeKing/vibe-research.git
cd vibe-research
python3 scripts/quick_validate.py .
python3 scripts/export_skill.py ~/.agents/skills/vibe-research
python3 ~/.agents/skills/vibe-research/scripts/quick_validate.py ~/.agents/skills/vibe-research
```

The destination must be a new directory named `vibe-research`; `export_skill.py` refuses to overwrite an existing installation. When upgrading an exported copy, back up any local edits, remove the old directory (or stage into a temporary path and swap), then re-run export and validation.

## Develop and verify

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/quick_validate.py .
python3 scripts/validate_research_state.py templates/research_state.example.json
python3 scripts/manuscript_consistency_check.py path/to/manuscript.md
```

Optional figure and DOCX utilities remain in `scripts/` (`figure_code_smoke_check.py`, `figure_legend_overlap_check.py`, `figure_scale_smoke_check.py`, `figure_whitespace_smoke_check.py`, `svg_layout_smoke_check.py`, `docx_equation_smoke_check.py`). Behavioral and multi-turn evaluation scenarios live in `evals/`.

See [design sources](docs/design-evidence.md), [specialist guidance map](docs/retained-specialist-guidance.md), [0.7 migration notes](docs/migration-0.7.md), and [evaluation protocol](evals/README.md).

## Repository layout

`SKILL.md` owns routing and core contracts; `roles/` defines per-task outcomes and Definition of Done; `references/` holds on-demand scientific craft guides; `system/` owns coordination, portability, and integrity boundaries; `templates/` defines optional artifacts; `scripts/` provides deterministic checks.
