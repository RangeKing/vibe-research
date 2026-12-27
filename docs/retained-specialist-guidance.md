# Specialist guidance map

The entry `SKILL.md` stays lean because specialist guides and utilities load only for the active branch.

| Need | Active resource | Loading boundary |
|---|---|---|
| Abstract architecture & compression | `references/abstract-workflow.md` | Abstract-specific task |
| Editorial sentence audit | `references/sentence-level-writing-audit.md` | Requested prose review |
| Journal expression, zh-to-en & anti-slop | `references/high-journal-expression.md` | Style, zh-to-en, or AI-tone edit |
| Citation support and parameter provenance | `references/reference-adequacy-audit.md` | Citation/provenance or whole-package audit |
| Methods & SI structure, equations & hygiene | `references/supplementary-information-audit.md` | Drafting, editing, or auditing SI/Methods or full packages |
| Figure production & printed-size QA | `references/figure-production.md` | Figure implementation or production audit |
| Reviewer/collaborator responses, partial-comment extrapolation & blind isolation | `references/reviewer-response.md` | Actual reviewer, editor, or co-author revision work |
| Claim-to-evidence mapping | `templates/claims_evidence_map.md` | Substantial claim audit |
| Point-by-point reviewer reply | `templates/review_reply.md` | Requested point-by-point response |
| Mechanical & submission-hygiene consistency check (`.md`/`.tex`/`.docx`) | `scripts/manuscript_consistency_check.py` | Full-draft assessment, polish, SI/submission audit, or revision sync |

Existing figure and DOCX utilities (`figure_code_smoke_check.py`, `figure_legend_overlap_check.py`, `figure_scale_smoke_check.py`, `figure_whitespace_smoke_check.py`, `svg_layout_smoke_check.py`, `docx_equation_smoke_check.py`) remain available for applicable artifacts. Source-only docs, unit tests, and evaluation fixtures stay outside the exported runtime manifest.
