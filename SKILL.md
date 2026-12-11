---
name: oss-selection-landscape-verdict
version: 1.3.1
display_name: 开源选型全景裁决
display_name_en: OSS Selection Landscape Verdict
description: 面向 GitHub 开源项目的全景尽调与选型裁决。当用户要求调研、评估、选型、对比某个开源项目，判断某个开源库能否用于生产、做竞品测绘、快速摸底仓库，或要求输出 Markdown 调研报告时，必须使用本技能。基于仓库可观察证据执行模式 A 选型尽调、模式 B 深度技术审计、模式 C 快速摸底，输出带证据路径、确定性标注、可比性声明与核查局限说明的 Markdown 报告，并给出 ADOPT / BORROW / BUILD 裁决。禁止凭记忆编造项目名、指标或对比结论。
description_zh: 面向 GitHub 开源项目的全景尽调与选型裁决。当用户要求调研、评估、选型、对比某个开源项目，判断某个开源库能否用于生产、做竞品测绘、快速摸底仓库，或要求输出 Markdown 调研报告时，必须使用本技能。基于仓库可观察证据执行模式 A 选型尽调、模式 B 深度技术审计、模式 C 快速摸底，输出带证据路径、确定性标注、可比性声明与核查局限说明的 Markdown 报告，并给出 ADOPT / BORROW / BUILD 裁决。禁止凭记忆编造项目名、指标或对比结论。
description_en: Full-lifecycle due diligence and selection verdict for GitHub open-source projects. Use when the user asks to research, evaluate, select, compare an open-source project, judge production readiness, map competitors, or request a Markdown research report. The skill runs Mode A selection diligence, Mode B deep technical audit, and Mode C quick scan on observable repository evidence, and delivers a Markdown report with evidence paths, certainty labels, comparability statements, and verification limitations, ending with an ADOPT / BORROW / BUILD verdict. Never fabricate project names, metrics, or comparison conclusions from memory.
tags: [github, open-source, due-diligence, oss-selection, code-audit, supply-chain, risk-assessment, competitive-analysis, repo-analysis, markdown-report, ai-skill]
tags_zh: [开源尽调, 选型裁决, 代码审计, 供应链安全, 风险评估, 竞品分析, 开源评分, 调研报告]
agent_created: true
---

# 开源选型全景裁决（oss-selection-landscape-verdict）

## 一、目的与适用边界

把「某个开源项目能不能用、在候选里排第几」变成一份可复现、可追溯的 Markdown 尽调报告。

- 唯一事实来源：GitHub 仓库文件、提交与发布记录、GitHub API、包管理器与依赖反查数据、工具扫描结果。
- 核心原则：事实与判断严格分离；没看到就写「未观察到」，不猜测、不凭记忆补项目名和指标。
- 裁决只针对用户给定的使用场景。脱离场景的「总分排名」一律不输出。
- 运行时以本文件为准。`提示词.md` 是原始来源，仅作历史留档，不作为运行时指令加载。

## 二、开工前：收齐输入并选模式

执行任何检索前，先确认以下五项；缺失项用占位符向用户一次性问清，不要边查边猜：

1. 仓库 URL 或 `owner/repo`（模式 A/B/C 均必填）。
2. 调研模式：A 选型尽调 / B 深度技术审计 / C 快速摸底，可多选。
3. 使用场景：生产依赖 / 内部工具 / 二次开发 / 竞品分析 / 教学研究等。
4. 最关心的 1–3 个问题。
5. 已有关注的候选竞品（若有，必须纳入对比，不得遗漏）。

模式选择规则（与 9Lens 的三级深度对齐：C＝Quick Scan，A＝Standard，B＝Deep Dive）：

| 用户意图 | 模式 |
|---|---|
| 「能不能用」「选哪个」「和谁比」「帮我做选型」 | A |
| 「逐文件审一遍」「代码质量/安全审计」「风险分级」 | B |
| 「简单看看」「十分钟摸个底」「值不值得深挖」 | C |
| 未说明且信息不足 | 先跑 C，再询问是否升级到 A 或 B |

补充镜头（按需，不替代六维核查）：采用成本、产生收益、适用人群、变现途径。用户关心「值不值得」「适合谁」时必须补上，且「适合谁」与「不适合谁」成对输出。

硬停止条件：若当前环境无法访问 GitHub 或仓库内容，立即说明限制并停止，不生成「看起来合理」的虚构报告。

## 三、证据纪律（所有模式强制）

完整规则见 `references/evidence-rules.md`，执行时先读取该文件。摘要如下：

