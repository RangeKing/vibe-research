# Scoped submission-package audit

Load for whole-package submission preparation or readiness audits. Confirm the canonical manuscript, target journal, content type, and delivery scope; verify current official author guidelines for that exact journal when accessible and mark unverifiable rules transparently.

## Scientific alignment, single-run lock, and mechanical consistency

Cross-check central claims across manuscript text, figures, captions, tables, source data, Methods, and SI for matching populations, denominators, units, precision, parameter provenance, and headline values:
- **Single-run canonical lock:** verify that every unit count, capacity/effect total, embedded figure asset, SI table, and bibliography audit ledger derives from **one locked pipeline run** — catching mixed counts from earlier vs. corrected runs (e.g., sliver-fix updates that preserve rounded totals while changing unit counts or figure hashes) and discarding stale citation-verification JSONs after reference renumbering.
- **Mechanical & hygiene sweep:** run `scripts/manuscript_consistency_check.py` across manuscript Markdown, plain text, LaTeX, or `.docx` files to catch terminology, precision, and unit drift alongside leaked QA-log phrases, raw binary archive filenames, and pseudo-`Source Data` aliases; inspect every flagged occurrence in context.

## Reproducibility, Methods, and Supplementary Information

Verify data versions, preprocessing, equations, variable definitions, thresholds, validation procedures, and every main-text pointer to supplementary notes, figures, tables, equations, or datasets. Load `references/supplementary-information-audit.md` for detailed Methods/SI crosswalks.

For DOCX deliverables containing equations, run `scripts/docx_equation_smoke_check.py` to check Office Math objects and tables, followed by visual inspection when available. Keep legitimate software versions and code/data citations while removing internal paths and draft chatter from submission-facing text.

## Data, Source Data, and Code Availability

Separate **journal Figure/Table `Source Data`** cleanly from **external code and data repository archives**:
- **Journal `Source Data` workbooks (`within_paper`):** human-readable spreadsheet files (e.g., one Excel workbook with tabs named `Fig. 1b`, `Fig. 2a-b`, `Supplementary Fig. 1`) containing the exact plotted/tabulated values, referenced concisely in figure legends (`Source data are provided with this paper.`) and `Data availability`.
- **External repository deposits (`public_repository`, e.g., Zenodo/Figshare):** large spatial/unit ledgers (`.parquet`, `.csv`), optimization vectors (`.npz`), replication scripts, SHA-256 manifests, and file dictionaries (`data_dictionary.json`, `README.md`). Cite the repository record in `Data availability` and `Code availability` — never label unattached repository bundles or binary files as `Source Data Table D1–D22` inside manuscript or SI prose, and promote compact reader-essential validation tables directly into `Supplementary Tables`.

Inventory supporting datasets, administrative/geographic boundary layers (verifying authoritative map provenance and approval/version metadata rather than unverified local shapefiles), and central analysis code by actual access route:
- `public_repository` (persistent accession/DOI and license)
- `controlled_access` (named committee/portal, eligibility criteria, expected timeline)
- `within_paper` (figure Source Data workbooks / visible SI tables)
- `reused_public` (original persistent identifier + official dataset & paper citations)
- `third_party_restricted` (named restriction and contact/application route)
- `justified_request` (specific legal, ethical, or commercial constraint — flag bare “available upon request” as weak unless justified)

Verify reviewer access to newly developed central code/data and keep planned deposits visibly distinct from verified public identifiers.

## Figures, structure, and references

Audit final figure renders using `references/figure-storytelling.md` and `references/figure-production.md`. Verify display-item budgets, section headings, article-type identity, word/reference limits, and stage-specific upload rules against the exact target journal's instructions. Load `references/reference-adequacy-audit.md` when auditing citation support or parameter provenance.

## Deliver

Report inspected surfaces, located defects (with severity, action, and acceptance check), and access unknowns separately in `manuscript_state.md`, distinguishing scientific, communication, production, and author-decision actions.
