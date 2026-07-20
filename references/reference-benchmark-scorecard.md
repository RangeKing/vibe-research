# Reference-Benchmark Scorecard Overlay

Use this reference together with `references/target-journal-scorecard.md` whenever a named-journal score, publication-gap diagnosis, journal-specific rewrite, or figure/style assessment needs standards finer than official author instructions.

## Navigation

- Purpose and precedence
- Required artifact
- Benchmark source modes
- Automatic benchmark selection
- Standards extraction
- Scoring integration
- Confidence and fallback rules
- Anti-imitation and provenance rules
- Output contract

## Purpose and precedence

Official journal instructions define hard requirements but rarely describe the full editorial phenotype of a successful paper. A relevant published paper can supply observable, manuscript-level anchors for story architecture, writing style, figure form, visual grammar, captions, statistical disclosure, and supplementary organization.

Keep three evidence layers separate:

1. `official_requirement`: a current instruction from the target journal or publisher. This is binding and can activate a gate or cap.
2. `benchmark_observation`: a directly observed feature of a user-specified or selected published paper. This may refine an existing score axis but is not journal policy.
3. `inference`: an interpretation derived from the benchmark. Label it explicitly, keep its confidence below the underlying observation, and do not use it as a hard requirement.

When layers conflict, current official guidance outranks a published example. General scientific credibility, evidence, methods, and anti-inflation rules outrank stylistic resemblance. A benchmark paper can sharpen the rubric; it cannot prove acceptance probability or create a shortcut around a blocking cap.

## Required artifact

Create or refresh the canonical `target_reference_benchmark.md` before finalizing a named-journal scorecard. Use `templates/target_reference_benchmark.md`.

- Refresh the file in place while the target journal, content type, and manuscript identity remain stable.
- Record title, DOI or stable URL, journal, publication date, content type, access date, access level, selection mode, and exact evidence locations.
- Keep the candidate-selection log and criterion provenance in this artifact rather than expanding the scorecard into a browsing transcript.
- If the target journal or content type changes, rebuild the benchmark rather than inheriting the old article's standards.

## Benchmark source modes

### User-specified reference

Use the user's supplied paper or papers as the primary benchmark source. Do not silently replace them with an automatically selected paper.

- Verify whether each source matches the target journal and content type.
- If the user supplies multiple papers, extract shared patterns and paper-specific differences; do not cherry-pick whichever example makes the current manuscript score higher.
- If a supplied paper is from another journal or content type, keep it as a user-designated comparator, label the mismatch, and reduce the confidence of journal-native conclusions.
- Inspect the full text and rendered figures when available. Abstract-only access cannot support detailed claims about section rhythm, captions, figure program, typography, or palette.
- A thumbnail, search-result preview, graphical teaser, or low-resolution crop does not establish figure access. Classify that state as abstract or metadata only. Use an abstract-plus-figures label only when the relevant full panels and captions are inspectable at enough resolution to verify variables, trends, statistical expression, and narrative function. Never infer a full palette, caption rule, panel program, or Methods/SI structure from a thumbnail.

### Automatically selected reference

When the user does not specify a reference and a target journal is named, search for the most relevant paper published in that target journal. Do not ask the user to choose unless selection would materially change the task and no defensible primary benchmark can be identified.

Before searching, write a compact manuscript profile:

- scientific question and central claim
- content type
- study design and method family
- data source, scale, geography, population, or system
- main result product
- expected figure forms
- target audience

Use current web or browser search. Prefer the official journal article page for full text, figures, captions, article type, and publication metadata. Metadata services may help discover candidates but do not replace inspection of the article itself.

## Automatic benchmark selection

### Candidate filter

Prefer candidates that satisfy all of the following:

- published in the named target journal
- same content type as the manuscript being scored
- primary research when the manuscript is primary research
- close scientific question or claim function
- close method, evidence, and data-scale profile
- recent enough to reflect the current journal phenotype, normally within five years
- enough accessible text and figures to support the requested criteria

Do not use an editorial, review, perspective, news item, or methods paper as the main benchmark for an Article or Analysis unless the manuscript has the same content type. If no same-type candidate exists, label the fallback and lower confidence.

### Relevance ranking

Record two to five plausible candidates and rank them on a 100-point relevance score:

| Criterion | Weight | Question |
|---|---:|---|
| Scientific question and claim function | 30 | Does the paper answer a similar kind of question and make a comparable class of claim? |
| Method and evidence profile | 25 | Are the study design, analysis family, validation burden, and evidence chain comparable? |
| Data scale and study system | 15 | Are spatial, temporal, population, sample, or system scales meaningfully similar? |
| Content-type match | 15 | Is it the same journal article category and does it make the same editorial promise? |
| Result and figure program | 10 | Are the central result product and main display-item functions comparable? |
| Recency and inspectability | 5 | Is it recent and sufficiently accessible for evidence-backed extraction? |

Select the highest-scoring defensible candidate, not the most famous or visually attractive paper. A content-type mismatch normally disqualifies a candidate even when topical similarity is high. Report ties honestly and use the more inspectable candidate when the relevance difference is negligible.

