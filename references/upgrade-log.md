# 历史迭代记录

修改技能前必须整包 zip 备份到 `D:/BaiduSyncdisk/WorkBuddy/Skills/`，校验哈希；改完在此表追加一行。禁止删除历史行。

| 版本 | 日期 | 具体改动 | 备份路径 | 备份 SHA256 |
|---|---|---|---|---|
| v1.0.0 | 2026-12-10 | 基于 `提示词.md` 建立技能；新增 GitHub 连接器采集事实脚本、Markdown 报告模板、证据规则、三模式清单、可复用工具清单。借鉴 `lucy-cxy/oss-investment-scorecard` 的硬否决/风险标记分离、Star Health、观察日志分级与编码规则；借鉴 OpenSSF Scorecard 的单项检查优先与聚合分限制；按用户截图补充 `AbramHsu/9Lens`、`coryeleven/github-trending-analyzer-skill`、`ridges0315/repo-analyst`、`yycy134679/github-repo-intro`、`yzddmr6/repo-analyzer` 五项已验证项目的能力；两项未验证项目只记方法要点、不列为工具 | `D:/BaiduSyncdisk/WorkBuddy/Skills/oss-selection-landscape-verdict-backup-2026-12-09.zip` | `0C0541C0DE450E9C04A881581EDBB009143AA12CB7F83CBEEE8121DD58749C20` |
| v1.1.0 | 2026-12-10 | 按用户要求调整 `SKILL.md` 头部元数据：补齐 `version`、`display_name`、`display_name_en`、`description_zh`、`description_en` 五个模块，保留 `name`、`description`、`agent_created` 以兼容技能校验器与运行时；描述均写单行以避开校验器对折叠式 `>` 的误判。正文逻辑不变 | `D:/BaiduSyncdisk/WorkBuddy/Skills/oss-selection-landscape-verdict-backup-2026-12-10.zip` | `CBA7B5182693142D84C0D2B85ABA3EF1CEE78EF23097FDA2F5714E48141BB563` |
| v1.1.1 | 2026-12-10 | 新增六种语言 README：`README.md`（中文主）、`README_en.md`、`README_fr.md`、`README_ru.md`、`README_ja.md`、`README_ko.md`，统一版本 1.1.0、统一语言互链、同构章节结构；已做非目标语种字符混入检查，仅保留语言名与 `提示词.md` 文件名的固有字符。正文 SKILL.md 未改 | `D:/BaiduSyncdisk/WorkBuddy/Skills/oss-selection-landscape-verdict-backup-2026-12-10.zip` | `CBA7B5182693142D84C0D2B85ABA3EF1CEE78EF23097FDA2F5714E48141BB563` |
| v1.2.0 | 2026-12-10 | 按用户要求，六语言 README「快速开始」统一增加多 Agent 调用说明：Claude Code 原生 `SKILL.md` 安装路径与斜杠命令/自然语言两种触发；OpenAI Codex、GitHub Copilot、Cursor、Gemini CLI 通过 `AGENTS.md` 接入的方式与两点限制。调用方式经 Anthropic 官方文档与 AGENTS.md 标准资料核实。正文 SKILL.md 未改 | `D:/BaiduSyncdisk/WorkBuddy/Skills/oss-selection-landscape-verdict-backup-2026-12-10-v2.zip` | `2F445775F827948E7DD8D2A6FDB1B55169F63FC9E8BC5005B3A28684635B07E1` |