1. 每个结论标注来源：文件路径、目录名、API 字段、release/tag 名、issue/PR 编号、topic 名、包名、工具名与扫描日期。无法追溯的标「推断」并降低确定性。
2. 严格区分三类信息：**事实**（直接观测）、**推断**（基于事实的分析，写明依据）、**未观察到**（证据缺失或访问受限）。禁止用「应该」「通常」填充空白。
3. 确定性标注：高＝直接可验证；中＝多个间接证据一致；低＝单一弱信号或推断。
4. 「未找到」不等于「不存在」。先找间接信号，给区间估计，并列入待核验清单；不要把缺数据写成弱结论。
5. 对比锚定场景：同一使用场景、同一抽象层级才对比。库对比框架、SDK 对比 SaaS、单一工具对比平台一律先分类再分别对比。
6. 禁止凭记忆列竞品。每个被点名的项目必须写明发现路径，并回 GitHub 验证 `owner/repo` 真实可访问；验证不了就不写进对比矩阵。
7. 键盘指标优先于鼠标指标：生产依赖数、安装量、集成数、PR 合并时长比 Star 更能说明价值；Star 必须结合项目年龄和同类项目解读。
8. 禁止对同一事实重复计分。互为倒数的指标（如 Star/Fork 与 Fork/Star）只保留一个。
9. 单一聚合分不得作为裁决依据。工具分数是启发式信号，必须拆到单项检查并说明假阳性/假阴性可能。
10. 观察数据分级：Class 1＝第三方可自动采集；Class 2＝需按固定编码规则人工/模型判定；Class 3＝仅项目方自报，标注「自报未核实」。「不可观测」不是「表现差」。
11. 维度评分按 `references/evidence-rules.md` 第 13 节执行：每个分数必须有证据锚点，「未观察到」的维度不给分也不计 0；硬否决触发时评分整体作废；加权总分只作参考线，禁止跨场景、跨项目排名。

## 四、工具路由：先采集，后判断

按维度调用工具，工具清单、已验证的仓库证据与命令入口见 `references/github-research-toolkit.md`。

| 维度 | 首选工具 / 数据源 | 产出证据 |
|---|---|---|
| 存在性、活跃度、基础指标 | `scripts/collect_repo_facts.py`（GitHub REST 事实采集）+ GitHub 连接器 | 时间戳、release 数、90 天提交、贡献者数、issue/PR 计数、文件存在性 |
| 社区与治理健康 | CHAOSS 指标定义（chaoss/metrics、chaoss/CollectOSS、chaoss/grimoirelab） | 贡献者分布、关闭率、合并时长、治理文件 |
| 安全与健康信号 | OpenSSF Scorecard（`ossf/scorecard`）REST API / webviewer / CLI | 单项 0–10 检查与检查日期，不只看聚合分 |
| 许可证合规 | `licensee/licensee`、`fossology/fossology`、`oss-review-toolkit/ort` | SPDX 许可证识别、版权与许可证冲突、SBOM |
| 依赖与供应链 | `owasp-dep-scan/dep-scan`、`XmirrorSecurity/OpenSCA-cli` | 漏洞、许可证限制、依赖树、SBOM、VEX |
| 竞品发现 | GitHub topics/搜索、目标 README 的 Alternatives 章节、Awesome 清单（`RunaCapital/awesome-oss-alternatives` 等）、issue 中的迁移讨论 | 候选清单及每条的发现路径 |
| 方法借鉴 | `lucy-cxy/oss-investment-scorecard`（MIT） | 硬否决/风险标记分离、Star Health、观察日志分级、编码规则 |
| 深度架构与图 | `yzddmr6/repo-analyzer`（MIT，508★） | 覆盖率披露、交叉验证、Mermaid 架构图、自适应报告章节 |
| 可借鉴模式提取 | `ridges0315/repo-analyst`（MIT，5★） | 先分类再分析；不采纳也输出可复用技术；每个特性写「vs 现有方案」 |
| README 声明核实 | `yycy134679/github-repo-intro`（MIT，21★） | 卖点待核实清单、已核实/部分核实/未核实、适合/不适合成对输出 |
| 分级与风险清单 | `AbramHsu/9Lens`（MIT，1★）、`coryeleven/github-trending-analyzer-skill`（MIT，1★） | 9 维补充镜头、Quick Scan→Standard→Deep Dive、风险检查清单、跟踪清单 |

截图清单中另有两项未在 GitHub 检索到可验证同名仓库（`repo-tech-due-diligence-prompt`、DeFi 信任评分版 `repo-analyzer`），只吸收其方法要点，不得作为已验证工具引用。详见 `references/github-research-toolkit.md` 第 4 节。

脚本用法：

```bash
python scripts/collect_repo_facts.py owner/repo [owner/repo2 ...] --out facts.json
```

脚本只输出事实与来源 URL，未取到的字段为 `null` 并附限制说明。脚本结果不得直接当作结论；必须回读关键字段确认，再写入报告。若未设置 `GITHUB_TOKEN`，API 限流会更早出现，需在「核查局限说明」中写明。

## 五、模式 A：选型尽调

