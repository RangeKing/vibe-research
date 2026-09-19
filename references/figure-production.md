# Figure production details

Load for an actual figure implementation or production audit, after the scientific brief is settled. Use checks applicable to the artifact; do not run an unrelated tool merely because it is listed here.

## Labels, captions and layout

For ordinary manuscript artwork, keep the global title, narrative explanation and long caveats in editable manuscript legends unless the exact target format requires otherwise. Retain panel letters, axes, units, scale bars, decoding keys and interpretation-essential statistical annotations. Graphical abstracts and conceptual diagrams may need short internal headlines.

Define panel rectangles, text bounds and reserved legend space before fixing coordinates. Wrap or shorten labels before shrinking type. Standard plot-layout engines and reusable SVG text/container helpers reduce clipping risk, but the final export still needs inspection. Reclaim space left by removed titles/footers; avoid wide blank margins and panels too small for their scientific job.

## Legend geometry

Prefer direct series labels or a reserved external legend row/column for dense trajectories and uncertainty bands. An external anchor without allocated space can still clip. An in-axes legend must be checked against the final curves, markers, bars, intervals and annotations. `loc="best"`, smaller fonts and a translucent background do not establish zero overlap.

The retained `scripts/figure_legend_overlap_check.py` provides `assert_no_legend_data_overlap(fig)` and a generator-factory interface. Read its usage and import it from the actual installed skill path. Draw the final canvas after labels, fonts, limits and layout are settled, then run the check. Inspect the saved file as well: export-time layout or cropping may differ. Do not label unsupported artist types as tested without verifying the utility's coverage.

## Maps, ranges and accounting

Preserve geographic projection/aspect and distinguish geographic coordinates from projected units. Avoid stretching a world map into an arbitrary panel rectangle. Marginal distributions must use compatible bins, axes and source totals where they are intended to describe the same map.

Keep scales comparable across panels when the science requires it. Do not automatically stretch a color scale to the observed range merely because part of the colorbar is unused; explain fixed reference ranges and observed coverage. Use sequential/diverging semantics appropriate to the variable and reference point. Check whether threshold colors imply categories actually supported by the data.

Verify that maps, histograms, totals, captions and source data use the same population/area/aggregation basis or clearly explain a deliberate difference. Label biological versus technical replicates, representative examples, error-bar definitions and statistical tests when needed. Check duplicated panels, unjustified exclusions, misleading axes, undisclosed processing and synthetic images presented as empirical data.

## Applicable tools and closeout

- `scripts/figure_code_smoke_check.py`: common Python source patterns, including embedded titles and unverified legend placement.
- `scripts/figure_legend_overlap_check.py`: supported legend/data rendered geometry.
- `scripts/svg_layout_smoke_check.py`: supported SVG text/layout conditions.
- `scripts/figure_whitespace_smoke_check.py`: raster content bounds and whitespace risks.
- `scripts/figure_scale_smoke_check.py`: range-use diagnostics from source data; warnings require scientific interpretation.

Record tool versions/options, checks actually run and remaining limitations. Rerender after substantive changes and inspect at intended physical size. Passing production checks establishes only those checks, never scientific validity or publication readiness. Preserve editable source, caption and data provenance in the authorized deliverables.
