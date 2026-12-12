# Figure production and printed-size QA

Load for figure implementation or production QA after the scientific brief is settled. Run only checks applicable to the artifact.

## Printed size, typography, and editable exports

Judge every font and stroke at **final printed manuscript size**, not by nominal `fontsize` in source code:
- Keep rendered body/tick/legend text readable at target column width (typically 5–7 pt for dense multi-panel journal figures; enforce a rendered glyph floor of at least 5 pt, remembering that mathtext superscripts/subscripts scale ~0.7× — use Unicode like `R²` or increase parent size).
- Draw at target physical width (converting TeX pt `1/72.27 in` to PDF pt `1/72 in` when matching LaTeX `\textwidth`) so placement avoids unintended rescaling (e.g., tight-cropped exports stretched by `\includegraphics[width=\textwidth]`).
- Keep vector text editable (`svg.fonttype = "none"`, `pdf.fonttype = 42` in Matplotlib; `svglite` / `cairo_pdf` in R).
- Keep global titles, narrative caveats, and long explanations in manuscript captions for ordinary data figures; retain panel letters, axes, units, scale bars, decoding keys, and essential statistical cues inside the artwork.

## Panel alignment, layout, and legend geometry

- Align shared rows and columns by **final plot-area rectangles** and keep repeated gutters uniform (unequal tick-label widths must not shift inner axes boxes). Anchor outside bold panel letters with fixed physical point offsets rather than axes fractions so tall and short panels align cleanly.
- Define panel bounds and reserved legend space before placing annotations; wrap or shorten labels before shrinking font size, and set explicit round tick steps after resizing.
- For dense curves or uncertainty bands, prefer direct series labels or a reserved external legend row/column. Verify in-axes legends against final rendered curves, error bars, and intervals — derive annotation coordinates from `max(center + spread) + margin` rather than hardcoded constants, and avoid opaque white boxes that cut through data lines.
- For Python/Matplotlib figures, `scripts/figure_legend_overlap_check.py` provides `assert_no_legend_data_overlap(fig)` and a factory interface; run it after final layout draw and also inspect the exported file.

## Uncertainty, paired views, maps, and color semantics

- Encode consistent spread/uncertainty definitions across all comparable aggregate panels (seeds, folds, subjects, replicates) and document any deliberate exception.
- When repeated units are matched and between-unit variance masks the within-unit effect, pair marginal summaries with a **paired-difference view**.
- Preserve geographic projection and aspect ratio on maps, and align marginal histogram bins, axes, and totals with the map they summarize.
- Match sequential/diverging palettes to variable semantics and reference points, keep comparable panels on shared scales when science requires it, and verify color-vision safety, grayscale legibility, and visual salience (hero evidence visually stronger than neutral baselines).

## Quantitative and image-integrity minimums

- **Quantitative panels:** record `n` unit (biological vs. technical replicates), center and spread statistics, test/model, multiple-comparison correction, and source-data trace.
- **Microscopy, gels, or image panels:** include calibrated scale bars (not magnification alone), keep adjustments global and transparent, and record raw-to-processed provenance, crops, stitching, and any reuse across figures.

## Utilities and closeout

- `scripts/figure_code_smoke_check.py`: Python source patterns (embedded titles, unverified legend placement).
- `scripts/figure_legend_overlap_check.py`: Matplotlib legend-vs-data rendered geometry.
- `scripts/svg_layout_smoke_check.py`: SVG text/container bounds and layout checks.
- `scripts/figure_whitespace_smoke_check.py`: raster content bounds and excessive whitespace diagnostics.
- `scripts/figure_scale_smoke_check.py`: source-data range-use diagnostics (interpret warnings scientifically).

Record checks run, tool options, and any uninspected surface or missing runtime. After any substantive change, rerender and visually inspect at final physical size; deliver editable source, exports, and caption notes matched to scope.
