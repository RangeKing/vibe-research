# Scientific writing

Match drafting and editing to the requested scope while preserving scientific values, units, sample sizes, uncertainty, and claim boundaries. Naming a target journal calibrates register and structure; a local paragraph edit stays local.

## Adapt structure to paper type

Let the reader's central question drive section architecture rather than forcing one universal template:

| Paper type | Reader's central question |
|---|---|
| `research` | What was found, how solid is the evidence, and what does it mean? |
| `methods` | Does the method/protocol work, beat alternatives, and reproduce cleanly? |
| `hypothesis` | Does discriminating evidence establish or rule out the proposed mechanism? |
| `algorithmic` | Does the model/system perform reliably under fair comparison, and where does it fail? |
| `review` | What is established, where do studies disagree, and what remains open? |

## Problem-driven Introduction and main-text discipline

Keep **Introduction** problem-driven rather than method-front-loaded: move from domain context and physical, biological, or policy tension to prior-work limits and the exact research questions before introducing model operationalization. Defer screening mechanics, percentile cutoffs, conversion constants, neighborhood radii, design-code threshold comparisons, and scoring formulas to **Methods** (or a one-line functional definition at first use in **Results**).

Separate **evidence completeness** (preserved across main text, figures, Methods, source data, and SI) from **main-text completeness** (the shortest sufficient chain that establishes and bounds the central claim):

- **Allocate results by function:** keep `core_discovery`, `necessary_support`, and conclusion-changing `qualification`/`edge_case` findings in the main text; route routine `robustness`, `provenance_detail`, and non-conclusion-changing `alternative_inference` (such as cross-year historical layer reconciliations that bound scope without overturning the primary claim) to Methods or SI with a single-sentence main-text pointer. Never bury contradictory or conclusion-changing evidence in SI.
- **Anchor threshold claims on endogenous bounds:** when round-number scenario targets sit near a physical, capacity, or feasibility cliff, anchor the narrative and regime transitions on the **endogenous system boundary** (e.g., available capacity limit $Q_{\text{mod}}$ or $Q_{\text{all}}$) and present round targets as illustrative points below, near, or beyond that boundary so minor boundary refinements do not flip qualitative headlines.
- **Paragraph necessity test:** ask of each Results paragraph whether removing it would leave the central claim unestablished. If the claim still stands, relocate the paragraph to SI/response letter or cut duplicated prose.
- **Prevent revision accretion (and reorganize when structure is broken):** whenever adding explanation during revision, prefer replacement or compression over appending; when reader confusion stems from inverted section order or front-loaded mechanics, reorder and rewrite cleanly rather than stacking local patch sentences onto a broken flow. Choose one authoritative place (prose or caption/table) for full numeric lists rather than duplicating every value.

## Results versus Discussion and modality

- **Results** advances claims in an escalating sequence (`observation -> discriminating comparison/perturbation -> evidence-bound local interpretation -> next question`), using conclusion-bearing subheadings when evidence supports them.
- **Discussion** synthesizes across Results in a reverse-funnel arc (`anchor finding -> cross-Results synthesis -> positioning in prior work -> bounded interpretation -> claim boundaries -> uncertainty-resolving next tests`) instead of replaying Results numbers. State how prior work relates to the finding (`confirms`, `extends`, `qualifies`, `reconciles`, or `connects`). Frame each limitation as a **claim boundary** (`affected claim -> untested condition -> consequence -> what remains supported -> resolving test`), and tie future work to one or two discriminating uncertainties.
- **Calibrate modality to evidence strength:**

| Evidence status | Calibrated verbs / modals |
|---|---|
| Directly established within tested design | `shows`, `establishes`, `demonstrates` |
| Supported, with credible alternatives or indirect mechanism | `supports`, `indicates`, `suggests`, `is consistent with` |
| Plausible extrapolation beyond direct test | `may`, `might`, `raises the possibility` |
| Logical or physical exclusion (use rarely) | `must`, `cannot` |

Use one calibrated verb or modal per claim — skip both overclaiming and stacked/reflexive hedges (`may perhaps suggest`).

## Terminology ledger, stage-distinct naming, and citations

For multi-section drafting or polishing, establish a brief **terminology ledger** on first contact (canonical method/model names, cohorts, variables, units, statistical symbols, and first-use abbreviations):
- **Translate pipeline jargon into plain domain language:** replace coined internal code/pipeline compounds (e.g., `capacity envelope`, `cumulative screening`, `allocation-invariance boundary`, `substitution space`) with self-explanatory domain terms readers grasp on first sight.
- **One name per concept, distinct names per stage:** keep one term per identical quantity throughout, and assign distinct names to distinct pipeline stages or quantities (e.g., *mapped potential* before exclusions vs. *available capacity limit* after screening vs. *selected/allocated capacity* at a target; *candidate parcel area* vs. *direct array footprint*) rather than stretching one umbrella noun across stages.
- Distinguish `confidence interval` (parameter) from `prediction interval` (future observation) and keep precision and units consistent across text and tables.

Select the fewest adequate, inspected sources per claim, keeping background context distinct from direct evidential support.

## On-demand specialist guides

- Abstract architecture and compression: `references/abstract-workflow.md`
- Editorial sentence audit: `references/sentence-level-writing-audit.md`
- Mature journal expression, Chinese-to-English drafting, and anti-slop cleanup: `references/high-journal-expression.md`
- Citation support and parameter provenance: `references/reference-adequacy-audit.md`
