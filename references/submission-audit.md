# Scoped submission-package audit

Use for whole-package preparation or readiness review, not merely because a journal is named in a local editing request. Confirm the current manuscript, target journal, content type and actual delivery scope. Query current official requirements when available; disclose unverifiable policy. A published comparison paper is not binding journal policy.

## Scientific package

Inspect central claims against the manuscript, figures, captions, source data and Methods. Check population/denominator, transformations, units, parameter provenance, uncertainty and consistency of headline values. Distinguish scientific validity from clean packaging. Apply validation appropriate to the study design; do not impose one experiment class on all research.

## Reproducibility and supplementary material

Check data sources and versions, preprocessing, equations, variable definitions, thresholds, model/ranking logic, sensitivity analyses and validation procedures where relevant. Resolve every main-text pointer to an actual supplementary note, table, figure, equation or dataset with matching terminology and numbering. Never replace a detailed SI with an unexplained narrative summary during rewriting. For SI/Methods work, load `references/supplementary-information-audit.md` for the detailed crosswalk.

Use formal equations appropriate to the requested format. When creating DOCX and equations are required, verify usable equation objects; `scripts/docx_equation_smoke_check.py` is an optional structural check, not proof of mathematical correctness. Preserve legitimate software names, code/data identifiers and provenance needed for reproducibility; remove accidental local paths and draft-management residue from submission-facing prose.

## Figures, structure and references

Inspect final figure renders for scientific meaning and production quality using figure guidance. Check display budgets, section/headings, captions, equation/table conventions, article-type identity, word/reference rules and stage-specific production requirements against the actual journal instructions. Do not transplant one Nature-family journal's rules into another.

For citation and parameter-provenance review, load `references/reference-adequacy-audit.md`. Audit support by claim type and important missing or contradictory work. Verify numbering, metadata and cross-references without adding citation stacks as decoration. Respect access limitations.

## Deliver

Report inspected surfaces, concrete defects and unknowns separately. Use critical/major/minor findings only for observed applicable problems, with an action and acceptance check. Explain which changes are scientific, communication, production or author decisions. A readiness statement must name its scope and unresolved limitations; never derive it from a total score, file count or test count.
