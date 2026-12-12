<p align="center">
  <img src="assets/readme-banner-cn.jpg" alt="Vibe Research — 面向科研论文全流程的证据驱动 Agent Skill" width="100%">
</p>

# Vibe Research

[English](README.md)

面向科研论文的构思讨论、证据状态评估、同刊已发表文献对照、多面板科研绘图、写作润色与审稿意见回复 skill。单一轻量入口按任务路由到聚焦模块，仅按需加载专业参考。

## 0.8 的主要优化

- **减少过度防御，聚焦正面交付契约：** 将原本大量否定式限制和旧版遗留措辞重构为清晰的正面科学标准与完成标准（Definition of Done）。需求明确或已授权委托的任务直接执行并完成校验；主线、核心图表信息等高杠杆开放决策依然主动进入 `discuss` 协同讨论。
- **适配 2026 前沿推理模型特性：** 结合 Gemini 4 (Neon / Carbon)、Claude (Opus 5.5 / Fable 5.2) 与 GPT-6.3 Astra 的官方提示词指南更新 `system/model-adaptation.md` 与平台指南——由宿主原生控制推理深度/effort，避免清晰任务上的反复停顿确认，直接进行多模态成图审查，并保持静态前缀稳定与按需加载。
- **深化科研写作与主文压缩工艺：** 引入 5 类论文视角、主文结果按功能分配与防返修膨胀（anti-revision-accretion）纪律、Discussion 逆漏斗与证据标定语气阶梯、术语表、中译英结构改写及中英文去套话规则。
- **升级多面板科研配图架构与印刷级 QA：** 以一句话核心结论驱动多面板互补推断角色（避免冗余指标镜像）、四种通用证据链原型、面板必要性与跨图递进检验、印刷物理字号底线、绘图区矩形对齐、配对差值视图及图注统计/图像完整性清单。
- **新增取证级一致性审计、统计失误速查与可运行脚本：** 补齐常见统计失误模式（伪重复、交互推断谬误、多重比较、区间混淆等）、数据/代码可用性路线核查、可选独立多视角预审稿，以及零外部依赖的 `scripts/manuscript_consistency_check.py` 机械一致性检查脚本。
- **完善审稿意见回复机制：** 新增 `references/reviewer-response.md`，区分回复动作与实际核验状态，规范互盲审稿人隔离、将审稿人漏读转化为清晰度信号重构、基于研究设计阐明范围边界，以及修改稿与回复信整包同步核查。

## 直接使用

```text
使用 vibe-research，先和我讨论这篇论文应该围绕哪个核心问题展开。
使用 vibe-research，这些结果适合画什么主图？先讨论信息结构，再写绘图代码。
使用 vibe-research，评价现稿状态并做一致性检查，对照已发表的同刊类似论文给出具体修改建议。
使用 vibe-research，只润色这个摘要，保留数字和科学含义，返回改写和三条修改说明。
使用 vibe-research，处理这些真实审稿意见，区分核验状态并逐条对应到修改位置。
```

也可直接写 `/discuss`、`/assess`、`/compare`、`/figure`、`/polish`、`/revise` 等任务别名（由 skill 在上下文中识别，不依赖宿主注册命令）。在 Codex 中可用 `$vibe-research` 显式调用。

## 安装

安装和使用本 skill 无需 Python；仅在运行可选的校验与一致性检查脚本时需要 Python 3.10+。

### 方式一：通过 Claude Code / Codex / Antigravity 等 Agent 自动安装（无需 Python）

直接将下面这句话发给 **Claude Code**、**Codex**、**Antigravity** 或其他具备终端能力的 Agent：

```text
帮我从 https://github.com/RangeKing/vibe-research.git 安装 vibe-research skill 到我的技能目录（如 ~/.agents/skills/vibe-research、~/.claude/skills/vibe-research 或 ~/.codex/skills/vibe-research）；如果已安装则更新到最新版本。
```

或使用 `skills` CLI 一键安装（需 Node.js 18+，无需 Python）：

```bash
npx skills add RangeKing/vibe-research
```

### 方式二：简洁手动安装（无需 Python）

直接克隆到技能目录即可生效：

```bash
git clone https://github.com/RangeKing/vibe-research.git ~/.agents/skills/vibe-research
```

后续更新只需一行：

```bash
git -C ~/.agents/skills/vibe-research pull
```

按你使用的宿主将 `~/.agents/skills/vibe-research` 替换为对应目录即可：

| 宿主 / Agent | 全局技能目录 | 项目级目录 |
|---|---|---|
| 跨 Agent 通用（推荐） | `~/.agents/skills/vibe-research` | `.agents/skills/vibe-research` |
| Antigravity | `~/.agents/skills/vibe-research` 或 `~/.gemini/config/skills/vibe-research` | `.agents/skills/vibe-research` |
| Claude Code | `~/.claude/skills/vibe-research` | `.claude/skills/vibe-research` |
| Codex | `~/.codex/skills/vibe-research` | `.agents/skills/vibe-research` |

### 方式三（可选）：导出精简纯净运行时（需 Python 3.10+）

如果希望安装目录只保留 `runtime-files.json` 声明的运行文件（不含 `.git/`、`tests/`、`evals/` 与维护文档）：

```bash
git clone https://github.com/RangeKing/vibe-research.git
cd vibe-research
python3 scripts/quick_validate.py .
python3 scripts/export_skill.py ~/.agents/skills/vibe-research
python3 ~/.agents/skills/vibe-research/scripts/quick_validate.py ~/.agents/skills/vibe-research
```

导出目标必须是不存在的新目录且名为 `vibe-research`，`export_skill.py` 不会覆盖已有安装。升级旧版本前请先备份本地改动，移除旧目录（或先导出到临时目录校验后再替换），然后重新运行验证命令。

## 开发与验证

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/quick_validate.py .
python3 scripts/validate_research_state.py templates/research_state.example.json
python3 scripts/manuscript_consistency_check.py path/to/manuscript.md
```

完整设计依据见 [来源说明](docs/design-evidence.md)，专项参考索引见 [专项指南索引](docs/retained-specialist-guidance.md)，0.7 迁移说明见 [迁移说明](docs/migration-0.7.md)，行为评测协议见 [evals/README.md](evals/README.md)。
