# Supplementary Information and reproducibility audit

Load when creating, editing, or auditing Methods or Supplementary Information (SI), or reviewing a full submission package. Preserve accurate technical detail — smoother prose complements rather than replaces equations, tables, and protocols needed for reproduction.

## Reconstructability crosswalk

Trace every main-text, caption, and reviewer reference to its corresponding supplementary note, figure, table, equation, dataset, or validation result. Compare against any prior detailed supplement to catch omitted, renamed, or stale pointers, and synchronize terminology and numbering after edits.

Check the technical layers that apply to this study so an independent reader can reconstruct the reasoning without author chat history:

- **Inputs:** dataset identity, version/date, provenance, inclusion/exclusion rules, and native resolution.
- **Preprocessing:** transforms, joins, harmonization, unit conversions, spatial/temporal aggregation, and missing-data handling.
- **Notation:** variables, units, source fields, normalization, and class labels matched across equations, text, and figures.
- **Mathematics:** formal equations or explicit logical predicates defining models, inclusion rules, indices, rankings, class assignments, and uncertainty propagation.
- **Parameters:** coefficients, weights, thresholds, overrides, sources/derivations, and sensitivity-range rationale.
- **Validation and sensitivity:** what varies, what stays fixed, controls, evaluation data, uncertainty, falsification criteria, and test limits.
- **Output crosswalk:** which method steps and source data produce each main panel, table, and headline claim.

Apply checks selectively by study design rather than treating every layer as a universal checklist.

## Repair and verification

Restore missing source tables, equations, and definitions before style edits, and align every main-text promise with its actual SI target. Keep legitimate software names, versions, code/data identifiers, and required citations while removing local filesystem paths and draft-management notes from submission-facing text.

Use native equations and tables for the requested output format. For DOCX deliverables containing equations, run `scripts/docx_equation_smoke_check.py` to verify Office Math objects and table presence, then visually inspect the rendered pages when possible and note any checks you could not run. Link concrete reproducibility gaps (such as a missing formula needed to reproduce a headline figure) to `manuscript_state.md` with clear acceptance checks.
