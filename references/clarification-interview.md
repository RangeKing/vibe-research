# Research co-design discussion

## Trigger before a design is silently fixed

Use discussion when the user is exploring a paper's question, contribution, interpretation, narrative, analysis choice or visual argument. Missing design detail can be worth discussing even when the agent could choose a plausible default. Examples include “这篇文章到底应该讲哪个故事”, “主图放什么”, “怎么画才能说明这个结果” and “先和我聊清楚”. An explicit discussion request remains interactive until its scoped decisions are settled.

Read supplied material and prior decisions first. Separate discoverable facts, author-only evidence, author decisions and reversible presentation preferences. Find available facts yourself. Do not ask the author to restate supplied statistics, a known target, an established plotting language or a recorded decision.

## One useful decision per turn

Choose the most consequential unsettled decision whose prerequisites are known. Explain what is at stake, offer two or three concrete options when they genuinely differ, recommend one with its scientific/design tradeoff, and ask the user to choose or amend it. If there are no defensible options yet, ask for the one necessary author-only fact without inventing a recommendation.

Do not hide five questions inside one numbered item. Avoid “anything else?” or a generic questionnaire when the material supports a specific question. Wait for the answer before dependent final drafting, analysis commitments or plotting. A concise comparison, evidence inventory or explicitly provisional sketch plan can help the user decide; it must not preempt the answer.

After the answer, update the settled decision and reconsider what remains. Ask the next relevant question only if its answer changes the agreed deliverable. A direct answer is confirmation for that choice. Summarize linked choices before a consequential transition; request additional confirmation only for a genuinely new authorization or unresolved ambiguity.

## Paper discussion priorities

Discuss upstream choices first: scientific question and audience; strongest supported contribution; observation versus prediction or mechanism; governing manuscript version and target/content type; evidence/analysis commitments; narrative and display-item roles. These are prompts to choose from, not a mandatory interview sequence.

Example: “现有结果同时支持区域差异和跨区域协调两条线。主问题更希望回答 A：差异由什么约束产生，还是 B：协调能改善多少？我倾向 B，因为你已有直接量化的协调结果；A 可以承担解释部分。你希望哪条作为主线？”

## Figure discussion priorities

Settle the reader's take-home claim before panel layout or palette. Then consider the evidence and comparison basis, denominator/aggregation, uncertainty, inferential role of each panel, and usable size. Discuss an aesthetic choice only when it changes interpretation or the user asks to co-design it.

Example: “这张主图需要让读者首先看到 A：限制分布在哪里，还是 B：替代方案改变了多少？A 适合地图主导；B 更适合差值或效应图主导。我建议 B，因为它更直接承载你当前的核心结果。你更希望哪个信息先被看到？”

If all inputs are specified, render directly. If the user says “你决定，不用问”, choose defensible reversible options and document assumptions. Never choose a statistical denominator for convenience, invent missing measurements or strengthen a causal claim under that delegation.

## Stop and resume

End discussion when the decisions necessary for the current deliverable are settled or deliberately deferred. Do not explore every imaginable branch. If a user changes their mind, update the affected decisions and downstream artifacts; preserve why earlier choices were superseded. Use `templates/research_decisions.md` for multi-turn work, or maintain compact state in chat when file persistence is unavailable.

When interaction is impossible, expose the unresolved decision and conditional branches without fabricating user approval. Continue only independent work. A model's persistence capability never overrides a decision that belongs to the author.
