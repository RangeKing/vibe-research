# Scientific credibility and argument

Match scientific checks to the study's actual question and design. Preserve the strongest conclusion the evidence supports while testing its weakest crucial inferential link.

## Evidence to claim

For each central or disputed claim, identify its unit of claim, population/system/scenario, denominator, comparison, effect size, and uncertainty. Distinguish direct observations, model predictions, sensitivity analyses, extrapolations, and hypotheses, stating clearly what is established, suggested, untested, or outside scope.

Align validation class with claim strength: direct outcome validation, mechanism-direction support, component validation, observability checks, and diagnostic consistency license different statements. Arithmetic reproducibility or plausible signs alone cannot establish causality or real-world effectiveness; conversely, theoretical, resource, and synthesis papers are judged by standards fit to their design rather than an intervention-experiment template.

Trace parameters, units, thresholds, conversion factors, and scenario bounds to supplied data, cited sources, or transparent derivations, flagging missing provenance rather than guessing. Verify temporal and spatial alignment before joining historical observations with modern covariates.

## High-impact statistical failure modes

Inspect these high-leverage failure patterns whenever quantitative claims, tables, or figures are involved:

| Failure mode | Signal | Fix |
|---|---|---|
| **Pseudoreplication** | `n` counts cells, images, fields, runs, or repeated readings while treatment is assigned at animal, patient, site, culture, or batch level | Analyse at the independent experimental unit (or hierarchical/mixed-effects model); display subsample spread transparently |
| **Wrong interaction inference** | Two subgroups are claimed to differ because one is significant and the other is not | Test the interaction or directly compare effect sizes and intervals |
| **Uncorrected multiplicity** | Many outcomes, genes, time points, or pairwise contrasts tested with selective significant reporting | Define the test family, apply multiplicity control, or separate prespecified primary tests from exploratory analyses |
| **Dependence mismatch** | Paired, matched, longitudinal, blocked, or clustered data analysed with independent tests | Match test/model to the pairing, nesting, or repeated-measures structure |
| **Interval conflation** | `confidence interval` reported for per-observation spread or vice versa | Separate parameter uncertainty (CI) from future-observation range (prediction interval) |
| **Significance-only claims** | Headline rests on stars or `p < 0.05` without magnitude or uncertainty | Report effect size, interval, `n`, and exact `p` value; keep statistical significance distinct from practical importance |
| **Undisclosed exclusions** | Outliers or points disappear without prespecified rules | State timing, criteria, count removed, and sensitivity to inclusion |

## Contribution, limitations, and contradiction checks

Sharpen the paper's core logic: question -> missing understanding -> new evidence -> central result -> mechanism or interpretation -> claim boundaries -> implication, adapting structure naturally to the discipline.

Triage limitations by consequence: whether a limit overturns the central claim, narrows generalizability/included cases, widens uncertainty, or constrains causal wording. Keep supported findings prominent rather than letting quality-control notes crowd out the core scientific contribution.

Inspect rendered figures alongside text, captions, tables, Methods, and SI to reconcile numerical or directional discrepancies — investigate the source before assuming either text or plot is right. Link objections to located evidence and distinguish genuine scientific vulnerabilities from out-of-scope reviewer demands.
