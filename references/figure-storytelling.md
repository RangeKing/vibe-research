# Figure storytelling and integrity

Use this reference when **figures, panels, or captions** must support the manuscript’s argument without overclaiming, and when reviewers or collaborators flag **misalignment** between visuals and text.

## Navigation

- Main message
- Figure contract
- Five-second central-result test
- High-impact figure argument gate
- Main-figure scoring rubric
- Journal-artwork text contract
- Legend non-occlusion contract
- Production layout contract
- Geospatial Panels And Color Scales
- Captions
- Alignment with main-text claims
- Integrity and common pitfalls
- When to escalate routes

## Main message

- Each figure should have **one primary message** the reader can state in one sentence.
- Panels (a–d) should be **ordered** to match the argument, not lab notebook order.
- The manuscript **figure legend** should state what is shown and what conclusion is **not** implied. For ordinary journal figures, keep that title and explanation outside the artwork itself.

## Figure contract

Before polishing a figure set or caption package, define:

- the one-sentence conclusion the figure must defend
- the claim boundary the figure can and cannot support
- the evidence chain from each panel to that conclusion
- the unique scientific job of each panel
- metric name, unit/class, comparison basis, effect size, denominator, uncertainty or robustness marker, scope labels, source data, `n`, error bars, statistical tests, and image-integrity notes
- export or production needs, including editable text and journal format constraints when known

Panels that repeat the same scientific question should be combined, moved to supplementary material, or dropped.

## Five-second central-result test

A reader should be able to identify the central result within five seconds from the key figure or table.

Every main figure/table should expose:

- one sentence message
- metric name and unit/class
- comparison basis
- effect size
- denominator
- uncertainty interval or robustness marker
- scope labels such as scenario, condition, subgroup, dataset, horizon, intervention, or model
- source or method traceability
- claim supported
- claim boundary

If a main figure/table only shows provenance, inputs, workflow, decorative maps, dense dashboards, or component inventories, it cannot carry the central claim unless redesigned. Use `templates/figure_table_claim_gate.md` when a display item carries a central claim.

## High-impact figure argument gate

For selective journals, evaluate figures as arguments, not displays.

Each figure must pass all five tests:

1. **Question test**: What precise scientific question does this figure answer?
2. **Answer test**: Can a skeptical editor state the answer from the figure alone within 10 seconds?
3. **Evidence test**: Are effect size, uncertainty, denominator and comparator visible?
4. **Hierarchy test**: Does the most important result dominate the visual hierarchy?
5. **Claim-boundary test**: Does the caption state what the figure does not prove?

Failure handling:

- If the figure is mostly provenance, move it to Extended Data or Supplementary Information.
- If the figure needs prose to explain the main conclusion, redesign it.
- If the figure contradicts the abstract, revise the claim before styling.
- If the figure combines more than two scientific jobs, split or demote panels.

## Main-figure scoring rubric

Score each figure out of 100:

- Scientific job clarity: 15
- Central-claim support: 20
- Quantitative effect size visibility: 15
- Uncertainty / model agreement / n visibility: 15
- Visual hierarchy: 10
- Panel economy: 10
- Caption/source-data/method alignment: 10
- Production quality: 5

Rules:

- Any central figure <80 blocks a manuscript score >=90.
- Any figure <70 must be redesigned or moved to Supplementary Information.
- Any figure with a direct claim contradiction caps the manuscript at 55.
- A figure cannot pass only by being visually clean.

## Journal-artwork text contract

Default to a clean artwork file and a separate manuscript figure legend. This matches the common production model used by Nature Portfolio, PLOS, Elsevier, Wiley, and Taylor & Francis: the legend carries the brief figure title and explanation, while the artwork carries only the text needed to decode the visual.

For ordinary main, Extended Data, and Supplementary figures:

1. Do not place the figure's global title or narrative headline inside the artwork. Put the brief title at the start of the separate figure legend.
2. Do not bake a caption, prose paragraph, methods note, claim-boundary statement, source note, or long caveat into the top or bottom margin. A caption-like footer is manuscript text, not chart content.
3. Keep only interpretation-essential text inside the artwork: panel labels; axes, ticks, units and scale bars; concise legends or keys; short group/category labels; `n`, statistical markers and compact data-linked annotations; and labels required to understand a schematic.
4. Use panel headings only when they function as short categorical identifiers. Avoid sentence-length panel claims that duplicate the Results or figure legend.
5. Move explanatory material in this order: brief figure title, panel-by-panel description, symbol/abbreviation definitions, statistical or methodological details, caveats/claim boundaries, and source attribution into the separate legend or Methods/Supplementary Information as appropriate.
6. Do not preserve an embedded title or footer by shrinking it. Remove it from the artwork, migrate its information, reclaim the canvas, and enlarge the actual data region if useful.

Exceptions must be explicit. A graphical abstract, table-of-contents graphic, conference slide, protocol diagram, or journal-mandated schematic may intentionally use an in-art headline or more explanatory labels. Even then, keep the wording brief and compositional rather than embedding a manuscript caption. A figure and caption may appear together in an initial-submission Word/PDF, but the caption should remain editable manuscript text below the figure rather than pixels or vector text baked into the artwork file.