## Standards extraction

Extract only observable features and cite their locations. Use counts, section names, figure numbers, caption features, paragraph functions, or other inspectable evidence rather than vague statements such as "Nature style".

### Scientific and narrative profile

- problem framing and audience bridge
- closest-prior-work contrast and contribution sentence
- title and abstract information sequence
- Results progression and section-function order
- Discussion balance among interpretation, mechanism, limitations, and implications
- claim strength, uncertainty placement, and boundary language

### Writing profile

- opening-sentence function and paragraph rhythm
- balance of direct active statements versus hedged interpretation
- typical sentence density and use of signposting
- quantitative-result placement and evidence-to-claim cadence
- terminology discipline, abbreviations, and non-AI expression

Do not copy phrases or imitate an author's distinctive wording. Convert observations into functional criteria such as "each Results subsection opens with the scientific question and closes with the bounded implication."

### Figure and visual profile

- number and narrative function of main figures
- panel count and panel progression
- map, schematic, distribution, relationship, uncertainty, and validation forms
- presence or absence of embedded global titles and caption-like footers
- hierarchy of panel labels, axes, units, legends, and data-linked annotations
- palette type, semantic role of color, cross-panel consistency, colorblind accessibility, and grayscale robustness
- uncertainty encoding, denominators, effect sizes, statistical marks, and source-data linkage
- caption structure and division of labor between artwork and legend

Treat color as a semantic system before treating it as a set of hex values. Reuse the benchmark's logic—categorical separation, sequential magnitude, diverging change, uncertainty emphasis—not its exact palette unless the user explicitly asks and the result remains accessible and scientifically appropriate.

### Methods, SI, and references profile

- where reproducibility details live
- equation, parameter, threshold, and sensitivity disclosure
- relation between main Methods and SI
- availability statements and source-data organization
- citation density by section and use of closest-prior-work references

## Scoring integration

Keep the existing 100-point score, axis maxima, calibrated bands, and blocking caps unchanged. The reference benchmark is a rubric overlay inside the existing axes, not an eleventh axis and not bonus points.

For every benchmark-derived criterion that affects a score, record:

- observed standard and exact source location
- evidence layer: `official_requirement`, `benchmark_observation`, or `inference`
- confidence: high, medium, or low
- affected existing score axis
- manuscript evidence and gap
- point effect inside that axis
- repair or justified divergence

Apply these safeguards:

- Official requirements may activate gates or caps. Benchmark observations only refine scoring inside a relevant axis.
- No more than half of any axis's available points may depend on benchmark-derived expectations; the rest must come from general scientific, evidentiary, methodological, and communication quality.
- Do not count the same mismatch against multiple axes unless it has distinct, documented consequences in each.
- Similarity to the benchmark cannot earn novelty, evidence-strength, validation, or methods credit by itself.
- A justified innovative departure is not a defect. Record it as `intentional_divergence` and judge whether it still serves the journal audience and scientific claim.
- Benchmark-specific criteria can change a score only when the relevant manuscript surface and benchmark surface were both inspected.
- Preserve score history comparability. When the benchmark changes, identify which axis criteria changed and do not describe the resulting score movement as manuscript improvement.

## Confidence and fallback rules

Set benchmark confidence independently from overall score confidence:

- `high`: same journal and content type; full text, figures, captions, and relevant sections inspected.
- `medium`: strong topical/content-type match but some surfaces are inaccessible, or a user-specified comparator comes from a closely related journal.
- `low`: abstract/metadata only, content-type mismatch, weak relevance, or figure/style surfaces unavailable.

When no defensible accessible article can be found:

- record `benchmark_status: unavailable`
- retain the official-guidance plus general-rubric score
- do not invent a comparator or infer visual/writing standards from snippets
- do not penalize the manuscript for benchmark-specific criteria that could not be observed
- state which searches were attempted and what would allow a higher-confidence benchmark later

If only abstract-level access exists, use it for title/abstract framing at most. Do not use it to score figure form, palette, full-manuscript writing style, Methods/SI organization, or caption practice.

## Anti-imitation and provenance rules

- Paraphrase functional standards; never reproduce substantial wording from the reference.
- Do not copy a distinctive figure composition or exact palette merely to resemble a published paper.
- Keep every extracted criterion traceable to a DOI/URL plus section, paragraph function, figure, panel, caption, table, or supplement location.
- Separate directly observed facts from interpretations.
- Treat one paper as a primary comparator, not proof of a journal-wide rule.
- Verify current official instructions separately even when the benchmark paper appears compliant.

## Output contract

Return or update:

1. `target_reference_benchmark.md`
2. benchmark mode and selection confidence
3. selected reference plus candidate-selection rationale
4. extracted scientific, writing, figure, palette, caption, Methods/SI, and reference standards
5. criterion-to-score-axis mapping with provenance and point effects
6. intentional divergences and low-confidence criteria
7. the benchmark-informed sections of `target_journal_scorecard.md`
