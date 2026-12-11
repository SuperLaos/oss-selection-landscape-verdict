# 开源选型全景裁决（oss-selection-landscape-verdict）

面向 GitHub 开源项目的全景尽调与选型裁决技能（Skill）。它把「某个开源项目能不能用、在候选里排第几」变成一份可复现、可追溯的 Markdown 尽调报告。

![License: MIT](https://img.shields.io/badge/License-MIT-8CC63F?style=flat-square&labelColor=555F6D) ![Version 1.3.1](https://img.shields.io/badge/Version-1.3.1-9B59B6?style=flat-square&labelColor=555F6D) ![Modes A | B | C](https://img.shields.io/badge/Modes-A%20%7C%20B%20%7C%20C-E74C3C?style=flat-square&labelColor=555F6D) ![Platform WorkBuddy](https://img.shields.io/badge/Platform-WorkBuddy-3498DB?style=flat-square&labelColor=555F6D) ![Platform Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-BDC3C7?style=flat-square&labelColor=555F6D) ![Platform Codex · Copilot · Cursor](https://img.shields.io/badge/Platform-Codex%20%C2%B7%20Copilot%20%C2%B7%20Cursor-4B0082?style=flat-square&labelColor=555F6D)

**语言**：[中文](README.md) · [English](README_en.md) · [Français](README_fr.md) · [Русский](README_ru.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

---

## 它能解决什么

- **选哪个**：在多个候选开源项目之间，基于同一使用场景做横向对比，给出 ADOPT / BORROW / BUILD 裁决。
- **能不能用**：核查许可证、知识产权、安全、活跃度、生产验证，识别硬否决与风险标记。
- **值不值得深挖**：十分钟快速摸底，输出一句话定位与健康快照，判断是否进入深度尽调。
- **报告可追溯**：每个结论标注来源文件路径、API 字段、release/tag、issue/PR 编号；没看到就写「未观察到」。

## 三种模式

| 模式 | 名称 | 用途 | 典型问题 |
|---|---|---|---|
| A | 选型尽调 | 竞品测绘 → 目标核查 → 横向对比 → 选型结论 | 「能不能用」「选哪个」「和谁比」 |
| B | 深度技术审计 | 架构、代码质量、测试、依赖与供应链、风险分级 | 「逐文件审一遍」「安全审计」 |
| C | 快速摸底 | README、首页、LICENSE、近期 release/issue 标题、顶层目录 | 「简单看看」「十分钟摸个底」 |

未说明意图且信息不足时，先跑 C，再询问是否升级到 A 或 B。

## 核心纪律

1. 事实 / 推断 / 未观察到三分，禁止用「应该」「通常」填充空白。
2. 确定性标注：高＝直接可验证，中＝多个间接证据一致，低＝单一弱信号或推断。
3. 对比锚定同一使用场景、同一抽象层级；库对比框架、SDK 对比 SaaS 前先分类。
4. 竞品必须回 GitHub 验证 `owner/repo` 真实存在，禁止凭记忆列项目名、星数、日期。
5. 键盘指标优先于鼠标指标：生产依赖数、安装量、集成数、PR 合并时长比 Star 更能说明价值。
6. 同一事实不重复计分，互为倒数的指标只保留一个。
7. 单一聚合分不得作为裁决依据；工具分数须拆到单项检查。
8. 硬否决（许可证冲突、知识产权权属不清、伪造数据、核心诉讼）直接改写裁决；风险标记（单人贡献、无外部记录等）单独记录。

## 工具生态（2026-12-10 观测）

| 维度 | 工具 / 数据源 |
|---|---|
| 基础指标与活跃度 | OpenSSF Scorecard、GitHub REST；本仓库 `scripts/collect_repo_facts.py` |
| 社区与治理 | CHAOSS 指标（chaoss/metrics、chaoss/grimoirelab） |
| 许可证合规 | licensee、FOSSology、ORT |
| 依赖与供应链 | OWASP dep-scan、OpenSCA-cli |
| 竞品发现 | GitHub topics/搜索、Awesome 清单、README Alternatives 章节 |
| 方法借鉴 | oss-investment-scorecard、9Lens、repo-analyzer、repo-analyst、github-repo-intro |

截图清单中 `repo-tech-due-diligence-prompt` 与 DeFi 信任评分版 `repo-analyzer` 未检索到可验证同名仓库，只吸收方法要点，不作为已验证工具引用。

## 快速开始

### 在 WorkBuddy 中调用

把本技能目录放入 WorkBuddy 的 skills 目录后，直接说：

```
用开源选型全景裁决调研 owner/repo，场景是生产后端依赖，输出 Markdown 报告
```

### 在 Claude Code（Anthropic）中调用

Claude Code 原生支持 `SKILL.md` 格式的自定义技能。把整个技能目录复制到个人技能目录（所有项目可用）：

```bash
cp -r oss-selection-landscape-verdict ~/.claude/skills/
```

也可放到当前项目的 `.claude/skills/`，仅该项目可用、可随仓库共享。

装好后两种触发方式：

```bash
# 方式一：斜杠命令直接调用
/oss-selection-landscape-verdict 调研 owner/repo，场景是生产后端依赖

# 方式二：自然语言提问，由 frontmatter 的 description 匹配后自动加载
用开源选型全景裁决调研 owner/repo，输出 Markdown 报告
```

Claude Code 读取 frontmatter 的 `name` 决定命令名、`description` 决定何时自动加载；技能正文在 `SKILL.md`，`references/` 与 `scripts/` 按需读取，不预先占用上下文。

### 在其他 Agent（OpenAI Codex、GitHub Copilot、Cursor、Gemini CLI）中调用

这些工具不按 Skill 目录按需加载，而是读取项目根的 `AGENTS.md`（由 Linux 基金会 Agentic AI Foundation 托管的开放指令标准，Codex、Copilot、Cursor、Gemini CLI 等均支持）。用法：

1. 在项目根建 `AGENTS.md`，把本技能 `SKILL.md` 的正文（至少含证据纪律与 A/B/C 三模式流程）纳入。
2. 用自然语言下达任务：「按 AGENTS.md 的开源选型全景裁决流程调研 owner/repo，输出 Markdown 报告」。

两点限制：`AGENTS.md` 在会话开始时整份注入上下文，没有 Skill 的按需分文件加载能力，`references/` 与 `scripts/` 需在提示中显式指定才会读取；Gemini CLI 默认读 `GEMINI.md`，需配置 `context.fileName` 指向 `AGENTS.md` 或直接把内容写进 `GEMINI.md`。Claude Code 不直接读 `AGENTS.md`，可在 `CLAUDE.md` 里写 `@AGENTS.md` 引用。

### 事实采集脚本

```bash
python scripts/collect_repo_facts.py owner/repo [owner/repo2 ...] --out facts.json
```

脚本只输出带来源 URL 的事实，未取到的字段为 `null` 并附限制说明；结果不得直接当结论，须回读关键字段确认。设置 `GITHUB_TOKEN` 可提高接口限流阈值。

## 目录结构

```
.
├── SKILL.md                          # 主指令（运行时权威）
├── 提示词.md                          # 原始来源，历史留档
├── references/
│   ├── evidence-rules.md             # 证据规则、否决/风险标记、观察数据分级
│   ├── github-research-toolkit.md    # 已验证工具清单与命令入口
│   ├── mode-a-checklist.md           # 模式 A 核查清单
│   ├── mode-b-checklist.md           # 模式 B 审计清单
│   ├── mode-c-checklist.md           # 模式 C 摸底清单
│   ├── report-template.md            # Markdown 报告模板
│   └── upgrade-log.md                # 历史迭代记录
└── scripts/
    └── collect_repo_facts.py         # GitHub REST 事实采集
```

## 报告产出

Markdown，编号标题，指标与对比用表格（维度 / 证据 / 判断 / 确定性）。每个模式末尾给 3–5 行「如果只记住一件事」浓缩结论；全文末尾保留「核查局限说明」。模式 A 附六维 0–5 分评分表：每分须有证据锚点，「未观察到」不给分；支持场景权重与 ±20% 敏感性检验，加权总分仅作参考线、不作裁决依据。

## 维护约定

修改技能前先整包 zip 备份并校验哈希，改完在 `references/upgrade-log.md` 追加版本号、日期、具体改动、备份路径。禁止直接覆盖 `提示词.md`。
