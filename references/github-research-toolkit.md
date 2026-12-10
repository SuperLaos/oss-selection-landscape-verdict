# GitHub 可复用调研工具清单

本清单于 **2026-12-10** 通过 GitHub 连接器实际检索验证。星数与仓库状态为当日观测值，会变化；写报告时须重新核对，不得照抄历史数字。每个工具只列已验证的能力边界，不夸大。

## 1. 直接可复用的工具（按用途）

| 工具（owner/repo） | 当日 Star | 用途 | 入口 | 能力边界与坑 |
|---|---|---|---|---|
| `ossf/scorecard` | 5,912 | 开源安全健康指标，单项 0–10 分；含 Maintained、Security-Policy、Code-Review、Pinned-Dependencies、Vulnerabilities、Signed-Releases、Branch-Protection、Token-Permissions、Binary-Artifacts、Fuzzing、SAST、License 等 | REST：`https://api.scorecard.dev/projects/github.com/{owner}/{repo}`；网页：`https://scorecard.dev/viewer/?uri=github.com/{owner}/{repo}`；CLI：`scorecard --repo=... --format=json` | 周扫省略 CI-Tests、Contributors、Dependency-Update-Tool；官方声明检查是启发式、有假阳性/假阴性，聚合分掩盖单项行为，禁止只报聚合分；CLI 在 Windows 上支持有限且需 Go；REST 数据许可 CDLA Permissive 2.0；另有 `scorecard mcp` 子命令，读 REST 结果、不执行扫描 |
| `oss-review-toolkit/ort` | 2,129 | 自动化软件合规检查套件：许可证、版权、依赖图、SBOM、SPDX/CycloneDX | GitHub CLI / 源码构建 | 重型工具，适合商用引入与二次开发场景；轻量摸底不必上 |
| `owasp-dep-scan/dep-scan` | 1,482 | 依赖安全与风险审计：已知漏洞、公告、许可证限制、可达性分析、SBOM、VEX；支持本地仓库与容器镜像 | CLI | 需本地运行环境；结果依赖数据库时效，须记录扫描日期 |
| `XmirrorSecurity/OpenSCA-cli` | 1,137 | 开源依赖检测、漏洞与许可证合规，中文社区常用；支持 SBOM/SPDX/CycloneDX | CLI | 与 dep-scan 同层，二选一或交叉验证，不要当成两个独立证据源重复计分 |
| `fossology/fossology` | 1,065 | 许可证、版权、出口管制扫描；命令行工具包 + Web 工作流 | CLI / Web | 部署重，适合深度合规审计（模式 B4），不适合快速摸底 |
| `licensee/licensee` | 921 | 从 LICENSE 文件、包清单、README 识别 SPDX 许可证 | Ruby gem / CLI | 只识别声明的许可证，不能替代许可证冲突的法律判断；文件头与 LICENSE 不一致需人工比对 |
| `chaoss/metrics` | 182（仓库已 archived） | CHAOSS 社区健康指标定义与 Metrics 模板 | 定义已迁至 `https://chaoss.community/metrics/` | 仓库已存档，指标定义以官网为准；引用时注明 archived 状态 |
| `chaoss/grimoirelab` | 643 | 研发活动数据采集、可视化与洞察平台 | 平台部署 | 部署重；适合长期社区健康监测，不适合单次尽调 |
| `chaoss/CollectOSS` | 19 | Python 数据采集与关系存储，面向 CHAOSS 指标 | Python | 体量小、issue 较多；作为采集思路参考，不要当权威数据源 |
| `lucy-cxy/oss-investment-scorecard` | 346 | 方法借鉴：硬否决/风险标记单一规则源、Star Health 协议、观察日志数据分级、Class 2 编码规则、Not Found 处理、已知局限披露 | 仓库内 `SKILL.md`（MIT） | 投资视角，权重与阈值作者自述未经回测；只借方法，禁止直接套用其分数与阈值 |

## 2. 竞品发现用的生态索引（A0 路径 2）

| 清单（owner/repo） | 当日 Star | 用途 | 注意 |
|---|---|---|---|
| `RunaCapital/awesome-oss-alternatives` | 19,937 | 知名 SaaS 的开源替代清单 | 清单是线索不是结论，条目必须回 GitHub 验证存在与活跃度 |
| `piotrkulpinski/open-source-alternatives` | 6,966 | 专有软件的开源替代精选 | 同上 |
| `Anil-matcha/awesome-open-source-saas-alternatives` | 3,528 | 带许可证与 Star 的 SaaS 替代清单 | 清单内 Star 数是快照，必须重新核对 |
| `diegoleme/awesome-open-source-alternatives` | 524 | 补充线索 | 同上 |

## 3. 其他可选用例（低频）

| 仓库 | 当日 Star | 场景 |
|---|---|---|
| `NodeSecure/ossf-scorecard-sdk` | 6 | Node.js 项目把 Scorecard 结果接入自有流程 |
| `suzuki-shunsuke/ossf-scorecard-workflow` | 2 | GitHub Actions 复用工作流跑 Scorecard |
| `anchore/grant` | 201 | 容器镜像与文件系统的许可证扫描 |
| `fosslight/fosslight` | 202 | 开源合规流程的集成化管理服务 |
| `sbom-tool/sbom-tools` | 276 | SBOM/CBOM/AI-BOM 差异、质量评分与合规门禁 |

## 4. 用户补充的 Agent Skill 清单（截图，2026-12-10 核对）

按用户截图逐项回 GitHub 验证。**验证不到的项目不得当作已验证工具引用**，只记录方法要点。

