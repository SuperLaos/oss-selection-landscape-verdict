# 오픈소스 선정 파노라마 판정 (OSS Selection Landscape Verdict)

GitHub 오픈소스 프로젝트에 대한 전체 수명 주기 실사와 선정 판정을 수행하는 WorkBuddy 스킬(Skill)입니다. "이 프로젝트를 쓸 수 있는가, 후보 중에서 어떤 위치에 있는가"를 재현 가능하고 추적 가능한 Markdown 실사 보고서로 바꿔 줍니다.

![License: MIT](https://img.shields.io/badge/License-MIT-8CC63F?style=flat-square&labelColor=555F6D) ![Version 1.3.1](https://img.shields.io/badge/Version-1.3.1-9B59B6?style=flat-square&labelColor=555F6D) ![Modes A | B | C](https://img.shields.io/badge/Modes-A%20%7C%20B%20%7C%20C-E74C3C?style=flat-square&labelColor=555F6D) ![Platform WorkBuddy](https://img.shields.io/badge/Platform-WorkBuddy-3498DB?style=flat-square&labelColor=555F6D) ![Platform Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-BDC3C7?style=flat-square&labelColor=555F6D) ![Platform Codex · Copilot · Cursor](https://img.shields.io/badge/Platform-Codex%20%C2%B7%20Copilot%20%C2%B7%20Cursor-4B0082?style=flat-square&labelColor=555F6D)

**언어**: [中文](README.md) · [English](README_en.md) · [Français](README_fr.md) · [Русский](README_ru.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

---

## 무엇을 해결하는가

- **무엇을 고를까**: 같은 사용 시나리오에서 후보를 비교하고 ADOPT / BORROW / BUILD 판정을 내립니다.
- **쓸 수 있을까**: 라이선스, 지식재산권, 보안, 활동성, 운영 환경 도입 여부를 확인하고 하드 거부와 위험 신호를 분리합니다.
- **더 파고들 가치가 있을까**: 10분 퀵 스캔으로 한 줄 포지셔닝과 건전성 스냅샷을 출력합니다.
- **추적 가능한 보고서**: 모든 결론에 출처 파일 경로, API 필드, 릴리스/태그, 이슈/PR 번호를 기재합니다. 증거가 없으면 "관찰되지 않음"이라고 씁니다.

## 세 가지 모드

| 모드 | 이름 | 목적 | 전형적인 질문 |
|---|---|---|---|
| A | 선정 실사 | 경쟁사 매핑 → 대상 검토 → 횡단 비교 → 판정 | "쓸 수 있나", "무엇을 고르나", "어떻게 비교되나" |
| B | 심화 기술 감사 | 아키텍처, 코드 품질, 테스트, 의존성, 공급망, 위험 등급 | "파일별로 검토", "보안 감사" |
| C | 퀵 스캔 | README, 홈페이지, LICENSE, 최근 release/issue 제목, 최상위 디렉터리 | "훑어보기", "10분 안에 파악" |

의도가 불분명하고 정보가 부족하면 먼저 C를 실행한 뒤 A 또는 B로 진행할지 묻습니다.

## 핵심 원칙

1. **사실 / 추론 / 관찰되지 않음**을 구분하고, "아마도", "보통은"으로 빈칸을 메우지 마세요.
2. 확신도 라벨: 높음 = 직접 검증 가능, 보통 = 여러 간접 증거가 일치, 낮음 = 단일 약신호 또는 추론.
3. 비교는 같은 시나리오와 추상 수준에 고정합니다. 라이브러리와 프레임워크, SDK와 SaaS를 비교하기 전에 분류하세요.
4. 거론된 모든 경쟁사는 GitHub에서 `owner/repo`를 검증합니다. 프로젝트 이름, 별 개수, 날짜를 기억으로 지어내지 마세요.
5. "키보드 지표"를 "마우스 지표"보다 우선합니다. 운영 환경 의존 프로젝트 수, 설치 수, 연동 수, PR 병합 시간이 별보다 더 많이 말해 줍니다.
6. 같은 사실을 두 번 채점하지 않습니다. 서로 역수 관계인 지표 중 하나만 유지합니다.
7. 단일 집계 점수를 판정 근거로 삼지 않습니다. 도구 점수는 개별 검사로 분해합니다.
8. 하드 거부(라이선스 충돌, 지식재산권 불명확, 확인된 데이터 조작, 핵심 소송)는 판정을 뒤집습니다. 위험 신호(단일 유지보수자, 외부 이력 없음 등)는 별도로 기록합니다.

## 도구 생태계 (2026-12-10 관찰)

| 차원 | 도구 / 출처 |
|---|---|
| 기본 지표와 활동성 | OpenSSF Scorecard, GitHub REST. 이 저장소의 `scripts/collect_repo_facts.py` |
| 커뮤니티와 거버넌스 | CHAOSS 지표 (chaoss/metrics, chaoss/grimoirelab) |
| 라이선스 준수 | licensee, FOSSology, ORT |
| 의존성과 공급망 | OWASP dep-scan, OpenSCA-cli |
| 경쟁사 발견 | GitHub topics/검색, Awesome 목록, README의 Alternatives 절 |
| 참고한 방법 | oss-investment-scorecard, 9Lens, repo-analyzer, repo-analyst, github-repo-intro |

참고 스크린샷의 두 항목(`repo-tech-due-diligence-prompt`와 DeFi 신뢰 점수판 `repo-analyzer`)은 GitHub에서 검증 가능한 동명 저장소가 없어, 방법만 흡수하고 검증된 도구로는 기재하지 않았습니다.

## 빠른 시작

### WorkBuddy에서 호출

본 스킬 디렉터리를 WorkBuddy의 skills 폴더에 넣은 뒤 이렇게 요청합니다:

```
오픈소스 선정 파노라마 판정을 사용해 owner/repo를 조사해 주세요. 시나리오는 운영 환경 백엔드 의존성입니다. Markdown 보고서를 출력해 주세요
```

### Claude Code(Anthropic)에서 호출

Claude Code는 `SKILL.md` 형식의 사용자 정의 스킬을 기본적으로 지원합니다. 스킬 디렉터리 전체를 개인 스킬 폴더(모든 프로젝트에서 사용 가능)에 복사합니다:

```bash
cp -r oss-selection-landscape-verdict ~/.claude/skills/
```

또는 현재 프로젝트의 `.claude/skills/`에 두면 해당 프로젝트에만 적용되며 저장소와 함께 공유할 수 있습니다.

설치 후 호출 방법은 두 가지입니다:

```bash
# 1. 슬래시 명령(직접 호출)
/oss-selection-landscape-verdict owner/repo를 운영 환경 백엔드 의존성으로 조사

# 2. 자연어. frontmatter의 description이 일치하면 자동 로드
오픈소스 선정 파노라마 판정으로 owner/repo를 조사하고 Markdown 보고서를 출력해 주세요
```

Claude Code는 frontmatter의 `name`을 명령 이름으로, `description`을 자동 로드 시점 판단에 사용합니다. 본문은 `SKILL.md`에 있고 `references/`와 `scripts/`는 필요할 때 읽히므로 미리 컨텍스트를 소모하지 않습니다.

### 다른 에이전트(OpenAI Codex, GitHub Copilot, Cursor, Gemini CLI)에서 호출

이 도구들은 Skill 디렉터리를 필요할 때 읽지 않고 프로젝트 루트의 `AGENTS.md`를 읽습니다(Linux 재단 산하 Agentic AI Foundation이 관리하는 개방형 지침 표준으로 Codex, Copilot, Cursor, Gemini CLI 등이 지원). 사용법:

1. 프로젝트 루트에 `AGENTS.md`를 만들고 이 스킬의 `SKILL.md` 본문(최소한 증거 규칙과 A/B/C 모드 흐름)을 넣습니다.
2. 자연어로 요청합니다: "AGENTS.md의 오픈소스 선정 파노라마 판정 흐름에 따라 owner/repo를 조사하고 Markdown 보고서를 출력해 줘".

두 가지 제한: `AGENTS.md`는 세션 시작 시 전체가 주입되며 Skill처럼 파일을 필요할 때 읽지 않으므로 `references/`와 `scripts/`는 프롬프트에 명시해야 읽힙니다. Gemini CLI는 기본적으로 `GEMINI.md`를 읽으므로 `context.fileName`을 `AGENTS.md`로 설정하거나 내용을 `GEMINI.md`에 복사하세요. Claude Code는 `AGENTS.md`를 직접 읽지 않지만 `CLAUDE.md`에서 `@AGENTS.md`로 참조할 수 있습니다.

### 사실 수집 스크립트

```bash
python scripts/collect_repo_facts.py owner/repo [owner/repo2 ...] --out facts.json
```

스크립트는 출처 URL이 붙은 사실만 출력합니다. 값을 얻지 못한 필드는 `null`이 되고 제한 사항이 함께 기재됩니다. 결과를 결론이 아닌 단서로 취급하고, 보고서 작성 전에 핵심 필드를 다시 확인하세요. `GITHUB_TOKEN`을 설정하면 API 요청 한도를 높일 수 있습니다.

### 디렉터리 구조

```
.
├── SKILL.md                          # 메인 명령 (실행 시 기준)
├── 提示词.md                          # 원본 출처, 기록 보관
├── references/
│   ├── evidence-rules.md             # 증거 규칙, 거부/위험 신호, 관찰 데이터 등급
│   ├── github-research-toolkit.md    # 검증된 도구 목록과 명령 진입점
│   ├── mode-a-checklist.md           # 모드 A 체크리스트
│   ├── mode-b-checklist.md           # 모드 B 감사 체크리스트
│   ├── mode-c-checklist.md           # 모드 C 스캔 체크리스트
│   ├── report-template.md            # Markdown 보고서 템플릿
│   └── upgrade-log.md                # 변경 이력
└── scripts/
    └── collect_repo_facts.py         # GitHub REST 사실 수집
```

## 보고서 출력

Markdown, 번호 매긴 제목, 지표와 비교는 표 형식(차원 / 증거 / 판단 / 확신도). 각 모드 끝에 3~5줄의 "하나만 기억한다면" 요약을 두고, 보고서 전체 끝에 "검증 한계" 절을 둡니다. 모드 A에는 6차원 0–5 점수표가 포함됩니다. 각 점수는 증거에 근거하며, 증거가 없는 차원은 빈칸으로 둡니다. 시나리오 가중치와 ±20% 민감도 검사를 포함하며, 가중 총점은 참고선일 뿐 판정 근거가 아닙니다.

## 유지 보수

스킬을 수정하기 전에 디렉터리 전체를 zip으로 백업하고 해시를 검증하세요. 수정 후에는 버전, 날짜, 변경 내용, 백업 경로를 `references/upgrade-log.md`에 추가합니다. `提示词.md`를 직접 덮어쓰지 마세요.