# オープンソース選定パノラマ判定（OSS Selection Landscape Verdict）

GitHub 上のオープンソースプロジェクトに対するフルライフサイクルのデューデリジェンスと選定判定を行う WorkBuddy スキル（Skill）です。「このプロジェクトは使えるのか、候補の中でどの位置にいるのか」を、再現可能で追跡可能な Markdown デューデリジェンスレポートに変えます。

![License: MIT](https://img.shields.io/badge/License-MIT-8CC63F?style=flat-square&labelColor=555F6D) ![Version 1.3.1](https://img.shields.io/badge/Version-1.3.1-9B59B6?style=flat-square&labelColor=555F6D) ![Modes A | B | C](https://img.shields.io/badge/Modes-A%20%7C%20B%20%7C%20C-E74C3C?style=flat-square&labelColor=555F6D) ![Platform WorkBuddy](https://img.shields.io/badge/Platform-WorkBuddy-3498DB?style=flat-square&labelColor=555F6D) ![Platform Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-BDC3C7?style=flat-square&labelColor=555F6D) ![Platform Codex · Copilot · Cursor](https://img.shields.io/badge/Platform-Codex%20%C2%B7%20Copilot%20%C2%B7%20Cursor-4B0082?style=flat-square&labelColor=555F6D)

**言語**：[中文](README.md) · [English](README_en.md) · [Français](README_fr.md) · [Русский](README_ru.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

---

## 何を解決するか

- **どれを選ぶか**：同じ利用シナリオで候補を比較し、ADOPT / BORROW / BUILD の判定を出します。
- **使えるかどうか**：ライセンス、知的財産権、セキュリティ、アクティビティ、本番導入を確認し、ハード拒否とリスクシグナルを分離します。
- **深掘りする価値があるか**：10 分のクイックスキャンで、一行のポジショニングと健全性スナップショットを出力します。
- **追跡可能なレポート**：すべての結論にソースファイルのパス、API フィールド、リリース/タグ、issue/PR 番号を記載します。証拠がなければ「観察されず」と書きます。

## 3 つのモード

| モード | 名称 | 目的 | 典型的な問い |
|---|---|---|---|
| A | 選定デューデリジェンス | 競合マッピング → 対象レビュー → 横断比較 → 判定 | 「使えるか」「どれを選ぶか」「どう比較されるか」 |
| B | 詳細技術監査 | アーキテクチャ、コード品質、テスト、依存関係、サプライチェーン、リスク格付け | 「ファイルごとに審査」「セキュリティ監査」 |
| C | クイックスキャン | README、トップページ、LICENSE、最近の release/issue タイトル、トップレベルディレクトリ | 「ざっと見る」「10 分で把握」 |

意図が不明で情報が不足している場合は、まず C を実行し、A または B に進めるかを確認します。

## 基本規律

1. **事実 / 推論 / 観察されず**を分離し、「たぶん」「普通は」で空白を埋めないでください。
2. 確信度ラベル：高＝直接検証可能、中＝複数の間接証拠が一致、低＝単一の弱いシグナルまたは推論。
3. 比較は同じシナリオと抽象度に固定します。ライブラリとフレームワーク、SDK と SaaS を比較する前に分類してください。
4. 名前が挙がった競合はすべて GitHub で `owner/repo` を検証します。プロジェクト名、スター数、日付を記憶から捏造しないでください。
5. 「キーボード指標」を「マウス指標」より優先します。本番利用依存数、インストール数、連携数、PR マージ時間はスター数より多くを語ります。
6. 同じ事実を二重に採点しません。互いに逆数関係にある指標のうち一方だけを保持します。
7. 単一の集計スコアを判定根拠にしません。ツールのスコアは個別チェックに分解します。
8. ハード拒否（ライセンス衝突、知的財産権の不明確さ、確認済みのデータ捏造、中核訴訟）は判定を上書きします。リスクシグナル（単一メンテナー、外部実績なしなど）は別途記録します。

## ツール生態系（2026-12-10 観察）

| 次元 | ツール / ソース |
|---|---|
| 基本指標とアクティビティ | OpenSSF Scorecard、GitHub REST。本リポジトリの `scripts/collect_repo_facts.py` |
| コミュニティとガバナンス | CHAOSS 指標（chaoss/metrics、chaoss/grimoirelab） |
| ライセンス準拠 | licensee、FOSSology、ORT |
| 依存関係とサプライチェーン | OWASP dep-scan、OpenSCA-cli |
| 競合の発見 | GitHub topics/検索、Awesome リスト、README の Alternatives 節 |
| 手法の借鉴 | oss-investment-scorecard、9Lens、repo-analyzer、repo-analyst、github-repo-intro |

参考スクリーンショットのうち 2 項目（`repo-tech-due-diligence-prompt` と DeFi 信頼スコア版 `repo-analyzer`）は GitHub で検証可能な同名リポジトリが見つからなかったため、手法のみ吸収し、検証済みツールとしては記載していません。

## クイックスタート

### WorkBuddy での呼び出し

本スキルのディレクトリを WorkBuddy の skills フォルダーに配置してから、次のように話しかけます：

```
オープンソース選定パノラマ判定を使って owner/repo を調査してください。シナリオは本番バックエンド依存です。Markdown レポートを出力してください
```

### Claude Code（Anthropic）での呼び出し

Claude Code は `SKILL.md` 形式のカスタムスキルをネイティブにサポートします。スキルディレクトリ全体を個人用スキルフォルダー（すべてのプロジェクトで利用可能）にコピーします：

```bash
cp -r oss-selection-landscape-verdict ~/.claude/skills/
```

または現在のプロジェクトの `.claude/skills/` に置けば、そのプロジェクト限定となり、リポジトリと一緒に共有できます。

インストール後の呼び出し方は 2 通りです：

```bash
# 1. スラッシュコマンド（直接呼び出し）
/oss-selection-landscape-verdict owner/repo を本番バックエンド依存として調査

# 2. 自然言語。frontmatter の description が一致すると自動ロード
オープンソース選定パノラマ判定で owner/repo を調査し、Markdown レポートを出力して
```

Claude Code は frontmatter の `name` をコマンド名として、`description` を自動ロードの判定に使います。本文は `SKILL.md` にあり、`references/` と `scripts/` は必要時に読まれるため、事前にコンテキストを消費しません。

### 他のエージェント（OpenAI Codex、GitHub Copilot、Cursor、Gemini CLI）での呼び出し

これらのツールは Skill ディレクトリを必要時に読み込まず、プロジェクト直下の `AGENTS.md` を読みます（Linux 財団配下の Agentic AI Foundation が管理するオープンな指示標準で、Codex、Copilot、Cursor、Gemini CLI などが対応）。使い方：

1. プロジェクト直下に `AGENTS.md` を作り、本スキルの `SKILL.md` 本文（最低限、証拠規律と A/B/C モードのフロー）を取り込みます。
2. 自然言語で依頼します：「AGENTS.md のオープンソース選定パノラマ判定フローに従って owner/repo を調査し、Markdown レポートを出力して」。

2 つの制限：`AGENTS.md` はセッション開始時に全文が注入され、Skill のような必要時ファイル読み込みがないため、`references/` と `scripts/` はプロンプトで明示的に指定しないと読まれません。Gemini CLI は既定で `GEMINI.md` を読むため、`context.fileName` に `AGENTS.md` を設定するか、内容を `GEMINI.md` にコピーしてください。Claude Code は `AGENTS.md` を直接読みませんが、`CLAUDE.md` から `@AGENTS.md` で参照できます。

### 事実収集スクリプト

```bash
python scripts/collect_repo_facts.py owner/repo [owner/repo2 ...] --out facts.json
```

スクリプトはソース URL 付きの事実のみを出力します。取得できなかったフィールドは `null` となり、制限事項が添付されます。結果は結論ではなく手がかりとして扱い、レポート作成前に重要フィールドを再確認してください。`GITHUB_TOKEN` を設定すると API レート制限を緩和できます。

## ディレクトリ構成

```
.
├── SKILL.md                          # メイン命令（実行時の権威）
├── 提示词.md                          # 元のソース、履歴アーカイブ
├── references/
│   ├── evidence-rules.md             # 証拠規則、拒否/リスクシグナル、観察データの格付け
│   ├── github-research-toolkit.md    # 検証済みツール一覧とコマンド入口
│   ├── mode-a-checklist.md           # モード A チェックリスト
│   ├── mode-b-checklist.md           # モード B 監査チェックリスト
│   ├── mode-c-checklist.md           # モード C スキャンチェックリスト
│   ├── report-template.md            # Markdown レポートテンプレート
│   └── upgrade-log.md                # 更新履歴
└── scripts/
    └── collect_repo_facts.py         # GitHub REST 事実収集
```

## レポート出力

Markdown、番号付き見出し、指標と比較は表形式（次元 / 証拠 / 判断 / 確信度）。各モードの末尾に 3〜5 行の「一つだけ覚えるなら」要約を付け、レポート全体の末尾に「検証の限界」節を設けます。モード A には 6 次元 0〜5 のスコア表が付きます。各スコアは証拠に紐づき、証拠のない次元は空欄とします。シナリオ重みと ±20% の感度検査を含み、加重合計は参考ラインであり判定根拠ではありません。

## メンテナンス

スキルを変更する前に、ディレクトリ全体を zip でバックアップし、ハッシュを検証してください。変更後はバージョン、日付、変更内容、バックアップパスを `references/upgrade-log.md` に追記します。`提示词.md` を直接上書きしないでください。