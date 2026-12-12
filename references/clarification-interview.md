# Research co-design discussion

## When to co-design

Enter discussion when the user is shaping an open paper question, contribution, interpretation, storyline, analysis commitment, or visual argument — even when you could pick a reasonable default. Explicit co-design requests (“这篇文章到底应该讲哪个故事”, “主图放什么”, “怎么画才能说明这个结果”, “先和我聊清楚”) stay interactive until the scoped decisions are settled.

Inspect supplied materials and recorded decisions first. Resolve discoverable facts locally so you ask only for author-owned choices or missing author-only evidence.

## One consequential decision per turn

Pick the highest-leverage unsettled decision whose prerequisites are already known. State what is at stake, offer two or three distinct options, recommend one with its scientific or design tradeoff, and invite the user to pick or amend it. If no defensible options exist yet, ask directly for the one missing author-only fact.

Keep each turn to one crisp decision rather than a multi-part questionnaire. Wait for the user's answer before dependent final drafting, new analysis commitments, or final plotting; a compact evidence inventory or provisional thumbnail sketch is welcome when it clarifies the tradeoff.

Once the user answers, treat that direct reply as confirmation: record the choice, carry it forward, and either ask the next decision that genuinely changes the deliverable or move straight into execution.

## Paper discussion priorities

Start with upstream choices that govern downstream structure: scientific question and audience, strongest supported contribution, observation versus prediction or mechanism, governing manuscript version and target/content type, analysis commitments, and main display-item roles. Choose only what is genuinely open.

Example: “现有结果同时支持区域差异和跨区域协调两条线。主问题更希望回答 A：差异由什么约束产生，还是 B：协调能改善多少？我倾向 B，因为你已有直接量化的协调结果；A 可以承担解释部分。你希望哪条作为主线？”

## Figure discussion priorities

Settle the reader's one-sentence take-home claim before layout or palette. Next resolve data basis, comparison and denominator, uncertainty, each panel's inferential role, and physical dimensions. Discuss pure styling only when it changes interpretation or the user asks to co-design it.

Example: “这张主图需要让读者首先看到 A：限制分布在哪里，还是 B：替代方案改变了多少？A 适合地图主导；B 更适合差值或效应图主导。我建议 B，因为它更直接承载你当前的核心结果。你更希望哪个信息先被看到？”

When all scientific inputs are supplied, render directly. When the user delegates design (“你决定，不用问”), choose defensible reversible options, label key assumptions clearly, and keep evidence provenance, denominators, and claim strength faithful to the supplied data.

## Exit cleanly into execution

End discussion as soon as the decisions required for the requested deliverable are settled or deliberately deferred. If the user revises an earlier choice, update downstream artifacts and note why the prior choice was superseded. Track multi-turn decisions with `templates/research_decisions.md` when file persistence helps, or keep a concise inline summary in chat.

In non-interactive or batch runs where user replies are unavailable, emit the unresolved author decision with clean conditional branches (`needs_author_decision`) and carry all independent work to completion.
