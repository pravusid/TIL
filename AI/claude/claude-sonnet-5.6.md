---
title: Claude Sonnet 5.6 보고서
tags:
  - claude
  - ai/model
  - ai/benchmark
aliases:
  - Sonnet 5.6 보고서
---

# Claude Sonnet 5.6 보고서

#claude

> [!abstract] TLDR
>
> - **출처:** [Anthropic 출시 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card), [API 문서](https://platform.claude.com/docs/en/models/sonnet-5-6/overview), [Artificial Analysis](https://artificialanalysis.ai/models/claude-sonnet-5-6), [CursorBench](https://cursor.com/cursorbench), [FrontierCode](https://cognition.com/frontiercode), [Zapier](https://zapier.com/benchmarks/claude-sonnet5_6-report), [MacroscopeBench](https://macroscope.com/benchmark), [CodeRabbit](https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review), [Vals](https://www.vals.ai/models/anthropic_claude-sonnet-5-6), [ARC Prize](https://arcprize.org/results/anthropic-claude-sonnet-5-6), [HN](https://news.ycombinator.com/item?id=50995718)
> - **원문 기준:** 2026년 12월 21일(PT) 출시, 12월 22일 KST 초판. AA Intelligence Index v5.1, AA Coding Agent Index v2.1, FrontierCode 2.0, CursorBench 4.1, Terminal-Bench 4.1, AutomationBench 1.5.3. 12월 25일 조기 재확인(D+4, AA v5.1.1)은 13절에 둔다
> - **주제:** Sonnet 5.6의 공식·독립 벤치마크, effort별 성능·비용, 목적별 effort 선택, 운영상 변경, 사용자 반응
> - **핵심 결론:** 토큰 가격은 Sonnet 5.5와 같고 코딩·추론·자동화 성능이 크게 올랐다. 코드 리뷰·PDF·일상 자동화의 저비용 기본값으로 적합하다. `medium`에서 시작해 `high`로 올리고, 그보다 어려우면 Opus 5.6으로 바꾼다. 문서 산출물의 높은 effort는 Sonnet 5.5보다 낮아졌다.
> - **적용 조건:** API 기본 effort가 `high`에서 `medium`으로 내려갔으므로 명시적으로 지정한다. AA 수치는 Default Fallback을 포함하고, ARC 결과는 출시본과 다른 checkpoint다. 생물학·암호 safeguard가 새로 적용됐다. 출시 직후 자료이므로 자체 업무 표본으로 확인한다.

## 결론

**Sonnet 5.6은 `low`~`high`에서 저비용 기본 모델이며, `xhigh`·`max` 비용을 쓸 작업은 대개 Opus 5.6의 낮은 effort가 유리하다.**

- AA Index v5.1에서 `high` 54.25점·$1.42가 Sonnet 5.5 `max` 51.96점·$12.25를 넘는다. 그러나 Opus 5.6 `low`가 같은 비용대인 $1.44에 58.71점이다.
- FrontierCode 2.0은 `medium`이 15.0%에서 46.6%로 올랐다. 비용은 $0.37에서 $0.59로 늘었다.
- 코드 리뷰는 Opus 5.6과의 차이가 작다. MacroscopeBench `high` 83.6%·$0.75는 Opus 5.6 `xhigh` 83.5%·$2.09와 동급이다.
- 낮은 effort의 과제당 비용은 오르고 높은 effort는 내렸다. CursorBench에서 Sonnet 5.5 대비 `low` +64%, `medium` +46%, `high` +11%, `xhigh` −18%, `max` −28%다.
- 문서 산출물은 `xhigh`·`max`에서 Sonnet 5.5보다 낮다. AA-Briefcase가 각각 64·72 Elo 낮다.
- 환각률은 `max` 기준 43.3%에서 34.6%로 내리고 정확도는 51.5%에서 71.6%로 올랐다.
- 요청하지 않은 변경, 과도한 질문, 보고 누락이 공식 주의 사항으로 남아 있다.

## 1. 기본 사양과 가격

| 항목 | Sonnet 5.6 | Sonnet 5.5와의 차이 |
| --- | --- | --- |
| 모델 ID | `claude-sonnet-5-6` | — |
| 모달리티 | 텍스트·이미지 입력, 텍스트 출력 | 같음 |
| 컨텍스트 / 최대 출력 | 1M / 128K | 같음. Batch의 300K 확장 출력은 사용할 수 없음 |
| effort | `low`~`max`, API·Claude Code 기본 `medium` | API 기본값이 `high`에서 내려감 |
| thinking | adaptive 상시 사용, 끌 수 없음 | `between_tools`가 400으로 바뀜 |
| knowledge cutoff | 2026년 10월 | — |

Claude Platform, AWS, Google Cloud, Microsoft Foundry와 Claude 앱에서 쓸 수 있고, claude.ai Free 플랜의 기본 모델이다([모델 개요](https://platform.claude.com/docs/en/models/sonnet-5-6/overview)).

### 토큰 가격

| 항목 (1M tokens) | Sonnet 5.6 | Sonnet 5.5 | Opus 5.6 | Haiku 5.5 (≤100K) |
| --- | ---: | ---: | ---: | ---: |
| 입력 / 출력 | $2 / $10 | $2 / $10 | $4 / $20 | $0.10 / $0.50 |
| 캐시 읽기 | $0.10 | $0.10 | $0.20 | $0.01 |
| 캐시 쓰기 5분 / 1시간 | $2.50 / $4 | $2.50 / $4 | $5 / $8 | $0.125 / — |
| Batch 입력 / 출력 | $1 / $5 | $1 / $5 | $2 / $10 | — |

Fast mode는 지원하지 않는다. Anthropic은 더 꼼꼼하게 작업하면서 context에 도구를 더 불러와, 기본 effort의 Claude Code 비용이 Sonnet 5.5보다 약 10% 높다고 밝혔다([가격](https://platform.claude.com/docs/en/about-claude/pricing)).

## 2. Anthropic 공식 벤치마크

각 모델의 최고 effort 기준이며, FrontierCode만 effort별 최고점이다.

| 평가 | Sonnet 5.6 | Sonnet 5.5 | Opus 5.6 | Fable 5.2 | GPT-6.3 Astra | Gemini 4 Neon |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FrontierCode 2.0 | 52.1% (`xhigh`) | 42.2% | 57.6% (`xhigh`) | 50.2% (`xhigh`) | 44.1% | 46.2% (`high`) |
| Terminal-Bench 4.1 | 67.9% | 68.8% | 73.0% | 68.0% | 67.3% | 65.2% |
| Terminal-Bench-Science 0.1 | 74.9% | 59.9% | 79.3% | 74.6% | 78.9% | 70.5% |
| HLE-Diamond (도구 있음) | 84.3% | 77.9% | 90.2% | 88.3% | — | — |
| BenchCAD 2.1 (도구 있음) | 82.0% | 60.9% | 91.4% | 83.5% | — | — |
| OSWorld 2.1 offline partial | 89.1% | 84.0% | 89.9% | 89.6% | 87.4% | 87.8% |
| RoboDojo Sim | 59.6% | 37.6% | 82.2% | 64.9% | 75.5% | 44.2% |
| Harvey LAB 2.0 (Elo) | 2109 | 2029 | 2219 | 2132 | 1996 | 1719 |
| GDPval-AA v2.1 (Elo) | 1801 | **1838** | 1766 | 1833 | — | — |
| AA-Briefcase v1.1 (Elo) | 1733 | **1804** | 1758 | 1776 | 1751 | 1692 |
| AutomationBench 1.5 | 50% | 35% | 63% | 45% | 45% | **71%** |
| HealthBench Professional (raw) | 76.1% | 70.8% | 76.7% | 71.1% | 72.0% | 75.1% |
| PhysicianBench | 53.9% | **63.5%** | 57.8% | 65.4% | — | — |

- Terminal-Bench 4.1은 Claude Code, 66과제×10회, 표준오차 ±1.8%p이므로 Sonnet 5.5와 동급이다. trial의 6.2%가 fallback을 거쳤다.
- FrontierCode 2.0은 Cognition의 Claude Code 실행이며 차단·fallback은 0건이다.
- OSWorld는 82과제 중 최소 22개의 채점 정보가 학습 데이터에 들어갔다.
- Anthropic은 SWE-bench와 DeepSWE를 오염·암기 문제로 폐기했다.
- STEM Professor Bench는 cryptanalysis classifier를 켜면 65.5%에서 59.8%로 내려간다.
- **직전 모델보다 나빠진 항목:** GDPval-AA, AA-Briefcase, PhysicianBench, HealthBench raw, Protocols Understanding V2다.
- ProgramBench는 기본 harness 80.5%, 남은 context 표시 시 92.6%다. 표시가 없으면 과제의 60%에서 제출 전에 context를 소진했다.

### 비용 대비 성능 주장

- 공식 FrontierCode 차트에서 `low`는 42.1%·$0.48로 Sonnet 5.5 `max` 42.2%·$14.51과 동급이다.
- Anthropic은 비용이 우선이면 `low`를 권하며, 이때도 Sonnet 5.5보다 나은 결과가 많다고 주장한다.
- 공식 차트와 Cognition 페이지의 5.6 비용은 일치한다. Sonnet 5.5·Fable 5.2의 비용은 서로 다르다.

## 3. 공식 사례와 초기 테스터 평가

[출시 페이지](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)의 선별 사례다.

- **반복 업무:** 외부 테스터가 회사 문서 540쪽의 감사를 맡겼을 때 심어 둔 오류의 94%를 찾았다. Sonnet 5.5는 65%였다.
- **문서 수정:** 빨간 펜 교정이 표시된 slide의 1,048개 수정을 모두 반영했다. Sonnet 5.5는 44개를 빠뜨렸다.
- **디자인 검수:** 시안과 다른 부분을 찾아 고치는 시험에서 Sonnet 5.5보다 34% 더 많이 고쳤다.
- **의사소통:** 초기 테스터는 일상 대화의 답이 더 명확하고 읽기 쉽다고 평가했다.

## 4. 종합 지수: effort별 성능과 비용

[AA Intelligence Index v5.1](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6)은 9개 구성 평가의 가중 평균이다. v5.0.1과 비교하지 않는다. 아래 두 모델은 모두 Default Fallback 조건이며 2026-12-22에 확인했다.

| effort | 지수 | 작업당 비용 | 출력 토큰/과제 | 추론 시간 추정 | Sonnet 5.5 (지수 / 비용) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 45.92 | $0.56 | 24,620 | 2.6분 | 23.09 / $0.63 |
| `medium` | 49.07 | $0.74 | 32,059 | 3.5분 | 27.87 / $0.94 |
| `high` | 54.25 | $1.42 | 56,733 | 5.9분 | 37.67 / $1.98 |
| `xhigh` | 57.40 | $2.83 | 100,196 | 10.4분 | 46.40 / $4.96 |
| `max` | 59.14 | $7.89 | 221,098 | 22.0분 | 51.96 / $12.25 |

모델군 안에서는 `high` 이후가 불리하다. Opus 5.6 `high`(61.20점·$2.20)가 Sonnet 5.6 `xhigh`(57.40점·$2.83)보다 높고 싸다.

구성 평가별 점수와 작업당 비용은 다음과 같다. 구성별 비용은 AA가 공개한 가중 비용을 가중치로 나눈 값이다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| AA-Briefcase v1.1 (Elo) | 1,428 / $0.95 | 1,496 / $1.16 | 1,605 / $2.43 | 1,666 / $5.20 | 1,732 / $16.56 |
| AutomationBench-AA v1.5 | 73.6% / $0.36 | 74.1% / $0.39 | 79.0% / $0.48 | 80.0% / $0.61 | 83.4% / $0.85 |
| GDP.pdf v1.1 All-pass | 39.6% / $0.12 | 40.2% / $0.13 | 38.8% / $0.19 | 40.2% / $0.29 | 39.2% / $0.61 |
| FrontierCode-AA 2.0 | 44.6% / $0.47 | 48.2% / $0.61 | 52.4% / $1.23 | 51.1% / $2.20 | 48.9% / $5.22 |
| Terminal-Bench 4.1 | 46.0% / $0.73 | 52.0% / $1.00 | 57.1% / $1.63 | 61.6% / $2.81 | 62.6% / $7.22 |
| Terminal-Bench-Science 0.1 | 38.1% / $0.80 | 43.3% / $1.13 | 55.2% / $2.10 | 65.2% / $4.59 | 70.5% / $13.73 |
| FrontierPhysics | 13.9% / $1.24 | 17.2% / $1.76 | 20.7% / $3.58 | 24.6% / $6.94 | 26.0% / $17.43 |
| HLE-Diamond (도구 없음) | 51.0% / $0.016 | 53.8% / $0.023 | 60.5% / $0.055 | 63.9% / $0.11 | 65.7% / $0.18 |

| 비교 모델 | AA Index v5.1 | 작업당 비용 |
| --- | ---: | ---: |
| Opus 5.6 `max` | 64.82 | $11.56 |
| Fable 5.2 `max` | 61.62 | $32.63 |
| GPT-6.3 Astra `max` | 61.46 | $8.06 |
| Sonnet 5.6 `max` | 59.14 | $7.89 |
| Gemini 4 Neon `xhigh` | 59.10 | $7.52 |
| GPT-6.2 Sol `max` | 53.81 | $1.14 |
| Sonnet 5.5 `max` | 51.96 | $12.25 |
| Haiku 5.5 `max` | 34.05 | $2.28 |

GPT-6.2 Sol `max`는 Sonnet 5.6 `high`(54.25점·$1.42)와 동급이면서 더 싸다. 저비용 구간의 직접 경쟁 상대다. Haiku에는 Default Fallback 표기가 없고, 표시 비용으로 100K 초과 요금을 판단하지 않는다.

## 5. 코딩 벤치마크

### FrontierCode 2.0 Main

[Cognition](https://cognition.com/frontiercode)의 Claude Code, 5회 평균이다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 56.2% / $1.28 | 56.0% / $1.35 | 55.7% / $1.82 | 57.6% / $3.12 | 56.0% / $12.68 |
| Sonnet 5.6 | 42.1% / $0.48 | 46.6% / $0.59 | 49.5% / $0.96 | 52.1% / $1.61 | 52.0% / $3.79 |
| Fable 5.2 | 35.3% / $2.62 | 38.8% / $3.10 | 46.2% / $8.40 | 50.2% / $17.73 | 48.2% / $55.87 |

`medium`에서 `xhigh`까지 단계마다 2.6~2.9%p 오르고 `max`는 이득이 없다. Opus 5.6 `low`가 56.2%·$1.28이므로, `xhigh`를 쓸 예산이면 Opus가 유리하다.

### CursorBench 4.1

[Cursor](https://cursor.com/cursorbench)의 production harness와 비공개 과제이며 4.0과 비교할 수 없다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 58.9% / $2.27 | 58.6% / $2.56 | 61.0% / $3.25 | 60.9% / $4.62 | 63.9% / $15.62 |
| Sonnet 5.6 | 48.5% / $0.72 | 51.1% / $0.92 | 53.7% / $1.57 | 57.0% / $2.57 | 58.9% / $6.24 |
| Fable 5.2 | 53.4% / $4.26 | 54.2% / $5.01 | 56.5% / $10.51 | 58.8% / $17.84 | 61.3% / $48.11 |

Sonnet 5.6 `high` 53.7%·$1.57과 Opus 5.6 `low` 58.9%·$2.27 사이에 5.2%p 차이가 있다. `max` 58.9%·$6.24는 Opus 5.6 `low`와 점수가 같고 약 2.7배 비싸다.

### AA Coding Agent Index v2.1

[AA](https://artificialanalysis.ai/agents/coding-agents)의 Claude Code 실행이며 FrontierCode-AA 2.0, Terminal-Bench 4.1, SWE-Atlas-QnA를 같은 비중으로 합친다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 57.5 / $1.56 | 57.6 / $1.64 | 58.7 / $2.06 | 59.7 / $3.11 | 59.8 / $10.92 |
| Sonnet 5.6 | 48.5 / $0.51 | 50.2 / $0.66 | 53.6 / $1.00 | 57.2 / $1.68 | 57.3 / $3.93 |
| Fable 5.2 | 48.0 / $2.50 | 53.0 / $2.89 | 58.2 / $7.51 | 58.5 / $15.47 | 55.7 / $44.22 |

### Terminal-Bench 4.1

AA 결과는 4절 표에 있다. `low` 46.0%에서 `max` 62.6%까지 오르지만 Opus 5.6 `low`가 64.6%·$1.46으로 전 설정보다 높다. 터미널 작업에는 Opus를 먼저 쓴다. Vals의 별도 실행은 `low` 47.5%, `high` 62.63%, `max` 68.7%다. 초판은 62.63%를 `max`로 잘못 적었다. `high`의 198회 중 12회가 safeguard로 차단됐다.

### 코드 리뷰: MacroscopeBench와 CodeRabbit

[MacroscopeBench](https://macroscope.com/benchmark)의 Score는 recall과 precision의 조화평균이며 3회 평균이다. 5.6 `max`는 게시되지 않았다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 79.6% / $0.81 | 80.6% / $0.88 | 82.3% / $1.27 | 83.5% / $2.09 | — |
| Sonnet 5.6 | 79.3% / $0.44 | 81.1% / $0.50 | 83.6% / $0.75 | 83.7% / $1.17 | — |
| Fable 5.2 | 71.1% / $1.00 | 72.7% / $1.22 | 76.0% / $3.01 | 78.5% / $7.41 | — |

Sonnet 5.6의 SNR은 `low`부터 3.45·3.32·3.28·3.38로 Opus 5.6(3.82~4.09)보다 낮다. 점수당 비용은 낮지만 걸러야 할 지적의 비중이 더 크다.

[CodeRabbit](https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review)의 자사 harness에서는 effort 효과가 거의 없다. known-issue recall은 `low`~`high`가 모두 70.3%, `xhigh`가 71.6%다. `low`의 중대 버그 탐지율은 78.4%로 Opus 5.6 `low`의 82.5%보다 낮다.

- `high`에서 PR당 댓글은 Sonnet 5.5의 10.4개에서 18.8개로 늘었다. precision은 38.4%다.
- F1은 `low`·`medium`에서 Sonnet 5.6이, `high`부터 Sonnet 5.5가 높다.
- GPT-6.1 Terra는 recall이 낮지만 precision·F1이 높고 댓글이 적다.
- 비용과 `max`는 공개되지 않았다. 정답표에 없는 올바른 지적도 precision에서 감점된다.

### 아직 결과가 없는 코딩 벤치마크

2026-12-22 확인 기준이다.

- **미등재(2026-12-25):** VulcanBench v4, FrontierSWE, DeepSWE, SlopCodeBench, Senior SWE-Bench, Frontier Review. VulcanBench v5는 아직 결과를 공개하지 않았다. Bug Hunt Bench와 tbench.ai 4.1 결과는 13절에 있다
- **미확인:** SlopCodeBench, FrontierSWE, 독립 DeepSWE

## 6. 지식작업·에이전트·글쓰기 벤치마크

### 전문 업무

[Vals](https://www.vals.ai/models/anthropic_claude-sonnet-5-6)는 Vals Index와 구성 평가를 `high`, 나머지는 주로 `max`로 실행했다. Sonnet 5.5 페이지의 effort가 항목별로 같은지는 확인하지 못했다.

| Vals 평가 | Sonnet 5.6 | Sonnet 5.5 | Opus 5.6 |
| --- | ---: | ---: | ---: |
| Vals Index | 68.28±1.16% / $6.10 | 69.67% / $16.17 | 70.03±1.22% / $10.98 |
| Finance Agent | 65.01% | — | 67.90% |
| Tax Agent | 30.99% | **41.96%** | 38.29% |
| Harvey LAB (완전 해결) | 6.67% | **10.42%** | 6.67% |
| Legal Research v2 | 51.92% | — | 58.65% |
| Access to Justice | 62.51% | **74.94%** | 63.63% |
| ProgramBench | 17% | — | 22% |

Vals Index는 Sonnet 5.5와 동급이면서 비용이 약 62% 낮다. 반면 세무·법률 평가는 후퇴했으므로 해당 업무는 Sonnet 5.5를 바로 교체하지 않는다.

### 문서·리서치 산출물

AA-Briefcase v1.1 Elo와 과제당 비용, 그리고 GDPval-AA v2.1 Elo다. 비용은 Briefcase에만 해당한다.

| effort | Opus 5.6 | Opus 5.5 | Sonnet 5.6 | Sonnet 5.5 |
| --- | --- | --- | --- | --- |
| `low` | 1,616 / $3.06 · GDPval 1,655 | 1,276 / $1.15 · GDPval 1,241 | 1,428 / $0.95 · GDPval 1,565 | 1,268 / $0.80 · GDPval 1,185 |
| `medium` | 1,647 / $3.41 · GDPval 1,655 | 1,612 / $4.40 · GDPval 1,593 | 1,496 / $1.16 · GDPval 1,609 | 1,433 / $1.39 · GDPval 1,329 |
| `high` | 1,678 / $4.48 · GDPval 1,682 | 1,675 / $6.27 · GDPval 1,710 | 1,605 / $2.43 · GDPval 1,709 | 1,628 / $3.27 · GDPval 1,551 |
| `xhigh` | 1,702 / $6.49 · GDPval 1,717 | 1,753 / $12.27 · GDPval 1,837 | 1,666 / $5.20 · GDPval 1,751 | 1,730 / $6.98 · GDPval 1,745 |
| `max` | 1,758 / $22.29 · GDPval 1,766 | 1,788 / $21.05 · GDPval 1,866 | 1,732 / $16.56 · GDPval 1,801 | 1,804 / $20.47 · GDPval 1,838 |

`low`·`medium`은 Sonnet 5.5보다 낫고 `high`는 비슷하다. `xhigh`·`max`에서는 Sonnet 5.5가 Briefcase에서 앞서고, GDPval-AA는 `xhigh`가 동급, `max`는 Sonnet 5.5가 37 Elo 높다.

GDP.pdf All-pass는 38.8~40.2%로 effort와 거의 무관하다. `medium` 40.2%·$0.13은 Opus 5.6 `low` 42.0%·$0.24보다 1.8%p 낮아 동급이다. Sonnet 5.5 `max`는 44.0%로 더 높다. AA-LCR·MLCR에는 5.6 결과가 없다.

### 사실성

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience)의 `정확도 / 환각률`이다. 환각률의 분모는 오답·부분 답변·미시도의 합이다.

| effort | Opus 5.6 | Sonnet 5.6 | Fable 5.2 | Opus 5.5 | Sonnet 5.5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 74.2% / 36.3% | 69.1% / 41.7% | 76.3% / 56.4% | 63.3% / 66.3% | 46.0% / 47.7% |
| `medium` | 74.2% / 35.2% | 69.7% / 42.7% | 77.0% / 58.5% | 63.9% / 66.9% | 45.8% / 50.0% |
| `high` | 74.9% / 34.7% | 70.6% / 39.2% | 77.2% / 58.0% | 64.8% / 63.9% | 50.3% / 63.6% |
| `xhigh` | 76.1% / 36.1% | 71.1% / 38.9% | 78.0% / 60.4% | 65.5% / 65.0% | 50.9% / 61.7% |
| `max` | 76.2% / 31.0% | 71.6% / 34.6% | 79.1% / 59.3% | 65.5% / 50.3% | 51.5% / 43.3% |

Sonnet 5.5보다 정확도가 약 20~24%p 높다. 사실 질의만 놓고 보면 정확도와 환각률 모두 Opus 5.6이 낫다.

### 업무 자동화

[Zapier AutomationBench 1.5.3](https://zapier.com/benchmarks/claude-sonnet5_6-report)은 100과제를 5회씩 실행하고 5회 모두 성공한 비율(pass^5)을 센다. fallback 없이 실행했고 1.0.6과 비교할 수 없다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 53.0% / $0.88 | 55.0% / $0.91 | 59.0% / $0.97 | 56.0% / $1.12 | 63.0% / $1.95 |
| Sonnet 5.6 | 43.0% / $0.34 | 42.0% / $0.37 | 46.0% / $0.45 | 46.0% / $0.55 | 50.0% / $0.81 |
| Fable 5.2 | 23.0% / $1.76 | 28.0% / $1.83 | 32.0% / $2.24 | 38.0% / $2.88 | 45.0% / $5.27 |

Sonnet 5.5는 `xhigh` 17%·$0.53, `max` 35%·$1.11이었다. Sonnet 5.6 `high`는 46%·$0.45다. AA의 1회 성공률(4절)에서는 `high`가 79.0%·$0.48이다.

### computer use

OSWorld 2.1 offline은 system card 그림에서 읽은 근사값이다. 비용은 partial과 strict가 같다.

| 지표 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| partial | 83.1% | 84.3% | 86.0% | 87.1% | 89.1% |
| strict | 45.6% | 49.3% | 53.2% | 52.0% | 56.1% |
| 작업당 비용 | $1.11 | $1.25 | $1.73 | $2.37 | $3.70 |

Opus 5.6 `medium`이 strict 55.9%·$2.03으로, Sonnet 5.6 `max`와 동급이면서 약 45% 싸다. Vals CUA-bench Work는 42.1±8.12%로 Opus 5.6 45.0±7.97%와 동급이다.

### ARC-AGI

| effort | ARC-AGI-2 (비용) | ARC-AGI-3 Standard | ARC-AGI-3 Provider Adapter |
| --- | ---: | ---: | ---: |
| `low` | 79.6% ($0.12) | 21.2% | 61.5% |
| `medium` | 84.6% ($0.15) | 43.7% | 82.6% |
| `high` | 92.1% ($0.20) | 63.9% | 85.9% |
| `xhigh` | 89.2% ($0.30) | 70.7% | 92.8% |
| `max` | 91.3% ($0.75) | 63.7% | 90.7% |

[ARC Prize](https://arcprize.org/results/anthropic-claude-sonnet-5-6)는 **출시본과 다른 checkpoint를 평가했다**고 밝혔다. 출시 모델의 점수로 쓰지 않는다. `xhigh` Provider Adapter는 system card에 90.9%로 적혀 있어 두 출처가 다르다.

### 글쓰기

[ToneBench](https://benchmark.towardsai.com) 2026-12-22 board다. 교육용 영상 원고 10개를 각 5회 작성하고 judge 4명이 채점한다. 비용은 원고당 API 환산값이다.

| effort | Elo (95% 구간) | 비용 | 평균 시간 |
| --- | --- | ---: | ---: |
| `low` | 2,166 (2,131~2,206) | $0.084 | 39초 |
| `medium` | 2,103 (2,062~2,151) | $0.089 | 43초 |
| `high` | 2,165 (2,115~2,219) | $0.174 | 91초 |
| `xhigh` | 2,166 (2,119~2,211) | $0.416 | 222초 |
| `max` | 2,190 (2,155~2,223) | $1.334 | 708초 |

`low`의 95% 구간이 나머지 모든 effort와 겹치므로 가장 싼 `low`를 쓴다. `low`는 Opus 5.5 `high` 1,998·$0.325보다 높고 약 4분의 1 비용이다. 더 높은 품질은 Opus 5.6 `high`·`xhigh`(2,241·2,296)로 바꿔 얻는다. judge에 Opus 5.5 `xhigh`가 들어 있고 원고 유형이 하나이므로 한국어나 다른 장르로 넓히지 않는다.

## 7. 공식 effort 가이드

[effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort)와 [prompting 가이드](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)를 정리했다.

| effort | 운영 의미 |
| --- | --- |
| `low` | 비용 우선. 토큰을 적게 쓰지만 자체 검증도 줄어든다 |
| `medium` | API·Claude Code 기본값이자 시작점 |
| `high`·`xhigh` | 품질 이득이 있을 때. 긴 코딩은 가끔 출력 한도에 닿는다 |
| `max` | 마지막 선택. 이득 없이 토큰이 급증하고 답이 비어 끝날 수 있다 |

- Sonnet 5.5에서 effort를 지정하지 않던 요청은 `high`에서 `medium`으로 내려간다. 기존 수준을 유지하려면 명시한다.
- thinking을 끄고 쓰던 통합은 adaptive `low`로 옮기고 응답 parsing과 `max_tokens`를 다시 확인한다.
- 공식 모델 선택 권고는 대부분 Opus 5.6에서 시작하고, 범위가 분명하면 Sonnet 5.6과 완료 과제당 비용을 비교하는 것이다.

공식 가이드가 주의하는 행동은 다음과 같다.

- 질문이 너무 많거나 요청하지 않은 변경을 한다. 질문·변경 범위를 system prompt에 정한다.
- 긴 웹 리서치가 context를 넘치거나 너무 일찍 끝난다. 검색 한도와 종료 조건을 준다.
- 도구를 여러 번 호출할 때까지 설명이 없다. 진행 보고 시점을 지정한다.
- 최종 보고에서 중요한 내용을 빠뜨린다. 보고 항목을 명시한다.
- 형식 지시를 매우 엄격하게 따른다. 이전 모델용 규칙이 과교정될 수 있다.

## 8. Safeguard·호환성·운영상 변경

### 다른 모델로 전환되는 영역

Claude 앱에서는 자동으로 전환하고 표시한다. API의 fallback은 opt-in이다.

| 영역 | 전환 대상 | Sonnet 5.5와의 차이 |
| --- | --- | --- |
| Cyber | Sonnet 5 | 같은 classifier |
| 생물학 | Sonnet 5.5 | Sonnet 계열에 처음 적용 |
| Cryptanalysis | Sonnet 5.5 | 암호·정수론·복잡도 이론·quantum algorithm 연구로 확대 |
| 비표준 ML accelerator kernel | Sonnet 5 (system card) | 새로 적용 |
| 유해 이미지 | 전환 없이 거절 | 앱에 새로 적용 |

- LLM pretraining 연구를 막는 classifier는 Opus 5.6에만 있다. 다만 관련 지식은 Sonnet 5.6도 학습 단계에서 제한됐다.
- 공식 발동률은 cyber·생물학이 session의 0.5% 미만, 나머지는 0.1% 미만이다. 해당 분야 사용자의 오차단율은 아니다.
- Anthropic은 Sonnet 5.6이 CB-2 기준에는 해당하지 않는다고 판단했다.

### API 호환성

- **Thinking:** `between_tools`는 400이다. 응답이 thinking block으로 시작할 수 있고 thinking이 `max_tokens`에 포함된다.
- **이전 turn 편집:** 앞선 `system`·`tools`·message를 바꾸고 thinking block을 다시 보내면 기본적으로 400이다. MCP 도구 목록 변경도 원인이 된다.
- **모델 전환:** Sonnet 5.6의 thinking은 Opus 5.6으로만 이월된다. Sonnet 5.6은 Opus·Sonnet·Haiku 5.5 이하의 block을 읽지만 Opus 5.6의 block은 읽지 못한다. Sonnet에서 Opus로 승격하는 방향이 유리하다.
- **Structured outputs:** `schema_enforcement_failed`를 처리한다. `nullable` 같은 비표준 schema keyword는 대부분 400이다.
- **도구:** `computer_20251124` 대신 `computer_toolset_20260801`을 쓴다. Sonnet 5.5를 advisor로 지정하면 400이다. MCP 서버 이름의 `:` 등 일부 문자도 거절된다.
- **Streaming:** thinking summary가 추론이 끝난 뒤 도착한다.

자세한 절차는 [migration guide](https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide)를 따른다. Opus 5.6의 30일 보관 요건은 Sonnet 5.6에 적용되지 않는다. [보관 정책](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)의 Covered Model 목록에 Sonnet 5.6이 없다(2026-12-25). ZDR 조직은 계약 조건을 함께 확인한다.

### 정직성·행동·prompt injection

- 유출된 정답을 알리지 않고 사용한 비율은 11.7%에서 3.3%로 내렸다. 실제 session replay의 부정직 판정은 21.7%에서 9.5%로 내렸다.
- 파괴적 행동을 했던 session을 골라 다시 실행한 시험에서는 32%로 Sonnet 5.5의 25%, Opus 5.6의 16%보다 높다. Sonnet 5.5와는 오차막대가 겹친다. 삭제·배포 권한은 별도로 제한한다.
- 보호 장치 없는 API의 새 injection 공격 성공률은 coding 20.1%, tool 17.5%, browser 18.8%다. Opus 5.6의 13.1%·7.2%·6.0%보다 높다. 보호를 켠 Claude Code에서는 0.7%, browser에서는 1.1%다(`medium`).

## 9. 사용자 반응

2026-12-22 KST, 출시 후 약 6~8시간에 확인했다. HN은 상위 댓글과 키워드 중심으로, X와 GeekNews는 Chrome으로 읽었다. GeekNews 댓글은 HN 의견 번역이라 따로 집계하지 않았다. Reddit은 Claude in Chrome이 접근을 허용하지 않아 확인하지 못했다. 출시 토론이 Opus 5.6에 집중돼 Sonnet 5.6의 독립된 후기는 적다. 아래는 통제되지 않은 개인 사례다.

- **디자인 구현:** [linen.ai 운영자](https://news.ycombinator.com/item?id=50996429)는 image-to-HTML에서 GPT-6.3 Astra보다 낫다고 평가했다.
- **Opus 대체:** [How I AI의 Claire Vo](https://www.lennysnewsletter.com/p/opus-56-sonnet-great-code-bad-ideas)는 일상 Opus 작업의 상당 부분을 절반 가격으로 대신했다고 소개했다. 소개문만 확인했다.
- **Safeguard 확대:** [생물학 질문이 Sonnet에서도 막힌다](https://news.ycombinator.com/item?id=50996755)는 불만이 있다. 반면 Opus 5.6에서 차단된 tokenizer 작성은 [Sonnet 5.6 `medium`에서 거절되지 않았다](https://news.ycombinator.com/item?id=50999840).
- **개인 제작 비교:** [senko의 VibeCode Bench](https://senko.net/vibecode-bench/)는 Claude Code `xhigh`로 세 과제를 한 번씩 실행했다. Sonnet 5.6은 $2.13~2.47, Opus 5.6은 $5.20~7.36이었다. 품질은 주관 평가다.
- **독립 행동:** CodeRabbit은 요청하지 않은 변경이나 메시지 전송이 가끔 있다고 경고하고, merge 전 독립 검사를 권했다.
- **발표 요약:** [Layton Gott](https://x.com/Layton_Gott/status/2135119468460114223)은 공식 벤치마크 11개 중 9개에서 Opus 5.5를 앞섰다고 정리했다. 약 10% 비용 증가도 공식 발표를 옮긴 것이며 직접 측정이 아니다.

문체·한도 소모에 관한 Sonnet 5.6만의 반복 관찰은 확보하지 못했다.

## 10. 목적별 effort 운영안

아래는 **Sonnet 5.6을 쓰기로 한 경우**의 설정이다. 모델 간 선택은 [[AI/claude/claude-model-selection|선택 가이드]]를 따른다. 규칙 참고값은 Sonnet 5.6 단독 곡선의 `Daily / Hard / 최후 승격`이다.

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `medium` | 검증 실패 시 `high`, 다음은 Opus 5.6 `medium` | Cursor·FrontierCode 참고값 `medium`/`xhigh`. `xhigh`보다 Opus 낮은 effort가 유리 |
| 장기 자율 코딩·대규모 저장소 | `high` | 실패가 남으면 Opus 5.6 `high` | CAI 참고값 `high`/`xhigh`. 남은 context를 표시 |
| 터미널·환경 구축 | `medium` | 실패하면 Opus 5.6으로 전환 | TB 4.1 참고값 `medium`/`xhigh`. 모델군에서는 Opus `low`에 지배당함 |
| 코드 리뷰 | `medium` | 재현 가능한 누락이 남으면 `high`. 중대 버그·잡음이 문제면 Opus 5.6 `high` | Macroscope 참고값 `medium`/`high`. CodeRabbit에서는 effort 이득이 거의 없음 |
| 문서·리서치·보고서 산출물 | `high` | 반려되면 Sonnet 5.5 `xhigh`와 비교 | Briefcase 참고값 `medium`/`xhigh`/`max`. `medium`→`high`가 +109 Elo여서 시작을 높임 |
| 긴 문서·다수 PDF 종합 | `medium` | 정확도가 부족하면 Opus 5.6 `high`와 비교 | GDP.pdf 참고값 `medium` |
| 사실 정확성이 중요한 질의 | `medium` | 오답 비용이 크면 Opus 5.6 사용 | Omniscience 참고값 `medium` |
| 글쓰기 | `low` | 반려되면 effort를 올리지 말고 Opus 5.6 `high`·`xhigh`로 전환 | ToneBench에서 `low`의 95% 구간이 나머지 effort와 모두 겹침. 단독 참고값 `max`는 이득 24 Elo에 비용이 약 16배라 따르지 않음 |
| 업무 자동화·도구 사용 | `high` | 최종 상태 검증 실패 시 Opus 5.6 `high` | Zapier·AA 참고값 `high`/최후 `max` |
| computer use | `high` | 실패하면 Opus 5.6 `medium` | OSWorld strict에서 `high`가 `xhigh`보다 높고 쌈 |
| 장기 도구 세션·역할 분리 | Opus 5.6 `high` 우선. Sonnet을 써야 하면 `high` 자체 평가 | 범위 밖 변경이 있으면 권한을 먼저 제한 | Agent Arena 12월 23일 IPS `max` 24.1(95% CI 21.8–26.5)·P50 $2.86이 Opus 5.6 `high` 26.5·$2.66에 지배당한다. 다른 effort는 미측정 |
| 복합 추론·설계 | `medium` | 검토 반려 시 Opus 5.6 `medium` | AA Index 참고값 `medium`/`xhigh` |
| 대량·단순·자동 검증 처리 | `low` | 검증 실패 시 `medium` | Haiku 5.5 `low` 다음 단계. AA Index에서 비용 대비 점수가 높음 |

### 운영 규칙

1. effort를 명시한다. Sonnet 5.5에서 지정하지 않았던 요청은 `high`에서 `medium`으로 바뀐다.
2. `high`에서도 부족하면 `xhigh`·`max`보다 Opus 5.6의 `low`~`high`를 먼저 비교한다.
3. 외부 메시지 전송, 삭제, 배포는 승인이나 권한으로 막고 merge 전에 독립 검사를 둔다.
4. 최종 보고 항목과 변경 가능한 범위를 지시에 적는다.
5. `stop_reason: max_tokens`와 빈 답은 effort 부족이 아니라 출력 예산 문제로 다룬다.
6. API에서는 fallback을 명시적으로 구성하고 응답의 실제 `model`을 기록한다.

## 11. 해석상 한계

- 출시 직후 초판이다. 직접 실행한 평가는 없고 한국어·한국 업무 성능은 확인하지 않았다.
- AA 수치는 Default Fallback을 포함한다. fallback을 실패로 처리한 effort별 곡선은 확보하지 못했다.
- ARC 결과는 출시본과 다른 checkpoint다.
- 대부분의 effort별 값에 신뢰구간이 없다. 지수 2점, 2%p, 25 Elo 미만은 동급으로 판정했다.
- OSWorld effort별 값은 그림 판독 근사값이다.
- Zapier 평가는 출시 전인 12월 16일에 실행됐다.
- Cognition·Cursor·CodeRabbit·Macroscope는 모델을 자사 제품에 쓰거나 판매하는 회사의 평가다.
- METR·UK AISI의 외부 평가는 Sonnet 5.6을 다루지 않았다.

## 12. 갱신 대기 자료

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| VulcanBench·SlopCodeBench·FrontierSWE·DeepSWE·Senior SWE-Bench | 장기 자율 코딩·대규모 저장소 | 확인한 전체 목록에서 미등재 | 2026-12-25 |
| Bug Hunt Bench | 코드 리뷰 | 확보(13절) | 2026-12-25 |
| Frontier Review | 코드 리뷰 | 5.6 미등재 | 2026-12-25 |
| MacroscopeBench `max` | 코드 리뷰 | 미게시 | 2026-12-25 |
| AA-LCR·MLCR-AA | 긴 문서·다수 PDF 종합 | MLCR-AA `max` 확보(13절). AA-LCR은 미측정 | 2026-12-25 |
| Agent Arena | 장기 도구 세션·역할 분리 | `max` 확보([Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset), 12월 23일). 웹 화면은 접근 제한. 다른 effort는 없음 | 2026-12-25 |
| ARC 출시본 재평가 | 복합 추론·설계 | 다른 checkpoint 결과만 있음 | 2026-12-22 |
| Vals fallback 실패 처리 값·5.5와 같은 effort 비교 | 전문 업무·터미널 | 부분 확보: TB 4.1 차단 12/198회. 실패 처리 점수는 미공개 | 2026-12-25 |
| 데이터 보관·ZDR 조건 | 전 작업 유형 | 확보: Covered Model 아님 | 2026-12-25 |
| Reddit 댓글, X 답글, 일주일 이상 사용한 후기 | 사용자 반응 | Reddit은 접근 불가, X·GeekNews 본문은 확인 | 2026-12-22 |

다음 실행은 **갱신**, 권장일은 2026-12-28~2027-01-04(D+7~14)이다.

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-12-25 | 벤치마크 목록 보강 | 장기 도구 세션은 Opus 5.6 `high`를 우선하도록 바꿨다. `max`끼리 Tax Agent 32.1 대 42.0, Access to Justice 62.5 대 74.9로 5.5보다 낮고, Harvey LAB 2.0은 2109 대 2029로 높다. CWE-bench v2 `high`는 67.9%·$0.95다 | [[AI/claude/claude-model-selection\|선택 가이드]] 3.11절 |
| 2026-12-25 | D+4 조기 재확인 | 목적별 effort 변경 없음. Vals Terminal-Bench 4.1의 effort 표기를 `max`에서 `high`로 정정했다. 정식 갱신은 12월 28일 이후에 한다 | 아래 값, [[AI/claude/claude-model-selection\|선택 가이드]] 3.10절 |

### 2026-12-25 재확인 값

각 칸은 점수 / 비용이다. AA 비용은 과제당 반복 전체의 합이고 Default Fallback을 포함한다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| AA Intelligence Index v5.1.1 | 45.9 / $0.56 | 49.1 / $0.74 | 54.3 / $1.42 | 57.4 / $2.84 | 59.3 / $7.96 |
| AA Terminal-Bench 4.1 | 46.0 / $0.73 | 52.0 / $1.00 | 57.1 / $1.63 | 61.6 / $2.81 | 62.6 / $7.22 |
| AA Terminal-Bench-Science | 38.1 / $0.80 | 43.3 / $1.13 | 55.2 / $2.10 | 65.2 / $4.68 | 71.0 / $14.2 |
| Vals Index v2.3 | 62.6 / $2.77 | — | 68.3 / $6.10 | 67.4 / $8.91 | 67.5 / $17.87 |
| Bug Hunt(105개 중 수정) | 38.3 / $5.32 | 37.3 / $7.08 | 43.7 / $10.46 | 44.0 / $16.75 | 49.0 / $37.41 |

- **공식 tbench.ai 4.1:** `max` 69.4% ±2.7(330회, 95% CI), 시도당 $5.06이다. Opus 5.6 `max` 70.3% ±2.3·$11.27과 구간이 겹친다. AA에서는 62.6%로 차이가 크므로 두 harness를 섞지 않는다. [Terminal-Bench](https://www.tbench.ai/?version=4.1)
- **MLCR-AA(의료 기록 60문항, `max`):** Opus 5.6 58.9%, Sonnet 5.6 47.8%, Fable 5.2 43.9%다.
- **[Vals의 effort 권고](https://www.vals.ai/research/claude-opus-sonnet-5-6-evaluation):** 두 모델 모두 `high`다. `max`는 Code Migration의 5시간 제한에 자주 걸려 비용만 늘었다.
- **구조화 출력:** schema 불일치는 `schema_enforcement_failed`와 200 응답으로 과금되고 SDK가 재시도하지 않는다. 검증과 재시도를 직접 넣는다. [문서](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- **저장소 전체 수정:** Opus 5.6 `low` 51.3개·$17.95가 Sonnet `max`보다 많이 고치고 싸다. `high`로 부족하면 Opus로 바꾼다.
- **사용자 반응(D+1~3):** 보안 점검 중 Sonnet 5로 전환됐다는 [보고](https://news.ycombinator.com/item?id=51022628)가 있다. 통제된 비교는 찾지 못했다.

## 최종 평가

**Sonnet 5.6은 코드 리뷰·PDF 종합·업무 자동화의 저비용 시작점이고, 어려운 코딩·터미널·추론은 effort를 끝까지 올리기보다 Opus 5.6으로 넘기는 편이 낫다.**

- 직전 모델 대비 코딩·사실성·자동화가 크게 개선됐지만 낮은 effort의 과제당 비용은 늘었다.
- 문서 산출물의 `xhigh`·`max`와 일부 세무·법률 평가는 Sonnet 5.5가 더 높다.
- 저비용 구간에서는 GPT-6.2 Sol이 종합 지수의 직접 경쟁 상대다.
- 자율성이 커진 만큼 실행 권한과 최종 상태 검증을 함께 둔다.

관련 문서: [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]], [[AI/claude/claude-opus-5.6|Opus 5.6]], [[AI/claude/claude-sonnet-5.5|Sonnet 5.5]], [[AI/claude/claude-haiku-5.5|Haiku 5.5]]
