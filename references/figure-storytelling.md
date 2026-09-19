# Scientific figure design and verification

## Settle the visual question

A figure should answer a scientific question with real evidence. Before final plotting, determine its take-home claim, data basis, comparison/denominator, uncertainty and panel roles. When these are open, use discussion to choose with the author. Do not start a palette interview when the important uncertainty is what the figure means. Use `templates/figure_brief.md` for substantial designs.

Reuse choices already established in the task: language/backend, generator, dimensions, journal and content type. A fully specified request proceeds directly. For delegated design, choose reversible visual details and state assumptions. Commitments to new analyses or unsupported causal diagrams require separate discussion.

## Design around evidence

Give panels complementary inferential jobs. Prefer direct comparisons and legible uncertainty over decorative dashboards. Show units, effect sizes, denominators and sample/model/scenario basis where they are needed to interpret the result. Distinguish observations from predictions and mark extrapolated or evidence-insufficient regions.

For maps, preserve geometry, scale semantics and scope. Use color for meaning and accessibility; never choose ranges to exaggerate effects. For trajectories and uncertainty bands, reserve space for legends or direct labels so they do not hide data. A reference paper's functional design can inspire an adaptation; copied pixels, palettes or layout do not establish scientific quality.

Keep title, detailed explanation, caveats and attribution in a separate legend for ordinary manuscript figures unless the target format specifies otherwise. A graphical abstract or conceptual schematic may legitimately need an internal headline. Verify the exact journal/format requirements rather than hard-coding flagship rules.

## Implement and inspect

Edit the source generator when available. Preserve editable code, inputs and export settings. Do not invent data to make a convincing panel. Clearly label illustrative schematics and never substitute them for measured results.

Inspect the actual final rendered figure at intended physical size. Check scientific implication, figure-text-data agreement, statistical encoding, readable type, panel balance/alignment, clipping, aspect ratio, color scale, whitespace and legend/data overlap. Source-code inspection alone cannot establish rendered quality.

Existing optional utilities remain available under `scripts/`: `figure_code_smoke_check.py`, `figure_legend_overlap_check.py`, `figure_scale_smoke_check.py`, `figure_whitespace_smoke_check.py` and `svg_layout_smoke_check.py`. Read a utility's usage before calling it; its output proves only its stated checks. Do not label a plot scientifically validated because a layout script passed. Record unavailable dependencies or visual access instead of claiming success.

After a consequential change, rerender and recheck the affected figure. Close a recorded defect only against that final version. Deliver the requested source/export/legend or a design brief, according to scope; planning alone does not authorize production or paid image generation.