读取 `references/mode-a-checklist.md` 后执行，顺序不可颠倒：

1. **A0 竞品测绘**：五条发现路径（topics/关键词、Awesome 与生态索引、依赖与反向依赖、issue/PR 中的替代讨论、用户给定候选）逐条写出实际线索，产出直接竞品 2–5 个、相邻方案 1–3 个、类别排除说明。五条路径都没结果就明确写「未发现直接竞品」。
2. **A1 目标项目核查**：六维（存在性与官方性 / 时间与活跃度 / 安全与许可证 / 代码与架构质量 / 社区与治理健康 / 采纳与生产验证），每维输出「证据 → 判断 → 确定性 → 评分（0–5，按证据锚点）」。
3. **A2 横向对比**：对直接竞品复用 A1 同口径采集；输出对比矩阵、必填的可比性声明、按场景拆分的相对位置、设计取舍差异、被忽略的第三选项检查、六维评分表与权重敏感性检验。
4. **A3 选型结论**：给出 ADOPT / BORROW / BUILD 之一，并列出支撑证据、保留项、必须接受的 trade-off、相对最强竞品的唯一决定性理由（或「没有」）、评分摘要（分数条 + 场景加权参考线 + 敏感性结论）。

一票否决与风险标记：许可证冲突阻断商用、核心 IP 权属不清、经证据确认的伪造数据、核心未决诉讼属于硬否决，直接改写裁决；单人贡献、无外部 OSS 记录、L4 包装层、叙事不稳等属于风险标记，记录并在维度判断中说明，但不单独否决。详见 `references/evidence-rules.md`。

## 六、模式 B：深度技术审计

读取 `references/mode-b-checklist.md` 后执行 B1 概览与架构 → B2 代码质量指标 → B3 测试与工程实践 → B4 依赖与供应链安全 → B5 风险分级与建议 → B6 替代方案标注。每条风险必须带文件路径+行号或可复现的搜索路径；无测试写「no tests observed」，不得留空。工具扫描结果只作线索，必须回读文件确认。

## 七、模式 C：快速摸底

读取 `references/mode-c-checklist.md` 后执行。只用 README、仓库首页、LICENSE、最近 release、最近 30 条 issue/PR 标题、顶层目录，输出一句话定位、三行健康快照、一个红旗与一个最强信任信号、一条证据路径推出的最可能替代方案、确定性声明。明确写「未深入代码，结论仅用于是否进入模式 A/B 的初筛」。

## 八、输出规范

Markdown，编号标题，指标与对比用表格（维度 / 证据 / 判断 / 确定性）。按模板 `references/report-template.md` 组织。

每个模式结束给 3–5 行「如果只记住一件事」浓缩结论。全文末尾保留「核查局限说明」：因限流、权限、证据不足未覆盖的项，以及 A0 中未能验证的候选。

交付前逐项自检，任一项不满足则不得交付：

- [ ] 每个竞品都有发现路径，且 `owner/repo` 已在 GitHub 验证存在。
- [ ] 对比矩阵附可比性声明；口径不一致的数据未直接横向比较。
- [ ] 事实、推断、未观察到三类信息无混用；关键判断有确定性标注。
- [ ] 未出现凭记忆填写的项目名、星数、版本号、日期、榜单分数。
- [ ] 聚合分未被当作唯一裁决依据；Star 类指标未重复计分。
- [ ] 评分表（如输出）每个分数有证据锚点；「未观察到」的维度未给分；权重表与敏感性检验已输出；加权总分仅标注为参考线。
- [ ] 硬否决与风险标记分开列出；裁决与使用场景绑定。
- [ ] 每个模式末尾有浓缩结论；全文末尾有核查局限说明。
- [ ] 报告中的工具名称、仓库链接、扫描日期与实际采集结果一致。

## 九、资源索引

- `references/evidence-rules.md`：证据规则、否决/风险标记清单、观察数据分级与编码规则。
- `references/github-research-toolkit.md`：经 GitHub 检索验证的工具清单、能力边界与命令入口。
- `references/mode-a-checklist.md`：模式 A 完整核查清单。
- `references/mode-b-checklist.md`：模式 B 审计清单。
- `references/mode-c-checklist.md`：模式 C 摸底清单。
- `references/report-template.md`：Markdown 报告模板。
- `references/upgrade-log.md`：历史迭代记录（每次修改技能必须追加一行）。
- `scripts/collect_repo_facts.py`：GitHub REST 事实采集脚本。

## 十、维护约定

修改本技能前，先把整个技能目录打包 zip 备份到 `D:/BaiduSyncdisk/WorkBuddy/Skills/`，校验哈希；改完在 `references/upgrade-log.md` 追加版本号、日期、具体改动、备份路径。禁止直接覆盖 `提示词.md`。

## 十一、历史迭代记录

见 `references/upgrade-log.md`。
