# Supplementary Information and Methods craft

Load when drafting, restructuring, editing, or auditing Methods or Supplementary Information (SI), or reviewing a full submission package. Write SI as a self-contained scientific companion for interdisciplinary readers — preserving complete mathematical and methodological reconstructability while stripping internal software QA chatter.

## Unidirectional pedagogical flow (define-before-use)

Open multi-note supplements with a short 3–4 sentence **Overview** mapping what each Note establishes and in what units. Order notes monotonically along the dependency chain so no derived unit, normalized rank, or model subset appears in prose, tables, or figures before its definition:

`study domain, spatial/sample unit construction & deduplication -> physical unit/scale conversions & empirical benchmark sanity checks -> environmental/covariate extraction, normalization/percentile definitions & stagewise/joint filtering -> physical or mechanistic submodels -> primary optimization/statistical model & cross-period/layer comparisons -> threshold, parameter, and regional sensitivity analyses`

Check three frequent order inversions before finalizing SI:
- **Unit-jump inversion:** never report derived quantities (e.g., electrical capacity `GWac` converted from land area `km²`, or normalized scores) in figures, tables, or earlier notes before stating the conversion chain and reverse conversion (e.g., parcel area $A_i \to$ direct footprint $O_i \to$ capacity $C_i$, and back from allocated $y_i$).
- **Table-before-metric inversion:** explain why a normalization/ranking rule (such as area-weighted mid-rank percentiles or day-weighted monthly means) is needed and define its equation *before* presenting summary threshold tables that invoke it, keeping proportion notation (`0.20`, `0.80`) explicitly paired with percentile labels (`20th / 80th percentile, P20 / P80`).
- **Process-mixing confusion:** keep distinct pipeline stages separate and aligned verbatim with main-figure stage names (e.g., land-type overlap deduplication vs. administrative/offshore spatial assignment vs. conservation exclusions vs. resource/hazard screening; clearly state whether multiple criteria apply sequentially or simultaneously as a joint intersection decomposed into mutually exclusive failure combinations).

## Equation presentation and variable naming

Present every equation in a strict **three-part block**:
1. **Purpose lead-in:** one sentence before the display equation stating what physical, geometric, or optimization step it computes and which upstream output feeds into it.
2. **Complete inline symbol glossary:** immediately after the equation, define *every* first-use letter, function, set/geometry operator (e.g., set difference `\`, union $\cup$, topological repair), subscript/index domain (distinguishing focal unit $i$ from comparison index $j$, mode $m$, grid $g$, region $p$, time step $e$, bin $b$), and physical unit. Never leave readers to guess symbols or bounds.
3. **Downstream handoff:** one sentence stating which threshold, constraint, or objective consumes the resulting quantity (and clarify dimensionless risk/exposure averages explicitly so readers never mistake them for physical output).

In narrative prose, lead with the **scientific variable name** and physical reference datum first, placing raw NetCDF/reanalysis/database field names in parentheses or data-source table columns (e.g., *50-year extreme still water level above mean sea level (`wl_extreme_bestfit`)* or *near-surface $\mathrm{SO_2}$ mass concentration (`SO2SMASS`)* rather than bare code identifiers).

## Scientific prose versus repository QA logs

Separate **scientific reconstructability** (belongs in Methods/SI) from **pipeline verification and integrity logs** (belong in the external code/data repository `README.md` or test suite):

- **Keep in Methods/SI:** dataset identity/version/date, exact geometric and algorithmic execution order (including CRS at each step, tie-breaking rules, and nearest-neighbor fallback branches for unclipped/offshore records), physical conversion constants with exact denominators, solver/estimator names, dual/optimality formulations (including all active regional/group multipliers), and empirical benchmark comparison tables.
- **Move to repository `README.md` / tests (strip from SI prose):** file SHA-256/checksum match statements, Word/PDF embedded-figure byte comparisons, `.npz`/array zero-based vector indexing mechanics, internal solver objective rescaling (`10^-3`) and floating-point residual assertions (`< 10^-7`), machine-epsilon reproduction notes (`5 × 10^-16`), R-tree bounding-box candidate debug counts (`86 positive + 409 zero overlaps`), defensive meta- disclaimers (`these ledger values are provenance checks rather than fitted parameters`), and internal archive bundle codes (`Source Data Table D1–D22`).
- **Materialize small reader-essential ledgers:** when prose relies on a compact empirical validation or benchmark set (e.g., 15–30 observed projects checking parameter order of magnitude, or historical stock overlap summaries), present it directly as a visible `Supplementary Table` rather than hiding it behind an external repository filename.

## Reconstructability crosswalk and DOCX verification

Trace every main-text and caption pointer to its exact supplementary note, figure, table, or equation, verifying display titles match aggregated vs. disaggregated content (e.g., labeling total modified-coast bars accurately when subtypes are summed). Verify numbering and terminology stay synchronized after structural reordering.

Use native equations and tables for the requested output format. Run `scripts/manuscript_consistency_check.py` on Markdown, LaTeX, or `.docx` files to catch terminology/unit/precision drift, pseudo-`Source Data Table D*` callouts, and leaked repository/QA-log artifacts. For DOCX deliverables containing equations, run `scripts/docx_equation_smoke_check.py` to verify Office Math objects and tables, inspect rendered pages visually when possible, and link concrete reproducibility gaps to `manuscript_state.md` with clear acceptance checks.
