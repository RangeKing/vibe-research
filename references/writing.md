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

## Main-text discipline and anti-accretion

Separate **evidence completeness** (preserved across main text, figures, Methods, source data, and SI) from **main-text completeness** (the shortest sufficient chain that establishes and bounds the central claim):

- **Allocate results by function:** keep `core_discovery`, `necessary_support`, and conclusion-changing `qualification`/`edge_case` findings in the main text; route routine `robustness`, `provenance_detail`, and non-conclusion-changing `alternative_inference` to Methods or SI with concise pointers. Never bury contradictory or conclusion-changing evidence in SI.
- **Paragraph necessity test:** ask of each Results paragraph whether removing it would leave the central claim unestablished. If the claim still stands, relocate the paragraph to SI/response letter or cut duplicated prose.
- **Prevent revision accretion:** whenever adding new explanation (especially during revision), check which existing sentences already serve that role and prefer replacement or compression over appending. Choose one authoritative place (prose or caption/table) for full numeric lists rather than duplicating every value, and move multi-sentence reconciliations to SI unless the reconciliation is itself the discovery.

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

## Terminology ledger and citations

For multi-section drafting or polishing, establish a brief **terminology ledger** on first contact (canonical method/model names, cohorts, variables, units, statistical symbols, and first-use abbreviations) and keep one name per concept throughout. Distinguish `confidence interval` (parameter) from `prediction interval` (future observation) and keep precision and units consistent across text and tables.

Select the fewest adequate, inspected sources per claim, keeping background context distinct from direct evidential support.

## On-demand specialist guides

- Abstract architecture and compression: `references/abstract-workflow.md`
- Editorial sentence audit: `references/sentence-level-writing-audit.md`
- Mature journal expression, Chinese-to-English drafting, and anti-slop cleanup: `references/high-journal-expression.md`
- Citation support and parameter provenance: `references/reference-adequacy-audit.md`
