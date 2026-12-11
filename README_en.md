# OSS Selection Landscape Verdict

A WorkBuddy Skill for full-lifecycle due diligence and selection verdicts on GitHub open-source projects. It turns "can we use this project, and how does it rank among candidates" into a reproducible, traceable Markdown due diligence report.

![License: MIT](https://img.shields.io/badge/License-MIT-8CC63F?style=flat-square&labelColor=555F6D) ![Version 1.3.1](https://img.shields.io/badge/Version-1.3.1-9B59B6?style=flat-square&labelColor=555F6D) ![Modes A | B | C](https://img.shields.io/badge/Modes-A%20%7C%20B%20%7C%20C-E74C3C?style=flat-square&labelColor=555F6D) ![Platform WorkBuddy](https://img.shields.io/badge/Platform-WorkBuddy-3498DB?style=flat-square&labelColor=555F6D) ![Platform Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-BDC3C7?style=flat-square&labelColor=555F6D) ![Platform Codex · Copilot · Cursor](https://img.shields.io/badge/Platform-Codex%20%C2%B7%20Copilot%20%C2%B7%20Cursor-4B0082?style=flat-square&labelColor=555F6D)

**Languages**: [中文](README.md) · [English](README_en.md) · [Français](README_fr.md) · [Русский](README_ru.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

---

## What it solves

- **Which to pick**: compare candidates under the same usage scenario and issue an ADOPT / BORROW / BUILD verdict.
- **Can it be used**: check license, IP ownership, security, activity, and production adoption; separate hard vetoes from risk flags.
- **Worth a deeper look**: a ten-minute quick scan producing a one-line positioning and a health snapshot.
- **Traceable reports**: every conclusion cites a source file path, API field, release/tag, or issue/PR number; if evidence is absent, write "not observed".

## Three modes

| Mode | Name | Purpose | Typical question |
|---|---|---|---|
| A | Selection diligence | Competitor mapping → target review → comparison → verdict | "Can we use it", "which one", "how does it compare" |
| B | Deep technical audit | Architecture, code quality, tests, dependencies, supply chain, risk grading | "Review file by file", "security audit" |
| C | Quick scan | README, homepage, LICENSE, recent release/issue titles, top-level directories | "Take a quick look", "ten-minute scan" |

When intent is unclear and information is insufficient, run C first, then ask whether to escalate to A or B.

## Core discipline

1. Separate **fact / inference / not observed**; never fill gaps with "probably" or "usually".
2. Certainty labels: high = directly verifiable; medium = multiple consistent indirect signals; low = a single weak signal or inference.
3. Anchor comparisons to the same scenario and abstraction level; classify before comparing a library with a framework or an SDK with a SaaS.
4. Verify every named competitor's `owner/repo` on GitHub; never invent project names, star counts, or dates from memory.
5. Prefer keyboard metrics over mouse metrics: production dependents, installs, integrations, and PR merge time say more than stars.
6. Never score the same fact twice; keep only one of two reciprocal metrics.
7. A single aggregate score is never the verdict basis; decompose tool scores into individual checks.
8. Hard vetoes (license conflict, unclear IP ownership, confirmed fabricated data, core litigation) override the verdict; risk flags (single maintainer, no external record, etc.) are recorded separately.

## Tool ecosystem (observed 2026-12-10)

| Dimension | Tool / source |
|---|---|
| Basic metrics and activity | OpenSSF Scorecard, GitHub REST; this repo's `scripts/collect_repo_facts.py` |
| Community and governance | CHAOSS metrics (chaoss/metrics, chaoss/grimoirelab) |
| License compliance | licensee, FOSSology, ORT |
| Dependencies and supply chain | OWASP dep-scan, OpenSCA-cli |
| Competitor discovery | GitHub topics/search, Awesome lists, README Alternatives sections |
| Methods borrowed | oss-investment-scorecard, 9Lens, repo-analyzer, repo-analyst, github-repo-intro |

Two items from the reference screenshot (`repo-tech-due-diligence-prompt` and a DeFi trust-score variant of `repo-analyzer`) had no verifiable repository on GitHub; their methods were absorbed but they are not listed as verified tools.

## Quick start

### In WorkBuddy

Put this Skill's directory into WorkBuddy's skills folder, then say:

```
Use OSS Selection Landscape Verdict to research owner/repo for a production backend dependency, output a Markdown report
```

### In Claude Code (Anthropic)

Claude Code natively supports custom skills in `SKILL.md` format. Copy the whole skill directory into your personal skills folder (available in all projects):

```bash
cp -r oss-selection-landscape-verdict ~/.claude/skills/
```

Or put it under the current project's `.claude/skills/` to scope it to that project and share it with the repository.

Two ways to trigger it once installed:

```bash
# 1. Slash command (direct invocation)
/oss-selection-landscape-verdict research owner/repo for a production backend dependency

# 2. Natural language, auto-loaded when the frontmatter description matches
Use OSS Selection Landscape Verdict to research owner/repo and output a Markdown report
```

Claude Code uses the frontmatter `name` as the command name and `description` to decide when to auto-load; the body lives in `SKILL.md`, while `references/` and `scripts/` are read on demand and do not consume context up front.

### In other agents (OpenAI Codex, GitHub Copilot, Cursor, Gemini CLI)

These tools do not load Skill directories on demand; they read `AGENTS.md` at the project root (an open instruction standard stewarded by the Agentic AI Foundation under the Linux Foundation, supported by Codex, Copilot, Cursor, Gemini CLI, and others). How to use:

1. Create `AGENTS.md` at the project root and include this skill's `SKILL.md` body (at least the evidence discipline and the A/B/C mode workflow).
2. Give the task in natural language: "Follow the OSS Selection Landscape Verdict workflow in AGENTS.md to research owner/repo and output a Markdown report".

Two limitations: `AGENTS.md` is injected in full at session start with no on-demand file loading like Skills, so `references/` and `scripts/` must be named explicitly in the prompt to be read; Gemini CLI reads `GEMINI.md` by default, so set `context.fileName` to `AGENTS.md` or copy the content into `GEMINI.md`. Claude Code does not read `AGENTS.md` directly, but you can reference it with `@AGENTS.md` from `CLAUDE.md`.

### Facts collection script

```bash
python scripts/collect_repo_facts.py owner/repo [owner/repo2 ...] --out facts.json
```

The script emits only facts with source URLs; missing fields are `null` with a limitation note. Treat results as leads, not conclusions — re-read key fields before writing the report. Set `GITHUB_TOKEN` to raise the API rate limit.

## Directory structure

```
.
├── SKILL.md                          # Main instruction (runtime authority)
├── 提示词.md                          # Original source, historical archive
├── references/
│   ├── evidence-rules.md             # Evidence rules, veto/risk flags, observation grading
│   ├── github-research-toolkit.md    # Verified tool list and command entry points
│   ├── mode-a-checklist.md           # Mode A checklist
│   ├── mode-b-checklist.md           # Mode B audit checklist
│   ├── mode-c-checklist.md           # Mode C scan checklist
│   ├── report-template.md            # Markdown report template
│   └── upgrade-log.md                # Upgrade history
└── scripts/
    └── collect_repo_facts.py         # GitHub REST facts collection
```

## Report output

Markdown, numbered headings, tables for metrics and comparisons (dimension / evidence / judgment / certainty). Each mode ends with a 3–5 line "if you remember one thing" summary; the full report ends with a "verification limitations" section. Mode A includes a six-dimension 0–5 scoring table: every score is evidence-anchored and dimensions without evidence are left blank; scenario weights with a ±20% sensitivity check are included, and the weighted total is a reference line only — never the verdict.

## Maintenance

Before modifying the Skill, zip-backup the whole directory and verify the hash; after editing, append version, date, changes, and backup path to `references/upgrade-log.md`. Never overwrite `提示词.md` directly.
