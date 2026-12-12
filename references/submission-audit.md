# Scoped submission-package audit

Load for whole-package submission preparation or readiness audits. Confirm the canonical manuscript, target journal, content type, and delivery scope; verify current official author guidelines for that exact journal when accessible and mark unverifiable rules transparently.

## Scientific alignment and mechanical consistency

Cross-check central claims across manuscript text, figures, captions, tables, source data, Methods, and SI for matching populations, denominators, units, precision, parameter provenance, and headline values. Run `scripts/manuscript_consistency_check.py` across manuscript text/LaTeX files to catch terminology, precision, and unit drift, then verify every flagged occurrence in context.

## Reproducibility, Methods, and Supplementary Information

Verify data versions, preprocessing, equations, variable definitions, thresholds, validation procedures, and every main-text pointer to supplementary notes, figures, tables, equations, or datasets. Load `references/supplementary-information-audit.md` for detailed Methods/SI crosswalks.

For DOCX deliverables containing equations, run `scripts/docx_equation_smoke_check.py` to check Office Math objects and tables, followed by visual inspection when available. Keep legitimate software versions and code/data citations while removing internal paths and draft chatter from submission-facing text.

## Data and Code Availability

Inventory supporting datasets and central analysis code, classifying each item by its actual access route:
- `public_repository` (persistent accession/DOI and license)
- `controlled_access` (named committee/portal, eligibility criteria, expected timeline)
- `within_paper` (Source Data / SI tables)
- `reused_public` (original persistent identifier + citation)
- `third_party_restricted` (named restriction and contact/application route)
- `justified_request` (specific legal, ethical, or commercial constraint — flag bare “available upon request” as weak unless justified)

Verify reviewer access to newly developed central code/data and keep planned deposits visibly distinct from verified public identifiers.

## Figures, structure, and references

Audit final figure renders using `references/figure-storytelling.md` and `references/figure-production.md`. Verify display-item budgets, section headings, article-type identity, word/reference limits, and stage-specific upload rules against the exact target journal's instructions. Load `references/reference-adequacy-audit.md` when auditing citation support or parameter provenance.

## Deliver

Report inspected surfaces, located defects (with severity, action, and acceptance check), and access unknowns separately in `manuscript_state.md`, distinguishing scientific, communication, production, and author-decision actions.