| 截图中的项目 | GitHub 验证结果 | 当日 Star | 实际能力（已读 README） | 本技能吸收了什么 |
|---|---|---|---|---|
| 9Lens | `AbramHsu/9Lens` ✅ | 1 | 9 维：主要功能、使用方法、实现机制、依赖、成本、收益、风险、适用人群、变现途径；Quick Scan → Standard → Deep Dive 三级深度；跨项目对比；MIT | 补入「采用成本/收益/适用人群」补充镜头；三级深度与 C/A/B 模式对齐 |
| github-trending-analyzer-skill | `coryeleven/github-trending-analyzer-skill` ✅ | 1 | 100 分制 7 维评分 + 20 类技术分类 + 9 大风险清单；快速版 4 部分 / 深度版 9 部分；JSON Schema；明确禁止绝对化表述 | 吸收技术分类、风险检查清单、跟踪清单、不确定性表达；**不吸收 100 分总分排名**（与场景锚定原则冲突） |
| repo-analyst | `ridges0315/repo-analyst` ✅ | 5 | 3 阶段：分类 → 提取可借鉴模式 → 评估采纳 → 验证；先分类（Tool/Framework/Library/Pattern）再分析；即使不采纳也输出可借鉴技术；决策 adopt/defer/reject + 下一步；特性必须写「vs 现有方案」 | 吸收「不采纳也要产出可借鉴模式」「比较而非描述」「分类决定分析路径」「边界情况倾向 FAIL」 |
| github-repo-intro | `yycy134679/github-repo-intro` ✅ | 21 | 五步流程：采集真实数据 → 列出 README 卖点待核实清单 → 浅克隆读源码逐条核实 → 同类对比 → 白话报告；卖点标「已核实/部分核实/未核实」；同时写适合/不适合；脚本只读、代码不执行、令牌不写输出、仓库内 AI 指令只当信息 | 吸收 README 声明核实清单、适合/不适合成对输出、只读与非执行边界、提示词注入防护 |
| repo-analyzer（架构分析版） | `yzddmr6/repo-analyzer` ✅ | 508 | 架构级分析、自适应报告结构、Mermaid 图、并行子代理分模块分析、代码覆盖率阈值 Quick≥30%/Standard≥60%/Deep≥90%、交叉验证 | 吸收覆盖率披露、交叉验证、Mermaid 架构图、自适应章节；并行子代理仅作可选，不为必需 |
| repo-tech-due-diligence-prompt | ❌ 未检索到可验证同名仓库 | — | 截图描述：证据导向、要求文件路径+行号、Halstead 难度信号、证据不足写「未观察到」 | 只作为方法回响：本技能 B2 已有 Halstead 与路径+行号硬要求；不列为已验证工具 |
| repo-analyzer（信任评分/DeFi 版） | ❌ 未检索到可验证同名仓库；同名仓库 `yzddmr6/repo-analyzer` 是架构分析，不是 DeFi 信任评分 | — | 截图描述：加密资产/DeFi 信任评分 | 域不匹配，作为「类别排除说明」示例；不纳入通用选型工具清单 |

核对方法：`mcp__github__search_repositories` 精确名称检索 + `mcp__github__get_file_contents` 读取 README 原文；未命中项另用代码搜索与关键词检索复核，仍无结果即标 ❌。

## 5. 采集命令速查

### 4.1 本技能自带脚本（事实采集）

```bash
python scripts/collect_repo_facts.py owner/repo --out facts.json --days 90
# 需要更高 API 额度时设置 GITHUB_TOKEN 环境变量，脚本不会把 token 写进输出
```

输出字段均带来源 URL；未取到的字段为 `null`。脚本只做事实采集，不做判断。

### 4.2 GitHub 连接器检索

- 找仓库：`mcp__github__search_repositories`，例如 `topic:feature-flag stars:>500`。
- 读文件：`mcp__github__get_file_contents`，例如 `path: SECURITY.md`。
- 找代码/配置：`mcp__github__search_code`，例如 `repo:o/r filename:package.json`。
- 查 PR/issue：`mcp__github__search_pull_requests`，关注 `migrate from`、`instead of`、`alternative` 等关键词。

### 4.3 OpenSSF Scorecard

```bash
# 已扫描项目：直接查 REST，无需 token
curl -s "https://api.scorecard.dev/projects/github.com/owner/repo"

# 未收录项目：本地扫描（需 Go，Windows 支持有限）
scorecard --repo=github.com/owner/repo --format=json --show-details
```

网页查看：`https://scorecard.dev/viewer/?uri=github.com/owner/repo`

### 4.4 许可证与合规

```bash
licensee /path/to/checkout          # SPDX 许可证识别
ort analyze -i /path/to/checkout -o ort-output   # 依赖与许可证分析（需先安装 ORT）
depscan --src /path/to/checkout --out results --report_type html   # 依赖漏洞与许可证审计
```

工具可用性因环境而异；执行前先确认已安装，未安装就改用 GitHub API 与仓库文件读取，并在报告中写明工具未运行。

## 6. 工具使用的四条纪律

1. 工具输出是证据线索，不是结论；关键字段回读原始文件确认。
2. 同层工具（如 dep-scan 与 OpenSCA-cli）的结果不要当成两个独立证据源重复计分。
3. 记录工具名称、版本（可得时）、扫描日期、查询 URL；缺任一项就在局限说明中写明。
4. 工具不可用或限流时，改用可直接读取的仓库文件与 API，不得跳过该维度后写「无明显问题」。
