# Claim-specific reference and parameter audit

Load for a requested citation or provenance review, new factual/numerical claims, or a whole-package submission audit. Scope checks to the active passage or manuscript without imposing arbitrary bibliography quotas.

## Claim-bucket coverage

Check coverage across the buckets relevant to the text: scientific problem and significance; nearest competing and methodological precedents; population/region/system context; data and measurement sources; methods and validation; alternative explanations and limitations; and quantitative parameter provenance. Watch for broad review citations that provide background while leaving a specific causal, methodological, or population claim unbacked — and check for important contradictory or qualifying literature, not only confirming work.

For each checked claim, record its location, the cited source and inspected location, alignment of scope and evidential strength, and any repair needed. Choose the minimum adequate, directly relevant source set rather than stacking citations for optics.

## Source support labels

- `direct`: inspected evidence supports the claim at its stated scope.
- `partial`: supports only part of the claim, population, method, or interpretation.
- `background`: useful context without direct support for the specific assertion.
- `limiting_or_contradictory`: narrows or challenges the claim.
- `unverified`: access or inspection was insufficient to judge support.

Match the label to what was actually inspected: an abstract supports narrow abstract-level facts, whereas Method or numerical verification requires inspecting the full text or data. Record access limits and source versions accurately.

## Parameter provenance and high-frequency citation traps

For each material coefficient, threshold, conversion factor, weight, prior, scenario bound, or sensitivity range, verify: value, unit, exact denominator, analytical role, literature source or derivation, scope match, uncertainty, and sensitivity rationale. Separate statutory/design-standard mandates, literature-backed values, author measurements, mathematical derivations, and openly declared scenario assumptions.

Audit four recurring mismatch traps when inspecting cited sources and datasets:
- **Entity, habitat, or constraint transfer mismatch:** verify the cited study examines the exact physical/ecological entity and constraint regime claimed (e.g., open intertidal shellfish beds vs. enclosed aquaculture ponds; vegetated saltmarsh vs. bare tidal flat; floating solar coverage scenarios paired with per-reservoir area caps vs. uncapped percentages).
- **Physical-constant denominator mismatch:** check that prose states the exact denominator used in code and source tables (e.g., chloride mass fraction of *dry sea-salt solute* `0.5503396` vs. bulk *seawater* `~0.01935`; power density per *direct array area* vs. *candidate parcel area*; AC vs. DC capacity basis).
- **Upstream dataset errata & dual paper/data citations:** check official dataset documentation and known-issue logs (e.g., documented reanalysis window anomalies) before attributing data replacements to local download corruption; pair methodological archive papers with versioned dataset DOIs and full consortium attribution required by data licenses (e.g., IBTrACS paper + NOAA v04r01 dataset record; KBA Partnership attribution).
- **Stale verification ledgers:** after adding, deleting, or reordering references, rebuild citation-verification tables directly against the current manuscript numbering and DOIs rather than carrying forward shifted indices from earlier drafts.

When a manuscript-facing parameter lacks provenance, ask the author for its source rather than guessing a plausible value; clearly labeled placeholders are fine during planning and kept out of final scientific claims.

## Deliver and verify

Return a compact coverage map with prioritized additions, removals, or wording calibrations. After authorized edits, verify citation numbering, bibliographic metadata, and text/figure/SI cross-references. Report access gaps separately from demonstrated unsupported claims, and link substantial findings to `manuscript_state.md`.
