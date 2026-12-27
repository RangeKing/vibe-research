<p align="center">
  <img src="assets/readme-banner-cn.jpg" alt="Vibe Research — 面向科研论文全流程的证据驱动 Agent Skill" width="100%">
</p>

# Vibe Research

[English](README.md)

面向科研论文的构思讨论、证据状态评估、同刊已发表文献对照、多面板科研绘图、写作润色与审稿意见回复 skill。单一轻量入口按任务路由到聚焦模块，仅按需加载专业参考。

## 0.9 的主要优化

- **SI 与 Methods 单向递进叙事及去审计日志化：** 将 `references/supplementary-information-audit.md` 直接接入起草、润色与评估流程；强制“先定义后使用”的单向依赖顺序（先交代面积—容量等量纲换算与实测对照表，再报告派生量纲下的筛选损失；先讲加权百分位原理与公式，再列门槛总表）、公式“三段式”全符号就地定义、科学变量名优先于底层数据字段名，并将文件 SHA-256 校验和、求解器残差断言、零基数组索引、嵌图字节比对等程序验收日志剥离至代码仓 `README.md`。
- **问题驱动的 Introduction、分阶段精确命名与内生阈值锚定：** 更新 `references/writing.md` 与 `references/high-journal-expression.md`，禁止在引言中前置筛选分位数、邻域半径、换算常数与评分公式；将内部流水线生造复合词（如 `capacity envelope`、`cumulative screening`）拆解为区分不同阶段（映射潜力、筛后可用上限、目标入选容量）的自然学术语言；当人为整点目标紧贴容量或可行性边界时，以系统内生边界（如 $Q_{\text{mod}}, Q_{\text{all}}$）作为核心叙事锚点。
- **部分批注全篇外推与结构重构升级：** 更新 `references/reviewer-response.md` 与 `roles/revise.md`，针对合作者/导师/审稿人“只批前几页、声明全文同类问题不再逐一标出”的常见场景，先提炼系统性病灶类别并横扫全部未批注章节；当病灶属于体裁错位或叙事倒置时，主动从“局部逐条打补丁”升级为章节与 SI 结构重排。
- **计算与空间建模取证、Source Data 规范分离与高发引文陷阱：** 补齐代码—公式与执行顺序一致性核查（投影与测地线距离度量、离岸余块最近邻归属、等距破平局容差、区域上限对偶乘子）、离散格网浮点漂移的上游共享输入溯源、单一运行版本锁定与重算后全称量词（`all`、`100%`、`feasible`）复核、法定红线与情景假设分离、期刊图表 Excel `Source Data` 与 Zenodo 代码台账分离（废除正文中的 `Source Data Table D*` 伪表格代号），以及引文对象错配、物理常数分母错位和上游数据集官方勘误归因核查。
- **原生支持 `.docx` 与投稿卫生扫描的一致性脚本：** `scripts/manuscript_consistency_check.py` 现无需外部依赖即可直接解析 `.docx` 接受显示态文本（自动忽略修订删除内容），并在术语、精度、单位漂移之外自动检出 `PSEUDO_SOURCE_DATA`、`REPO_ARTIFACT_LEAK` 与 `AUDIT_LOG_SMELL`。
- **延续 0.8 核心底座：** 正面完成标准契约、2026 前沿推理模型适配（Gemini 4 Neon/Carbon、Claude Opus 5.5 / Fable 5.2、GPT-6.3 Astra）、多面板互补推断配图与印刷级 QA、统计失误核查及互盲审稿人隔离机制。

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
python3 scripts/manuscript_consistency_check.py path/to/manuscript.docx path/to/supplement.docx
```

完整设计依据见 [来源说明](docs/design-evidence.md)，专项参考索引见 [专项指南索引](docs/retained-specialist-guidance.md)，0.7 迁移说明见 [迁移说明](docs/migration-0.7.md)，行为评测协议见 [evals/README.md](evals/README.md)。
