# Scientific figure design and verification

## Start from the figure-level claim

Begin with one sentence (with a verb) stating what the figure establishes, plus what observation could overturn it — not with a list of datasets or metrics. Settle data basis, comparison/denominator, uncertainty, and panel roles before writing plotting code. When the visual message or panel story is genuinely open, use `discuss`; when specified or delegated, execute directly while reusing established language/backend, generator, and target dimensions. Use `templates/figure_brief.md` for substantial designs.

## Multi-panel evidence architecture

Give panels **complementary inferential roles** rather than repeating the same finding across mirror metrics (e.g., `R² -> R² pairwise tests -> MAPE -> MAPE pairwise tests`). Pick the smallest set of distinct roles the claim needs:

`setup/schematic` · `representative instance` · `primary quantitative evidence` · `baseline/control` · `decomposition` · `stratification` · `orthogonal validation` · `perturbation/stress test` · `boundary/failure case` · `mechanistic evidence`

Four portable figure archetypes:
- **Validation envelope:** define capability -> establish it -> probe distinct failure modes -> attack and bound it.
- **Scale-to-instance:** global map or distribution -> quantity/scale -> internal structure -> diagnostic concrete example.
- **Discovery sequence:** hypothesis -> decisive test -> analysis -> refined test or mechanism.
- **Capability ladder:** learned behavior -> fair baseline comparison -> stress-test under harder regimes -> generality boundary.

Apply two structural tests:
- **Panel necessity test:** cover a panel mentally. If the figure-level inference stays intact, merge it, move it to Extended Data/SI, or remove it — while keeping conclusion-changing negative results or failure boundaries visible in the main figure.
- **Across-figure claim escalation:** each successive figure should answer the deeper question created by the preceding figure rather than re-demonstrating that the method works well.

## Visual hierarchy and scientific encoding

Let evidence hierarchy drive visual hierarchy: give decisive evidence the hero position or largest area, keep baselines and controls quieter yet legible, and maintain consistent condition, color, and uncertainty mappings across panels. Show units, effect sizes, denominators, and sample/model/scenario basis wherever needed for interpretation. Clearly separate empirical observations, model predictions, extrapolated regions, and conceptual schematics.

For maps, preserve projection geometry and scale semantics. For dense trajectories and uncertainty bands, reserve clean space for direct labels or legends. Keep global titles, narrative caveats, and full statistical details in editable manuscript legends for ordinary data figures; graphical abstracts and conceptual schematics may carry concise internal headlines. Adapt functional ideas from inspected peer figures without copying palettes or layouts blindly.

## Implement and inspect

Modify the established source generator when present and keep editable code, source data, and export settings intact. Inspect the actual rendered figure at intended printed size whenever visual tools are available, verifying scientific agreement with text/data, statistical encoding, legibility, alignment, clipping, color semantics, and legend/data separation.

Optional deterministic utilities live under `scripts/` (`figure_code_smoke_check.py`, `figure_legend_overlap_check.py`, `figure_scale_smoke_check.py`, `figure_whitespace_smoke_check.py`, `svg_layout_smoke_check.py`). Check usage before invoking and report both automated results and rendered visual inspection accurately. Rerender and recheck after any substantive layout or data edit.
