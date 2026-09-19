# Supplementary Information and reproducibility audit

Use when creating, editing or checking SI or Methods details, or when reviewing a complete submission package. Preserve existing correct technical detail. A smoother narrative cannot substitute for promised evidence, equations or tables.

## Establish what this study needs

Trace main-text, caption and reviewer references to supplementary notes, figures, tables, equations, datasets and validation results. Inventory actual items and compare with any prior detailed supplement. Identify omitted, renamed and stale entries. Match terminology and numbering after any reordering.

For applicable technical analyses, check:

- **Inputs:** dataset identity, version/date, access/provenance, selection/exclusion rules and native resolution when relevant.
- **Preprocessing:** transforms, joins, harmonization, unit conversion, spatial/temporal aggregation and missing-data treatment.
- **Notation:** variables, units, source fields, transforms, normalization and class labels used in equations and figures.
- **Mathematics:** displayed equations or logical predicates needed to reconstruct inclusion rules, models, indices, rankings, class assignments and uncertainty propagation. Scientific scores within a study remain legitimate quantitative results; the retired manuscript-readiness scoring system is separate.
- **Parameters:** coefficients, weights, thresholds, overrides, sources/derivations and the reason for sensitivity ranges.
- **Validation/sensitivity:** what varies, what stays fixed, evaluation data, controls, uncertainty, what an outcome would invalidate and the limits of the chosen checks.
- **Output crosswalk:** which method and source-data locations generate each relevant panel, table and headline claim.

These are applicability checks, not a demand for every manuscript to contain every table or analysis. Inspect whether a critical reader can reconstruct the actual reasoning without access to author chat history.

## Repair and delivery

Restore required source tables, formulas and definitions before style edits. Resolve every promise or explicitly revise it within the authorized scope. Keep legitimate software, version, code/data identifiers and required citations; remove accidental local paths and workflow chatter from submission-facing prose.

Use real equations and tables appropriate to the requested format. For DOCX, `scripts/docx_equation_smoke_check.py` can count Office Math/table objects; it cannot prove every formula is correct or legible. Inspect the delivered artifact when capable and report unavailable checks honestly.

Record located problems, unknowns and acceptance checks in the current manuscript state. A missing equation needed for reproduction is a concrete finding. No numeric readiness cap is applied, and file existence alone cannot close a scientific issue.