Audit all three surfaces before delivery:

- **Source**: inspect `suptitle`, high-position `fig.text`, low-position `fig.text`/`figtext`, manually drawn SVG text, and text boxes. Run `scripts/figure_code_smoke_check.py` on plotting code.
- **Rendered artwork**: inspect the top and bottom margins for an embedded global title or caption-like footer, and confirm that removal did not leave a large blank band.
- **Manuscript/package**: confirm that every removed title, panel explanation, definition, caveat, and attribution still appears in the separate caption or the correct Methods/Supplementary location.

Official production examples behind this default include the [Nature formatting guide](https://www.nature.com/nature/for-authors/formatting-guide), [PLOS figure guidance](https://journals.plos.org/plosmedicine/s/figures), [Elsevier artwork guidance](https://www.elsevier.com/en-gb/subject/next/guide-for-authors), [Wiley figure preparation guidance](https://authorservices.wiley.com/asset/photos/electronic_artwork_guidelines.pdf), and [Taylor & Francis artwork guidance](https://authorservices.taylorandfrancis.com/publishing-your-research/making-your-submission/submit-electronic-artwork/). Always let a named target journal's current instructions override the generic default.

## Legend non-occlusion contract

A legend is a decoding aid, not a cover layer. It must not obscure a curve, marker, bar, confidence band, error bar, contour, map symbol, data label, or panel annotation in the final exported figure. This is a rendered-geometry requirement, not a judgment inferred from the legend call in source code.

Use this order of preference:

1. Reduce redundant entries or directly label a small number of series at their endpoints when that stays readable.
2. For dense line, trajectory, survival, response-curve, and uncertainty-band plots, reserve an external legend row or column, or a dedicated `GridSpec` legend cell. Keep that space inside the final canvas rather than pushing the legend beyond the saved bounding box.
3. With a recent Matplotlib version and constrained layout, an `outside ...` figure-legend location may reserve space automatically. For older or mixed environments, use `bbox_to_anchor` together with an explicit margin or dedicated legend axes. `bbox_to_anchor` without reserved layout space can still clip or cover content.
4. Use an in-axes legend only when compact format or journal design makes it materially better and the final renderer proves the chosen position has zero data overlap. `loc="best"` minimizes an internal placement cost; it is not proof that no curve or uncertainty band is covered.
5. If no zero-overlap internal position exists, do not shrink the legend, lower its opacity, or accept partial occlusion. Move it outside, simplify/direct-label the series, split the panel, or enlarge the layout.

Run the check after all artists, labels, limits, fonts, figure dimensions, and layout adjustments are final:

```python
from scripts.figure_legend_overlap_check import assert_no_legend_data_overlap

fig.canvas.draw()
assert_no_legend_data_overlap(fig)
fig.savefig(output_path, dpi=300, bbox_inches="tight")
```

Alternatively, keep the generator structured around a no-argument `build_figure()` that returns the final `Figure`, then run `python scripts/figure_legend_overlap_check.py path/to/generator.py --factory build_figure`. When the plotting project should not depend on the installed skill at runtime, copy the small helper into the project's own QA utilities or use it only in the validation path. Returning the `Figure` lets the checker inspect the real final canvas before saving or closing it.

Audit all three legend surfaces:

- **Source**: run `scripts/figure_code_smoke_check.py`. An in-axes legend on data-bearing plots must be renderer-verified; an external legend must have a reserved layout zone. The checker intentionally warns on unverified defaults and `loc="best"`.
- **Runtime geometry**: run `scripts/figure_legend_overlap_check.py` through `legend_overlap_report` or `assert_no_legend_data_overlap` after the final draw. Treat a hit as a failed production gate.
- **Exported artwork**: visually inspect the PNG/SVG/PDF at the target aspect and manuscript scale. Confirm that the legend is not clipped, does not create an excessive blank band, and still maps every visual encoding unambiguously.

## Production layout contract

When creating or editing figure files, treat visual legibility as part of the scientific contract. A figure that clips labels, overlaps text, or wastes most of its canvas is not ready even if the data are correct.

Use this workflow before delivery:

1. Sketch the panel grid first: figure size, panel bounds, reserved margins, and legend zones. Keep caption and footnote prose in the separate manuscript legend rather than reserving an artwork footer.
2. Give every in-art text element a container. Panel labels, short panel headers, legends, axis labels, and data-linked annotations should have a known maximum width and line count before coordinates are finalized.
3. Prefer plotting libraries with layout engines (`constrained_layout`, `tight_layout`, `GridSpec`, faceting, or equivalent) for standard charts. If hand-writing SVG, build reusable helpers such as `wrap_text`, `text_box`, `panel_frame`, and `legend_rows` instead of emitting long single-line `<text>` nodes.
4. Treat each panel rectangle as a hard text boundary. Every text node should belong to a panel, plot area, legend box, or essential annotation box. Global figure titles and caption-like footer nodes do not belong to ordinary journal artwork. Do not place text by fixed x increments when the label width is unknown; compute the label's container width first, wrap or shorten it, then place it.
5. Keep text-density budgets explicit: short panel headers <= 45 characters, legend labels <= 32 characters or wrapped, data-linked annotations as brief as the evidence allows, and no single rendered text line wider than its panel.
6. Balance whitespace by resizing panels or simplifying content. Do not solve overflow by shrinking all fonts below legible size; shorten labels, wrap them, move detail to captions, or split the figure.
7. Render the final figure to a raster preview and inspect it at the target aspect ratio. Verify that no right/bottom edge is clipped, panel headers fit, axis tick labels do not collide, every legend is inside its reserved zone and covers no plotted mark, no global title or caption-like footer is embedded, and the plotted content is not stranded on one side of the canvas.
8. Run smoke checks on the delivered visual format before delivery. For SVGs with direct text nodes, run `scripts/svg_layout_smoke_check.py`. For PNG previews or final raster figures, run `scripts/figure_whitespace_smoke_check.py` to detect large side margins, content bounding-box imbalance, and wasted canvas; add `--check-bottom-text` when footer text or x-axis collision is suspected. For plotting code, run `scripts/figure_code_smoke_check.py` when source files are available; it flags embedded figure titles, caption-like footers, and unverified in-axes legends by default. For Matplotlib figures, run `scripts/figure_legend_overlap_check.py` after final layout to test legend-data geometry. For heatmaps or maps with semantic color scales, run `scripts/figure_scale_smoke_check.py` against the plotted source-data column. Treat the scripts as smoke tests: passing them does not replace visual inspection, but failing them means layout risk remains.

## Geospatial Panels And Color Scales

- For global or regional lon-lat maps, preserve map/data aspect. Do not use `aspect="auto"` for an `imshow` with geographic extents such as `[-180, 180, -90, 90]` unless a projection-aware transform explicitly justifies it. A world lon-lat panel should visually respect the 2:1 data extent or the chosen projection, not become a flattened strip inside an over-wide axes box.
- In multi-panel map figures, set the panel grid around the map aspect rather than forcing the map into a generic subplot rectangle. Use `aspect="equal"`, `set_box_aspect`, map projections, or a layout with fewer columns when needed.
- For semantic risk palettes such as green-yellow-red, verify the source-data range uses the promised color semantics. If all plotted values occupy only the yellow-red part of a 1-5 scale, do not leave an unused green legend implying observed low-risk cells. Either calibrate the displayed norm to the observed range and label it, use a sequential palette, or annotate the observed range on the colorbar.
- If a fixed absolute scale is scientifically required, still report the observed min-max and check whether unused colorbar segments dominate the visual. A fixed scale is not a license to ship a misleading legend.
- Do not place footnotes, caveats, source-data notes, or panel-by-panel prose in a bottom `fig.text` footer. Move them to the separate figure legend. If a compact data-linked annotation is indispensable inside one panel, place it near the relevant mark with an explicit container; it must not overlap x tick labels, axis titles, panel labels, or colorbars.

## Captions

Write the caption as separate manuscript text, not as part of the image file. Begin with a brief figure title, then cover:

- **What**: experimental setup, sample, n, units, scale bars, statistical test names (not just “p < 0.05” without context).
- **How to read**: color keys, abbreviations, and any cropping or normalization.
- **Boundary**: what the figure **cannot** prove (e.g. correlation vs causation, representative vs quantified across all samples).

## Alignment with main-text claims

- Every **strong claim** in the Results that references a figure should have a **matching panel** and **no contradictory** error bars or labels.
- Summary plots (bar charts, heatmaps) should match **supplementary** or **raw** descriptions where applicable; avoid “cherry-picked” exemplars without a defined rule.
- Statistics in the figure (tests, multiple comparisons, exclusion counts) should match **Methods** and **Results** wording.
- When a figure mixes **map, histogram, table, and captioned totals**, verify that every panel uses the **same accounting basis** unless the caption explicitly justifies a different one.
- If marginal plots are meant to correspond to a map or image panel, check that the **bin edges, shared axes, and source-data totals** truly align with the visual panel rather than only sounding aligned in the legend.

## Integrity and common pitfalls

- **Image manipulation**: only adjustments allowed by the target venue (e.g. linear brightness/contrast on full images); no splicing of unrelated lanes without explicit notation.
- **Duplication**: accidental reuse of panels across figures; verify before submission.
- **Selective y-axes**: scales that exaggerate small differences; justify range or show full data.
- **Representative**: if “representative of n experiments” is used, **n** and **independence** (biological vs technical) should be clear in Methods or caption.
- **AI-generated or heavily processed** images: disclose per journal policy; do not pass synthetic data as empirical.

## When to escalate routes

- If the issue is **whether the claim matches the evidence**, use `claim` after a tight `assess` of the figure set.
- If the issue is **rewriting captions or restructuring figures** for clarity, use `draft` with this reference.
- If a **reviewer** raised specific figure issues, use `revise` with a comment-to-action mapping.
