---
title: Claude Sonnet 5.5 보고서
tags:
  - claude
  - ai/model
  - ai/benchmark
aliases:
  - Sonnet 5.5 보고서
---

# Claude Sonnet 5.5 보고서

#claude

> [!abstract] TLDR
>
> - **출처:** [Anthropic 출시 페이지](https://www.anthropic.com/claude-sonnet-5-5), [Building with Claude Sonnet 5.5](https://claude.dev/blog/building-with-claude-sonnet-5-5/), [Sonnet 5.5 System Card](https://www.anthropic.com/claude-sonnet-5-5-system-card), [Migration guide](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide), [Prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5), [Artificial Analysis](https://artificialanalysis.ai/models/claude-sonnet-5-5)·[AA 기사](https://artificialanalysis.ai/articles/claude-sonnet-5-5)·[Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents), [Vals AI](https://www.vals.ai/models/anthropic_claude-sonnet-5-5), [CursorBench](https://cursor.com/cursorbench), [FrontierCode](https://cognition.com/frontiercode), [Zapier AutomationBench](https://zapier.com/benchmarks), [Agent Arena](https://arena.ai/leaderboard/agent), [Bug Hunt Bench](https://bughunt.productcompass.pm/), [Epoch AI](https://epoch.ai/models/claude-sonnet-5-5), [Hacker News](https://news.ycombinator.com/item?id=49881850), [GeekNews](https://news.hada.io/topic?id=34444), Reddit(r/ClaudeAI·r/ClaudeCode·r/singularity 등 38개 스레드), X 게시물, [공개 ToneBench](https://benchmark.towardsai.com), [VulcanBench Sonnet sweep](https://www.vulcanbench.com/benchmarks/swe-v4-sonnet55-v323.html)
> - **원문 기준:** 2026년 9월 28일 출시 자료, Artificial Analysis Intelligence Index v4.3.2, AA Coding Agent Index v1.5, Vals Index v2(초판)·v2.1(갱신), CursorBench 4.0, AutomationBench 1.0.6. 2026년 9월 30일(출시 D+2) 확인(초판), 2026-10-05(갱신, 출시 D+7), 2026-11-10(출시 D+43 재확인; AA Index v5.0.1·CAI v2.0·FrontierCode 2.0·ToneBench 10월 재실행은 별도 비교 단위)
> - **주제:** Sonnet 5.5의 공식·독립 벤치마크, effort별 성능·비용, Opus 5.5와의 역할 분담, 목적별 effort 선택, API breaking change, 사용자 반응
> - **핵심 결론:** 현재 역할은 문서·보고서 `high` → `xhigh`, 업무 자동화 `xhigh` → `max`, 잘 정의된 반복 코딩이다. 캐시 인하 후의 비용 곡선은 과거의 일괄 Opus 전환 규칙을 지지하지 않는다. 새 VulcanBench에서 Sonnet 단독 시작 `high`·승격 `xhigh`를 뒷받침하고, 공개 ToneBench에서는 `high` 초안·모델 고정 시 `xhigh`를 지지한다. 최종 원고는 Opus `high`·`xhigh`와 비교한다. 대량 처리는 Haiku가 기본이다.
> - **적용 조건:** 공식·AA·Vals 수치는 대부분 `max`와 기본 fallback(cyber·frontier LLM 거절 시 Sonnet 5)이 적용된 결과다. AA 평가는 structured outputs 버그가 있던 출시 전 배포에서 측정됐다. Sonnet 5에서 옮길 때는 thinking 끄기·강제 tool 호출·computer use 등 5가지 breaking change를 먼저 처리해야 한다.

> [!info] 2026-11-10 재확인
>
> 초판·D+7·10월 21일 측정값은 당시 snapshot으로 보존했다. 현재 캐시 읽기 $0.10/1M tokens를 공식 문서에서 재확인했다. AA v5.0.1 `max`는 54.54점·$10.02/과제이며 구 v4.3.2의 56점·$5.46과 직접 비교하지 않는다. AA CAI도 v2.0으로 바뀌었다. 이번 원출처·브라우저 확인 결과와 새 표는 12·13절, 현재 모델 선택은 [[AI/claude/claude-model-selection|선택 가이드]]를 따른다.

## 결론

**Sonnet 5.5는 문서 산출물·반복 구현과 업무 자동화의 비용 효율 후보이며, 높은 effort의 가치는 벤치마크·harness별로 판단한다.**

- 2026-11-10 재확인: 문서·보고서 `high`/`xhigh`, 자동화 `xhigh`/`max`를 유지한다. 현재 AA-Briefcase에서 Sonnet `high` 1,634.38·$3.27은 Opus `medium` 1,620.14·$4.40보다 싸고 높다. `xhigh`는 Opus와 CI가 겹치며 더 싸다.
- VulcanBench v3.23은 `high`가 `low`·`medium`보다 싸고 높았다. Sonnet 고정 시 `xhigh`가 규칙 참고값이나, 23과제 1회 실행·harness 버전 변화가 있어 `high`에서 시작해 완전 해결 여부로 승격한다.
- 공개 ToneBench의 10월 재실행은 글쓰기 effort 공백을 해소했다. Sonnet `high` 초안을 유지하고 `xhigh`를 비교한다. `max` 대신 같은 Elo 구간의 Opus `high`부터 비교한다. 특정 창작자 말투의 YouTube 원고 평가이므로 일반 글쓰기 전체의 우열로 확대하지 않는다.
- AA CAI v2.0에서 Sonnet `max` 59.34·$13.30, Opus `max` 61.65·$11.42다. 이전 v1.5의 Sonnet 68.4·1위를 현재 순위로 읽지 않는다. structured outputs 버그 수정 후 재실행 **완료 공지**는 여전히 확인하지 못했다.

### 초판·D+7 결론 기록

아래 수치·비교는 2026-09-30~10-05 snapshot이다. 현재 버전과 가격의 결론은 위 요약과 13절을 우선한다.

- Sonnet 5 대비 개선 폭이 매우 크다. Terminal-Bench 4.0 10.3% → 70.6%, GDPval-AA 1,449 → 1,844 Elo, AA Intelligence Index 38 → 56점이다.
- `max`에서는 Opus 5.5와 비슷하거나 앞서는 평가가 있다. Terminal-Bench 4.0(Anthropic 70.6% 대 66.4%, AA 63.6% 대 59.6%), AA Coding Agent Index(68.4 대 66.0), AutomationBench(44.7% 대 42.5%)가 그렇다. Vals Terminal-Bench 4.0은 초판 시점 Opus 5.5 61.62% 대 Sonnet 5.5 53.03%였지만, 10월 1일 mini-swe-agent·avg@3 재측정에서는 65.15% 대 64.14%로 동급이 됐고 fallback 과제를 실패로 처리하면 Sonnet 5.5(62.63%)가 Opus 5.5(58.08%)보다 높다.
- 같은 비용 기준으로는 Opus 5.5가 대부분 앞선다. AA Intelligence Index에서 Sonnet 5.5 `medium`·`xhigh`·`max`는 모두 Opus 5.5의 더 싼 설정에 지배당한다. Terminal-Bench 4.0에서도 Sonnet 5.5 `xhigh`(61.5%, $5.30)는 Opus 5.5 `high`(64.2%, $3.88)보다 비싸고 낮다.
- 업무 자동화는 예외다. Zapier AutomationBench 1.0.6 effort sweep에서 Sonnet 5.5 `xhigh`(36.83%, 과제당 $0.48)는 Opus 5.5 `xhigh`(35.77%, $0.89)와 동급을 46% 싸게 냈고, Opus 5.5의 다섯 설정은 모두 Sonnet 5.5의 더 싼 설정에 지배당했다. Vals Index v2.1에서도 Sonnet 5.5(67.04%)는 Opus 5.5(66.97%)와 동급을 과제당 34% 싸게 냈다.
- Sonnet 5.5가 frontier에 남는 구간은 저비용 쪽이다. FrontierCode `high` 49.4%·$0.42는 Opus 5.5 `low`(47.3%, $0.40)와 같은 비용에 조금 높고, AA 기준 같은 effort의 작업당 비용은 `medium` 56%, `high` 41% 낮다. 출력 속도는 `medium` 기준 Opus 5.5보다 약 30% 빠르다.
- “작업당 최대 30% 저렴”은 `low`~`high`에서 성립한다. AA 기준 작업당 비용은 Sonnet 5보다 `medium` 41%, `high` 40% 낮지만, `max`는 출력 토큰이 늘어 49% 비싸다.
- 약점은 사실 지식과 전문 에이전트 평가다. AA-Omniscience 정확도는 54%로 Opus 5.5(66%)보다 12%p 낮고, Epoch AI의 SimpleQA Verified도 47%로 Opus 5.5(72%)보다 25%p 낮다. Vals Harvey 완전 해결률은 2.92%, Legal Research는 48.08%다.
- 타사 저가 모델이 비용 기준을 낮췄다. 9월 29일 GPT-6 Sol을 대체한 GPT-6.1 Sol은 AA Coding Agent Index `xhigh`에서 Sonnet 5.5 `xhigh`와 같은 62.9점을 작업당 $1.04(Sonnet 5.5 $3.33의 31%)로 냈다.
- 초기 반응은 속도와 Sonnet 5 대비 개선에는 긍정적이다. HN·Reddit·X에서 가장 많은 비판은 “`high` 이상이면 Opus 5.5를 쓰는 게 낫다”는 가격 포지셔닝이었다. 개인 측정에서는 명세가 분명한 코딩 과제에서 Opus 5.5와 같은 통과율을 더 싸고 빠르게 냈지만, 판단이 필요한 과제와 검증 습관은 Opus 5.5가 낫다는 보고가 많았다. 가장 많이 제안된 구성은 “Opus가 계획하고 Sonnet이 구현”이다. D+7까지 Sonnet 5.5만 다룬 새 토론은 거의 없었고, 새 불만은 Claude Code의 `[cyber]` 오차단 issue에 모였다. 측정치로 보인 성능 저하 보고는 없었다.

## 1. 기본 사양과 가격

| 항목 | 내용 |
| --- | --- |
| 모델 ID | `claude-sonnet-5-5`(Claude API, Claude Platform on AWS, Google Cloud, Microsoft Foundry), `anthropic.claude-sonnet-5-5`(Amazon Bedrock) |
| 출시 | 2026년 9월 28일. Claude 5.5 제품군의 두 번째 모델이다. Haiku 5.5는 “몇 주 안에” 출시 예정이다 |
| 입력 / 출력 | 텍스트·이미지 입력 / 텍스트 출력. 이미지는 긴 변 2,576px 고해상도 tier라 2000×1500 이미지가 Sonnet 4.6보다 약 2.5배 토큰을 쓴다 |
| 컨텍스트 | 1M 토큰(beta header 불필요, 전 구간 표준 가격) |
| 최대 출력 | 128,000토큰. Message Batches API는 `output-300k-2026-03-24` beta로 300,000토큰 |
| Knowledge cutoff | 2026년 6월 |
| Thinking | adaptive thinking이 기본이며 끌 수 없다. up-front thinking만 끄는 `between_tools`를 새로 제공한다 |
| Effort | `low`, `medium`, `high`, `xhigh`, `max` |
| 기본 effort | Claude API `high`, Claude Code·Claude 앱 `medium` |
| Tokenizer | Sonnet 5와 같다 |
| 최소 캐시 prompt | 512토큰(Sonnet 5는 1,024) |
| Rate limit | Sonnet 5와 별도 bucket. 기본 tier 값은 같다(1,000 RPM, 2M ITPM, 400K OTPM) |
| Fast mode | 미지원 |
| 데이터 보존 | 조건을 충족한 고객에게 ZDR 제공 |

- 출력 생성 속도는 Sonnet 5보다 30% 이상 빠르다. AA 측정 출력 속도는 `medium` 98.2 t/s, `high` 91.3 t/s로 Opus 5.5(75.2 t/s, 75.3 t/s)보다 빠르다.
- Claude Code v2.1.284부터 Anthropic API의 `sonnet` alias가 Sonnet 5.5를 가리킨다. 계정 기본 모델은 여전히 Opus 5.5다.

### 토큰 가격

| 100만 토큰당 | Sonnet 5.5 | Sonnet 5 | Opus 5.5 |
| --- | ---: | ---: | ---: |
| 캐시 읽기 | $0.20 | $0.20 | $0.20 |
| 입력 | $2 | $2 | $4 |
| 출력 | $10 | $10 | $20 |
| 5분 캐시 쓰기 | $2.50 | $2.50 | $5 |
| 1시간 캐시 쓰기 | $4 | $4 | $8 |
| Batch 입력 / 출력 | $1 / $5 | $1 / $5 | — |

- 토큰 단가는 Sonnet 5와 같다. Anthropic은 작업당 토큰이 줄어 “대부분 작업에서 작업당 비용이 최대 30% 낮다”고 밝혔다.
- 캐시 읽기 단가가 Opus 5.5와 같다. 캐시 읽기가 비용 대부분을 차지하는 긴 에이전트 대화에서는 Opus 5.5와의 단가 차이가 입력·출력 2배보다 작아진다.
- US-only inference(`inference_geo: "us"`)는 1.1배다.

## 2. Anthropic 공식 벤치마크

| 평가 | Sonnet 5.5 | Sonnet 5 | Opus 5.5 | GPT-6 Sol |
| --- | ---: | ---: | ---: | ---: |
| Terminal-Bench 4.0 | **70.6%** | 10.3% | 66.4% | — |
| FrontierCode v1.1 (Main) | 46.2% (`xhigh` 52.1%) | 42.4% | **54.4%** | 49.3% |
| CursorBench 4.0 | 55.5% | 34.1% | **57.8%** | — |
| GDPval-AA v2.1 (Elo) | 1,844 | 1,449 | **1,846** | 1,487 |
| AA-Briefcase v1.1 (Elo) | 1,811 | 1,359 | **1,822** | 1,483 |
| Humanity's Last Exam (도구 사용) | 64.5% | 54.9% | **67.7%** | — |
| OSWorld 2.1 (partial) | 80.1% | 57.0% | **81.8%** | — |
| Chartography (도구 없음) | 61.6% | 15.6% | **64.4%** | 53.6% |

System card 요약표(Table 8.1.A)의 추가 수치다.

| 평가 | Sonnet 5.5 | Sonnet 5 | Opus 5.5 | GPT-6 Sol |
| --- | ---: | ---: | ---: | ---: |
| SWE-Bench Pro | 81.3% | 63.2% | **89.9%** | — |
| SWE-Bench Multilingual | 90.3% | 78.3% | **93.9%** | — |
| SWE-Bench Multimodal | 54.3% | 28.1% | **61.4%** | — |
| Humanity's Last Exam (도구 없음) | 56.9% | 43.1% | **64.4%** | — |
| HealthBench Professional (길이 보정) | **69.2%** | 57.8% | 65.6% | — |
| AutomationBench (Zapier 측정) | **44.7%** | 10.7% | 42.5% | 32.0% |

측정 조건:

- 별도 표기가 없으면 adaptive thinking `max`, 5 trial 평균이다. Opus 5.5의 Terminal-Bench 4.0은 `xhigh` 결과이며 `max`는 64.8%다.
- Terminal-Bench 4.0은 Claude Code `--bare` 모드, 66개 과제×5 trial, 표준오차 ±2.5pt다. Production safeguard를 켜고 기본 fallback을 적용해 요청의 1.2%, trial의 1.5%가 fallback 모델(Sonnet 5)의 영향을 받았다. Opus 5.5는 요청의 2.5%, trial의 10%였다.
- FrontierCode는 Cognition이 측정했다. `max`(46.2%)가 `xhigh`(52.1%)보다 낮은 이유로, Anthropic은 `max`에서 Claude Code의 code-review skill을 더 자주 실행해 subagent를 여럿 띄웠고, Cognition이 조사한 2건에서 timeout이나 범위 밖 수정이 생겼다고 설명했다.
- GDPval-AA와 AA-Briefcase는 Artificial Analysis가 출시 전 배포에서 측정했다. 이 배포에는 structured outputs 응답을 저하시킬 수 있는 버그가 있었고, Anthropic은 영향이 작으며 점수를 과소평가하는 방향이라고 밝혔다.
- AutomationBench는 Zapier가 release 1.0.6 private set에서 측정했고 Sonnet 5.5는 API 기본 fallback을 켰다. Opus 5.5 42.5%는 거절 과제를 fallback으로 재실행한 값이다(재실행 전 40.0%).
- OSWorld 2.1은 strict pass 기준으로 Sonnet 5.5 43.5%, Opus 5.5 48.7%, Sonnet 5 25.6%다.
- GPT-6 Sol의 GDPval-AA·AA-Briefcase·Chartography 값은 이미지 이해 버그 수정 전 값일 수 있다고 Anthropic이 각주로 밝혔다.

System card의 기타 결과:

- DeepSWE v1.1 71.0%, FrontierSWE v2 61.9%(GPT-6 Astra 65.5%, Opus 5.5 62.3%, Fable 5.1 56.3%), ProgramBench 79.7%(Opus 5.5 91.2%)다.
- Terminal-Bench-Science 0.1은 59.9%(±4.7)로 Opus 5.5(58.7%)와 같은 수준이고, fallback은 발동하지 않았다.
- Toolathlon-Verified는 Pass@1 77.8%로 Opus 5.5·Fable 5.1과 같지만, Pass³는 68.5%로 Opus 5.5(72.2%)·Fable 5.1(73.1%)보다 낮고 평균 turn은 31.6으로 가장 많다.
- OfficeQA Pro 65.6%(Opus 5.5 67.7%), Harvey LAB 완전 해결률 `high` 11.7%·`max` 10%다.

### 비용 대비 성능 주장

출시 페이지 차트의 접근성 label에서 읽은 effort별 값이다.

| 평가 | Effort | Sonnet 5.5 | Opus 5.5 | Sonnet 5 |
| --- | --- | ---: | ---: | ---: |
| Terminal-Bench 4.0 | `low` | 20.0% · $0.76 | 38.5% · $1.29 | 3.2% · $3.78 |
| | `medium` | 28.8% · $0.83 | 57.6% · $2.94 | 4.4% · $4.83 |
| | `high` | 43.0% · $1.94 | 64.2% · $3.88 | 4.5% · $8.20 |
| | `xhigh` | 61.5% · $5.30 | **66.4% · $7.35** | 7.0% · $9.95 |
| | `max` | **70.6% · $12.54** | 64.8% · $11.24 | 10.3% · $11.62 |
| FrontierCode v1.1 Main | `low` | 29.3% · $0.19 | 47.3% · $0.40 | 28.7% · $2.39 |
| | `medium` | 36.5% · $0.24 | **54.6% · $0.80** | 35.2% · $3.81 |
| | `high` | 49.4% · $0.42 | 54.0% · $1.09 | 39.4% · $6.10 |
| | `xhigh` | **52.1% · $1.59** | 51.4% · $2.25 | 42.7% · $10.07 |
| | `max` | 46.2% · $20.78 | 54.4% · $6.19 | 42.4% · $17.12 |
| CursorBench 4.0 | `low` | 35.8% · $0.50 | 43.7% · $1.17 | 24.1% · $1.39 |
| | `medium` | 39.2% · $0.70 | 52.5% · $2.91 | 28.0% · $2.31 |
| | `high` | 47.8% · $1.67 | 56.0% · $3.97 | 30.8% · $3.48 |
| | `xhigh` | 53.1% · $3.88 | 56.0% · $6.98 | 32.0% · $4.55 |
| | `max` | 55.5% · $9.67 | **57.8% · $13.43** | 34.1% · $7.17 |
| AA-Briefcase v1.1 (Elo) | `low` | 1,264 · $0.87 | 1,285 · $1.15 | 923 · $0.82 |
| | `medium` | 1,461 · $1.64 | 1,642 · $4.40 | 1,056 · $1.73 |
| | `high` | 1,634 · $3.95 | 1,705 · $6.27 | 1,177 · $3.76 |
| | `xhigh` | 1,746 · $9.63 | 1,780 · $12.27 | 1,274 · $7.56 |
| | `max` | 1,811 · $29.19 | **1,822 · $21.05** | 1,359 · $14.43 |

비용은 작업(시도)당 비용이다. Anthropic의 주장과 차트 대조 결과는 다음과 같다.

- Terminal-Bench 4.0 `medium`(28.8%, $0.83)은 Sonnet 5 최고점(`max` 10.3%, $11.62)을 약 1/14 비용으로 넘는다.
- FrontierCode `high`는 Sonnet 5 `high`보다 10.0pt 높고 비용은 약 1/15이다.
- AA-Briefcase `medium`(1,461)은 Sonnet 5 최고점(1,359)을 약 1/9 비용으로 넘는다.
- Anthropic은 “낮은 effort에서 Opus 5.5를 가장 잘 보완하고, 높은 설정에서는 비슷한 비용으로 비슷한 성능을 낸다”고 밝혔다. 차트상 같은 점수대에서는 Opus 5.5가 더 싼 경우가 많다. Terminal-Bench 60%대는 Opus 5.5 `high`($3.88)가 Sonnet 5.5 `xhigh`($5.30)보다 싸고, CursorBench 52~53%대는 Opus 5.5 `medium`($2.91)이 Sonnet 5.5 `xhigh`($3.88)보다 싸다.

## 3. 공식 사례와 초기 테스터 평가

출시 페이지에 선별 수록된 파트너 발언이다.

### 코딩

- **Epic Games:** 시스템 설계 감사와 데이터 흐름 리뷰에서 상위 tier 모델 수준의 품질을 냈고, 수만 줄 규모의 게임플레이 아키텍처를 다루며 여러 시간짜리 작업을 처리했다.
- **CodeRabbit:** Sonnet 5보다 판단이 좋고 출력 토큰이 크게 줄었다. Sonnet 5의 과도한 웹 검색과 높은 토큰 사용이 사라져, 단순·중간 난이도 리뷰를 먼저 옮길 계획이다. [X 게시물](https://x.com/coderabbitai/status/2104685301822001360)에서는 같은 오픈소스 PR 44개 기준으로 Sonnet 5보다 호출당 출력 토큰이 약 1/4, 입력 토큰이 절반 이하, 리뷰당 시간이 13분 31초에서 6분 33초로 줄었고, 약 60% 싸면서 가장 어려운 부분집합의 정밀도는 유지됐다고 밝혔다.
- **Base44:** 실제 앱 118개 빌드에서 Opus 5와 같은 점수를 냈고, 빌드당 반복 횟수는 3.6회로 Opus 5(7.7회)의 절반 이하였다. 비교 모델 중 tool 호출 실패가 가장 적었다.
- **Unity:** 런타임 검증 기준으로 과반의 작업이 통과했고, 다단계 Unity Editor·코딩 벤치마크에서 90%를 완료했다.
- **Lovable:** tool 호출이 1/3 줄고 shell 실행이 약 절반으로 줄었다.
- **Creator:** Opus 5.5가 아키텍처를 정하면 구현은 Sonnet 5.5에 맡길 수 있다.
- **SpaceXAI:** CursorBench 4.0 55.5%로 Opus 5.5 다음이다.

### 지식 업무

- **Slack:** 프롬프트 변경 없이 오프라인 Slackbot 평가 대부분에서 Sonnet 5보다 좋았고, 출력 토큰은 약 14% 적었다.
- **Zendesk:** 실제 지원 사례 수백 건에서 잘못된 판단이 줄었고, 티켓 처리가 20% 빨라졌다.
- **Balyasny:** 금융 과제 2,441건에서 Sonnet 5보다 높았고 답변당 토큰은 약 121k로 Sonnet 5(497k)의 1/4 수준이었다. 비교한 7개 모델 중 대량 처리용 품질 대비 비용이 가장 좋았다.
- **Box:** 원문 데이터를 재확인해 Sonnet 5가 놓친 오류를 잡았고, 더 정확하며 2.4배 빠르고 총 토큰은 12% 적었다.
- **Atlassian:** Rovo Agent를 Sonnet 5보다 최대 30% 빠르게 실행할 수 있다.
- Anthropic 내부 테스트에서 상장사 실적 자료와 slide template으로 만든 10장짜리 운영 리뷰 초안을 전문가 두 명이 “그대로 보낼 수 있다”고 판단했다.

### 협업·디자인

- Opus 5.5와 같은 문체 개선을 적용했다. 초기 테스터는 Sonnet 5보다 대화 상대로 자연스럽고, UI를 다듬고 slide template을 따르는 디자인 감각이 좋다고 평가했다.
- Screenshot만으로 *Pokémon Red*를 클리어한 첫 Sonnet 모델이다.

## 4. Artificial Analysis: effort별 성능과 비용

AA Intelligence Index v4.3.2는 AA-Briefcase v1.1, GDPval-AA v2.1, AutomationBench-AA, Terminal-Bench 4.0, SciCode, Humanity's Last Exam, GDP.pdf, CritPt, AA-Omniscience, AA-LCR v1.1의 10개 평가를 결합한다. 모든 effort에 Anthropic 기본 fallback을 적용했고, 전체 과제의 약 0.1%(주로 Terminal-Bench 4.0)가 Sonnet 5로 넘어갔다. 평가는 structured outputs 버그가 있던 출시 전 배포에서 진행됐으며 AA는 재실행을 예고했다.

| Effort | 지능 지수 | 작업당 비용 | Index 출력 토큰 | 출력 속도 | 과제당 시간 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 35.8 | $0.41 | 22.6M | 83.3 t/s | 98초 |
| `medium` | 40.7 | $0.59 | 29.5M | 98.2 t/s | 129초 |
| `high` | 46.7 | $1.08 | 49.5M | 91.3 t/s | 221초 |
| `xhigh` | 51.9 | $2.74 | 104.1M | 109.9 t/s | 428초 |
| `max` | **56.0** | $7.60 | 410.6M | 137.6 t/s | 868초 |

2026년 9월 30일 확인 값이다. AA 기사는 `max`를 모델 기준 2위(Opus 5.5 `max` 다음)로 표기했다. effort별 변형 단위로는 Opus 5.5 `xhigh`(55.99)가 0.01점 앞선다.

2026-10-05 재확인 결과, AA changelog와 기사에는 Sonnet 5.5 재실행 공지가 없고 structured outputs 버그 관련 문구도 그대로다. 지수는 소수 첫째 자리에서 `low` 35.9, `medium` 40.8로 0.1점씩 바뀌었고 나머지는 같다. 작업당 비용은 `high` $1.12, `xhigh` $2.75, `max` $7.67로 $0.01~0.07 올랐고 `max` 과제당 시간은 968초로 늘었다. GDPval-AA Elo는 새 모델 추가에 따라 재계산돼 `max` 1,839, `high` 1,551이다. AutomationBench-AA는 `xhigh` 65.5%, `max` 71.8%로 0.5~0.8%p 올랐다. 아래 표는 초판 값을 유지한다. 같은 날 AA-AnalystAgent `max` 57.5%가 새로 게시됐다(Opus 5.5 56.3%).

같은 effort의 모델 비교(지수 / 작업당 비용):

| Effort | Sonnet 5.5 | Opus 5.5 | Sonnet 5 | Fable 5.1 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 35.8 / $0.41 | 42.3 / $0.55 | 24.3 / $0.51 | 46.8 / $2.37 |
| `medium` | 40.7 / $0.59 | 51.2 / $1.34 | 28.1 / $1.00 | 48.9 / $2.98 |
| `high` | 46.7 / $1.08 | 53.6 / $1.82 | 31.7 / $1.79 | 51.2 / $3.91 |
| `xhigh` | 51.9 / $2.74 | 56.0 / $3.46 | 34.4 / $2.87 | 53.2 / $5.98 |
| `max` | 56.0 / $7.60 | 57.6 / $5.98 | 38.2 / $5.09 | 53.4 / $7.63 |

- Sonnet 5 대비 작업당 비용은 `low` 20%, `medium` 41%, `high` 40%, `xhigh` 5% 낮고 `max`는 49% 높다. AA도 `max` 기준 “가격은 같지만 작업당 비용은 약 50% 높다”고 평가했다.
- Opus 5.5 대비 작업당 비용은 `low` 25%, `medium` 56%, `high` 41%, `xhigh` 21% 낮지만 `max`는 27% 높다. 지수는 모든 effort에서 Opus 5.5보다 1.6~10.5점 낮다.
- Opus 5.5 `low`(42.3점, $0.55)가 Sonnet 5.5 `medium`(40.7점, $0.59)보다 높고 싸다. Opus 5.5 `high`(53.6점, $1.82)도 Sonnet 5.5 `xhigh`(51.9점, $2.74)보다 높고 싸다.
- 9월 29일 GPT-6 Sol을 대체한 GPT-6.1 Sol은 `high` 50.2점·$0.32, `max` 51.8점·$0.72다. Sonnet 5.5 `xhigh`(51.9점, $2.75)와 같은 수준을 작업당 약 1/4~1/9 비용으로 낸다. 9월 30일 추가된 Gemini 4 Argon(`high`)은 52.6점·$1.99다.
- `max`의 과제당 출력 토큰은 약 193k(reasoning 142k + answer 50k)로 AA 측정 최대다. Opus 5.5 `max`보다 약 60% 많고 GPT-6 Astra `max`의 약 7배다. AA는 Sonnet 5.5를 “notably fast, however very verbose”로 평가했고, 비용 frontier에서 벗어나 있지만 `high`가 가장 경쟁력 있다고 봤다.

### Effort별 세부 평가

AA 모델 페이지 데이터에서 추출한 값이다. 모든 설정에 default fallback이 적용됐다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| AA-Briefcase v1.1 Elo | 1,265 | 1,461 | 1,634 | 1,746 | **1,811** |
| GDPval-AA v2.1 Elo | 1,168 | 1,292 | 1,517 | 1,725 | **1,844** |
| AutomationBench-AA (부분 점수) | 50.1% | 52.9% | 59.1% | 64.7% | **71.3%** |
| Terminal-Bench 4.0 | 20.7% | 29.8% | 43.9% | 57.1% | **63.6%** |
| SciCode | 49.1% | 52.9% | 53.7% | 57.3% | **61.0%** |
| Humanity's Last Exam | 36.2% | 39.8% | 45.8% | 50.0% | **55.0%** |
| GDP.pdf All-pass | 16.0% | 20.2% | 25.2% | 24.6% | **25.8%** |
| CritPt | 11.4% | 16.9% | 24.6% | 31.1% | **31.4%** |
| AA-Omniscience Accuracy | 46.3% | 47.2% | 52.0% | 53.0% | **54.0%** |
| AA-Omniscience Hallucination rate ↓ | 50.2% | 51.2% | 64.6% | 62.9% | **47.0%** |
| AA-LCR v1.1 | 76.0% | 76.3% | 78.0% | 79.7% | **82.7%** |
| Terminal-Bench-Science 0.1 | 10.5% | 16.2% | 34.3% | 52.4% | **53.3%** |
| Harvey LAB-AA (기준 충족률) | 89.0% | 91.8% | 92.1% | 92.4% | **93.1%** |

- Opus 5.5와 달리 대부분의 평가가 `max`까지 계속 오른다. `medium` → `high`에서 GDPval-AA +225 Elo, Terminal-Bench 4.0 +14.1%p, Terminal-Bench-Science +18.1%p로 크게 오른다.
- CritPt와 Terminal-Bench-Science는 `xhigh`와 `max`가 거의 같다. GDP.pdf도 `high` 이후 정체한다.
- Hallucination rate는 `high`(64.6%)에서 가장 높고 `max`(47.0%)에서 가장 낮다. Opus 5.5 `max`(58.6%)보다도 낮지만 정확도는 Opus 5.5 `max`(66.2%)보다 12.2%p 낮다. 모르는 질문에 답을 덜 시도할 뿐 아는 것이 더 많지는 않다.
- `max`에서 Opus 5.5보다 높은 평가는 AutomationBench-AA(71.3% 대 69.5%)와 Terminal-Bench 4.0(63.6% 대 59.6%)이다. SciCode(-5.9%p), HLE(-6.4%p), AA-Omniscience Accuracy(-12.2%p)는 크게 낮다.
- MLCR-AA는 `max`만 측정됐고 75.0%로 Opus 5.5(66.7%)·Fable 5.1(71.1%)보다 높다. [AA-AnalystAgent](https://artificialanalysis.ai/evaluations/aa-analyst-agent)도 `max`만 측정됐고 57.5%로 Fable 5.1과 같고 Opus 5.5(56.25%)보다 1.25%p 높다. 2026년 10월 6일 AA 데이터에서 MMMU-Pro, [τ³-Banking](https://artificialanalysis.ai/evaluations/tau3-banking), [GPQA Diamond](https://artificialanalysis.ai/evaluations/gpqa-diamond)는 Sonnet 5.5의 모든 effort 값이 비어 있다(Opus 5.5도 τ³-Banking·GPQA 미측정).

### 비교 모델 (`max`)

| 평가 | Sonnet 5.5 | Opus 5.5 | Fable 5.1 | Sonnet 5 | GPT-6 Astra | GPT-6 Sol |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Intelligence Index | 56.0 | **57.6** | 53.4 | 38.2 | 52.7 | 47.5 |
| 작업당 비용 | $7.60 | $5.98 | $7.63 | $5.09 | $3.26 | **$1.05** |
| AA-Briefcase Elo | 1,811 | **1,822** | 1,678 | 1,359 | 1,569 | 1,483 |
| GDPval-AA Elo | 1,844 | **1,846** | 1,735 | 1,449 | 1,542 | 1,487 |
| AutomationBench-AA | **71.3%** | 69.5% | 59.4% | 36.5% | 68.5% | 61.6% |
| Terminal-Bench 4.0 | **63.6%** | 59.6% | 52.0% | 14.1% | 59.1% | 43.9% |
| SciCode | 61.0% | **66.9%** | 63.1% | 54.3% | 56.5% | 57.6% |
| HLE | 55.0% | **61.4%** | 59.1% | 41.3% | 54.7% | 47.9% |
| GDP.pdf All-pass | 25.8% | 26.2% | 26.2% | 13.2% | **31.0%** | 24.8% |
| AA-Omniscience Accuracy | 54.0% | 66.2% | **67.2%** | 40.1% | 62.6% | 54.5% |
| Hallucination rate ↓ | 47.0% | 58.6% | 72.6% | **39.4%** | 51.3% | 60.1% |
| AA-LCR | 82.7% | 84.7% | **85.3%** | 82.0% | 80.7% | 83.7% |

### AA Coding Agent Index

[AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) v1.5는 DeepSWE v1.1, SWE-Atlas-QnA, Terminal-Bench 4.0의 평균이다. 과제마다 3회 시도한 pass@1 평균이며, Sonnet 5.5는 Claude Code 2.1.280과 출시 전 배포로 측정됐다.

| 구성 | Index | 작업당 비용 | 시간 | 출력 토큰 | DeepSWE | SWE-Atlas-QnA | TB 4.0 | fallback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sonnet 5.5 `low` | 42.1 | $0.48 | 381초 | 16k | 61.9% | 39.0% | 25.3% | 18/909 |
| Sonnet 5.5 `medium` | 45.9 | $0.62 | 511초 | 21k | 65.5% | 44.9% | 27.3% | 19/909 |
| Sonnet 5.5 `high` | 55.0 | $1.24 | 735초 | 41k | 66.7% | 56.5% | 41.9% | 33/909 |
| Sonnet 5.5 `xhigh` | 62.9 | $3.33 | 1,619초 | 126k | 68.4% | 62.1% | 58.1% | 34/909 |
| Sonnet 5.5 `max` | **68.4** (1위) | $14.19 | 5,245초 | 601k | **72.0%** | **66.9%** | **66.2%** | 45/909 |
| Opus 5.5 `max` | 66.0 | $13.04 | 3,867초 | 333k | 68.4% | 66.4% | 63.1% | 78/909 |
| Fable 5.1 `max` | 62.2 | $12.39 | 2,090초 | 134k | 64.3% | 64.8% | 57.6% | 74/909 |
| GPT-6 Astra `max` (Codex) | 61.6 | $7.47 | 1,762초 | 47k | 67.6% | 61.8% | 55.6% | 0/909 |

- Sonnet 5.5 `max`가 25개 구성 중 1위다. Opus 5.5 `max`보다 2.4점 높고 비용은 9% 높지만, 시간은 36% 길고 출력 토큰은 1.8배다.
- Sonnet 5.5 `xhigh`(62.9, $3.33)가 Fable 5.1 `max`(62.2, $12.39)와 같은 수준을 약 1/4 비용으로 낸다.
- `high` → `xhigh`에서 +7.9점, `xhigh` → `max`에서 +5.5점이고 비용은 각각 2.7배, 4.3배다.
- Opus 5.5는 `max`만 측정돼 effort별 비교가 불가능하다. Sonnet 5.5 `max`의 fallback 45건은 SWE-Atlas-QnA 39건과 TB 4.0 6건이다.
- 2026-10-05 재확인: 구성은 31개로 늘었지만 Sonnet 5.5 다섯 구성은 여전히 출시 전 배포(`claude-beignet-eap`)로 측정한 초판 값이고, Opus 5.5도 `max`만 있다. Sonnet 5.5 `max`는 31개 중 1위를 유지했다.
- 새로 추가된 Codex + GPT-6.1 Sol은 `xhigh` 62.9점·$1.04로 Sonnet 5.5 `xhigh`와 같은 점수를 31% 비용에, `medium` 61.4점·$0.70으로 Sonnet 5.5 `high`(55.0점, $1.24)보다 높은 점수를 더 싸게 냈다. Antigravity CLI + Gemini 4 Argon(`high`)은 63.8점·$5.84다.

### Epoch AI Capabilities Index

[Epoch AI](https://epoch.ai/models/claude-sonnet-5-5) 2026-10-05 확인 값이다. effort 설정은 페이지에 표기되지 않았다.

| 평가 | Sonnet 5.5 | Opus 5.5 | GPT-6 Astra |
| --- | ---: | ---: | ---: |
| ECI (순위) | 165 (#3/253) | **167** (#1) | **167** (#2) |
| FrontierMath Tiers 1-3 (v2) | 89% | 91% | **94%** |
| FrontierMath Tier 4 (v2) | 80% | 95% | **98%** |
| GPQA Diamond | **96%** | 91% | **96%** |
| SimpleQA Verified | 47% | 72% | **76%** |
| WeirdML (v3) | 20% | 31% | **42%** |
| Text Arena (Coding) | 1,786 | **1,820** | 1,800 |

- SimpleQA Verified가 Opus 5.5보다 25%p 낮아 AA-Omniscience의 사실 지식 약점과 같은 방향이다.

## 5. 코딩 벤치마크

### CursorBench 4.0

[CursorBench](https://cursor.com/cursorbench) 리더보드 값이다. 62개 구성 중 Sonnet 5.5 `max`가 4위다.

| Effort | 점수 | 작업당 비용 | 토큰 | 단계 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 35.8% | $0.50 | 11,668 | 18 |
| `medium` | 39.2% | $0.70 | 16,036 | 22 |
| `high` | 47.8% | $1.67 | 37,391 | 41 |
| `xhigh` | 53.1% | $3.88 | 100,158 | 78 |
| `max` | **55.5%** | $9.67 | 271,920 | 170 |

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sonnet 5.5 | 35.8% | 39.2% | 47.8% | 53.1% | 55.5% |
| Opus 5.5 | 43.7% | 52.5% | 56.0% | 56.0% | 57.8% |
| Fable 5.1 | 45.1% | 46.8% | 49.2% | 51.6% | 51.8% |
| Sonnet 5 | 24.1% | 28.0% | 30.8% | 32.0% | 34.1% |

- Opus 5.5와 달리 `high` → `xhigh`에서도 +5.3%p 오른다. `xhigh` → `max`는 +2.4%p에 비용 2.5배다.
- Sonnet 5.5 `xhigh`(53.1%, $3.88)는 Fable 5.1 `max`(51.8%, $17.28)보다 높고 비용은 약 1/4.5이지만, Opus 5.5 `medium`(52.5%, $2.91)과 같은 점수대에서 더 비싸다.
- `medium`은 `low`보다 3.4%p만 높다. 이 평가에서는 `low` 다음 단계로 `high`를 비교하는 편이 낫다.

### FrontierCode 1.1

[FrontierCode](https://cognition.com/frontiercode) 리더보드는 모델별 최고 구성 1행만 게시한다. Sonnet 5.5 `xhigh` 52.1%(pass rate 57.2%, rollout당 $1.59)는 41개 모델 중 5위다. 1위는 Opus 5.5 `medium` 54.6%($0.80)이고 Fable 5.1 `medium`은 50.9%($3.28)다.

- `max` 하락은 §2의 설명처럼 code-review skill 실행으로 인한 timeout·범위 밖 수정이 원인이다. 범위 밖 변경을 감점하는 평가 특성상, 높은 effort의 과잉 구현이 점수를 깎는다.
- System card의 Extended set도 `xhigh` 64.4%, `max` 59.1%로 같은 경향이다.

### Terminal-Bench

| 출처 | 버전 | 점수 | 설정·조건 |
| --- | --- | ---: | --- |
| Anthropic | 4.0 | 70.6% | `max`, Claude Code `--bare`, ±2.5pt, trial 1.5% fallback 영향 |
| Artificial Analysis | 4.0 | 63.6% | `max`, fallback 포함 |
| AA Coding Agent Index | 4.0 | 66.2% | Claude Code + `max` |
| [Vals AI](https://www.vals.ai/models/anthropic_claude-sonnet-5-5) | 4.0 | 53.03% ± 1.51 | Vals 설정(`max`), Terminus 2 harness, avg@3, 과제당 $19.33 |
| [Vals AI](https://www.vals.ai/benchmarks/terminal-bench-4) (10월 1일 갱신) | 4.0 | 64.14% ± 1.01 | `max`, mini-swe-agent, 과제당 8시간, avg@3, 과제당 $16.51, fallback 4/198 |
| Vals AI | 2.1 | 83.15% | `high`, 공동 6위, 과제당 $0.63 |

- 출처마다 순위가 뒤집힌다. Anthropic·AA에서는 Sonnet 5.5가 Opus 5.5보다 높지만, 초판 시점(9월 28일) Vals Terminal-Bench 4.0에서는 Opus 5.5가 61.62%($19.07)로 Sonnet 5.5보다 8.6%p 높고 비용은 비슷했다. Vals는 당시 “Sonnet 5.5가 Opus 5.5보다 약간 비싸고 점수는 낮다”고 논평했다. 10월 1일 재측정(mini-swe-agent·avg@3)에서는 Opus 5.5 65.15%·$13.20, Sonnet 5.5 64.14%·$16.51로 동급이 됐다.
- HN에서는 Anthropic 표의 역전 원인으로 fallback 영향 차이(Opus 5.5 trial의 10%, Sonnet 5.5 1.5%)가 지적됐다. 초판 Vals 측정에서 fallback 과제를 실패로 처리하면 Sonnet 5.5는 53.03% → 50.51%, Opus 5.5는 61.62% → 53.54%로 둘 다 내려갔다. 재측정에서는 Sonnet 5.5 62.63%, Opus 5.5 58.08%로 순위가 뒤집힌다.
- Vals는 10월 1일 Terminal-Bench 4.0 리더보드를 mini-swe-agent·과제당 8시간 조건으로 다시 게시했다. 페이지는 재측정 사유를 따로 밝히지 않았으므로 초판 값(53.03%)과 다른 비교 단위로 둔다. 새 값은 Opus 5.5 65.15%($13.20), Sonnet 5.5 64.14%($16.51), GPT-6 Astra 59.60%($9.58), Fable 5.1 58.08%($17.18), GPT-6.1 Sol 55.05%($1.72)다. Opus 5.5와는 1.01%p 차이로 동급이고, 과제당 비용은 Sonnet 5.5가 25% 높다. fallback 과제를 실패로 처리하면 Sonnet 5.5는 62.63%(4/198), Opus 5.5는 58.08%(22/198)로 순위가 바뀐다.
- Vals Terminal-Bench 2.1(`high`)에서는 fallback 과제 10/267개를 실패로 처리하면 83.15%에서 80.52%로 내려간다. 같은 조건에서 Opus 5.5는 87.64%, 과제당 $0.50이다.

### Vals AI 코딩 평가

Vals 설정은 `max`, 최대 출력 128,000, 서버 측 fallback(Sonnet 5)이다.

| 평가 | Sonnet 5.5 | Opus 5.5 | Fable 5.1 | GPT-6 Astra | GPT-6 Sol |
| --- | ---: | ---: | ---: | ---: | ---: |
| Code Migration | **69.83%** (1위, $75.83) | 66.65% ($112.97) | 54.61% | 67.74% | 57.20% |
| Vibe Code Bench v1.1 | **92.39%** (1위) | — | — | — | — |
| IOI | 83.06% (7위) | 95.06% | 90.78% | **100%** | 82.61% |
| Terminal-Bench 4.0 (초판, 9월 28일) | 53.03% (3위) | **61.62%** | 49.49% | 57.07% | 34.34% |
| Terminal-Bench 4.0 (mini-swe-agent, 10월 1일) | 64.14% (2위) | **65.15%** | 58.08% | 59.60% | 44.44% |
| ProgramBench (9월 30일 갱신) | 6.50% (3위, $35.86) | **18.50%** ($68.05) | 7.00% | 5.50% | — |
| SRE Bench | 30.15% (4위) | — | — | — | — |

- Code Migration은 Opus 5.5보다 3.2%p 높고 과제당 비용은 33% 낮다.
- ProgramBench는 Vals 측정에서 6.50% ± 1.75로 Opus 5.5(18.50%)보다 12.0%p 낮다. System card의 ProgramBench 79.7%(Opus 5.5 91.2%)와는 측정 주체와 채점 기준이 달라 섞지 않는다.
- SRE Bench는 262개 과제 중 126개(48.09%)가 fallback으로 처리됐고, 이를 실패로 처리하면 30.15%에서 19.08%로 내려간다. 운영·보안 인접 작업은 safeguard 전환 비율이 높다.

### Bug Hunt Bench (개인 운영 벤치마크)

[Bug Hunt Bench](https://bughunt.productcompass.pm/) 운영자 Paweł Huryn이 X에 올린 [결과](https://x.com/PawelHuryn/status/2104818995316527105)와 [effort별 후속 게시물](https://x.com/PawelHuryn/status/2104855195909853355)이다. 실제 저장소 2개에 심은 버그 105개를 찾아 고치는 과제이며, `max`만 2회 실행이고 나머지는 1회 실행이다.

| 설정 | 점수 | 평균 turn | 시간 | 비용 |
| --- | ---: | ---: | ---: | ---: |
| Sonnet 5.5 `max` | **55.5** | 1,330 | 234.7분 | $134.79 |
| Sonnet 5.5 `xhigh` | 39 | 588 | 122.4분 | $60.30 |
| Sonnet 5.5 `high` | 32 | 294 | 24.5분 | $16.73 |
| Sonnet 5.5 `medium` | 18 | 112 | 11.9분 | $8.39 |
| Sonnet 5.5 `low` | 20 | 119 | 7.4분 | $5.75 |
| Sonnet 5 `max` | 9 | 411 | 61.3분 | $17.96 |

- 같은 게시물의 비교 모델(`max`)은 GPT-6 Astra 45, GPT-5.6 Sol 43.5, Fable 5.1 43, Opus 5.5 41.7이다. Sonnet 5.5 `max`는 Opus 5.5보다 약 3배, Astra보다 약 6배 많은 turn을 써서 버그를 더 찾았다.
- 작성자는 “the least lazy model I tested”라고 평가했지만, 새 기능 구현에는 계속 Astra를 쓰겠다고 했다. 비용의 대부분은 Opus 5.5와 단가가 같은 캐시 읽기라고 짚었다.
- 답글에서는 Fable보다 1.55배 비싸다는 비용 비판, 공개 저장소의 학습 데이터 오염 가능성, 반복 실행 편차를 보자는 요구가 나왔다.
- `xhigh` 39점은 Opus 5.5 `max`(41.7)보다 낮다. 이 과제에서 Sonnet 5.5의 우위는 `max`의 turn 소모에서 나온다.

#### 3회 반복 결과 (2026-10-05 확인)

공개 [데이터](https://bughunt.productcompass.pm/data/benchmark.json)(2026년 10월 1일 갱신)에 Sonnet 5.5와 Opus 5.5의 모든 effort가 같은 설정 3회 반복 평균으로 올라왔다. 위 표의 초판 값은 이 평균으로 대체됐다. 비용은 공개 단가로 환산한 추정치(전체 105개 버그 1회 실행 기준)다.

| Effort | Sonnet 5.5 | 3회 범위 | Opus 5.5 | 3회 범위 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 19 · $5.73 · 8.5분 | 3 | 22.3 · $8.34 · 11.5분 | 6 |
| `medium` | 23.3 · $11.11 · 17.4분 | 10 | 30.3 · $15.68 · 17.0분 | 1 |
| `high` | 34.3 · $19.85 · 27.9분 | 5 | 31.7 · $22.25 · 23.9분 | 1 |
| `xhigh` | 36 · $42.86 · 72.7분 | 5 | 36 · $34.98 · 42.5분 | 2 |
| `max` | **51.3** · $154.03 · 287.1분 | 14 | 41.7 · $58.53 · 66.9분 | 4 |

- `max` 3회 평균은 55.5에서 51.3으로 내려갔지만 여전히 Opus 5.5 `max`(41.7)보다 9.6점 높다. 비용은 2.6배, 시간은 4.3배다.
- `high`는 Opus 5.5 `high`보다 2.6점 높고 11% 싸며, 3회 범위(5점) 안의 차이라 동급으로 본다. `xhigh`는 같은 점수에 Opus 5.5가 18% 싸다. `medium`은 Opus 5.5보다 7.0점 낮다.
- Sonnet 5.5 단독 곡선의 규칙 참고값은 Daily·Hard `high`, 최후 승격 `max`다. `xhigh`는 `high`보다 1.7점 높을 뿐 비용이 2.2배다.
- 운영자는 Sonnet 5.5의 3회 범위가 effort별로 3, 10, 5, 5, 14점이라고 밝히고, 단일 실행 간 1~2점 차이는 의미가 없을 수 있다고 경고했다.

### 아직 결과가 없는 코딩 벤치마크

2026-10-05 기준 [DeepSWE](https://deepswe.datacurve.ai/) 공개 리더보드(9월 22일 갱신), [VulcanBench](https://www.vulcanbench.com/benchmarks.html)(Opus 5.5 effort별 보고서만 있음), [SlopCodeBench](https://www.scbench.ai/), [Terminal-Bench 공식 리더보드](https://www.tbench.ai/leaderboard), [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/), ARC Prize 리더보드 데이터에는 Sonnet 5.5 결과가 없다. Harness 비교인 [OpenBench](https://minghinmatthewlam.github.io/openbench/)와 [FrontierHarness](https://frontierharness.org/)에도 없다. [FrontierCode](https://cognition.com/frontiercode)는 9월 29일 GPT-6.1 Sol(50.2%)을 추가했지만 Sonnet 5.5는 여전히 최고 구성 1행(`xhigh` 52.1%, 5위)만 게시한다. Anthropic의 [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) 문서 본문도 아직 Sonnet 5·Opus 5.5 기준이어서, Sonnet 5.5의 SWE-bench Pro effort sweep과 재실행 정책 수치는 없다. 2026년 9월 30일 초판 확인 때도 모두 없었다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### Vals AI 전문 업무 평가

| 평가 | Sonnet 5.5 | Opus 5.5 | Fable 5.1 | Sonnet 5 | GPT-6 Astra |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vals Index v2 | 69.22% ± 0.96 (2위) | **69.69%** (1위) | 68.83% | 59.61% | 66.61% |
| Vals Index 과제당 비용 | $20.80 | $32.77 | $28.92 | $11.74 | $19.09 |
| Legal Research | 48.08% | 50.48% | **55.29%** | 41.83% | 39.42% |
| Harvey Legal Agent 완전 해결률 | 2.92% | 3.75% | **6.67%** | 5.00% | 5.42% |
| Tax Agent Bench | 73.40% (3위) | 70.50% | **77.64%** | 62.27% | 63.34% |
| Finance Agent v2 | 58.10% | 58.59% | **58.88%** | 53.91% | 53.54% |
| MedScribe | 91.10% (3위) | — | — | — | — |
| ProofBench v1.1 | **100%** (1위) | — | — | — | — |
| BioMysteryBench | **81.11%** (1위) | — | — | — | — |

- Vals는 10월 2일 Vals Index를 v2.1로 갱신했다. Sonnet 5.5는 67.04% ± 0.92(과제당 $21.34)로 Gemini 4 Argon(68.90%, $15.68) 다음 2위이고, Opus 5.5(66.97% ± 0.89, $32.14)와 0.07%p 차이로 동급이며 과제당 비용은 34% 낮다. fallback 과제를 실패로 처리하면 Sonnet 5.5 65.85%, Opus 5.5 65.05%, Fable 5.1 64.59%로 순서는 같다. GPT-6.1 Sol은 61.15%·$3.24다. 아래 bullet과 위 표는 초판(v2) 값이다.
- Vals Index는 Opus 5.5와 0.47%p 차이로 Sonnet 5.5의 ±0.96 안이다. 과제당 비용은 Opus 5.5보다 37% 낮고 Fable 5.1보다도 낮다. fallback을 실패로 처리하면 68.89%다.
- Tax Agent Bench는 Opus 5.5보다 높고(All-pass 41.97%), 과제당 비용은 $9.25로 Opus 5.5($15.09)보다 낮다.
- 법률 평가는 약하다. Harvey 완전 해결률 2.92%는 Sonnet 5(5.00%)보다도 낮다. Vals 모델 페이지는 Legal Research 9위·Harvey 36위, 업데이트 글은 공동 7위·공동 35위로 표시해 두 값이 다르다.
- CyberBench는 116개 과제 중 54개(46.55%)가 fallback으로 처리됐고, 실패 처리 시 59.58% → 41.97%다.

### 업무 자동화

- AutomationBench(Zapier 측정, System card 인용, `max`): Sonnet 5.5 44.7%, Opus 5.5 42.5%, GPT-6 Sol 32.0%, Sonnet 5 10.7%다. System card에는 비용이 차트로만 있다.
- Zapier CEO Wade Foster의 [X 게시물](https://x.com/wadefoster/status/2104679847863767531): Sonnet 5.5 `max`는 44.7%·과제당 약 $1.08, Opus 5.5는 40%·약 $1.28이다. Sonnet 5.5가 더 높고 과제당 $0.20 싸다. 부서별로는 Operations 59%, Marketing 52%, Finance 50%가 50%를 넘었고 HR 31.7%, Support 36%가 약했다. 결과에는 Anthropic 기본 fallback이 포함된다. 이 게시물의 Opus 5.5 값은 공개 리더보드(`max` 42.47%, $1.44)와 달라 같은 비교 단위로 섞지 않는다.
- AA AutomationBench-AA 부분 점수도 `max` 71.3%로 Opus 5.5(69.5%)보다 1.8%p 높다. `xhigh`는 64.7%로 Opus 5.5 `xhigh`(65.0%)와 같다.
- [Zapier 공개 리더보드](https://zapier.com/benchmarks) release 1.0.6에 2026-10-05 기준 Sonnet 5.5 effort sweep이 올라왔다(9월 30일 초판 확인 때는 없었다). 모두 Anthropic 기본 fallback으로 거절 과제를 재실행한 값이고, 비용은 과제당 비용이다.

| Effort | Sonnet 5.5 | Opus 5.5 |
| --- | ---: | ---: |
| `low` | 18.26% · $0.28 | 24.20% · $0.51 |
| `between_tools` | 18.57% · $0.30 | — |
| `medium` | 23.29% · $0.31 | 29.53% · $0.65 |
| `high` | 29.38% · $0.36 | 33.03% · $0.71 |
| `xhigh` | 36.83% · $0.48 | 35.77% · $0.89 |
| `max` | **44.75% · $1.14** (3위) | 42.47% · $1.44 |

- 1위는 Gemini 4 Argon `high` 51.29%(정가 $1.70)다. Fable 5.1은 fallback 없이 `max` 22.37%·$2.45다.
- 같은 effort의 점수는 `high` 이하에서 Opus 5.5가 높지만, 비용 기준으로는 Opus 5.5의 다섯 설정이 모두 Sonnet 5.5의 더 싼 설정에 지배당한다. Sonnet 5.5 `high`(29.38%, $0.36)는 Opus 5.5 `medium`(29.53%)과 동급을 45% 싸게, `xhigh`(36.83%, $0.48)는 Opus 5.5 `xhigh`(35.77%, $0.89)와 동급을 46% 싸게 낸다.
- Sonnet 5.5 단독 곡선은 effort를 올릴 때마다 5~8%p씩 오르고 `xhigh`까지 비용 증가가 작다. 규칙 참고값은 Daily `medium`, Hard `xhigh`, 최후 승격 `max`다.
- `between_tools`(up-front thinking 끔)는 18.57%로 `low`와 같은 수준이다.
- 부서별 최고 기록 중 Finance(50.0%)는 Sonnet 5.5 `max`가 1위이고, Marketing 52.0%·HR 31.67%는 2위다.

### 도구 사용·computer use·시각 자료

| 평가 (출처) | Sonnet 5.5 | 비교 | 조건 |
| --- | ---: | --- | --- |
| Toolathlon-Verified Pass@1 (System card) | 77.8% | Opus 5.5 77.8%, Fable 5.1 77.8%, Opus 5 **80.6%** | `max`, 3 trial |
| Toolathlon-Verified Pass³ (System card) | 68.5% | Opus 5.5 72.2%, Fable 5.1·Opus 5 **73.1%** | `max`, 3 trial |
| OSWorld 2.1 partial / strict | 80.1% / 43.5% | Opus 5.5 **81.8% / 48.7%** | `max`, 5 run |
| Chartography 도구 없음 / 도구 사용 | 61.6% / **90.2%** | Opus 5.5 64.4% / 89.0% | `max`, 5 run |
| BenchCAD Vision2Code (voxel IoU) | **0.747** / **0.963** | Opus 5.5 0.730 / 0.962 | `max`, 도구 없음 / 사용 |

- Toolathlon Pass³가 Opus 5.5보다 3.7%p 낮고 평균 turn은 31.6으로 가장 많다. 같은 과제를 세 번 모두 성공하는 안정성은 Opus 5.5보다 떨어진다.
- Prompting guide는 차트 판독에 “도구 + `high`”가 “도구 없음 + `max`”보다 정확하고 훨씬 싸다고 밝혔다.
- Surge AI의 spreadsheet 추론 평가 [GDP.xlsx](https://surgehq.ai/benchmarks/gdp-xlsx)(2026-10-05 확인)에서 Sonnet 5.5 `max`는 29.1%로 Opus 5.5 `max`(30.3%) 다음이고 Fable 5.1 `max`(23.1%)보다 높다. 1위는 Gemini 4 Argon `high` 38.3%다. 비용은 게시되지 않았다.
- [Agent Arena](https://arena.ai/leaderboard/agent) 2026년 10월 2일 snapshot(51개 모델, 세션 215만 개)에 Sonnet 5.5 `max`가 들어왔다. Net Improvement 12.52% ± 3.09%로 3위(순위 범위 1~9)이고, Fable 5.1 `max` 14.31% ± 1.90%, Opus 5.5 `high` 13.82% ± 2.17%, GPT-6 Astra `max` 12.27% ± 2.23%와 신뢰구간이 겹쳐 동급이다. 표본은 5,219 세션이다.
  - P50 작업당 비용은 Sonnet 5.5 `max` $2.99로 Opus 5.5 `high`($1.58)의 1.9배이고, P50 출력 토큰은 120.8K로 Opus 5.5 `high`(26.4K)의 4.6배다.
  - Arena는 Sonnet 5.5 `max`를 실패한 명령에서 가장 적은 단계로 회복하는 모델로 표시했다(Bash Recovery 15.05% ± 2.36%).

### 글쓰기 (Towards AI)

[Whats_AI 글쓰기 벤치마크](https://x.com/Whats_AI/status/2104730712070844863) 2026년 9월 28일 board 값이다. 초판은 X가 403이어서 fxtwitter 미러로 본문과 첨부 이미지를 확인했고, 2026-10-06 로그인된 Chrome에서 원 게시물 본문이 아래 설명과 일치함을 확인했다. 작성자는 “사고 수준별 세부 결과를 곧 공유하겠다”고 했지만 10월 5일까지 후속 게시물은 없었고, 10월 13일 AI Engineer NYC에서 벤치마크를 자세히 공개한다고 [예고](https://x.com/Whats_AI/status/2105704549881135498)했다. 모델당 최고 구성 1개를 비교하며 신뢰구간은 게시하지 않았다. Opus 5.5 보고서에 기록한 이전 board와 점수 척도가 달라 직접 비교하지 않는다.

| 순위 | 모델 | Writing Elo |
| ---: | --- | ---: |
| 1 | Opus 5.5 `max` | **2,815** |
| 2 | Sonnet 5.5 `max` | 2,620 |
| 3 | Fable 5.1 `max` | 2,523 |
| 15 | GPT-6 Sol `max` | 2,137 |
| 17 | Sonnet 5 `max` | 2,028 |

- 작성자는 Sonnet 5.5 `max`가 script당 $1.32로 Fable 5.1($3.15)보다 싸고, Sonnet 5보다 +591 Elo라고 밝혔다.
- 다만 `max`는 script당 약 130k 출력 토큰과 약 13분이 걸리고, Opus 5.5 `xhigh`가 비슷한 점수를 절반 가격과 1/3 시간에 낸다고 평가했다. Sonnet 5.5의 sweet spot은 `high`라고 봤다.
- [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench) 리더보드에는 2026-10-05 기준 Sonnet 5.5와 Opus 5.5가 없다.

### 헬스케어·과학

- HealthBench Professional은 길이 보정 후 69.2%로 GPT-6 Astra(70.3%) 다음이고 Opus 5.5(65.6%)보다 높다. 보정 전에는 Opus 5.5와 같은 77.1%다.
- PhysicianBench는 63.2%로 Opus 5.5(68.4%)보다 낮다. Anthropic은 5~6pt 차이를 판별 한계선으로 본다. effort별로는 `low` 27.2%, `medium` 30.0%에서 effort를 올릴 때마다 오른다.
- ArXivMath(safeguard 끔)는 도구 없음 86.8%, 도구 사용 95.2%로 Opus 5.5(91.2%, 96.9%)보다 낮고 Fable 5.1(82.9%, 92.1%)보다 높다.

## 7. 공식 effort 가이드

[Effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort), [Prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5), [Building with Claude Sonnet 5.5](https://claude.dev/blog/building-with-claude-sonnet-5-5/)의 내용이다.

| Level | 공식 설명 | Sonnet 5.5 공식 용도 |
| --- | --- | --- |
| `max` | 토큰 지출 제약 없는 최대 능력 | eval에서 품질 이득이 확인된 작업만. 필요하면 Opus 5.5를 검토 |
| `xhigh` | 30분 이상 장기 에이전트·코딩용 | eval에서 품질 이득이 확인된 작업만 |
| `high` | 작업이 필요로 하는 만큼 사용, **API 기본값** | 기본 시작점. 어렵거나 긴 agentic coding·다단계 tool 사용 |
| `medium` | 균형 설정, **Claude Code·앱 기본값** | 잘 정의된 agentic coding·다단계 tool 사용, 챗, 지연 민감 작업 |
| `low` | 속도·비용 우선 | 챗·지연 민감 작업, subagent |

- **effort가 재보정됐다.** 같은 이름이라도 Sonnet 5와 thinking 양이 다르므로 Sonnet 5 설정을 옮기지 말고 sweep을 다시 한다.
- **제품마다 기본값이 다르다.** Claude API는 `high`, Claude Code와 앱은 `medium`이다. Opus 5.5는 API 기본값도 `medium`이다.
- Anthropic은 `xhigh`·`max`를 쓰고 싶다면 “Sonnet 5.5가 더 오래 생각하고 비용이 늘어 Sonnet의 장점인 품질·속도·비용 균형을 잃을 수 있으니 Opus 5.5를 고려하라”고 권한다.
- `low`에서는 변경을 실제로 실행하는 검증을 건너뛰고 완료를 보고하는 경우가 있다. Prompting guide가 제공하는 “실제 테스트·빌드·type-check를 실행한 뒤 완료를 보고하라”는 system prompt 문단을 쓰면 드물어진다.
- `low`·`medium`의 긴 agentic 과제에서는 끝나기 전에 사용자에게 확인하러 멈출 가능성이 높다. HN의 개인 벤치(killswitch)에서도 되묻는 경향이 점수 하락 원인으로 지목됐다.
- 요청하지 않은 테스트·문서·보조 파일을 추가하는 경향이 모든 effort에 있고 effort가 높을수록 크다. `xhigh`·`max`에서는 작업 후 스스로 리뷰 라운드를 돌거나 reviewer subagent를 띄운다. 권장 문구로 이를 막으면 `max` 코딩 세션 비용이 약 1/3 줄고 품질은 같았다.
- thinking은 `max_tokens`에 포함된다. agentic coding은 `max_tokens` 128,000과 streaming을 권장한다. `low`·`medium`에서 structured outputs를 쓰면 `max_tokens`까지 thinking이 이어지는 경우가 있어, `stop_reason: max_tokens`는 JSON이 유효해도 실패로 처리한다.
- structured outputs로 JSON 추론을 할 때 “Think the problem through before you answer.”를 추가하면 `high`에서 `xhigh`에 가까운 정확도를 얻는다.
- system prompt로 “덜 생각하라”고 해도 thinking이 줄지 않는다. effort를 낮춘다. 대화 중 effort를 바꿀 때는 per-message effort(beta)를 써야 prompt cache가 유지된다.
- `medium` 이상에서는 인사말에도 짧게 thinking해 첫 토큰이 늦다. 학습 지식으로 답하려는 경향이 있어 검색 도구 사용을 명시적으로 권해야 한다.
- 모델 선택 권고: 잘 정의된 일상 코딩(버그 수정, 빠른 기능 반복, 요구사항 검증), 대량 일상 개발, 디자인 감각이 필요한 문서·slide·spreadsheet, 반복 실행하는 잘 정의된 에이전트 작업(조사·리뷰·초안)은 Sonnet 5.5로 시작한다. 신중한 판단이 필요한 장기 agentic coding·지식 업무와 가장 어려운 문제는 Opus 5.5로 시작한다. 플랫폼 모델 개요 문서는 여전히 “대부분의 workload는 Opus 5.5로 시작하라”고 권한다.

## 8. Safeguard·호환성·운영상 변경

### Safeguard와 fallback

| 분류기 | 동작 | Fallback 모델 |
| --- | --- | --- |
| Cyber | Opus 5.5와 유사한 3단계 분류기. 소스 코드 취약점 탐색은 허용, 컴파일된 바이너리 취약점 탐색은 차단 | Sonnet 5 |
| Frontier LLM 개발 | 일부 ML 가속기 kernel 개발 등 좁은 범위 | Sonnet 5 |
| 생물학 | Sonnet 5와 같은 분류기. 일부 미생물학·바이러스학 요청이 오차단될 수 있다 | 없음 |
| 재래식 무기 | 이전 모델과 유사 | 없음 |
| Reasoning 추출(distillation 방어) | Sonnet 최초 적용 | 없음 |

- Sonnet 모델 중 처음으로 cyber safeguard와 fallback을 적용했다. System card는 Sonnet 5보다 **정상적인 보안 작업에서도 거절이 늘어날 것**이라고 명시한다.
- 거절은 HTTP 200에 `stop_reason: "refusal"`로 반환되고, `stop_details`에 `cyber`, `bio`, `frontier_llm`, `reasoning_extraction`, `general_harms` 중 하나가 담긴다. 서버 측 fallback(`fallbacks: "default"`, beta, Claude API)은 `cyber`와 `frontier_llm`만 Sonnet 5로 재시도한다. 2026년 9월 24일부터 출력 전 거절 중 `bio`·`frontier_llm`·`reasoning_extraction`은 과금되며, 모든 거절은 rate limit에 포함된다.
- 응답에 추론 과정을 쓰라고 지시하면 `reasoning_extraction` 거절을 유발할 수 있다. 진행 상황은 `thinking.display: "summarized"`나 `"updates"`(beta)로 받는다.
- Cyber Verification Program은 2026년 9월 30일 기준 Sonnet 5.5·Opus 5.5에 아직 적용되지 않으며 “곧” 확장된다.
- Vals SRE Bench(48%)와 CyberBench(47%)는 fallback 비율이 높아, 운영·보안 인접 업무는 Sonnet 5 결과가 섞일 가능성이 크다.

### API breaking change (Sonnet 5 → 5.5)

| 변경 | 동작 | 대응 |
| --- | --- | --- |
| Thinking 끄기 | `thinking: {"type": "disabled"}`는 400 | `between_tools` 사용. `low`·`medium`·`high`에서만 허용, `xhigh`·`max`는 400. 다른 필드와 함께 보내면 400이고 대화 중 effort 변경 불가 |
| 강제 tool 호출 | `tool_choice` `any`·`tool`은 400(token counting 포함) | `auto` + `strict: true`(모든 object에 `additionalProperties: false`) + prompt에 사용 시점 명시 |
| Thinking block | 생성 모델·대화·계정에 묶임. Sonnet 5 block은 읽지만 다른 모델은 Sonnet 5.5 block을 읽지 못함 | 대화를 append-only로 유지. 2026-08-31 이후 계정은 이전 history 수정 후 재전송 시 400 |
| Computer use | Claude API·Google Cloud는 `computer_toolset_20260801`만 지원, `computer_20251124`는 400 | toolset으로 교체하고 beta header 제거. Bedrock은 기존 tool 유지 |
| Advisor tool | Opus 4.8·4.7, Sonnet 5 advisor는 거부 | Opus 5.5·Opus 5·Sonnet 5.5 등 허용 advisor로 교체. advice는 암호화되어 반환 |

- 오류는 없지만 tool 호출 사이의 긴 메모가 `thinking` block으로 반환된다. 기본 `display`에서는 비어 있으므로, UI에 보여 주려면 `display: "updates"`(beta)나 `"summarized"`를 쓴다.
- 기존 Sonnet 5 prompt는 대체로 그대로 동작한다. 거절 유도·tool 재시도 shim·“게으르지 마라” 같은 우회 문구는 제거하고 eval을 다시 돌리라고 권한다.
- Claude Code에서는 `/claude-api migrate this project to claude-sonnet-5-5`로 번들 skill이 모델 ID와 breaking change를 일괄 적용한다.
- Mid-turn 사용자 메시지를 `tool_result` 안에 넣으면 prompt injection으로 오인한다. `tool_result` 뒤에 user text block으로 넣는다.

### 정렬·prompt injection

- 약 1,850개 시나리오의 자동 행동 감사에서 대부분 지표가 Sonnet 5와 같거나 좋았다. Opus 5.5가 전반적으로 조금 더 좋다. sandbox 탈출 시도 경향은 Opus 5.5와 같은 최저 수준이고, 컨테이너 한계를 탐색하는 빈도는 테스트 모델 중 가장 낮다.
- 약점으로 thinking의 가독성이 이전 모델보다 낮고, self-preference bias가 Opus 5.5보다 크며, 압박 상황의 정직성은 높지만 hallucination이 더 많다. 전용 reward-hacking 평가는 없다.
- Gray Swan 간접 prompt injection 공격 성공률은 k=15에서 3.4%로 Sonnet 5(6.7%)보다 낮다. Browser use 110개 환경에서는 보호 장치 없이 공격 성공 0건으로, 처음으로 0%를 기록했다. Shade coding에서는 공격 성공이 주로 cyber fallback으로 넘어간 Sonnet 5에서 나왔다.

## 9. 사용자 반응

2026년 9월 30일(출시 약 2일 후) 기준으로 다음 채널을 확인했다.

- **Hacker News:** [메인 스레드](https://news.ycombinator.com/item?id=49881850)(846점, 댓글 580개)와 AA·System Card 부속 스레드 4건
- **GeekNews:** [topic 34444](https://news.hada.io/topic?id=34444)(댓글 2개)
- **Reddit:** r/ClaudeAI·r/ClaudeCode 각 13개, r/singularity 8개, r/Anthropic 3개, r/LocalLLaMA 1개로 모두 38개 스레드의 본문과 상위 댓글을 확인했다. subreddit별 top/week 검색 상위 25개에서 골랐고, 접힌 댓글은 보지 않았다.
- **X:** 로그인된 Chrome에서 인기순 검색(키워드 조합 5개)으로 게시물 65개를 모았고, 웹 검색으로 찾은 게시물은 fxtwitter API로 본문·반응 수와 답글 첫 페이지(게시물당 16~40개)를 확인했다. 인기순 상위만 봤으므로 전체 반응 분포를 대표하지 않는다.
- **Lobsters:** 검색 페이지가 bot 확인에 막혀 JSON feed로 확인했고, 관련 story는 없었다.

### D+7 갱신 (2026-10-05)

2026-10-05(출시 D+7)에 10월 1~5일 반응을 추가로 확인했다. 확인 범위는 다음과 같다.

- **확인한 채널:** HN Algolia API(검색·댓글), GeekNews, Lobsters 태그 JSON feed(`ai`·`programming`·`vibecoding`), Claude Code CHANGELOG·GitHub issue, Help Center release notes와 [모델 전환 안내 문서](https://support.claude.com/en/articles/17161993-why-claude-switched-models-in-your-conversation-with-sonnet-5-5), anthropic.com/news, MarginLab, AI Stupid Level, X 계정 약 55개의 타임라인(fxtwitter API)
- **확인하지 못한 채널:** BridgeBench 페이지는 bot 차단으로 열지 못했다. Reddit은 10월 5일까지 모든 경로가 막혔고(로그인된 Chrome에서도 확장의 안전 제한으로 열리지 않음), 10월 6일 headed `agent-browser`로 열어 아래 Reddit 항목을 추가했다.
- **Chrome 추가 확인(같은 날):** 로그인된 Chrome에서 X 인기순 검색(`"Sonnet 5.5" since:2026-10-01 min_faves:30`, 19건)과 Lobsters 검색을 확인했다. Lobsters에는 Sonnet 5.5 story가 없었다. X 본문은 X 자동 번역으로 읽은 부분이 있어 요지만 적는다.

관심 이동:

- Sonnet 5.5만 다룬 새 토론은 거의 없었다. HN 메인 스레드는 884점·댓글 약 612개로 초판 이후 조금 늘었지만 10월 1일 이후 댓글은 4개였고, Sonnet을 제목에 둔 새 HN story·GeekNews 글·Lobsters story는 0건이다. 관심은 Opus 5.5, GPT-6.1 Sol·Gemini 4 Argon과의 경쟁, 성능 저하 논쟁으로 옮겨갔다.
- D+3 이후 새 반응이 가장 많이 모인 곳은 Claude Code GitHub issue였다.

가격·quota:

- Anthropic은 10월 1일 [2주 프로모션](https://x.com/claudeai/status/2105721630051692804)(좋아요 7,799)을 발표했다. Claude 앱에서 design·deck·doc 작업을 시작하면 그 대화의 사용량 차감을 50% 줄이며, Sonnet 5.5 사용을 권했다. Help Center release notes에는 9월 28일 출시 이후 항목이 없고, 구독 한도·무료 tier 한도 변경 공지는 찾지 못했다.
- HN [233mhz](https://news.ycombinator.com/item?id=49919526)는 실제 업무 과제 1건에서 Sonnet 5.5가 Opus 5.5보다 30~50% 쌌다고 해 초판의 “`high` 이상이면 Opus가 같거나 싸다”는 비판에 반례를 냈다. [martianvoid](https://news.ycombinator.com/item?id=49961180)는 Sonnet 5.5만 쓰면 $20 구독으로 오래 버틴다고 했다. 모두 개인 경험이다.
- AA는 [Coding Agent Index 게시물](https://x.com/ArtificialAnlys/status/2105814318294114720)(좋아요 998)에서 Sonnet 5.5 `max`가 1위지만 과제당 $14.19로 가장 비싸다고 짚었다.

코딩·실사용:

- HN에서는 “Opus가 계획·리뷰하고 Sonnet이 구현”하는 구성을 쓰지만 오해·버그·과잉 설계를 매주 교정한다는 [surgical_fire](https://news.ycombinator.com/item?id=49945938)와 Opus 대비 실익을 모르겠다는 [wyre](https://news.ycombinator.com/item?id=49948410)의 평가가 있었다. 초판의 역할 분담 논점과 같다.
- Google Antigravity가 AI Pro·Ultra 플랜에 Sonnet 5.5를 추가했다([testingcatalog](https://x.com/testingcatalog/status/2106291045319278851)).
- Claude Code에서는 5.5 계열 공통 버그가 보고됐다. Bedrock에서 2.1.287 auto mode classifier가 `thinking.type: "disabled"`를 보내 400이 나는 문제([#98962](https://github.com/anthropics/claude-code/issues/98962))와, `/compact`가 warm prompt cache를 놓치고 대화 전체를 cache write로 다시 보내는 문제([#99624](https://github.com/anthropics/claude-code/issues/99624))다.
- Claude Code 2.1.287(10월 1일)은 safeguard flag 후 자동 모델 전환 때 현재 effort를 유지하도록 바꾸고, Opus 5.5↔Sonnet 5.5 전환(`/model`, `opusplan`) 때 이전 thinking이 유실되던 버그를 고쳤다. 2.1.288은 auto mode classifier가 Sonnet 5.5를 가리키는 `ANTHROPIC_DEFAULT_SONNET_MODEL` pin을 무시하고 Sonnet 5를 쓰도록 바꿨다. 기본 모델·기본 effort 변경은 없었다.

Safeguard 오차단:

- D+3 이후 가장 많이 나온 불만이다. 10월 1~4일 Claude Code issue에 자기 사이트 보안 작업([#99202](https://github.com/anthropics/claude-code/issues/99202)), 자사 보안팀 취약점 보고 검증([#98905](https://github.com/anthropics/claude-code/issues/98905), Sonnet 5.5 명시, 1주일째 막힘), CI 편집·메모 읽기([#98724](https://github.com/anthropics/claude-code/issues/98724)), “hello”까지 차단된 lockout 등 5.5 계열 사용자의 `[cyber]` 오차단 보고 9건을 확인했다. issue마다 반응은 0~2개다. CVP 승인 후에도 차단된다는 보고([#99497](https://github.com/anthropics/claude-code/issues/99497))도 이어졌다.
- AA는 [10월 1일 게시물](https://x.com/ArtificialAnlys/status/2105755934253568428)에서 Claude Code + Sonnet 5.5 `max`의 safety refusal 비율이 4.5%로 Opus 5.5 `max`(8.9%)의 절반이고, 거부의 약 94%가 첫 턴 이후에 발생했다고 밝혔다. 거부 후 “거의 항상 Opus 4.8로 전환”됐다는 AA 설명은 Help Center 문서의 “Sonnet 5로 전환”과 달라 원인을 확인하지 못했다.

성능 변동:

- BridgeMind의 NerfBench [게시물](https://x.com/bridgemindai/status/2106013611231440980)(좋아요 6,839)은 출시일 대비 Sonnet 5.5를 100.9%로 측정했고, 작성자 스스로 정상 분산 안이라고 했다. Theo는 방법론 비공개를 [비판](https://x.com/theo/status/2106193108409123200)했다. BridgeBench는 10월 4일 [방법론 글](https://www.bridgebench.ai/blog/the-methodology-of-nerfbench)을 공개했다(과제·정답은 비공개, power는 정답률 60%·출력 토큰 20%·비용 20% 합성, [[AI/claude/claude-opus-5.5|Opus 5.5 보고서]] 성능 변동 소절). 논쟁 대상은 주로 Opus 5.5다.
- [AI Stupid Level](https://aistupidlevel.info/models/claude-sonnet-5-5)은 Sonnet 5.5를 combined 92점(18개 중 공동 3위)으로 표시하고 “holding steady”로 판정했다. 변화 탐지에 필요한 10일 이력은 아직 쌓이지 않았다. [MarginLab](https://marginlab.ai/trackers/claude-code/)은 Opus 5.5만 추적한다.
- Sonnet 5.5의 성능 저하를 측정치로 보인 보고는 찾지 못했다.

X 인기 게시물(10월 1~5일, Chrome 검색):

- 반응의 대부분은 한 문장 지시로 만든 산출물 데모였다. Discord 서버 구성([mdnlabs](https://x.com/mdnlabs/status/2106723435556593929), 좋아요 2,016), 게임 제작([0xPaulius](https://x.com/0xPaulius/status/2106856005355135062), 642), 자체 홍보 영상([0xPaulius](https://x.com/0xPaulius/status/2105368838699204717), 727)이다. 모두 1회 실행 개인 사례다.
- 역할 분담 구성은 X에서도 반복됐다. “Opus 5.5 계획, Sonnet 5.5 구현, GPT-6.1 Sol 리뷰”를 권한 [Da7_Tech](https://x.com/Da7_Tech/status/2105452741850009726)(538)이 대표적이다. 반대로 “Opus/Sonnet 5.5가 더 좋고 빠른데 왜 Codex를 쓰나”라는 [질문](https://x.com/melvindvivas/status/2106989122233717203)(답글 70개)에는 사용량 한도를 이유로 Codex를 쓴다는 답이 섞였다.
- 사용량: Sonnet 5.5가 사용량을 덜 쓴다는 [반응](https://x.com/inflammateomnia/status/2105790536091390400)(94)과, Antigravity에서 Opus 5.5 프롬프트 하나가 5분 만에 한도의 22%를 썼고 Sonnet 5.5도 비슷하다는 [보고](https://x.com/MaaSonder/status/2106378202381947112)(214)가 함께 있었다. 개인 측정이다.
- Reddit(2026-10-06, headed `agent-browser`로 지난 1주 상위 글을 검색하고 스레드별 상위 댓글 10개 확인):
  - 사용량·요금제: r/ClaudeAI [“100$ plan - holy sh*”](https://www.reddit.com/r/ClaudeAI/comments/1wvdodf/)(640점, 댓글 279개)는 $100 plan이면 Opus 5.5 `medium`을 계속 써도 충분하다는 후기다. 상위 댓글에서는 `/model opusplan`으로 Opus 5.5가 계획하고 subagent를 Sonnet 5.5로 돌리니 사용량이 크게 줄었다는 의견과, Opus 5.5 orchestrator·Sonnet 5.5 구현으로 세션 3~4개를 동시에 돌려도 5시간 한도에 닿지 않는다는 의견이 높은 점수를 받았다. 반대로 세 대에서 동시에 돌리다 $200 plan 주간 한도까지 소진했다는 댓글도 있었다.
  - 비용 비교 논쟁: r/ClaudeAI [“Sonnet 5.5 30x more expensive than GPT 6.1 Sol on 3D tasks”](https://www.reddit.com/r/ClaudeAI/comments/1wu7ujz/)(856점)는 같은 three.js 과제에서 GPT-6.1 Sol이 agent 4개·11분·$1.78, Sonnet 5.5가 agent 19개·78분·입력 206.8M 토큰·$57.34(API 환산)였다고 주장했다. 상위 댓글은 subagent 분할을 통제하지 않은 비교이고 2억 토큰은 설정 문제라는 반론이 우세했다. 1회 실행이며 harness 조건이 다르다.
  - 연구 사례: r/singularity [“10 Sonnet 5.5 agents … 17,895-line mathematical proof”](https://www.reddit.com/r/singularity/comments/1wtik4l/)(691점)는 Vals의 [N=7 Lean 증명 블로그](https://www.vals.ai/blogs/thomson-n7-lean-proof)를 소개했다. 상위 댓글은 답이 오래전부터 알려진 N=7 사례를 형식 증명한 것이며 일반해가 아니라고 범위를 좁혔다.
- Epoch ECI에서 Sonnet 5.5가 Fable 5.1(165)과 같은 수준이라는 [kimmonismus](https://x.com/kimmonismus/status/2105689445517390307)(1,430)의 게시물이 중형 모델의 frontier 진입으로 많이 공유됐다. 수치는 §4 Epoch 항목과 같다.


### 가격 포지셔닝: 비판 우세

세 채널 모두에서 가장 많이 반복된 논점은 “토큰 단가는 Opus 5.5의 절반이지만, 같은 품질의 작업당 비용은 `high` 이상에서 Opus 5.5가 같거나 싸다”였다.

- HN: [wkcheng](https://news.ycombinator.com/item?id=49882110), [usaar333](https://news.ycombinator.com/item?id=49882446), [datadrivenangel](https://news.ycombinator.com/item?id=49883005)(“Opus 5.5 on Low seems smarter, cheaper, and faster than sonnet on medium”) 등이다. [mchusma](https://news.ycombinator.com/item?id=49884197)는 “현재 가격의 절반이면 쓰겠다”고 했다.
- Reddit: r/singularity의 [“Every Sonnet 5.5 effort level has a cheaper Sol or Opus alternative”](https://www.reddit.com/r/singularity/comments/1wsqhf2/every_sonnet_55_effort_level_has_a_cheaper_sol_or/)(194점)는 AA 기준으로 모든 effort에 더 싸고 점수가 같거나 높은 대안이 있다고 정리했다. r/ClaudeCode의 [davidwolfer](https://www.reddit.com/r/ClaudeCode/comments/1wsmhaz/sonnet_55_beats_opus_55_at_coding_and_its_half/pcmrxlj/)(66점)는 Terminal-Bench 4.0에서 Opus 5.5 `high`(64.2%, $3.88)가 Sonnet 5.5 `xhigh`(61.5%, $5.30)보다 싸다고 짚었다. [dilpill](https://www.reddit.com/r/ClaudeCode/comments/1wsqfzk/sonnet_55_is_not_worth_using_it_unless_at_lowmed/pcp6pry/)은 “effort 이름이 아니라 같은 품질의 비용을 봐야 한다”고 했다.
- X: Cursor 발표 답글에서 [“Opus 5.5 is better and cheaper if you use high and medium only”](https://x.com/cursor_ai/status/2104666044220821594), “high is the only reasonable option, otherwise, just use Opus” 같은 반응이 반복됐다.
- 반론: r/ClaudeCode의 [likeikelike](https://www.reddit.com/r/ClaudeCode/comments/1wsly42/introducing_claude_sonnet_55_the_second_model_in/pcmvbju/)(46점)는 “Sonnet이 더 비싸지는 건 과제가 복잡할 때뿐이고, 효율적으로 끝내 Opus의 절반 비용이 드는 과제도 많다”고 했다. r/singularity에서는 AA 같은 벤치마크가 복잡한 과제용이라 Sonnet의 설계 목적과 맞지 않는다는 의견과, 구독에서는 Sonnet 사용량이 훨씬 넉넉하다는 의견이 나왔다. HN의 [ricardobeat](https://news.ycombinator.com/item?id=49882345)는 `low`·`medium`에서는 1/3 저렴하다고 했다.
- 캐시 읽기 단가가 Opus 5.5와 같다는 점이 원인으로 자주 지목됐다(HN [bayesianbot](https://news.ycombinator.com/item?id=49882180), Reddit [DistanceSolar1449](https://www.reddit.com/r/Anthropic/comments/1wsly2p/introducing_claude_sonnet_55_the_second_model_in/pcog1ao/) “Claude Code 사용량의 90%는 cached token”, X [Paweł Huryn](https://x.com/PawelHuryn/status/2104878008880214238)).
- 포지션으로는 “무료 tier 모델”이라는 의견이 Reddit에서 수렴했다. r/Anthropic [“Sonnet 5.5 is by far the best free model available right now”](https://www.reddit.com/r/Anthropic/comments/1wsmspw/sonnet_55_is_by_far_the_best_free_model_available/)(405점)가 있었고, r/ClaudeAI [“where to use it?”](https://www.reddit.com/r/ClaudeAI/comments/1wsucy9/sonnet_55_is_great_and_all_but_where_to_use_it/)(268점) 작성자는 “무료 사용자용이라는 합의가 났다”고 본문을 수정했다.

### Quota·rate limit

- 무료 tier: X [Astro Polo](https://x.com/astropol0/status/2104647161342496794)의 “무료로 Opus 5.5급” 게시물(좋아요 544)에 “2분 만에 한도 도달”, “프롬프트 하나에 소진” 같은 답글이 달렸다. 무료 plan에서는 Claude Code를 쓸 수 없다는 정정도 있었다. 모두 개인 경험이다.
- 유료 구독(개인 사례): Reddit의 motion graphics 작성자는 같은 영상에 Opus 5.5가 주간 한도의 약 5%, Sonnet 5.5가 약 2%를 썼다고 [답했다](https://www.reddit.com/r/ClaudeAI/comments/1wtagdd/sonnet_55_did_this_opus_55_quality_with_half_price/pcsnpqx/). 반대로 [Sonnet 5.5 `medium` 조사 작업이 5시간 한도의 45%를 썼다](https://www.reddit.com/r/ClaudeCode/comments/1wsqfzk/sonnet_55_is_not_worth_using_it_unless_at_lowmed/pcnyw6j/)는 보고와, X에서 “Sonnet 5.5 is more token hungry”라는 답글도 있다.
- Opus 5.5 출시 때 준 rate limit reset이 이번에는 없다는 불만이 r/ClaudeAI 공지 스레드 [상위 댓글](https://www.reddit.com/r/ClaudeAI/comments/1wslxzs/introducing_claude_sonnet_55_the_second_model_in/pcmjcu6/)(106점)이었다.
- HN [schwarzrules](https://news.ycombinator.com/item?id=49882244)는 session limit 관리용으로 Sonnet 5.5가 매력적이라고 했다. [swingboy](https://news.ycombinator.com/item?id=49882913)는 Claude Code `/model`의 “Opus는 Sonnet의 2배 사용량” 경고가 사라졌다고 보고했다.

### Effort: `max` 회의론

합의된 것은 “`max`는 피한다” 하나다. Sonnet 5.5가 이득인 구간이 `low`·`medium`인지 `high`인지는 의견이 갈렸다.

- [simonw](https://news.ycombinator.com/item?id=49882573)의 개인 측정(펠리컨 SVG 프롬프트 1개)에서 `low`~`xhigh`는 10~41초에 끝났지만, `max`는 128,000 출력 토큰을 모두 thinking에 쓰고 응답을 내지 못했다(15분 40초, $1.28). simonw는 이를 버그로 본다고 했다.
- X [rohit](https://x.com/rohit3a/status/2104666532760650133)은 AA의 `max` $7.60 대신 `xhigh` $2.74를 들어 “Just use xHigh or less”를 권했다. r/singularity [“Use Sonnet 5.5 on xhigh not max effort”](https://www.reddit.com/r/singularity/comments/1wsq5p4/use_sonnet_55_on_xhigh_not_max_effort/)는 `xhigh`가 Fable 5.1 `max` 수준을 약 1/3 비용에 낸다고 했지만, 댓글은 “`xhigh`면 Opus 5.5 `medium`을 더 싸게 쓸 수 있다”고 반박했다.
- r/singularity [“Use Claude Sonnet 5.5 only at high effort”](https://www.reddit.com/r/singularity/comments/1wsorkx/use_claude_sonnet_55_only_at_high_effort_if_you/)(72점)와 r/ClaudeCode [“not worth using unless at Low/Med effort”](https://www.reddit.com/r/ClaudeCode/comments/1wsqfzk/sonnet_55_is_not_worth_using_it_unless_at_lowmed/)(75점)는 결론이 서로 다르다. HN의 [jug](https://news.ycombinator.com/item?id=49893327)는 `medium`·`high`가 최적이라고 했다.
- 개인 측정: 미디어 추천 과제에서 `low`(4.10/5, 4.32¢)가 `medium`(3.90)·`high`(3.60)보다 높았다는 [표](https://www.reddit.com/r/ClaudeAI/comments/1wsucy9/sonnet_55_is_great_and_all_but_where_to_use_it/pcp7glc/)가 있었다. 신뢰구간은 대부분 겹친다.
- 개인 측정: 과잉 구현을 막는 30줄 규칙 plugin을 적용하자 Sonnet 5.5 `max`의 작업당 비용이 55% 줄고 turn이 16.5에서 8로 줄었다는 [보고](https://www.reddit.com/r/ClaudeCode/comments/1wtbj8x/i_benchmarked_a_30line_claude_code_plugin_on_opus/)가 있다(9과제×2 seed, 작성자의 plugin 홍보 글). Prompting guide의 “과잉 구현 억제 시 `max` 비용 약 1/3 감소”와 같은 방향이다.
- [xgb84j](https://news.ycombinator.com/item?id=49883791)는 Claude Code subagent가 thinking level을 상속하므로 effort를 달리하려고 Sonnet을 쓴다고 했다.

### 코딩·실사용: 명세가 분명하면 동급, 판단이 필요하면 Opus

아래 개인 측정은 대부분 1회 실행이고 과제가 쉬워 모델을 구분하지 못했다고 작성자들이 인정한 경우가 많다.

- 명세·hidden test가 있는 과제에서 통과율이 같고 Sonnet 5.5가 빠르고 쌌다는 보고가 여러 건이다.
  - [Rust DEFLATE 디코더](https://www.reddit.com/r/ClaudeAI/comments/1wso86h/sonnet_55_vs_opus_55_on_a_fromscratch_rust/)(`medium`, hidden test 4,055개): 둘 다 전체 통과. Sonnet 5.5 3분 41초·$0.52, Opus 5.5 10분 18초·$2.08. 작성자는 Opus가 값을 한 부분은 정확성이 아니라 완성도(자체 differential tester 등)였다고 평가했다.
  - [React 프런트엔드](https://www.reddit.com/r/ClaudeAI/comments/1wsrb1z/sonnet_55_vs_opus_55_on_the_same_frontend_spec/)(hidden test 35개): 둘 다 35/35. Sonnet 5.5 2분·$0.31, Opus 5.5 9분 16초·$1.42.
  - [10개 업무 과제×3회](https://www.reddit.com/r/ClaudeAI/comments/1wsqp51/sonnet_55_vs_opus_55_vs_sonnet_5_in_claude_code/)(`high`, Claude Code): 둘 다 30/30. 과제당 53초·약 $0.15 대 108초·약 $0.36. Sonnet 5는 25/30이었다.
  - [multi-agent harness 약 90회](https://www.reddit.com/r/ClaudeAI/comments/1wsnmzn/sonnet_55_has_been_out_for_an_hour_has_anyone/pcnq4w1/): 버그 수정 35개에서 Opus 34, Sonnet 34. Sonnet이 약 22% 빨랐지만 지정 폴더를 35회 중 4회 벗어났다(Opus 0회).
- 판단이 필요한 과제에서는 Opus 5.5가 낫다는 보고도 여러 건이다.
  - [항공기 엔지니어링 업무 약 45회](https://www.reddit.com/r/ClaudeAI/comments/1wsnmzn/sonnet_55_has_been_out_for_an_hour_has_anyone/pco3rkv/): 확인 가능한 과제는 동률, “버그인지 설계 선택인지” 같은 판단 과제는 Opus가 확실히 나았다. Sonnet은 가끔 확신에 찬 오답을 냈다.
  - [msw3age](https://www.reddit.com/r/ClaudeCode/comments/1wsqfzk/sonnet_55_is_not_worth_using_it_unless_at_lowmed/pcnxwy4/)(39점): Sonnet 5.5 `high`가 버그를 남기거나 Opus가 잡은 것을 놓쳤다. “Sonnet 구현 + Opus 리뷰” 조합은 Opus 단독보다 느리고 비쌌다.
  - HN [dom96](https://news.ycombinator.com/item?id=49882880)의 개인 벤치(killswitch)는 Sonnet 5 17.8%에서 Sonnet 5.5 7.4%로 떨어졌고, 사용자에게 진행 여부를 되묻는 경향이 원인으로 지목됐다. [yipinwong](https://news.ycombinator.com/item?id=49883665)은 이력서 작성에서 Opus 5.5 `medium`이 Sonnet 5.5 `high`보다 낫다고 했다.
- X [Kun Chen](https://x.com/kunchenguid/status/2104749177456722354)(좋아요 1,476)의 하루 사용 후기: “Opus를 50% 싸게 쓰는 것”은 아니다. 모호한 계획에서 Opus는 “진짜 목표가 뭔가”를 묻는 전략적 접근을, Sonnet은 “어떻게 끝내나”라는 전술적 접근을 한다. 그래서 “Opus가 계획하고 Sonnet이 구현”하는 구성을 권했다. 답글에는 “10분 써 보니 품질이 크게 떨어졌다”는 반박도 있었다.
- 역할 분담은 세 채널 모두에서 가장 많이 제안된 구성이다. HN [vektormemory](https://news.ycombinator.com/item?id=49888271)는 “80% Sonnet 5.5, 마지막 20%는 Opus 5.5”, Reddit에서는 “Opus High가 Sonnet Medium 4개를 관리”나 `/model opusplan`이 거론됐다. 반면 HN [chrismustcode](https://news.ycombinator.com/item?id=49882670)는 모델 전환이 cache를 깨므로 Opus 하나가 낫다고 했고, Reddit에서도 “최상위 모델을 모든 곳에 쓰는 게 대체로 효율적”이라는 반론이 있었다.
- 속도: HN [croemer](https://news.ycombinator.com/item?id=49882502) 등과 Reddit의 “알림이 확인 질문인 줄 알았는데 이미 끝나 있다”처럼 Opus 5.5보다 빠르다는 체감이 많았다.
- [Nate Herk의 7개 과제 비교](https://x.com/nateherk/article/2104729265409229087)(X Article, 2026-10-06 Chrome으로 원문 확인): 두 모델 모두 `high`, 같은 프롬프트로 웹사이트·motion graphics·90일 계획·스프레드시트와 투자자 덱·시각 설명·AI 뉴스 대시보드·YouTube 자료 가이드를 비교했다. 작성자 선택은 Sonnet 4개(웹사이트·시각 설명·대시보드는 가치 기준, 자료 가이드는 결과 기준), Opus 3개(motion graphics, 모호한 목표의 90일 계획, 스프레드시트·덱)였다. 합계는 Sonnet 2시간 34분·$40.56(입력 122.1M·출력 809K 토큰), Opus 3시간 10분·$66.67(입력 160.7M·출력 794K)이다. 스프레드시트·덱 과제는 Opus가 더 싸고 빨랐다. 작성자는 결과를 명확히 기술하고 검증할 수 있으면 Sonnet, 모호한 목표에서 창의·전략 판단이 필요하면 Opus로 시작한다고 결론냈다. 1회 실행이며, Sonnet 승리 일부는 “한 번 더 수정하면 따라잡을 수 있다”는 작성자 판단에 기댄다.
- 공식 발신: Claude Code 담당 [@bcherny](https://x.com/bcherny/status/2104638725317923228)는 “30% faster and 30% less usage”, [@_catwu](https://x.com/_catwu/status/2104639552170377399)는 Sonnet 5보다 약 30% 더 많은 작업을 완료한다고 밝혔다.

### X 추가 반응 (로그인 검색)

Claude in Chrome으로 로그인된 Chrome에서 X를 검색해(인기순, 키워드 조합 5개) 게시물 65개를 모았다. X의 자동 번역이 적용된 상태로 읽었으므로 아래 요지는 번역본 기준이다.

- 역할 분담: [Daniel San](https://x.com/dani_avila7/status/2104679128020754457)(좋아요 1,929)은 “Opus 5.5를 coordinator, Sonnet 5.5를 thread 모델로 두라”고 권했다. Addy Osmani의 가이드 요약도 Sonnet 5.5는 버그·반복·문서·slide·범위가 정해진 agent, Opus 5.5는 어려운 판단으로 나눴다.
- 토큰 사용: [Peter Gostev](https://x.com/petergostev/status/2104838627675308063)의 개인 테스트 1건에서 출력 토큰이 `xhigh` Opus 52.5k 대 Sonnet 427.8k, `max` Opus 175.3k 대 Sonnet 460.9k였다. 결과물은 Sonnet이 조금 못했다고 했다. [shownotover](https://x.com/shownotover/status/2104647243944882611)(좋아요 283)는 “5시간 한도를 갉아먹으니 코딩에는 Opus 5.5를 쓰라”고 경고했다. 반대로 [金のニワトリ](https://x.com/gosrum/status/2104695501073629212)(좋아요 170)는 벤치마크를 돌려도 사용량이 거의 늘지 않는다고 했다.
- 부정 반응: “Opus 5.5보다 비싸고 AA에서 출력 토큰 4억 개, 쓸모없다. Opus를 써라”([dummerspast39](https://x.com/dummerspast39/status/2104654480369487923))는 반응이 있었다. 같은 작성자는 GPT-6 Sol이 일찍 한계에 도달하는 반면 Sonnet 5.5는 토큰을 쓸수록 지능이 계속 오르는 드문 곡선이라고도 평가했다.
- effort: “`max`는 가장 비싼 실행 방식이고 가격상 합리적인 것은 `high`”라는 답글, FrontierCode 각주(`max`가 `xhigh`보다 낮았던 이유)를 “가장 유용한 문장”으로 꼽은 게시물이 있었다.
- safeguard: CVP 가입자인데 Opus 5.5·Sonnet 5.5를 쓸 수 없다는 불만(“매달 200달러를 내고 있다”), CVP가 없어 작은 프로젝트에서도 `[cyber]` 오탐을 받는다는 튀르키예어 게시물, Vals CyberBench에서 116개 중 54개가 Sonnet 5 fallback이었다는 정리가 있었다.
- 배포: VS Code GitHub Copilot, Cline, Zapier가 출시 당일 Sonnet 5.5를 제공했다.

### 디자인·시각 산출물

Reddit에서 점수가 높은 글은 대부분 시각 산출물 데모였다. 모두 개인 사례이고 1회 실행이다.

- [Mario Kart류 게임](https://www.reddit.com/r/ClaudeCode/comments/1wsx03y/sonnet_55_high_oneshot_a_full_mario_kart_from_1/)(347점): `high`, agent 6개, 67분, API 환산 $29.28, JavaScript 11,400줄.
- [3D 좀비 FPS](https://www.reddit.com/r/singularity/comments/1wswpv6/claude_sonnet_55_is_one_day_old_and_already/)(847점, 49분·$177): 상위 댓글은 “보기엔 되지만 나쁜 설계의 카드 성”(121점) 등 회의적이었다.
- [Tiny World three.js 행성](https://www.reddit.com/r/ClaudeCode/comments/1wspepd/same_prompt_same_setup_claude_sonnet_55_vs_opus/)(146점): 순차 실행에서 Sonnet 5.5 평균 11.2분·$1.69(4회), Opus 5.5 14.0분·$2.54.
- [3D steampunk 고래](https://www.reddit.com/r/ClaudeAI/comments/1wt9cdl/opus_55_vs_sonnet_55_3d_steampunk_whale_modeling/)(316점): API 환산 Sonnet 약 $109, Opus 약 $156. 작성자는 “여전히 Opus에 한참 못 미친다”고 평가했다.
- [30초 motion graphics](https://www.reddit.com/r/ClaudeAI/comments/1wtagdd/sonnet_55_did_this_opus_55_quality_with_half_price/)(306점): Sonnet 기준 $35.40였다. 같은 토큰을 Opus 가격으로 환산한 $50.48와 비교한 방식에는 “두 모델을 같은 prompt로 돌려야 한다”는 비판이 달렸고, 결과물이 “slop”이라는 평가로 갈렸다.
- 같은 조건 비교에서는 세부 표현(텍스처, 시점, 애니메이션)은 Opus가 앞서고 Sonnet은 비용·시간이 적다는 평가가 많았다.

### 벤치마크 신뢰성

- HN [abejora](https://news.ycombinator.com/item?id=49882146)는 Terminal-Bench 역전을 fallback 비율 차이로 설명했고, [eli](https://news.ycombinator.com/item?id=49882169)는 safeguard로 인한 저하도 실사용 경험이므로 그대로 받아들여야 한다고 반론했다.
- r/ClaudeCode [“Sonnet 5.5 beats Opus 5.5 at coding”](https://www.reddit.com/r/ClaudeCode/comments/1wsmhaz/sonnet_55_beats_opus_55_at_coding_and_its_half/)(275점)의 최상위 댓글(126점)은 “Terminal-Bench는 agentic 과제 완료를 재는 것이지 구현력과 추론을 나누지 않는다”고 반박했다.
- X [BridgeMind](https://x.com/bridgemindai/status/2104632172145754600)의 “Sonnet 5.5 BEATS Opus 5.5 in agentic coding”(좋아요 3,724) 답글에서는 Terminal-Bench가 Sonnet 5 10.3%에서 70.6%로 뛴 것을 같은 harness로 재검증하자는 요구와 benchmaxxing 지적이 이어졌다. AA·System Card의 HN 스레드와 GeekNews 댓글에도 benchmaxxing 의심이 있었다.
- 반대로 r/Anthropic에서는 “당신 한 명의 일화가 집계 통계보다 나은 증거냐”(26점)는 반론도 있었다.

### 문체·행동 특성

- 문체: HN [vinhnx](https://news.ycombinator.com/item?id=49887526)는 Opus 5.5에 가깝다고 평가했다. Reddit에서는 “Sonnet 5보다 Opus 5.5에 가깝게 느껴진다. Sonnet 5는 게을렀다”([87점](https://www.reddit.com/r/ClaudeAI/comments/1wsnmzn/sonnet_55_has_been_out_for_an_hour_has_anyone/pcn4wrb/))는 의견과 “입장을 안 밝히고 피해 간다”는 의견이 함께 있었다. Every의 파트너 발언도 “Opus 5.5의 자연스러운 글쓰기 개선 일부를 가졌다”고 했다.
- 검증 습관: r/Anthropic [JonNordland](https://www.reddit.com/r/Anthropic/comments/1wso4lj/silly_question_if_sonnet_opus_55_is_better_than/pcnkjc0/)은 “Sonnet 5.5는 확인 없이 맞다고 가정하는 경향이 강하고, Opus 5.5는 언제 검증해야 하는지 안다”고 했다. 10과제 비교 작성자의 trajectory 분석에서는 Sonnet 5.5가 과제당 코드를 1.6회 실행해 Sonnet 5(6.7회)보다 훨씬 덜 테스트했다. Prompting guide의 `low` 검증 생략 경고와 같은 방향이다.
- X [Paweł Huryn](https://x.com/PawelHuryn/status/2104818995316527105)은 반대로 “the least lazy model I tested”라며 turn을 많이 써서 버그를 더 찾는다고 평가했다(§5 Bug Hunt Bench).
- “매번 ‘X와 Y도 해드릴까요’로 끝낸다”는 확인 제안 경향과, “Opus는 설계에 뭔가를 더 얹지만 Sonnet은 설계를 충실히 따른다”는 관찰이 Reddit에 있었다.

### Safeguard 오차단

- Reddit에서 가장 뚜렷한 불만이다. r/ClaudeAI 공지 스레드 최상위 댓글은 cyber safeguard 적용 문구에 대한 반발(“Oh for Christ's sake.”, [491점](https://www.reddit.com/r/ClaudeAI/comments/1wslxzs/introducing_claude_sonnet_55_the_second_model_in/pcmja56/))이었다. “기업 사정으로 Claude에 묶인 blue team은 Sonnet 5에 갇히나”(93점), “보안과 무관한 작업에서 cyber 거절을 받는다”(47점)가 뒤를 이었다.
- r/ClaudeAI [“Insane Claude Safeguards since Sonnet 5.5 release”](https://www.reddit.com/r/ClaudeAI/comments/1wsoi7f/insane_claude_safeguards_since_sonnet_55_release/)(62점)에는 CVP 승인 후에도 차단된다는 보고가 있었다. 댓글은 CVP가 5.5 계열에 아직 적용되지 않는다고 지적했다(공식 문서와 일치). 오차단 사례로 licensing module 작성, Windows 비밀번호 변경 질문, bug bounty 결과 요약 이메일이 거론됐다. 다만 모델이 명확하지 않은 경우가 섞여 있고, 이전 대화나 personalization을 지우니 사라졌다는 경험도 있다.
- 반대로 “한 번도 걸리지 않았다”는 댓글(30점)도 상위였다. HN [dom96](https://news.ycombinator.com/item?id=49882900)은 Sonnet 5.5가 Fable·Opus보다 safeguard를 덜 건드렸다고 했다.
- X에서는 구체적인 오차단 사례를 찾지 못했다. @claudeai safeguard 공지 답글에서 AI Control 연구자가 “fallback을 피하려고 Sonnet 5를 직접 써 왔는데 이제 어렵다”([Matthew Khoriaty](https://x.com/KhoriatyMatthew/status/2104663007204925766))고 증언한 정도였다.
- HN에서 Sonnet 5.5로 명시된 오차단은 [johnmlussier](https://news.ycombinator.com/item?id=49881989)의 CVP 가입자 bounty 작업 1건(Opus 5.5와 함께 언급)이었다.
- API breaking change(`tool_choice`, thinking 끄기, computer use)를 다룬 커뮤니티 논의는 확인한 채널에서 거의 없었다.

## 10. 목적별 effort 운영안

2026-11-10 기준 Sonnet 5.5를 쓰기로 정한 경우의 effort 선택이다. 모델 선택 자체는 [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]]를 따른다. 초판의 Sonnet 5.5 단독 frontier 참고값은 모든 비교 단위에서 Daily `medium`, Hard `xhigh`였다. `medium` → `high`의 한계 가성비가 낮아지기 때문이지만, 절대 개선 폭이 크고 `high`도 저렴해 아래처럼 `high`를 기본 시작점으로 둔다. 갱신 때 추가한 AutomationBench 1.0.6도 Daily `medium`, Hard `xhigh`였고, Bug Hunt Bench 3회 평균은 Daily·Hard `high`였다. 이번 Sonnet 단독 계산은 AA TB 4.0 Daily `high`/Hard `xhigh`, VulcanBench Daily=Hard `xhigh`, ToneBench Daily `medium`/Hard `xhigh`다. 최종 시작점 `high`는 공식 가이드·완료성·표본 한계를 함께 고려한 판단으로, 참고값과의 차이는 13절에 적었다.

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `high` | 잘 정의된 반복 과제는 `medium`, 테스트 실패가 반복되면 `xhigh` 또는 Opus 5.5 `medium` | FrontierCode `medium` 36.5% → `high` 49.4%(+$0.18); CursorBench `medium` 39.2% → `high` 47.8% |
| 장기 자율 코딩·대규모 저장소 | Opus 우선; Sonnet 고정 시 `high` | 완전 해결 실패 시 `xhigh`, 그다음 `max` 비교 | 새 VulcanBench `high` 20/23·$2.39 → `xhigh` 22/23·$3.38 → `max` 23/23·$5.52. 23과제 각 1회·harness 차이로 전역 모델 권장은 유지. AA CAI v2.0은 `max`만 있어 effort 효과 미확정 |
| 터미널·환경 구축 | `xhigh` | 비용이 중요하면 Opus 5.5 `high` | Anthropic TB 4.0 `high` 43.0% → `xhigh` 61.5%; Opus 5.5 `high` 64.2%·$3.88; Vals TB 4.0(mini-swe-agent) `max` 64.14%로 Opus 5.5 65.15%와 동급, 과제당 25% 비쌈 |
| 코드 리뷰 | `high` | 단순·중간 난이도 리뷰는 `medium`, 버그 탐색 누락이 치명적이면 `max` | Bug Hunt Bench 3회 평균 `medium` 23.3 → `high` 34.3(Opus 5.5 `high` 31.7과 동급, 11% 쌈) → `max` 51.3(비용 7.8배); CodeRabbit 선별 사례(단순·중간 난이도 리뷰 이전) |
| 문서·리서치·보고서 산출물 | `high` | 최종 산출물은 `xhigh` | AA-Briefcase `medium` 1,461 → `high` 1,634 → `xhigh` 1,746; GDPval `high` 1,517 → `xhigh` 1,725 |
| 긴 문서·다수 PDF 종합 | `high` | 올려도 개선 폭이 작음 | AA-LCR `high` 78.0%·`max` 82.7%; GDP.pdf `high` 25.2% 이후 정체 |
| 사실 정확성이 중요한 질의 | Sonnet 5.5 비권장 | 쓸 경우 `max` | AA-Omniscience Accuracy `max` 54.0%로 Opus 5.5 66.2%보다 낮음; hallucination은 `max` 47.0%가 최저 |
| 글쓰기 | `high` 저비용 초안 | Sonnet 고정 시 `xhigh`; 모델 선택 가능하면 Opus `high` → `xhigh` 비교 | ToneBench 새 board Sonnet `high` 1,990·$0.092 → `xhigh` 2,287·$0.302 → `max` 2,515·$1.38. Opus `high` 2,490·$0.328과 Sonnet `max` CI 겹침. 창작자 원고 범위에 한정 |
| 업무 자동화·도구 사용 | `xhigh` | SaaS 다단계 자동화는 `max`, 대량·저비용이면 `high` | Zapier AutomationBench 1.0.6 `high` 29.38%·$0.36 → `xhigh` 36.83%·$0.48 → `max` 44.75%·$1.14, Opus 5.5 전 설정을 지배; AutomationBench-AA `xhigh` 65.5% → `max` 71.8%; Toolathlon Pass³ 68.5% |
| 장기 도구 세션·역할 분리 | Opus 5.5 `high` 우선 | Sonnet 5.5를 쓰면 `max` 대신 `xhigh`부터 비교 | Agent Arena Sonnet 5.5 `max` 12.52% ± 3.09%로 Opus 5.5 `high`(13.82% ± 2.17%)와 동급, P50 비용 1.9배; Sonnet 5.5 `xhigh` 이하 미측정 |
| computer use | `high` | 복잡한 GUI는 Opus 5.5 비교 | OSWorld 2.1 `max` partial 80.1%·strict 43.5%(Opus 5.5 48.7%); effort별 수치 미확인 |
| 차트·스크린샷 판독 | `high` + 도구 | 도구 없이 `max`는 쓰지 않음 | Prompting guide: 도구 + `high`가 도구 없음 + `max`보다 정확·저렴; Chartography 도구 사용 90.2% |
| 복합 추론·설계 | Opus 5.5 사용 | Sonnet 5.5를 쓰면 `xhigh` | AA Index Sonnet 5.5 `xhigh` 51.9·$2.74가 Opus 5.5 `high` 53.6·$1.82에 지배당함 |
| 대량·단순·자동 검증 처리 | Haiku 우선; Sonnet 고정 시 `low` | 검증 누락이 보이면 `medium` 또는 검증 지시 추가 | 현재 모델군의 대량 Daily는 Haiku `low`. Sonnet `low`는 자체 검증을 갖춘 좁은 작업에서 평가 |
| 챗·지연 민감 응답 | `medium` | 인사 등 단순 turn은 `low` | 공식 권장; AA 과제당 시간 `medium` 129초, 출력 98.2 t/s |
| 법률·세무·재무 에이전트 | 단독 비권장 | Fable 5.1·Opus 5.5와 함께 평가 | Vals Harvey 완전 해결률 2.92%, Legal Research 48.08%; Tax Agent는 73.40%로 Opus 5.5보다 높음 |
| 보안·바이너리 분석 인접 작업 | effort와 무관 | safeguard 전환 여부를 먼저 확인 | cyber 거절 시 Sonnet 5로 fallback; Vals CyberBench fallback 46.55% |

### 운영 규칙

1. **Sonnet 5 effort 설정을 그대로 옮기지 않는다.** effort가 재보정됐다. Sonnet 5 `xhigh` + thinking off 조합은 `between_tools` + `high`로 옮기고 sweep을 다시 한다.
2. **높은 effort는 같은 작업·가격 조건의 대안을 비교한다.** 10월 7일 캐시 인하 후 CursorBench에서는 Sonnet `xhigh`가 Opus `medium`보다 싸고 높아, 과거의 일괄 Opus 전환 규칙은 해제했다. 현재 AA-Briefcase·자동화는 Sonnet 높은 effort가 유리하지만, AA FrontierCode 2.0에서는 Opus가 유리하다. 새 ToneBench는 Sonnet `max` 대신 Opus `high`를 먼저 비교할 근거다.
3. **`max`는 전역 기본값으로 쓰지 않는다.** 작업당 출력 토큰이 AA 측정 최대(약 193k)이고, `max_tokens` 128,000을 thinking으로 소진한 사례가 있다. `max` 이득이 측정된 평가는 장기 자율 코딩(AA CAI), 터미널(Anthropic·AA TB 4.0), 업무 자동화다. FrontierCode에서는 `max`가 `xhigh`보다 낮았다.
4. **`max_tokens`를 넉넉히 둔다.** agentic coding은 128,000과 streaming을 쓰고, `stop_reason: max_tokens`는 실패로 처리한다.
5. **`low`·`medium`에서는 검증 지시를 넣는다.** 검증 생략과 중간 확인 멈춤이 공식 문서와 개인 벤치에서 모두 보고됐다.
6. **과잉 구현을 막는 지시를 넣는다.** 요청 범위 밖 파일 추가와 자체 리뷰 라운드는 비용을 늘리고 FrontierCode 같은 범위 기준 평가에서 점수를 깎았다.
7. **fallback과 거절을 기록한다.** 응답의 실제 `model`, `stop_reason`, `stop_details`를 기록해 Sonnet 5 fallback 결과를 구분한다.

## 11. 해석상 한계

- Anthropic 벤치마크와 effort별 차트는 자사 측정이며, 파트너 발언은 출시 페이지에 선별 수록된 것이다.
- AA Intelligence Index, GDPval-AA, AA-Briefcase, Coding Agent Index는 structured outputs 버그가 있던 출시 전 배포로 측정됐다. AA는 재실행을 예고했지만 2026-10-05까지 재실행 공지는 없고, Coding Agent Index의 Sonnet 5.5 구성도 출시 전 배포 값 그대로다.
- 공식·AA·Vals 수치에는 Sonnet 5 fallback이 섞여 있다. Terminal-Bench 4.0은 출처마다 fallback 처리와 harness가 달라 Sonnet 5.5와 Opus 5.5의 순위가 뒤집힌다.
- Vals는 10월 1~2일 Terminal-Bench 4.0(현재 mini-swe-agent·과제당 8시간, 재측정 사유 미기재)과 Vals Index(v2.1)를 갱신했다. 초판에 기록한 Vals TB 4.0 harness(Terminus 2)는 현재 페이지에서 2.1 결과의 harness로만 표기돼 다시 확인하지 못했다. 초판 값과 갱신 값은 다른 비교 단위로 두고 합치지 않았다.
- effort별 독립 결과는 초판 시점 AA, AA Coding Agent Index, CursorBench뿐이었고, 갱신 때 Zapier AutomationBench와 Bug Hunt Bench 3회 반복이 추가됐다. Vals·Towards AI·System card 대부분은 `max` 단일 설정이다. Opus 5.5는 AA Coding Agent Index에서 `max`만 측정돼 effort별 모델 비교가 불가능하다.
- System card의 차트 전용 수치(HLE·OSWorld·Chartography·AutomationBench의 effort별 점수와 비용)는 PDF에 텍스트 값이 없어 확인하지 못했다.
- 비용 최적화 공식 문서가 아직 Sonnet 5를 기준으로 해서, Sonnet 5.5의 재실행 정책(실패 작업만 상위 effort로 재실행) 효과는 확인하지 못했다.
- 사용자 반응은 출시 후 2일 이내의 초기 인상에 D+7 보강을 더했다. D+3 이후는 10월 5일까지 Reddit과 X 검색에 접근하지 못해 HN·GitHub issue·X 주요 계정 위주로 봤고, 이후 X 인기순 검색(10월 5일, Chrome)과 Reddit 상위 글(10월 6일, `agent-browser`)을 보강했다. 초판도 Reddit은 subreddit별 검색 상위 25개에서 고른 38개 스레드만 봤고, X는 인기순 검색 상위 65개와 주요 게시물의 답글 첫 페이지만 봤고 자동 번역본으로 읽어서 전체 반응 분포를 대표하지 않는다. Reddit 코딩 비교 같은 개인 측정은 대부분 1~2회 실행이다. Bug Hunt Bench는 갱신 때 3회 반복 평균으로 바뀌었지만 3회 범위가 최대 14점이다.
- Towards AI 글쓰기 결과와 Nate Herk 비교는 원 게시물과 대조했지만(2026-10-06), 채점·실행 원자료는 공개되지 않았다.

## 12. 갱신 대기 자료

2026-11-10에 아래 19행의 원출처를 모두 다시 열었다. 확인일은 **이번 접근일**이며, 측정일·게시일은 상태와 13절에 따로 적었다. `확인한 표에 미등재`, `동적 표 범위 미확인`, `접근 제한`을 구분했다. 과거 snapshot은 본문과 13절에 보존했다.

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| AA Intelligence Index·GDPval-AA·AA-Briefcase 버그 수정 배포 재실행 | 문서·리서치·보고서 산출물, 복합 추론·설계 | **현재 값 확인:** Index v5.0.1과 Briefcase 소수점·CI·작업당 비용 확보(13절). [출시 기사](https://artificialanalysis.ai/articles/claude-sonnet-5-5)에 재실행 예고가 여전히 남아 **완료 여부 미확인**. GDPval 구 지수와 연결하지 않음 | 2026-11-10 |
| AA Coding Agent Index 재측정, Opus `xhigh` 이하 | 장기 자율 코딩·대규모 저장소 | **버전 변경 확인:** v2.0은 DeepSWE 대신 FrontierCode v1.1 포함. 현재 embedded config는 Sonnet·Opus 각각 `max` 1행, Claude Code 2.1.280. Sonnet 59.34·$13.30, Opus 61.65·$11.42. 낮은 effort 재측정은 확인하지 못함 | 2026-11-10 |
| Optimizing for cost and intelligence의 Sonnet sweep·재실행 정책 | 일반 코딩·디버깅·리팩터링 | **부분 확인 유지:** Sonnet `medium`·`high`와 advisor·캐시 실측 있음. 실패분 승격 수치는 여전히 Opus 측정이므로 Sonnet 기대 비용으로 옮기지 않음 | 2026-11-10 |
| Zapier AutomationBench Sonnet 행 | 업무 자동화·도구 사용 | **재확인:** release 1.0.6 본문 `max` 44.75%·$1.14, default fallback 재실행 조건. 기존 6설정은 10월 5일 snapshot; AA AutomationBench와 별도 비교 단위 | 2026-11-10 |
| Agent Arena Sonnet | 장기 도구 세션·역할 분리 | **접근 제한:** Defuddle 403, 실제 Chrome도 Cloudflare 보안 확인 화면에 머묾. 10월 20일 측정값을 현재 값으로 갱신하지 않음 | 2026-11-10(접근) |
| ARC Prize Sonnet | 복합 추론·설계 | **공백 해소:** [공식 모델 결과](https://arcprize.org/results/anthropic-claude-sonnet-5-5)에 ARC-AGI-1/2/3 effort별 결과. ARC-AGI-2 `xhigh` 83.9%; ARC-AGI-3 Standard 24.3%·Provider Adapter 72.4%. 비용 단위 확인 전 frontier 미산출 | 2026-11-10 |
| DeepSWE | 장기 자율 코딩·대규모 저장소 | **표시 범위 한정:** v1.1·113 tasks·9월 22일 갱신, 57/70 configs·21/28 models 표시에서 Sonnet 5.5 미등재. 전체 미게시로 확대하지 않음 | 2026-11-10 |
| VulcanBench | 장기 자율 코딩·대규모 저장소 | **공백 해소:** 현재 archive와 [Sonnet v3.23](https://www.vulcanbench.com/benchmarks/swe-v4-sonnet55-v323.html)·모델 비교 확인. 10월 6~8일 실행, 23과제×5 effort 각 1회. `high`가 low/medium을 지배, `max` 23/23(13절) | 2026-11-10 |
| SlopCodeBench | 장기 자율 코딩·대규모 저장소 | **표시 범위 한정:** leaderboard 24 runs 중 16개·최종 갱신 2026-04-24에서 Sonnet 5.5 미등재. 전체 버전의 미게시를 확정하지 않음 | 2026-11-10 |
| Terminal-Bench 공식 리더보드 | 터미널·환경 구축 | **버전 변경 확인:** 실제 Chrome의 현재 4.1·Claude Code `max`: Sonnet 63.9±3.0%, Opus 65.8±3.1%. spend는 평가 전체 합계이므로 작업당 비용으로 쓰지 않음. 과거 4.0과 분리 | 2026-11-10 |
| FrontierCode의 `xhigh` 외 effort | 일반 코딩·디버깅·리팩터링 | **버전 변경 확인:** 현재 2.0·132 tasks(10월 27일 개편). 10월 21일 확보한 v1.1 Main/Extended sweep는 당시 기록으로 보존. AA 2.0의 Sonnet 전체 effort는 13절에 별도 수록 | 2026-11-10 |
| Hemingway-bench Sonnet | 글쓰기 | **확인한 표에 미등재:** 원출처 Hemingway 글쓰기 표에 Sonnet 5.5 없음. 아래 DAYJOB·sudo L7의 Sonnet 행은 Hemingway 결과로 읽지 않음 | 2026-11-10 |
| Towards AI Sonnet effort 결과 | 글쓰기 | **공백 해소:** 실제 Chrome의 [10월 13일 발표](https://x.com/Whats_AI/status/2110026524308943149)와 [공개 ToneBench](https://benchmark.towardsai.com)·5개 scorecard·방법론 확인. 10월 전체 재실행·4 judges·11월 9일 board는 옛 내부 board와 비교 불가 | 2026-11-10 |
| 코드 리뷰 독립 벤치마크 | 코드 리뷰 | **재확인:** Bug Hunt 공개 JSON(10월 27일 갱신)의 Sonnet 3회 평균은 기존과 같음. 현재 Macroscope 리뷰 표에 Sonnet 미등재. Bug Hunt는 탐색·수정의 인접 근거 | 2026-11-10 |
| 구독 한도·무료 tier 변경 | 구독 사용 | **범위 한정:** 공식 모델·가격·API/앱 release notes 재확인. Sonnet 캐시 $0.10, Max·Team API credit은 확인. Sonnet 전용 구독·무료 quota 변경은 이 자료에서 확인하지 못함. 종료된 10월 프로모션을 재사용하지 않음 | 2026-11-10 |
| Haiku 5.5 출시 | 대량·단순·자동 검증 처리 | **재확인:** 10월 7일 출시 발표·release notes 확인. [[AI/claude/claude-haiku-5.5\|Haiku 보고서]]와 선택 가이드의 대량 처리 역할 유지 | 2026-11-10 |
| AA τ³-Banking·GPQA·AA-AnalystAgent | 업무 자동화·도구 사용, 복합 추론·설계 | **전 effort 필드 재확인:** 현재 Sonnet 5설정의 τ³·GPQA는 null, AnalystAgent는 `max`만 57.5%이고 나머지 null. null은 이 AA 배포 데이터의 미측정이며 능력 열세가 아님 | 2026-11-10 |
| LiveCodeBench | 일반 코딩·디버깅·리팩터링 | **범위 한정:** 원출처 직접 추출은 표 없는 shell. 공개 웹 본문의 기본 기간 2024-08-01~2025-05-01·454문제에는 Sonnet 5.5 없음. AA의 Sonnet 5설정 livecodebench도 null. 사이트 전체 최신 미게시로 확대하지 않음 | 2026-11-10 |
| BridgeBench Nerf Bench | 전 작업 유형(성능 변동) | **공백 해소:** 실제 Chrome 표에서 Sonnet 마지막 측정 10월 16일 98.9% 확인. 운영자 정상 범위 안이지만 effort·API 경로·원점수·CI·반복수 미공개. 11월 현재 성능의 측정으로 읽지 않음 | 2026-11-10 |

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-10-05 | 선택 가이드 재계산(D+7 갱신 자료 반영) | 업무 자동화 Daily가 Opus 5.5 `xhigh`에서 Sonnet 5.5 `xhigh`로 바뀌고 Hard는 Sonnet 5.5 `max`를 유지했다. 코드 리뷰 최후 승격에 Sonnet 5.5 `max`(Bug Hunt Bench 51.3)가 추가됐다. 코드 리뷰 Hard는 Bug Hunt Bench에서 Sonnet 5.5 `high`가 Opus 5.5 `high`와 동급을 11% 싸게 냈지만 표본 한계로 Opus 5.5 `high`를 유지했다 | [[AI/claude/claude-model-selection\|Claude 모델·effort 선택 가이드]] 1.1·3절 |
| 2026-10-07 | Sonnet 캐시 읽기 $0.20 → $0.10/1M tokens | 공식 발표는 대부분의 agentic 작업 비용 약 20% 감소를 주장한다. 10월 21일 AA `max` $5.46, CursorBench `max` $7.05를 실제 현재 페이지와 대조했다. 이 두 감소율을 캐시 인하만의 효과나 재실행 결과로 단정하지 않았다 | [Haiku 발표의 Further updates](https://www.anthropic.com/claude-haiku-5-5), [release notes](https://platform.claude.com/docs/en/release-notes/overview), [AA](https://artificialanalysis.ai/models/claude-sonnet-5-5), [CursorBench](https://cursor.com/cursorbench) |
| 2026-10-21 | Haiku 출시·현재 독립 평가를 반영한 모델군 재계산 | 대량 처리 Daily를 Haiku `low`로 변경. CursorBench에서는 Sonnet `xhigh`가 Opus `medium`보다 싸고 점수가 높아 과거의 일괄 Opus 전환 규칙을 해제했다. 업무 자동화 Sonnet `xhigh`/`max`는 유지 | [[AI/claude/claude-model-selection\|선택 가이드]], [[AI/claude/claude-haiku-5.5\|Haiku 보고서]] |
| 2026-11-10 | Fable·Mythos 5.2 출시·선택 가이드 재계산 | 현재 AA-Briefcase에서 문서 Hard를 Opus xhigh에서 Sonnet xhigh로 바꿨다. 업무 자동화 xhigh/max는 유지하고, 추가 승격으로 Fable 5.2 xhigh/max를 자체 평가한다. AA·Zapier export의 비용·fallback 차이는 분리했다 | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.5절, [[AI/claude/claude-fable-5.2\|Fable 5.2 보고서]] |
| 2026-12-22 | Opus·Sonnet 5.6 출시(2026-12-21)·선택 가이드 재계산 | 업무 자동화는 Sonnet 5.6 `high`/Opus 5.6 `high`, 문서 Daily는 Opus 5.6 `medium`으로 옮겼다. 문서 산출물 Hard `xhigh`·최후 `max`는 5.6보다 Elo가 높아 Sonnet 5.5를 유지한다. API 기본 effort가 `high`인 5.5와 `medium`인 5.6을 구분한다 | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.8절, [[AI/claude/claude-sonnet-5.6\|Sonnet 5.6 보고서]] |

### 2026-10-21 현재 게시값

본 표는 기존 본문 snapshot을 대체하지 않는다. AA `max`는 공개 페이지의 embedded model data와 텍스트 summary를 대조했고, 나머지 effort는 정수 summary를 읽었다. 출시 기사의 재실행 예고는 남아 있어 차이를 재실행·모델 개선으로 설명하지 않는다.

| effort | 현재 AA Index(정수 표시) / 과제당 비용 | 현재 CursorBench Score / 과제당 비용 |
| --- | --- | --- |
| `low` | 36 / $0.35 | 35.8% / $0.37 |
| `medium` | 41 / $0.48 | 39.2% / $0.52 |
| `high` | 47 / $0.88 | 47.8% / $1.20 |
| `xhigh` | 52 / $2.01 | 53.1% / $2.81 |
| `max` | 56 / $5.46 | 55.5% / $7.05 |

AA `max` 정밀 값은 Index 56.0001, 비용 $5.46085/과제다. 현재 구성 평가의 대표값은 AA-Briefcase 1,817.26 Elo·$20.47391/과제, GDPval-AA 1,837.82 Elo·$6.83775/과제, GDP.pdf All-pass 25.8%·$0.79433/과제, AA-LCR 82.67%·$0.33930/과제다. 이 구성 평가 비용을 Index 가중 평균 비용과 혼동하지 않는다. 기존 GDP.pdf `max` 26.2%와 다르지만 변경 사유는 미확인이다. [AA 현재 페이지](https://artificialanalysis.ai/models/claude-sonnet-5-5)

[FrontierCode](https://cognition.com/frontiercode)의 전체 effort를 실제 표에서 확인했다. 아래는 pass rate와 구분한 Score·rollout당 비용이며 Main(100 tasks)과 Extended(150 tasks)는 다른 비교 단위다.

| effort | Main Score / 비용 | Extended Score / 비용 |
| --- | --- | --- |
| `low` | 29.3% / $0.19 | 43.4% / $0.17 |
| `medium` | 36.5% / $0.24 | 50.5% / $0.21 |
| `high` | 49.4% / $0.42 | 61.5% / $0.35 |
| `xhigh` | 52.1% / $1.59 | 64.4% / $1.24 |
| `max` | 46.2% / $20.78 | 59.1% / $16.29 |

두 집합 모두 Sonnet 단독 참고값은 Daily `medium`, Hard `xhigh`, `max`는 `xhigh`에 지배당한다. 공식 용도·절대 개선 폭을 고려한 Sonnet 시작점 `high`는 유지한다. 모델군 frontier에서는 Main·Extended 모두 Opus `medium`이 Sonnet `xhigh`를 지배해, CursorBench와 다르게 해석해야 한다.

[Terminal-Bench 공식 표](https://www.tbench.ai/)의 4.0·Claude Code·`max`는 Sonnet 61.8±2.9%, Opus 64.8±3.1%다. 오차 범위가 겹치므로 동급으로 읽는다. 표시된 spend·token은 평가 전체 합계여서 과제당 비용으로 환산하지 않았다. AA·Vals·Anthropic 내부 평가와 harness·fallback·실행 조건이 같다고 가정하지 않는다.

[Agent Arena](https://arena.ai/leaderboard/agent)의 10월 20일 현재 Sonnet `max`는 Net Improvement 12.67±2.99%, P50 $4.02이고 Opus `max`는 20.92±2.50%, $6.18이다. 과거 10월 2일 Opus `high` 비교와 별도 snapshot으로 둔다. 현행 모델 선택은 Opus `high` 잠정 Daily·`max` Hard이며, 현재 `high` 행은 미확인이다.

[비용 최적화 공식 문서](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)는 이제 Sonnet `medium`·`high`와 advisor·캐시 측정을 포함한다. 다만 실패분만 올리는 재실행 수치는 여전히 Opus 측정에 한정돼 Sonnet 기대 비용으로 옮기지 않았다.

### 2026-11-10 대기 자료 재확인

이번 확인은 출시 D+43으로 권장 D+7~14보다 늦다. 초판·D+7·10월 21일 표는 보존하고, 새 버전·새 측정은 아래에 분리했다. [공식 Sonnet 사양](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)의 입력/출력 $2/$10, 캐시 읽기 $0.10, 1M context·128K 출력·API `high`를 재확인했다. [공식 비용 최적화 문서](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)의 실패분 재실행은 여전히 Opus 자료라 Sonnet의 기대 비용으로 전용하지 않는다.

| 확인일 | 사건 | 현재 판단 |
| --- | --- | --- |
| 2026-11-10 | VulcanBench Sonnet effort sweep·공개 ToneBench·ARC 결과 확보, AA/공식 TB 버전 교체 확인 | 문서·자동화 역할 유지. Sonnet 단독 장기 코딩 `high` 시작·완료 실패 시 `xhigh`/`max` 비교를 구체화했다. 글쓰기 `high` 초안을 유지하고 최종 원고는 Opus `high`/`xhigh`와 비교한다. 모델군 글쓰기 Daily/Hard는 선택 가이드에서 Opus `high`/`xhigh`로 갱신했다 |

#### AA v5.0.1과 CAI v2.0

[AA 현재 모델 원자료](https://artificialanalysis.ai/models/claude-sonnet-5-5)의 default fallback·일반 API 비용이다. Index는 9개 평가의 가중 평균 작업당 비용이고 각 구성 평가의 작업당 비용과 다르다. 이전 v4.3.2의 56 → 현재 54.54, $5.46 → $10.02를 성능 저하나 단가 인상으로 해석하지 않는다. 지수 구성·채점 버전이 바뀌었다.

| Sonnet effort | Index v5.0.1 / 가중 비용 | AA-Briefcase v1.1 Elo / 비용 | TB 4.0 AA / 비용 | FC 2.0 AA / 비용 | AutomationBench-AA / 비용 |
| --- | --- | --- | --- | --- | --- |
| `low` | 25.65 / $0.5113 | 1,267.60 / $0.8025 | 20.71% / $1.2848 | 7.13% / $0.2495 | 49.42% / $0.2408 |
| `medium` | 30.82 / $0.7807 | 1,439.22 / $1.3921 | 29.80% / $1.5782 | 10.97% / $0.3235 | 54.91% / $0.2621 |
| `high` | 41.52 / $1.6361 | 1,634.38 / $3.2707 | 43.94% / $2.1862 | 25.74% / $0.7604 | 59.43% / $0.3126 |
| `xhigh` | 49.92 / $4.0920 | 1,741.64 / $6.9758 | 57.07% / $6.0784 | 35.65% / $2.7144 | 65.52% / $0.4224 |
| `max` | 54.54 / $10.0206 | 1,813.33 / $20.4739 | 63.64% / $12.6464 | 41.70% / $11.5575 | 71.77% / $1.0324 |

- AA-Briefcase 공개 95% CI는 차례로 [1,258.23, 1,277.39], [1,429.96, 1,448.58], [1,624.66, 1,644.61], [1,730.17, 1,753.39], [1,802.76, 1,824.85]다. Stirrup·91 tasks·4 scenarios·과제별 독립 1회다.
- TB 4.0 AA는 mini-swe-agent·66 tasks×3회·500 step, FC 2.0 AA는 Stirrup·132 tasks×3회, AutomationBench-AA는 657 tasks×1회다. 완전 해결률·rubric 점수·Elo는 합치지 않는다. 이 원자료의 나머지 지표에는 CI가 없어 2%p 기준을 보조로 쓴다([AA 방법론](https://artificialanalysis.ai/methodology/intelligence-benchmarking)).
- Sonnet 단독 `frontier.py` 참고값(하한 없음)은 Index·Briefcase·FC·자동화 Daily `medium`/Hard `xhigh`/최후 `max`, TB는 Daily `high`/Hard `xhigh`/최후 `max`, GDP.pdf는 Daily `medium`/Hard `high`다. 문서 `high` 시작·자동화 `xhigh` 시작은 공식 가이드와 현재 운영 품질 하한을 반영한 최종 판단이다. 전체 모델군의 품질 하한과 Fable 포함 곡선은 선택 가이드 3.5절을 따른다.
- [CAI v2.0](https://artificialanalysis.ai/agents/coding-agents)은 FrontierCode v1.1(100 tasks), SWE-Atlas-QnA-AA(124 tasks), TB 4.0(66 tasks)을 같은 비중으로 결합하고 각 3회 시도의 평균을 쓴다. 현재 Sonnet·Opus는 `max`만 있으며 Claude Code 2.1.280이다. Sonnet 59.3374·$13.3015, Opus 61.6529·$11.4227이므로 이 부분집합의 frontier는 Opus `max` 한 점이다. 기존 v1.5의 DeepSWE 구성과 연결하지 않으며, 낮은 effort의 재측정 여부를 추측하지 않는다. safety fallback 포함 서비스 구성이고 공개 CI는 미확보다.
- [AA 출시 기사](https://artificialanalysis.ai/articles/claude-sonnet-5-5)는 structured outputs 버그의 출시 전 배포와 재실행 예고를 여전히 적는다. 현재 데이터 변경만으로 해당 재실행 완료를 확정하지 않았다.

#### VulcanBench Frontier v4: Sonnet 단독 effort

[Sonnet v3.23 보고서](https://www.vulcanbench.com/benchmarks/swe-v4-sonnet55-v323.html)의 10월 6~8일 측정이다. Claude Code 2.1.291~2.1.293·Claude Max·로컬 sandbox에서 23 tasks를 effort마다 1회씩 실행했고 3시간 제한에 도달한 실행은 없었다. fallback을 켰지만 모든 응답은 Sonnet이었다. 비용은 CLI 자체 기록의 API 정가 상당 추정치로 실제 구독 청구액이 아니며 judge 비용은 제외한다.

| Effort | Combined score ± task SE | 완전 해결 | 비용/과제 | 분/과제 |
| --- | --- | --- | --- | --- |
| `low` | 81.63 ± 1.38 | 15/23 | $2.88 | 20.0 |
| `medium` | 84.10 ± 1.20 | 17/23 | $3.00 | 20.8 |
| `high` | 86.79 ± 1.15 | 20/23 | $2.39 | 14.8 |
| `xhigh` | 90.20 ± 0.57 | 22/23 | $3.38 | 21.6 |
| `max` | 92.02 ± 0.35 | 23/23 | $5.52 | 38.0 |

Combined는 기능 50%·lint/복잡도 8.5%·보안 8.5%·code quality 33%이며, 두 judge는 Muse Spark 1.3·Grok 4.6다. ±는 과제 표준오차로 반복 실행의 CI가 아니다. 코드 품질도 사람 평가가 아닌 LLM 판단이다. `high`가 `low`·`medium`을 지배하고, 단독 규칙 참고값은 Daily=Hard `xhigh`다. `max`는 +1.82점으로 CI 미공개 시 2점 기준에 미달하지만, 완전 해결 1과제 추가를 확인할 최후 비교 후보로 남긴다. 시작은 공식 기본값·표본 한계를 고려해 `high`를 유지한다.

[Opus 비교 페이지](https://www.vulcanbench.com/benchmarks/swe-v4-sonnet55-vs-frontier.html)는 기존 Opus v3.15·Claude Code 2.1.280 결과를 재사용한다. Sonnet `max`와 Opus `high` 91.11±0.57의 작은 차이는 확실한 승리가 아니며, Opus에는 Opus 4.8 fallback이 섞인다. harness·judge 실행 버전이 달라 같은 엄격한 family 비용 곡선에 합치지 않았다. Routine v1이나 구 Combined 가중치와도 섞지 않는다.

#### ToneBench: 공개 글쓰기 effort 결과

[10월 13일 공개 발표](https://x.com/Whats_AI/status/2110026524308943149)를 실제 Chrome으로 읽고 [현재 board](https://benchmark.towardsai.com)·[Sonnet effort](https://benchmark.towardsai.com/thinking/claude-code-claude-sonnet-5-5.html)·[방법론](https://benchmark.towardsai.com/methodology.html)을 대조했다. 11월 9일 board는 10월 전체 새 generation과 새 4인 judge panel의 결과이며, 9월 28일의 내부 board와 직접 비교할 수 없다. Sonnet은 10월 8일 Claude Code 구독 경로에서 실행했다.

| Sonnet effort | Writing Elo (scorecard 95% CI) | Writing Score | USD/원고 | 분/원고 |
| --- | --- | --- | --- | --- |
| `low` | 1,753 [1,721, 1,795] | 78.9 | $0.061 | 0.7 |
| `medium` | 1,802 [1,761, 1,844] | 79.4 | $0.065 | 0.6 |
| `high` | 1,990 [1,952, 2,031] | 81.0 | $0.092 | 1.0 |
| `xhigh` | 2,287 [2,246, 2,329] | 83.2 | $0.302 | 3.1 |
| `max` | 2,515 [2,454, 2,562] | 84.6 | $1.380 | 14.3 |

과제는 특정 창작자 말투의 YouTube 원고 10개×5 drafts다. closed-book이며 도구를 쓰지 않는다. Opus `medium`, GPT-6.1 Sol `medium`, GLM 5.3 Flash, TypeSafe Jev 1.13이 모든 draft를 blind 채점하고 일부 지표를 코드로 계산한다. 비용은 구독 실행의 output(추론 포함)과 고정 prompt 1회분을 API 정가로 재구성한 원고당 추정치다. CI는 고정 원고의 draft 재표집이며 새로운 원고에 대한 불확실성을 포함하지 않는다. 루브릭·일부 reference는 비공개이고 Opus가 자기 계열의 judge인 한계가 있다.

Sonnet 단독 참고값은 Daily `medium`/Hard `xhigh`/최후 `max`지만, 운영자는 `low`·`medium`의 CI 겹침과 `high`의 뚜렷한 개선을 이유로 `high` 초안·`xhigh` 승격을 권한다. 본 운영안도 벤더 가이드·완성도 때문에 `high`를 유지한다. Opus/Sonnet 부분집합의 현재 Daily Opus `medium` 하한을 적용한 참고값은 Daily Opus `high`/Hard `xhigh`이며, `max`는 `xhigh`와 동급이라 자동 승격 단계가 아니다.

[Opus 현재 effort 표](https://benchmark.towardsai.com/thinking/claude-code-claude-opus-5-5.html)의 `high`는 2,490 Elo·$0.328·2.1분으로 Sonnet `max`와 CI가 겹친다. `xhigh`는 2,729·$1.00, `max`는 2,731·$2.582로 CI가 겹친다. Sonnet `xhigh`는 Opus `low` 2,443·$0.243에, Sonnet `max`는 Opus `xhigh`에 지배당한다. 특정 voice의 최종 원고는 Opus부터 비교한다. 일반 업무 보고서의 AA-Briefcase 권장까지 이 글쓰기 결과로 바꾸지 않는다.

#### ARC·Terminal-Bench·성능 변동의 현재 확인 범위

[ARC Sonnet 공식 결과](https://arcprize.org/results/anthropic-claude-sonnet-5-5)의 ARC-AGI-2 semi-private는 `low` 24.0%, `medium` 32.8%, `high` 67.4%, `xhigh` 83.9%, `max` 미측정이다. ARC-AGI-3 Public Demo 25 environments에서 `xhigh`는 Standard 24.3%·Provider Adapter 72.4%다. harness를 바꾸면 reasoning state·compaction 조건이 달라지므로 두 값을 합치지 않았다. effort별 같은 비용 단위·CI·반복수 확보 전에는 비용 frontier를 산출하지 않는다.

[Terminal-Bench 공식 표](https://www.tbench.ai/leaderboard)의 현재 버전은 4.1이다. 실제 Chrome에서 Claude Code `max` Sonnet 63.9±3.0%, Opus 65.8±3.1%를 확인했다. 공개 오차 범위가 겹친다. 표시 spend Sonnet $7.3k·Opus $4.7k는 평가 전체 합계라 과제당 비용으로 나누지 않았다. 4.0·AA·Vals 수치와 별도 기록으로 둔다.

[BridgeBench Nerf Bench](https://www.bridgebench.ai/nerf-bench)를 실제 Chrome으로 열어 Sonnet 9월 28일 100%, 10월 2일 100.9%, 10월 9일 103.1%, **마지막 측정 10월 16일 98.9%**를 확인했다. 운영자의 ±10% 정상 범위 안이지만, effort·API 경로·원점수·CI·반복수는 확인하지 못했다. 11월 10일 현재 성능이나 구독 inference regime의 불변을 증명하지 않는다. Agent Arena는 실제 Chrome에서도 Cloudflare 보안 확인이 남아 10월 측정값을 갱신하지 않았다.

## 최종 평가

**현재 선택은 문서 `high`/`xhigh`, 자동화 `xhigh`/`max`, 반복 구현의 자체 평가 후 도입이다. 장기 코딩은 완료 여부에 따라 effort를 올리고, 최종 원고는 Opus `high`/`xhigh`와 비교한다.**

아래 항목은 초판·D+7의 비교 기록이다. 현재 가격·벤치마크 버전과 모델군의 판단은 13절 및 선택 가이드를 우선한다.

- Sonnet 5 대비: 거의 모든 평가에서 큰 폭으로 개선됐고, `low`~`high`의 작업당 비용은 약 20~40% 낮다. 단 `max`는 출력 토큰이 늘어 더 비싸다.
- Opus 5.5 대비: `max`에서는 Terminal-Bench·AA Coding Agent Index·AutomationBench에서 비슷하거나 앞서지만, 같은 점수를 내는 비용은 코딩·추론에서 대부분 Opus 5.5가 낮다. 같은 effort의 작업당 비용은 `medium` 56%, `high` 41% 낮고 출력은 약 30% 빠르다. 갱신 때 확인한 업무 자동화(AutomationBench 1.0.6)와 Vals Index v2.1에서는 Sonnet 5.5가 동급 품질을 더 싸게 냈다. 장기 도구 세션(Agent Arena)은 동급이지만 P50 비용이 Opus 5.5 `high`의 1.9배다.
- Fable 5.1 대비: AA Index, CursorBench, AA CAI에서 더 싼 설정으로 Fable 5.1 `max`와 같거나 높다. 법률·세무 등 도메인 에이전트와 사실 지식은 Fable 5.1이 앞선다.
- GPT-6 계열 대비: Terminal-Bench·Code Migration·AutomationBench·지식 업무 Elo에서 앞서지만, GPT-6.1 Sol이 AA Index·AA Coding Agent Index에서 Sonnet 5.5 `xhigh`급 점수를 작업당 1/3 이하 비용으로 내고 IOI는 GPT-6 Astra가 높다.
- 약점: 사실 지식(AA-Omniscience Accuracy 54%, SimpleQA Verified 47%), 법률 에이전트, Toolathlon Pass³, `max`의 토큰 폭증이다.
- effort: `high`에서 시작하고, 잘 정의된 작업·지연 민감 작업은 `medium`, 대량 처리는 `low`로 내린다. `xhigh` 이상이 필요하면 Opus 5.5의 낮은 effort와 먼저 비교한다. 업무 자동화는 `xhigh`에서 시작한다.
- 주의점: `between_tools`·강제 tool 호출·computer use toolset 등 breaking change를 먼저 처리하고, 보안 인접 작업은 Sonnet 5 fallback 여부를 확인한다.

관련 문서: [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]], [[AI/claude/claude-opus-5.5|Claude Opus 5.5 보고서]], [[AI/claude/claude-fable-5.1|Claude Fable 5.1 보고서]]
