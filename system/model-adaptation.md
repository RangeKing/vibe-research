# Model and host portability

The scientific contract, discussion decision rights and deliverable remain stable across models. Adapt only the amount of execution guidance and the available tools.

## Default

Use the contract-first instructions in the root and active role. Do not guess the model from its self-description, writing style or product name. Unknown models use this default. No model-specific profile in this release has a measured performance advantage.

If the user or trusted host explicitly selects `guided`, additionally read `profiles/guided.md`. The profile is an instruction overlay, not an Agent Skills standard field or automatic runtime detector. Without a host integration, a user can request it in plain text: “使用 guided 执行方式”. Do not read every profile to decide which one fits.

Model identity and host capability are separate. Use actual exposed tools to establish file, browsing, code-execution, visual-inspection, isolated-agent and persistence capability. Do not infer these from the model brand.

## Degrade honestly

| Missing capability | Behavior |
|---|---|
| Browsing/full-text access | Assess available manuscript evidence; mark peer comparison or current policy unverified |
| Visual inspection | Review data/code/captions only; leave rendered-figure conclusions unknown |
| Code execution | Provide reproducible commands or inspection findings; do not claim checks passed |
| Independent context | Perform labeled self-review; do not simulate independent endorsement |
| Persistent files | Keep compact state and decisions in chat; do not claim they were saved |
| User replies in a batch job | Emit `needs_author_decision` and conditional alternatives for affected work; continue independent work |

A fast or highly autonomous model still needs author discussion when design intent is unresolved. A more guided model still executes a fully specified local edit without redundant questions.

## Adding a measured adapter

Record exact model identifier/version, host, reasoning settings, failed cases, proposed change, held-out results, cost and last test date. Change one factor at a time. Start with the common contract; add only a demonstrated missing cue or example. Re-test on model upgrades and remove unnecessary patches. Never weaken evidence standards, inject artificial urgency, require hidden chain-of-thought, mandate a fixed number of reviews, or impose a universal planning/subagent policy.
