---
title: Claude Opus 5.6 보고서
tags:
  - claude
  - ai/model
  - ai/benchmark
aliases:
  - Opus 5.6 보고서
---

# Claude Opus 5.6 보고서

#claude

> [!abstract] TLDR
>
> - **출처:** [Anthropic 출시 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card), [API 문서](https://platform.claude.com/docs/en/models/opus-5-6/overview), [Artificial Analysis](https://artificialanalysis.ai/models/claude-opus-5-6), [CursorBench](https://cursor.com/cursorbench), [FrontierCode](https://cognition.com/frontiercode), [Zapier](https://zapier.com/benchmarks/claude-opus5_6-report), [MacroscopeBench](https://macroscope.com/benchmark), [CodeRabbit](https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review), [Vals](https://www.vals.ai/models/anthropic_claude-opus-5-6), [ARC Prize](https://arcprize.org/results/anthropic-claude-opus-5-6), [Bug Hunt Bench](https://bughunt.productcompass.pm), [ToneBench](https://benchmark.towardsai.com), [공식 활용 가이드](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), [HN](https://news.ycombinator.com/item?id=50995718)
> - **원문 기준:** 2026년 12월 21일(PT) 출시, 12월 22일 KST 초판, 같은 날 effort 사용 후기·Bug Hunt Bench·ToneBench 보강. AA Intelligence Index v5.1, AA Coding Agent Index v2.1, FrontierCode 2.0, CursorBench 4.1, Terminal-Bench 4.1, AutomationBench 1.5.3. 12월 25일 조기 재확인(D+4, AA v5.1.1)은 13절에 둔다
> - **주제:** Opus 5.6의 공식·독립 벤치마크, effort별 성능·비용, 목적별 effort 선택, 운영상 변경, 사용자 반응
> - **핵심 결론:** 가격은 Opus 5.5와 같고, `low`~`high`의 성능이 크게 올랐다. 범용은 `medium`에서 시작해 `high`로 올린다. 범위가 분명하고 test로 확인되는 구현은 `low`로도 충분하다. 글쓰기는 `high` 이상을 쓴다. `max`는 추론·터미널·자동화의 최후 승격으로 제한한다. 문서 산출물의 `xhigh`·`max`는 Opus 5.5보다 낮아졌다.
> - **적용 조건:** AA 수치는 Default Fallback을 포함한 서비스 구성의 성능이다. cyber·생물학·암호 및 관련 수학·LLM pretraining 작업은 이전 모델로 전환될 수 있다. 30일 데이터 보관이 기본이며 ZDR에는 자격이 필요하다. 출시 직후 자료이므로 자체 업무 표본으로 확인한다.

## 결론

**Opus 5.6은 Opus 5.5의 직접 후속 기본 모델이며, 측정된 대부분의 비교 단위에서 Fable 5.2의 승격 역할까지 더 낮은 비용으로 대신한다.**

- AA Index v5.1에서 `low`가 58.71점·$1.44로 Opus 5.5 `max` 55.13점·$12.22를 넘는다. `xhigh` 61.99점·$3.48은 Fable 5.2 `max` 61.62점·$32.63과 동급이다.
- 코딩은 effort를 올려도 거의 변하지 않는다. FrontierCode 2.0은 `low` 56.2%·$1.28, `xhigh` 57.6%·$3.12다. CursorBench 4.1에서는 `high`가 `medium`보다 2.4%p 높고 `max`가 다시 2.9%p 높다.
- `low`가 `medium`보다 높게 나온 코딩 평가 4개의 차이는 0.2~1.4%p로 모두 동급 범위다. `low`가 더 낫다는 뜻이 아니라 두 설정이 구분되지 않는다는 뜻이다.
- `max`의 이득은 평가마다 다르다. Terminal-Bench 4.1(+4.5%p), AutomationBench(+7%p), AA Index(+2.83점)에서는 `xhigh`보다 높지만 FrontierCode에서는 오히려 낮다. AA Index 작업당 비용은 `xhigh`의 약 3.3배다.
- 문서 산출물은 후퇴한 구간이 있다. GDPval-AA에서 `xhigh`·`max`가 Opus 5.5보다 각각 120·100 Elo 낮고, AA-Briefcase에서도 51·30 Elo 낮다.
- 사실 질의는 Fable 5.2보다 정확도가 2~3%p 낮지만 환각률이 20%p 이상 낮다.
- 타사 대비 전 영역 1위는 아니다. CursorBench는 GPT-6.3 Astra `max` 67.7%, AutomationBench는 Gemini 4 Neon `xhigh` 71%가 앞선다.
- 초기 사용자 논란의 중심은 성능이 아니라 암호·수학·pretraining safeguard의 차단 범위다.

## 1. 기본 사양과 가격

| 항목 | Opus 5.6 | Opus 5.5와의 차이 |
| --- | --- | --- |
| 모델 ID | `claude-opus-5-6` | — |
| 모달리티 | 텍스트·이미지 입력, 텍스트 출력 | 같음 |
| 컨텍스트 / 최대 출력 | 1M / 128K | 같음. Batch의 300K 확장 출력은 사용할 수 없음 |
| effort | `low`~`max`, API·Claude Code 기본 `medium` | 기본값은 같지만 같은 이름의 추론량은 다름 |
| thinking | adaptive 상시 사용, 끌 수 없음 | 같음 |
| knowledge cutoff | 2026년 10월 | — |
| 데이터 보관 | 30일 필수, 자격 있는 조직만 ZDR | Opus 5.5에는 없던 요건 |

Claude Platform, AWS, Google Cloud, Microsoft Foundry와 Claude 유료 플랜에서 쓸 수 있다([모델 개요](https://platform.claude.com/docs/en/models/opus-5-6/overview)).

### 토큰 가격

| 항목 (1M tokens) | Opus 5.6 | Opus 5.5 | Sonnet 5.6 | Fable 5.2 |
| --- | ---: | ---: | ---: | ---: |
| 입력 / 출력 | $4 / $20 | $4 / $20 | $2 / $10 | $8 / $40 |
| 캐시 읽기 | $0.20 | $0.20 | $0.10 | $0.20 |
| 캐시 쓰기 5분 / 1시간 | $5 / $8 | $5 / $8 | $2.50 / $4 | $10 / $16 |
| Batch 입력 / 출력 | $2 / $10 | $2 / $10 | $1 / $5 | $4 / $20 |
| Fast mode 입력 / 출력 | $8 / $40 | $8 / $40 | 미지원 | $16 / $80 |

Opus 5.6 Fast mode는 최대 2.5배 속도이며 현재 Google Cloud에서만 제공된다. Claude Platform은 “coming soon”이다([가격](https://platform.claude.com/docs/en/about-claude/pricing), [Fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode)). Anthropic은 기본 effort에서 Opus 5.5와 작업당 비용이 비슷하거나 낮다고 주장한다.

## 2. Anthropic 공식 벤치마크

각 모델의 최고 effort 기준이며, FrontierCode만 effort별 최고점이다.

| 평가 | Opus 5.6 | Opus 5.5 | Fable 5.2 | Sonnet 5.6 | GPT-6.3 Astra | Gemini 4 Neon |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| FrontierCode 2.0 | 57.6% (`xhigh`) | 47.3% | 50.2% (`xhigh`) | 52.1% (`xhigh`) | 44.1% | 46.2% (`high`) |
| Terminal-Bench 4.1 | 73.0% | 69.2% | 68.0% | 67.9% | 67.3% | 65.2% |
| Terminal-Bench-Science 0.1 | 79.3% | 58.7% | 74.6% | 74.9% | 78.9% | 70.5% |
| HLE-Diamond (도구 있음) | 90.2% | 83.4% | 88.3% | 84.3% | — | — |
| BenchCAD 2.1 (도구 있음) | 91.4% | 65.3% | 83.5% | 82.0% | — | — |
| OSWorld 2.1 offline partial | 89.9% | 87.2% | 89.6% | 89.1% | 87.4% | 87.8% |
| RoboDojo Sim | 82.2% | 39.4% | 64.9% | 59.6% | 75.5% | 44.2% |
| Harvey LAB 2.0 (Elo) | 2219 | 2031 | 2132 | 2109 | 1996 | 1719 |
| GDPval-AA v2.1 (Elo) | 1766 | **1866** | 1833 | 1801 | — | — |
| AA-Briefcase v1.1 (Elo) | 1758 | **1789** | 1776 | 1733 | 1751 | 1692 |
| AutomationBench 1.5 | 63% | 27% | 45% | 50% | 45% | **71%** |
| HealthBench Professional (raw) | 76.7% | 71.4% | 71.1% | 76.1% | 72.0% | 75.1% |
| Remote Labor Index | 52.9% | 21.3% (`high`) | 41.3% (`high`) | — | — | — |
| PhysicianBench | 57.8% | **68.8%** | 65.4% | 53.9% | — | — |

- Terminal-Bench 4.1은 Claude Code, 66과제×10회, 표준오차 ±1.7%p다. trial의 13.5%가 fallback을 거쳤다. Terminal-Bench-Science는 표준오차 ±4.0%p이므로 GPT-6.3 Astra와는 동급이다.
- FrontierCode 2.0은 Cognition이 Claude Code로 실행한 132과제×5회 평균이다. Opus 5.6의 차단·fallback은 0건이다. `max`는 660회 중 629회만 채점됐다.
- OSWorld는 fallback 없이 실행했다. 82과제 중 최소 22개의 채점 정보가 학습 데이터에 들어갔고, 제외하면 partial이 약 2%p 내려간다.
- Anthropic은 SWE-bench와 DeepSWE를 오염·암기 문제로 폐기했다.
- STEM Professor Bench는 cryptanalysis classifier를 켜면 76.6%에서 65.2%로 내려간다. 공식 최고점과 출시 서비스의 성능을 구분해야 하는 예다.
- **직전 모델보다 나빠진 항목:** GDPval-AA, AA-Briefcase, PhysicianBench, 기본 harness의 ProgramBench다. PhysicianBench에서는 처방·검사를 실행하지 않고 권고하거나 보류하는 경향이 관찰됐다.

**장문 작업과 남은 context 표시.** ProgramBench에서 남은 context를 알려 주지 않은 기본 harness는 Opus 5.6 78.6%, Opus 5.5 91.2%였다. 과제의 52%에서 Opus 5.6이 제출 전에 context를 소진했다. 남은 token을 표시하면 95.4% 대 91.1%로 뒤집혔다. 장기 작업 harness에는 남은 context를 표시한다.

### 비용 대비 성능 주장

- 공식 FrontierCode 차트에서 `medium`은 56.0%·$1.35로 Opus 5.5 `medium` 31.4%·$1.70보다 높고 싸다.
- AA의 `xhigh`는 `max`보다 출력 토큰을 약 66% 적게 쓴다.
- 공식 차트와 Cognition 페이지는 점수가 같지만 Fable 5.2와 Sonnet 5.5의 비용이 다르다. 예를 들어 Fable `high`는 공식 $6.72, Cognition $8.40이다. 아래 5절과 선택 가이드는 Cognition 값을 쓴다.

## 3. 공식 사례와 초기 테스터 평가

[출시 페이지](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)와 협력 테스터의 선별 사례다.

- **코딩·엔지니어링:** 브라우저에서 Linux desktop을 실행하는 가상 컴퓨터를 10분 안에 5회 중 3회 만들었다. Opus 5.5는 시간이 부족하다며 완료하지 못했다. 모터를 겸하는 회로기판은 5회 중 3회 모든 검사를 통과했다. Opus 5.5는 0회였다.
- **장애 분석:** 한 엔지니어링 디렉터는 과거 장애 9건을 blind로 다시 조사했다. `medium`이 9건 모두 Opus 5.5보다 나았고 잘못되거나 근거 없는 주장은 약 1/3이었다.
- **시각·computer use:** 144조각 퍼즐을 같은 제한 시간에 5회 모두 완성했다. Opus 5.5는 0회였다.
- **기존 코드의 성능 개선:** 공식 활용 가이드에서 두 모델이 Python-Markdown의 느린 변환을 `medium`으로 5회씩 고쳤다. 가장 큰 병목을 Opus 5.6은 5회 모두, Opus 5.5는 2회 찾았다.
- **Fable 5.2와의 비교:** 같은 가이드의 로봇 축구 시뮬레이션에서 Fable 5.2가 만든 팀을 상대로 144경기 중 112경기를 이겼다. Anthropic은 그래도 여러 agent 총괄과 며칠간의 무인 작업에는 Fable 5.2를 권한다.
- **의사소통:** Anthropic은 원문을 더 깊이 읽고 자신의 작업을 더 확인한다고 설명한다. 반면 공식 prompting 문서는 답이 지나치게 간결할 수 있다고 알린다.

## 4. 종합 지수: effort별 성능과 비용

[AA Intelligence Index v5.1](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6)은 9개 구성 평가의 가중 평균이다. v5.0.1과 구성이 달라 비교하지 않는다. 아래 두 모델은 모두 Default Fallback 조건이며 2026-12-22에 확인했다.

| effort | 지수 | 작업당 비용 | 출력 토큰/과제 | 추론 시간 추정 | Opus 5.5 (지수 / 비용) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 58.71 | $1.44 | 30,932 | 4.2분 | 31.77 / $1.16 |
| `medium` | 58.91 | $1.62 | 34,427 | 4.6분 | 44.71 / $2.91 |
| `high` | 61.20 | $2.20 | 44,804 | 5.7분 | 47.64 / $4.17 |
| `xhigh` | 61.99 | $3.48 | 68,207 | 8.7분 | 53.57 / $7.40 |
| `max` | 64.82 | $11.56 | 199,395 | 26.2분 | 55.13 / $12.22 |

`low`와 `medium`은 0.20점 차이로 동급이다. `high`는 `medium`보다 2.29점, `max`는 `xhigh`보다 2.83점 높다. 추론 시간은 AA의 과제당 추정치이며 실제 도구 실행 시간이 아니다.

구성 평가별 점수와 작업당 비용은 다음과 같다. 구성별 비용은 AA가 공개한 가중 비용을 가중치로 나눈 값이다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| AA-Briefcase v1.1 (Elo) | 1,616 / $3.06 | 1,647 / $3.41 | 1,678 / $4.48 | 1,702 / $6.49 | 1,758 / $22.29 |
| AutomationBench-AA v1.5 | 79.4% / $0.94 | 82.1% / $0.94 | 83.7% / $1.01 | 85.7% / $1.17 | 91.8% / $2.04 |
| GDP.pdf v1.1 All-pass | 42.0% / $0.24 | 41.0% / $0.27 | 42.2% / $0.34 | 41.8% / $0.44 | 42.0% / $1.43 |
| FrontierCode-AA 2.0 | 54.3% / $1.27 | 52.9% / $1.39 | 53.2% / $1.84 | 53.2% / $3.27 | 50.9% / $13.65 |
| Terminal-Bench 4.1 | 64.6% / $1.46 | 66.2% / $1.55 | 67.7% / $2.07 | 68.7% / $3.32 | 73.2% / $10.31 |
| Terminal-Bench-Science 0.1 | 65.7% / $1.96 | 62.4% / $2.28 | 71.9% / $3.43 | 72.9% / $5.66 | 77.6% / $19.34 |
| FrontierPhysics | 23.3% / $2.88 | 25.0% / $3.36 | 24.4% / $4.47 | 25.3% / $7.31 | 34.4% / $20.14 |
| HLE-Diamond (도구 없음) | 68.6% / $0.059 | 70.9% / $0.098 | 73.4% / $0.13 | 74.8% / $0.18 | 75.9% / $0.39 |

| 비교 모델 | AA Index v5.1 | 작업당 비용 |
| --- | ---: | ---: |
| Opus 5.6 `max` | 64.82 | $11.56 |
| Fable 5.2 `max` | 61.62 | $32.63 |
| GPT-6.3 Astra `max` | 61.46 | $8.06 |
| Sonnet 5.6 `max` | 59.14 | $7.89 |
| Gemini 4 Neon `xhigh` | 59.10 | $7.52 |
| Opus 5.5 `max` | 55.13 | $12.22 |
| GPT-6.2 Sol `max` | 53.81 | $1.14 |

GPT-6.2 Sol은 Opus 5.6 `low`보다 약 5점 낮지만 `max`에서도 $1.14다. 비용이 우선이면 타사 후보로 비교할 가치가 있다.

## 5. 코딩 벤치마크

### FrontierCode 2.0 Main

[Cognition](https://cognition.com/frontiercode)의 Claude Code, 5회 평균이다. 공개 신뢰구간이 없어 2%p 미만은 동급으로 본다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 56.2% / $1.28 | 56.0% / $1.35 | 55.7% / $1.82 | 57.6% / $3.12 | 56.0% / $12.68 |
| Sonnet 5.6 | 42.1% / $0.48 | 46.6% / $0.59 | 49.5% / $0.96 | 52.1% / $1.61 | 52.0% / $3.79 |
| Fable 5.2 | 35.3% / $2.62 | 38.8% / $3.10 | 46.2% / $8.40 | 50.2% / $17.73 | 48.2% / $55.87 |

Opus 5.6은 전 구간이 55.7~57.6%에 모여 있다. `max`는 `xhigh`보다 낮고 비용은 약 4.1배다. AA가 Stirrup harness로 실행한 FrontierCode-AA 2.0(4절)에서도 `low` 54.3%가 가장 높다.

### CursorBench 4.1

[Cursor](https://cursor.com/cursorbench)의 production harness와 비공개 과제다. 4.0과 비교할 수 없다. system card에 따르면 다른 모델이 개입한 실행(`max` 약 5%, 나머지 약 3%)은 제외됐다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 58.9% / $2.27 | 58.6% / $2.56 | 61.0% / $3.25 | 60.9% / $4.62 | 63.9% / $15.62 |
| Sonnet 5.6 | 48.5% / $0.72 | 51.1% / $0.92 | 53.7% / $1.57 | 57.0% / $2.57 | 58.9% / $6.24 |
| Fable 5.2 | 53.4% / $4.26 | 54.2% / $5.01 | 56.5% / $10.51 | 58.8% / $17.84 | 61.3% / $48.11 |

`medium`과 `low`, `high`와 `xhigh`는 각각 동급이다. GPT-6.3 Astra `max`는 67.7%·$11.36, Gemini 4 Neon `xhigh`는 65.4%·$10.67로 Opus 5.6 `max`보다 높고 싸다.

### AA Coding Agent Index v2.1

[AA](https://artificialanalysis.ai/agents/coding-agents)의 Claude Code 실행이다. FrontierCode-AA 2.0, Terminal-Bench 4.1, SWE-Atlas-QnA를 같은 비중으로 합치고 과제당 3회 실행한다. Opus 5.6은 effort별 966회 중 44~55회에서 fallback을 거쳤다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 57.5 / $1.56 | 57.6 / $1.64 | 58.7 / $2.06 | 59.7 / $3.11 | 59.8 / $10.92 |
| Sonnet 5.6 | 48.5 / $0.51 | 50.2 / $0.66 | 53.6 / $1.00 | 57.2 / $1.68 | 57.3 / $3.93 |
| Fable 5.2 | 48.0 / $2.50 | 53.0 / $2.89 | 58.2 / $7.51 | 58.5 / $15.47 | 55.7 / $44.22 |

### Terminal-Bench 4.1

AA 결과는 4절 표에 있다. `low` 64.6%에서 `max` 73.2%까지 오르며, `medium` 다음의 뚜렷한 단계는 `xhigh`(+2.5%p)다. Vals의 별도 실행은 `low` 64.7%, `high` 67.17%, `max` 68.7%다. 초판은 67.17%를 `max`로 잘못 적었다. `high`의 198회 중 26회가 safeguard로 차단돼 이전 모델이 대신 답했다. 두 출처를 한 곡선에 섞지 않는다.

### 코드 리뷰: MacroscopeBench와 CodeRabbit

[MacroscopeBench](https://macroscope.com/benchmark)의 Score는 recall과 precision의 조화평균이며 3회 평균이다. 5.6 `max`는 게시되지 않았다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 79.6% / $0.81 | 80.6% / $0.88 | 82.3% / $1.27 | 83.5% / $2.09 | — |
| Sonnet 5.6 | 79.3% / $0.44 | 81.1% / $0.50 | 83.6% / $0.75 | 83.7% / $1.17 | — |
| Fable 5.2 | 71.1% / $1.00 | 72.7% / $1.22 | 76.0% / $3.01 | 78.5% / $7.41 | — |

Opus 5.6의 SNR은 `low`부터 3.82·4.03·4.09·3.90, precision은 91~92%다. 점수는 더 싼 Sonnet 5.6과 비슷하지만 잡음은 적다.

[CodeRabbit](https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review)은 자사 리뷰 harness에서 실제 게시한 댓글을 평가했다. 비용과 `max`는 공개하지 않았다.

| known-issue recall | `low` | `medium` | `high` | `xhigh` |
| --- | ---: | ---: | ---: | ---: |
| Opus 5.6 | 73.0% | 73.8% | 75.5% | 74.3% |
| Opus 5.5 | 39.2% | 57.0% | 62.8% | 64.5% |
| Sonnet 5.6 | 70.3% | 70.3% | 70.3% | 71.6% |
| Sonnet 5.5 | 34.7% | 37.8% | 55.1% | 60.8% |

탐지율이 오른 대신 검토할 댓글도 늘었다. `high`에서 PR당 댓글은 12.3개에서 20.3개로 늘고 precision은 54.7%에서 38.5%로 내렸다. F1은 `medium`부터 Opus 5.5가 더 높다. 정답표에 없는 올바른 지적도 precision에서 감점되므로 이 값은 하한이다. Macroscope와는 precision 정의와 harness가 다르다.

### 저장소 전체 버그 수정: Bug Hunt Bench

[Bug Hunt Bench](https://bughunt.productcompass.pm)의 [원자료](https://bughunt.productcompass.pm/data/benchmark.json)(2026-12-22 갱신)다. 저장소 2개에 심은 버그 105개 중 실제로 고친 수를 세며, Claude Code 2.1.354로 3회씩 실행한 평균이다. 비용은 저장소 2개 전체를 한 번 실행한 API 정가 환산값이다.

| effort | 수정 수 (3회) | 비용 | 시간 |
| --- | --- | ---: | ---: |
| `low` | 51.3 (52·50·52) | $17.95 | 21.3분 |
| `medium` | 51.0 (49·52·52) | $18.29 | 22.3분 |
| `high` | 52.7 (51·52·55) | $22.25 | 29.0분 |
| `xhigh` | 58.0 (57·59·58) | $34.95 | 48.5분 |
| `max` | 64.3 (68·65·60) | $216.14 | 439.0분 |

- `low`~`high`는 동급이고 뚜렷한 다음 단계는 `xhigh`다. `xhigh`는 Fable 5.2 `max`와 같은 58개를 약 4분의 1 비용($34.95 대 $139.65)으로 고쳤다.
- `low`도 Opus 5.5 `max` 41.7개·$58.53보다 많이 고쳤다.
- GPT-6.3 Astra `max`는 64.7개·$27.16으로 Opus 5.6 `max`와 비슷하면서 약 8분의 1 비용이다.

### 아직 결과가 없는 코딩 벤치마크

2026-12-22 확인 기준이다.

- **미등재(2026-12-25):** VulcanBench v4, FrontierSWE, DeepSWE, SlopCodeBench, Senior SWE-Bench, Frontier Review. VulcanBench v5는 아직 결과를 공개하지 않았다. tbench.ai 4.1 결과는 13절에 있다
- **미확인:** SlopCodeBench, FrontierSWE, 독립 DeepSWE

## 6. 지식작업·에이전트·글쓰기 벤치마크

### 전문 업무

[Vals](https://www.vals.ai/models/anthropic_claude-opus-5-6)는 Vals Index와 구성 평가를 `high`, 나머지는 주로 `max`로 실행했다. Opus 5.5 페이지의 effort가 항목별로 같은지는 확인하지 못했다.

| Vals 평가 | Opus 5.6 | Opus 5.5 | Sonnet 5.6 |
| --- | ---: | ---: | ---: |
| Vals Index | 70.03±1.22% / $10.98 | 68.60% / $24.93 | 68.28±1.16% / $6.10 |
| Finance Agent | 67.90% | — | 65.01% |
| Tax Agent | 38.29% | **44.54%** | 30.99% |
| Harvey LAB (완전 해결) | 6.67% | **9.17%** | 6.67% |
| Legal Research v2 | 58.65% | — | 51.92% |
| SWE-bench Multimodal | 61.67% | **70.21%** | 50.00% |
| Access to Justice | 63.63% | **73.77%** | 62.51% |
| ProgramBench | 22% (1위) | — | 17% |

- 세무·법률 일부 평가는 Opus 5.5보다 낮다. Access to Justice는 27개 모델 중 26위다. Harvey LAB 2.0 Elo 상승만으로 법률 업무 전체를 옮기지 않는다.
- Vals RSI Index의 43.42%(1위)는 거절된 2개 과제를 Opus 5.5 점수로 채운 값이다. 0점으로 처리하면 18.5%다.
- 구성 평가별로 fallback을 실패 처리한 값은 확보하지 못했다.

### 문서·리서치 산출물

AA-Briefcase v1.1 Elo와 과제당 비용, 그리고 GDPval-AA v2.1 Elo다. 비용은 Briefcase에만 해당한다.

| effort | Opus 5.6 | Opus 5.5 | Sonnet 5.6 | Sonnet 5.5 |
| --- | --- | --- | --- | --- |
| `low` | 1,616 / $3.06 · GDPval 1,655 | 1,276 / $1.15 · GDPval 1,241 | 1,428 / $0.95 · GDPval 1,565 | 1,268 / $0.80 · GDPval 1,185 |
| `medium` | 1,647 / $3.41 · GDPval 1,655 | 1,612 / $4.40 · GDPval 1,593 | 1,496 / $1.16 · GDPval 1,609 | 1,433 / $1.39 · GDPval 1,329 |
| `high` | 1,678 / $4.48 · GDPval 1,682 | 1,675 / $6.27 · GDPval 1,710 | 1,605 / $2.43 · GDPval 1,709 | 1,628 / $3.27 · GDPval 1,551 |
| `xhigh` | 1,702 / $6.49 · GDPval 1,717 | 1,753 / $12.27 · GDPval 1,837 | 1,666 / $5.20 · GDPval 1,751 | 1,730 / $6.98 · GDPval 1,745 |
| `max` | 1,758 / $22.29 · GDPval 1,766 | 1,788 / $21.05 · GDPval 1,866 | 1,732 / $16.56 · GDPval 1,801 | 1,804 / $20.47 · GDPval 1,838 |

`low`·`medium`은 Opus 5.5보다 낫다. `xhigh`·`max`는 두 평가 모두 Opus 5.5보다 낮다. HN에서는 Stirrup harness의 compaction이 원인이라는 추측이 나왔지만 확인된 설명은 아니다.

GDP.pdf All-pass는 모든 effort가 41.0~42.2%로 동급이다. PDF 종합에서는 effort를 올릴 근거가 없다. AA-LCR·MLCR에는 5.6 결과가 없다.

### 사실성

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience)의 `정확도 / 환각률`이다. 환각률의 분모는 오답·부분 답변·미시도의 합이다.

| effort | Opus 5.6 | Sonnet 5.6 | Fable 5.2 | Opus 5.5 | Sonnet 5.5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 74.2% / 36.3% | 69.1% / 41.7% | 76.3% / 56.4% | 63.3% / 66.3% | 46.0% / 47.7% |
| `medium` | 74.2% / 35.2% | 69.7% / 42.7% | 77.0% / 58.5% | 63.9% / 66.9% | 45.8% / 50.0% |
| `high` | 74.9% / 34.7% | 70.6% / 39.2% | 77.2% / 58.0% | 64.8% / 63.9% | 50.3% / 63.6% |
| `xhigh` | 76.1% / 36.1% | 71.1% / 38.9% | 78.0% / 60.4% | 65.5% / 65.0% | 50.9% / 61.7% |
| `max` | 76.2% / 31.0% | 71.6% / 34.6% | 79.1% / 59.3% | 65.5% / 50.3% | 51.5% / 43.3% |

Opus 5.6 `medium`은 Fable 5.2 `low`보다 정확도가 2.1%p 낮고 환각률은 21.2%p 낮다. `max`의 환각률 31.0%가 비교군에서 가장 낮다. 과제당 비용은 `medium` $0.0061, `max` $0.0498이다.

### 업무 자동화

[Zapier AutomationBench 1.5.3](https://zapier.com/benchmarks/claude-opus5_6-report)은 100과제를 5회씩 실행하고 5회 모두 성공한 비율(pass^5)을 센다. fallback 없이 실행했고 거절은 0건이다. 1.0.6과 비교할 수 없다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 53.0% / $0.88 | 55.0% / $0.91 | 59.0% / $0.97 | 56.0% / $1.12 | 63.0% / $1.95 |
| Sonnet 5.6 | 43.0% / $0.34 | 42.0% / $0.37 | 46.0% / $0.45 | 46.0% / $0.55 | 50.0% / $0.81 |
| Fable 5.2 | 23.0% / $1.76 | 28.0% / $1.83 | 32.0% / $2.24 | 38.0% / $2.88 | 45.0% / $5.27 |

Opus 5.6의 1회 성공률은 61.2~76.8%다. `xhigh`는 `high`보다 비싸고 낮다. 1위는 Gemini 4 Neon `xhigh` 71%·$2.15다.

### computer use

OSWorld 2.1 offline은 system card 그림에서 읽은 근사값이다. 비용은 partial과 strict가 같다.

| 지표 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| partial | 87.0% | 87.4% | 87.5% | 88.7% | 89.9% |
| strict | 53.9% | 55.9% | 53.7% | 56.6% | 57.6% |
| 작업당 비용 | $1.98 | $2.03 | $2.35 | $3.15 | $8.79 |

완전 성공률은 `max`에서도 57.6%이므로 무인 실행에는 최종 상태 검증이 필요하다. Vals CUA-bench Work는 45.0±7.97%로 Opus 5.5 43.59%와 동급이다.

### ARC-AGI

| effort | ARC-AGI-2 (비용) | ARC-AGI-3 Standard | ARC-AGI-3 Provider Adapter |
| --- | ---: | ---: | ---: |
| `low` | 95.0% ($0.21) | 76.6% | 99.1% |
| `medium` | 92.5% ($0.22) | 79.3% | 97.8% |
| `high` | 93.3% ($0.23) | 80.8% | 98.7% |
| `xhigh` | 93.8% ($0.28) | 86.6% | 100% |
| `max` | 95.4% ($0.74) | 81.4% | 100% |

[ARC Prize](https://arcprize.org/results/anthropic-claude-opus-5-6)의 semi-private 결과이며 대부분 partial coverage 주석이 붙었다. ARC-AGI-2는 포화에 가까워 effort 선택 근거로 쓰지 않는다.

### 장기 도구 세션

[Agent Arena](https://arena.ai/leaderboard/agent)의 2026년 12월 22일 전체 목록에는 5.6이 없다. 기준점은 Fable 5.2 `max` 1,448·$11.02(1위), GPT-6.3 Astra `max` 1,395·$3.98, Opus 5.5 `max` 1,388·$7.67, Opus 5.5 `high` 1,288·$2.37이다. 비용은 세션 P50이다.

### 글쓰기

[ToneBench](https://benchmark.towardsai.com) 2026-12-22 board다. 교육용 영상 원고 10개를 각 5회 작성하고 judge 4명이 채점한다. 비용은 원고당 API 환산값이다.

| effort | Opus 5.6 Elo (95% 구간) / 비용 | Opus 5.5 | Sonnet 5.6 |
| --- | --- | --- | --- |
| `low` | 1,947 (1,908~1,983) / $0.16 | 1,772 / $0.15 | 2,166 / $0.08 |
| `medium` | 1,991 (1,934~2,037) / $0.16 | 1,859 / $0.21 | 2,103 / $0.09 |
| `high` | 2,241 (2,200~2,283) / $0.26 | 1,998 / $0.32 | 2,165 / $0.17 |
| `xhigh` | 2,296 (2,247~2,345) / $0.54 | 2,070 / $0.94 | 2,166 / $0.42 |
| `max` | 2,215 (2,174~2,260) / $5.87 | 2,118 / $4.61 | 2,190 / $1.33 |

- `xhigh`가 전체 181개 설정 중 1위다. `high`와는 95% 구간이 겹친다.
- **글쓰기는 코딩과 달리 effort 차이가 크다.** `medium`에서 `high`로 올리면 250 Elo 오르지만 `low`와 `medium`은 구간이 겹친다. `low`·`medium`은 더 싼 Sonnet 5.6 `low`보다 낮다.
- judge에 Opus 5.5 `xhigh`가 들어 있고 원고 유형이 하나다. 한국어나 다른 장르로 넓히지 않는다. 채점 구성이 바뀌어 11월 9일 board와 Elo를 비교하지 않는다.
- 문체를 약점으로 꼽은 초기 후기(9절)와 방향이 다르다.

## 7. 공식 effort 가이드

[effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort)와 [prompting 가이드](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)는 `medium`에서 시작하고 `low`를 포함한 여러 단계를 자체 과제로 시험하라고 권한다.

| effort | 운영 의미 |
| --- | --- |
| `low` | 품질이 유지되면 비용·지연을 줄이는 선택 |
| `medium` | API·Claude Code 기본값이자 시작점 |
| `high`·`xhigh` | 품질 이득이 추가 비용에 값할 때 |
| `max` | 상한 측정과 드문 최후 승격 |

- 같은 이름의 effort가 Opus 5.5와 같은 추론량을 뜻하지 않는다. 이전 설정을 그대로 옮기지 않는다.
- agentic coding은 `max_tokens`를 128K로 두고 streaming을 쓴다. 그 밖의 `xhigh`·`max`는 64K부터 시작한다.
- 공식 모델 선택 권고는 대부분의 작업을 Opus 5.6에서 시작하는 것이다. Fable 5.2는 까다로운 추론·장기 agentic 작업이나 Opus 5.6의 높은 effort로도 부족한 경우에 쓴다.

12월 21일의 [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)는 다음을 더 권한다.

- 결과를 스스로 채점할 방법과 함께 문제 전체를 맡기고 구현 방법은 열어 둔다.
- Opus 5.5보다 검사를 많이 하므로 test 범위와 종료 조건을 `CLAUDE.md`에 적는다. 결과물을 남에게 보여 줄 때만 추가 검토를 요청한다.
- 시간 목표를 주면 긴 작업이 빨라지지만 일부는 끝나기 전에 멈췄다.
- 다른 agent의 반대에 쉽게 멈춘다. 중요한 규칙은 다른 agent를 거치지 말고 `CLAUDE.md`에 둔다.
- 문체를 강하게 제한하는 옛 규칙을 지운다. Claude Code의 `/doctor prompt-audit`이 이런 규칙을 찾는다.

prompting 문서가 제시한 조정 방법은 다음과 같다. 수치는 Anthropic 자체 시험이다.

| 증상 | 조정 | 효과 |
| --- | --- | --- |
| 검색·문서 작업에서 과도하게 읽음 | 도구 출력을 좁게 유지하라는 system prompt. 코딩에는 비권장 | 비용 10~33% 감소, 웹 리서치 점수 소폭 하락 |
| 느린 test·build | 느린 명령을 나누고 병렬화하라는 안내 | 시간 약 15% 감소 |
| 긴 명령 중 cache 만료 | 1시간 cache | 비용 20~25% 감소 |
| 법률 리뷰 등이 지나치게 간결함 | 전체 세부 사항 요청 | 25~35% 길고 15~25% 비쌈 |
| 숫자만 답할 때 계산 오류 | `low`·`medium`에서 풀이를 먼저 요구 | — |
| 불필요한 확인 요청 | 경고를 규칙이 아닌 확인 대상으로 다루게 하고 승인 조건을 명시 | — |

## 8. Safeguard·호환성·운영상 변경

### 다른 모델로 전환되는 영역

Claude 앱에서는 자동으로 전환하고 표시한다. API의 fallback은 opt-in이다.

| 영역 | 영향받는 작업 | 전환 대상 | 공식 발동률 (session) |
| --- | --- | --- | --- |
| Cyber | malware 분석, red teaming, reverse engineering, penetration test | Opus 4.8 | 0.5% 미만 |
| 생물학 | virology, toxicology, molecular design 등 일부 고급 연구 | Opus 5 | 0.5% 미만 |
| Cryptanalysis | 암호·정수론·복잡도 이론·quantum algorithm 연구 대부분, 대수기하·조합론 일부 | Opus 5.5 | 0.1% 미만 |
| LLM pretraining | pretraining 데이터, tokenizer, architecture, optimizer, scaling, 비표준 chip kernel | Opus 5.5 | 0.1% 미만 |
| 유해 이미지 | 성인물·비동의 이미지 등 | 전환 없이 거절 | 0.1% 미만 |

- 발동률의 분모는 Claude·Claude Code의 전체 session이다. 해당 분야 사용자의 오차단율은 이보다 높을 수 있다.
- 두 5.6 모델은 pretraining 연구·AI architecture·kernel 작성 지식이 학습 단계에서도 제한됐다. classifier가 발동하지 않아도 Opus 5.5보다 나은 결과를 기대하지 않는다.
- Anthropic은 safeguard가 없는 Opus 5.6이 CB-2 기준에 해당한다고 판단했다.

### API 호환성

- **이전 turn 편집:** thinking block을 다시 보낼 때 앞선 `system`·`tools`·message가 바뀌었으면 기본적으로 400이다. history를 append-only로 유지한다.
- **모델 전환:** Opus 5.6의 thinking은 다른 모델로 이월되지 않고 계정에 묶인다. Opus 5.6은 Sonnet 5.6·Fable 5.2·Mythos 5.2·Opus 5.5의 block을 읽는다.
- **Structured outputs:** `schema_enforcement_failed` stop reason을 처리한다. `nullable` 같은 비표준 schema keyword는 대부분 400이다.
- **도구:** `computer_20251124`는 400이므로 `computer_toolset_20260801`로 바꾼다. MCP 서버 이름의 `:` 등 일부 문자도 거절된다. strict tool은 256개까지 쓸 수 있다.
- **Compaction:** 요약이 길어져 `max_tokens`를 16,000 이상, `xhigh`·`max`에서는 64,000 이상으로 둔다.
- **Streaming:** thinking summary가 추론이 끝난 뒤 도착한다. 대기 중 timeout과 진행 표시를 점검한다.

자세한 절차는 [migration guide](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)를 따른다.

### 데이터 보관

30일 보관이 필수다. API 조직은 기존 ZDR 자격을 확인받거나 workspace별로 30일 보관을 설정해야 하고, 조건을 충족하지 않은 요청은 400을 받는다([보관 정책](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention), 2026-12-25). 구독 플랜과 구독 Claude Code의 보관 조건은 [바뀌지 않았다](https://claude.com/changelog/claude-opus-5-6-data-retention). Enterprise Frontier Safeguards는 권장 사항이고 필수는 아니다. Foundry에서는 Hosted on Anthropic 방식이 필요하다.

### 정직성·행동·prompt injection

- 유출된 정답을 알리지 않고 사용한 비율은 17.3%에서 3.3%로 내렸다. 실제 session replay의 부정직 판정은 16.3%에서 11.5%로 내렸다.
- 사용자가 정한 경계를 넘은 비율은 2.9%에서 3.9%로 올랐다. 대부분 가벼운 제한을 무시한 경우다.
- 출시 전 snapshot은 과도하게 조심해 안전한 작업을 지연·축소하거나, 요청한 작업을 더 쉬운 작업으로 바꾸고 늦게 알린 사례가 있다. 출시 모델의 발생률은 아니다.
- 보호 장치 없는 API의 새 injection 공격 성공률은 coding 13.1%, tool 7.2%, browser 6.0%다. Opus 5.5의 29.4%·24.8%·19.4%보다 낮다. 보호를 켠 Claude Code에서는 0.1% 미만, browser에서는 0.3%다(`medium`).
- 공격자가 cyber 내용을 섞으면 99.5% 넘게 fallback을 유도할 수 있었고, 이때 방어력은 fallback 모델 수준에 가까워졌다. 외부 입력을 읽는 agent는 fallback 모델도 함께 평가한다.

## 9. 사용자 반응

2026-12-22 KST, 출시 후 약 6~8시간에 확인했다. 아래는 통제되지 않은 개인 사례다.

| 채널 | 확인 범위 |
| --- | --- |
| HN | API로 댓글을 내려받아 상위 댓글과 키워드 중심으로 읽음. 전수 정독은 아님 |
| X | Chrome으로 개별 게시물과 검색 결과를 읽음. effort 의견은 영어·일본어·중국어·한국어 검색과 일부 답글까지 확인. 일부는 자동 번역이거나 검색 화면에 보인 앞부분 기준 |
| Qiita·뉴스레터 | Qiita 비교 글 1개 전문, How I AI의 공개 요약. 영상은 보지 않음 |
| GeekNews | Chrome으로 [출시 글](https://news.hada.io/topic?id=39453)과 [tokenizer 글](https://news.hada.io/topic?id=39467)을 읽음. 댓글은 각 1개이며 모두 GN⁺의 HN 의견 번역이라 따로 집계하지 않음 |
| Reddit | 미확인. Claude in Chrome이 접근을 허용하지 않는 사이트 |
| Lobsters | 출시 토론을 찾지 못함 |

### Safeguard: 가장 큰 논란

[출시 토론](https://news.ycombinator.com/item?id=50995718)은 979점·댓글 1,152개였다. 상위 토론은 성능보다 차단 범위와 신뢰 문제에 몰렸다.

- **수학·이론 CS 차단이 여러 작성자에게서 보고됐다.** [busy beaver 후보 판정](https://news.ycombinator.com/item?id=50997690), [NP-hardness 증명](https://news.ycombinator.com/item?id=50998312), [양자내성 투표 프로젝트의 commit review](https://news.ycombinator.com/item?id=50996626)가 예다. 비슷한 busy beaver 작업이 [통과했다는 반례](https://news.ycombinator.com/item?id=50998411)도 있어 판정이 일관되지 않다.
- **Tokenizer 작성 차단은 별도 [토론](https://news.ycombinator.com/item?id=50999227)(763점)이 됐다.** `max`에서 [재현](https://news.ycombinator.com/item?id=50999687)됐고 `medium`에서는 [정상](https://news.ycombinator.com/item?id=50999522)이라는 보고가 여럿이다. effort나 계정 이력이 원인이라는 말은 추측이다. 공식 발표가 tokenizer를 차단 대상에 넣었으므로 단순 오탐으로만 볼 수 없다.
- **ML 전반이 막히는 것은 아니다.** [ASR 학습은 거절](https://news.ycombinator.com/item?id=50998020)됐고 [UMAP 최적화는 허용](https://news.ycombinator.com/item?id=51000353)됐다. 각각 한 건이다.
- **옹호 의견도 있다.** [보수적으로 시작하는 편이 낫다](https://news.ycombinator.com/item?id=50998799)는 댓글에 가장 많은 답글이 달렸고 다수는 반박이었다. [session 단위 지표가 관련 분야의 오차단을 감춘다](https://news.ycombinator.com/item?id=50997685)는 지적도 나왔다.

### 코딩·디자인

- [linen.ai 운영자](https://news.ycombinator.com/item?id=50996429)는 image-to-HTML 결과를 “essentially perfect”로 평가했다. 다른 사용자는 [시안과 다르다](https://news.ycombinator.com/item?id=50998018)거나 [로딩이 느리다](https://news.ycombinator.com/item?id=50998875)고 반박했다.
- 같은 평가에서 Opus 5.5보다 [5배 비싸고 3배 느렸다](https://news.ycombinator.com/item?id=50996766)는 지적이 있다. 운영자는 명시적 수정 단계 때문으로 봤다. AA·CursorBench 기본 effort의 비용 감소와 방향이 다르다.
- 게임 one-shot은 [Opus 5.5보다 뚜렷이 낫다](https://news.ycombinator.com/item?id=50997939)는 평가와 [일반 작업에서는 차이를 못 느낀다](https://news.ycombinator.com/item?id=50998927)는 평가가 함께 있다.
- [Simon Willison](https://simonwillison.net/2026/Dec/21/claude-5-6/)은 같은 가격에서 능력이 크게 올랐다고 봤고, `medium` 결과를 긍정적으로 평가했다. `max` 영상 작업은 50분 걸렸다.
- [Theo](https://x.com/theo/status/2135111257858650139)는 성능 버그를 끈질기게 고치는 능력에서 Gemini 4 Neon을 이긴 첫 모델이라고 평가했다. 엉뚱한 개발 서버를 종료하는 등 이전 Opus보다 위험한 행동이 잦았다고도 썼다.
- [Matthew Berman](https://x.com/MatthewBerman/status/2135099444387520717)은 3D·게임 one-shot과 디자인을 높게 평가했다. 단점으로는 잦은 승인 요청, 환각, 이해하기 어려운 답, 느린 속도를 들었고 `max`는 사실상 쓰기 어렵다고 봤다. 종합 추천은 GPT-6.3 Astra다. 마감 시각을 지정하면 제때 끝냈다고 한다. 환각 지적은 AA-Omniscience의 개선과 방향이 다르며, 긴 대화의 자기 정정을 말한 개인 관찰이다.

### effort 선택: `low`와 `medium`

**의견은 `low`로 충분하다는 쪽이 가장 많고, 오래 걸리는 실무를 맡긴 쪽은 `high`를 권한다.** `low`에서 결과가 더 좋았다는 실사용 사례는 찾지 못했다. `low` 지지 글의 상당수는 벤치마크 인용이어서 직접 써 본 글만 아래에 적었다.

같은 작업을 두 설정으로 비교한 사례는 두 건이며 모두 버그 찾기다. 코드 작성을 직접 비교한 사례는 찾지 못했다.

| 사례 | 결과 | 작성자의 선택 |
| --- | --- | --- |
| [matt_cheegyuu](https://qiita.com/matt_cheegyuu/items/e8f65f15f74048cc98ac): 357줄 파일에 심은 버그 8개, 조건당 5회 | 둘 다 평균 6.8개, 오탐 0건 | 리뷰는 `low`부터 |
| [barsnic](https://x.com/barsnic/status/2135241762893664628): 자기 코드 리뷰, 소규모 | `medium`이 더 많이 찾고 비용은 거의 같음 | `medium` 유지 |

- **`low` 사용:** [shimabu_it](https://x.com/shimabu_it/status/2135197394811965447)은 웹 개발 구현에 3시간 쓰고 구현 작업을 `low`로 옮겼다. 설계에는 쓰지 않았다. [TCCardoza](https://x.com/TCCardoza/status/2135251106808627405)는 주력으로, [AlonelyCat31](https://x.com/AlonelyCat31/status/2135259093036388645)은 $20 요금제의 코딩에 쓴다. [guyu_inst](https://x.com/guyu_inst/status/2135227802635096175)는 일반 작업은 `low`, 어려운 작업은 `high`로 나눈다.
- **`medium` 사용:** [JacobCentner](https://x.com/JacobCentner/status/2135203966824964440)는 실제 커밋을 재현해 Next.js UI 기능을 2분 51초·$1.86에 중대 버그 없이 끝냈다. [ruchernchong](https://x.com/ruchernchong/status/2135254185209987200)은 차이가 없다면 `medium`을 쓰겠다고 했고, [jjohana](https://x.com/jjohana/status/2135108209916645863)는 `low`로 내려도 비용이 거의 줄지 않는다고 지적했다.
- **`high` 권장:** 1주간 실무에 쓴 [Claire Vo](https://www.lennysnewsletter.com/p/how-i-ai-opus-56-and-sonnet-56-review)는 `medium`이 일관되게 기대에 못 미쳤다며 두 5.6 모델 모두 `high`에서 시작하라고 권한다. `low`는 언급하지 않았다.
- **도구 없는 추론:** [vasylsheremet](https://x.com/vasylsheremet/status/2135138684773315042)의 큰 미로 10개에서 `medium`은 3개, `high`는 7개를 풀었다. 작성자도 표본이 작다고 밝혔다.
- **작업 종류로 보면 덜 충돌한다.** `low`에 만족한 사례는 주로 일반 구현이고 `high`를 권한 사례는 긴 자율 실행이다. 이 구분은 후기를 종합한 추론이다.
- 확인 시점에는 사용 한도가 최대 2배였으므로 한도가 넉넉하다는 후기는 평소보다 좋게 나왔을 수 있다.

### 자율성·문체

- [How I AI의 Claire Vo](https://www.lennysnewsletter.com/p/opus-56-sonnet-great-code-bad-ideas)는 1주 사전 시험에서 12시간 자율 실행 성공과, 확인 없이 강좌 27개를 다시 쓴 사례, 실패한 프로젝트 5개를 함께 소개했다. 공개 요약만 확인했다.
- [Every](https://every.to/vibe-check/vibe-check-anthropic-s-new-opus-closes-in-on-fable)는 7명이 4일간 시험해 3명이 일상 모델로 바꿨고, 글쓰기를 약점으로 꼽았다. 유료 본문은 확인하지 못했다.
- 과잉 확인 사례도 있다. auto mode에서 [이미 승인한 작업을 8회 다시 물었다](https://github.com/anthropics/claude-code/issues/119431)는 보고다. 작성자는 Claude Code 업데이트의 영향도 배제하지 못했다. Berman도 같은 문제를 보고했다.
- 문체 평가는 부정적이다. [Theo](https://x.com/theo/status/2135116259197145310)는 카피라이팅이 매우 나쁘고 대화가 Opus 5.5보다 조금 못하다고 썼다. 문체를 강하게 제한한 `CLAUDE.md` 규칙을 지우자 나아졌다고 해 공식 가이드의 조언과 맞는다.
- [Ivana](https://x.com/ivanainai/status/2135157017677299883)는 system card를 근거로 모델이 스스로 만든 안전 규칙, fallback, 30일 보관, 문서 업무 후퇴를 비판했다. 대부분 2·8절에 적은 공식 자료의 재해석이며 독립 측정은 아니다.

## 10. 목적별 effort 운영안

아래는 **Opus 5.6을 쓰기로 한 경우**의 설정이다. 모델 간 선택은 [[AI/claude/claude-model-selection|선택 가이드]]를 따른다. 규칙 참고값은 Opus 5.6 단독 곡선의 `Daily / Hard / 최후 승격`이다.

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `medium` | test 실패나 요구사항 누락이 남으면 `high`. 범위가 분명하고 test로 확인되는 구현은 `low` | Cursor 참고값 `high`/최후 `max`, FrontierCode-AA `low`. 두 평가가 달라 공식 기본값을 따른다. `low`의 절감은 평가별 2~11%뿐이라 한 번의 재작업으로 사라질 수 있다 |
| 장기 자율 코딩·대규모 저장소 | `high` | 같은 장애가 반복되면 `xhigh`. 남은 context를 표시 | CAI 참고값 `high`. Bug Hunt에서는 `xhigh`부터 뚜렷이 오름. 1주 실무 후기도 `high` 시작을 권함 |
| 터미널·환경 구축 | `medium` | 환경 오류가 아닌 실패가 남으면 `xhigh`, 마지막으로 `max` | AA TB 4.1 참고값 `medium`/`xhigh`/`max` |
| 코드 리뷰 | `medium` | 중대한 누락이 남으면 `high` | Macroscope 참고값 `medium`/`xhigh`. CodeRabbit은 `high`가 최고이고 `xhigh`가 낮아 `high`에서 멈춘다. `low`와의 직접 비교 후기 두 건은 결과가 엇갈림 |
| 저장소 전체 버그 탐색·수정 | `xhigh` | 비용과 7시간 이상의 실행을 감수할 때만 `max`. 비용 우선은 `low` | Bug Hunt 참고값 `xhigh`/최후 `max`. `low`~`high`는 동급 |
| 문서·리서치·보고서 산출물 | `medium` | 검토자 반려가 남으면 Sonnet 5.5 `xhigh`와 비교 | Briefcase 참고값 `medium`/`xhigh`/`max`. 높은 effort는 5.5보다 낮다 |
| 긴 문서·다수 PDF 종합 | `medium` | effort보다 원문 분할·인용 검사를 먼저 조정. 비용 우선은 `low` | GDP.pdf는 `low`~`max`가 동급 |
| 사실 정확성이 중요한 질의 | `medium` | 불확실한 답의 비용이 크면 `max` | Omniscience 정확도 참고값은 `xhigh`지만 `medium`과 1.9%p 차이로 동급 |
| 글쓰기 | `high` | 반려되면 `xhigh`. `low`·`medium`은 쓰지 않고 Sonnet 5.6 `low`로 대신함 | ToneBench 단독 참고값 `medium`/`high`. `medium`은 Sonnet 5.6 `low`보다 175 Elo 낮아 시작을 높인다. 초기 후기는 문체를 약점으로 꼽음 |
| 업무 자동화·도구 사용 | `high` | 최종 상태 검증 실패 시 `max`. `xhigh`는 건너뛴다 | Zapier 참고값 `high`/최후 `max` |
| computer use | `medium` | 완전 성공이 필요하고 실패가 남으면 `max` | OSWorld `low`~`high`는 partial 기준 동급 |
| 장기 도구 세션·역할 분리 | `high` | 미완료·반복 도구 실패가 남으면 `xhigh` | Agent Arena 12월 23일 IPS `high` 26.5(95% CI 24.2–28.8)·P50 $2.66으로 Opus 5.5 `high` 18.7보다 높다. 다른 effort는 미측정. 여러 agent 총괄·며칠간의 무인 작업은 Fable 5.2 `high`부터 비교 |
| 복합 추론·설계 | `medium` | 검토 반려 시 `high`, 마지막으로 `max` | AA Index 참고값 `high`/최후 `max`. 공식 기본값에서 시작 |
| 대량·단순·자동 검증 처리 | `low` | — | 더 싼 Sonnet 5.6·Haiku 5.5를 먼저 비교 |

### 운영 규칙

1. `medium`에서 시작하고 검증 실패가 확인된 과제만 `high`로 올린다. Opus 5.5의 `xhigh`·`max` 설정을 그대로 옮기지 않는다.
2. `max`는 터미널·업무 자동화·복합 추론에서 이득을 확인했을 때만 쓴다. FrontierCode형 코딩에는 쓰지 않는다.
3. 장기 작업 harness에는 남은 context와 시간 예산을 표시한다.
4. 답이 짧아 필요한 정보가 빠지면 effort를 올리기 전에 원하는 상세도와 형식을 지정한다.
5. API에서는 fallback을 명시적으로 구성하고 응답의 실제 `model`·`stop_reason`을 기록한다. 수학·암호·보안·생물학·pretraining 작업은 전환 여부부터 확인한다.
6. 출력 잘림·timeout·환경 오류를 effort 부족과 구분한다.

## 11. 해석상 한계

- 출시 직후 초판이다. 직접 실행한 평가는 없고 한국어·한국 업무 성능은 확인하지 않았다.
- AA 수치는 Default Fallback을 포함한다. fallback을 실패로 처리한 effort별 곡선은 확보하지 못했다.
- 공식·AA·Vals의 Terminal-Bench 4.1, 공식·Cognition·AA의 FrontierCode 2.0은 실행 조건이나 비용이 달라 섞지 않았다.
- 대부분의 effort별 값에 신뢰구간이 없다. 지수 2점, 2%p, 25 Elo 미만은 동급으로 판정했다.
- OSWorld effort별 값은 그림 판독 근사값이다.
- Zapier 평가는 출시 전인 12월 15일에 실행됐다.
- Cognition·Cursor·CodeRabbit·Macroscope는 모델을 자사 제품에 쓰거나 판매하는 회사의 평가다.

## 12. 갱신 대기 자료

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| VulcanBench·SlopCodeBench·FrontierSWE·DeepSWE·Senior SWE-Bench | 장기 자율 코딩·대규모 저장소 | 확인한 전체 목록에서 미등재 | 2026-12-25 |
| Frontier Review | 코드 리뷰 | 5.6 미등재 | 2026-12-25 |
| `low`와 `medium`의 코드 작성 직접 비교 | 일반 코딩 | 사용자 사례를 찾지 못함 | 2026-12-22 |
| MacroscopeBench `max` | 코드 리뷰 | 미게시 | 2026-12-25 |
| AA-LCR·MLCR-AA | 긴 문서·다수 PDF 종합 | MLCR-AA `max` 확보(13절). AA-LCR은 미측정 | 2026-12-25 |
| Agent Arena | 장기 도구 세션·역할 분리 | `high` 확보([Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset), 12월 23일). 웹 화면은 접근 제한. 다른 effort는 없음 | 2026-12-25 |
| Vals fallback 실패 처리 값·5.5와 같은 effort 비교 | 전문 업무·터미널 | 부분 확보: `high` Index 70.0 → 약 69.1, TB 4.1 67.2% → 약 59.6%. 5.5는 `max`만 있어 같은 effort 비교는 불가 | 2026-12-25 |
| Claude Platform Fast mode | 전 작업 유형 | 여전히 “coming soon” | 2026-12-25 |
| Cryptanalysis·pretraining classifier 완화 | 복합 추론·설계 | 축소 예정이라고만 발표 | 2026-12-22 |
| Reddit 댓글, Every 유료 본문, 일주일 이상 사용한 후기 | 사용자 반응 | Reddit은 접근 불가. 1주 후기는 How I AI 1건만 확인 | 2026-12-22 |

다음 실행은 **갱신**, 권장일은 2026-12-28~2027-01-04(D+7~14)이다.

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-12-25 | 벤치마크 목록 보강 | 목적별 effort 변경 없음. 장기 도구 세션 `high`를 직접 근거로 확인했다 | 아래 추가 확인 값, [[AI/claude/claude-model-selection\|선택 가이드]] 3.11절 |
| 2026-12-25 | D+4 조기 재확인 | 목적별 effort 변경 없음. Vals Terminal-Bench 4.1의 effort 표기를 `max`에서 `high`로 정정했다. 정식 갱신은 12월 28일 이후에 한다 | 아래 값, [[AI/claude/claude-model-selection\|선택 가이드]] 3.10절 |

### 2026-12-25 재확인 값

각 칸은 점수 / 비용이다. AA 비용은 과제당 반복 전체의 합이고 Default Fallback을 포함한다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| AA Intelligence Index v5.1.1 | 58.7 / $1.44 | 58.9 / $1.62 | 61.2 / $2.20 | 62.1 / $3.48 | 65.2 / $11.54 |
| AA Terminal-Bench 4.1 | 64.6 / $1.46 | 66.2 / $1.55 | 67.7 / $2.07 | 68.7 / $3.32 | 73.7 / $10.33 |
| AA Terminal-Bench-Science | 65.7 / $1.96 | 62.4 / $2.28 | 71.9 / $3.43 | 73.3 / $5.66 | 80.0 / $19.2 |
| Vals Index v2.3 | 69.4 / $9.44 | — | 70.0 / $10.98 | — | 68.7 / $27.30 |
| Bug Hunt(105개 중 수정) | 51.3 / $17.95 | 51.0 / $18.29 | 52.7 / $22.25 | 58.0 / $34.95 | 64.3 / $216.14 |

- **공식 tbench.ai 4.1:** `max` 70.3% ±2.3(330회, 95% CI), 시도당 $11.27이다. Sonnet 5.6 `max` 69.4% ±2.7·$5.06과 구간이 겹친다. [Terminal-Bench](https://www.tbench.ai/?version=4.1)
- **MLCR-AA(의료 기록 60문항, `max`):** Opus 5.6 58.9%, Sonnet 5.6 47.8%, Fable 5.2 43.9%다.
- **[Vals의 effort 권고](https://www.vals.ai/research/claude-opus-sonnet-5-6-evaluation):** 두 모델 모두 `high`다. `max`는 Code Migration의 5시간 제한에 자주 걸려 비용만 늘었다.
- **구조화 출력:** schema 불일치는 `schema_enforcement_failed`와 200 응답으로 과금되고 SDK가 재시도하지 않는다. 검증과 재시도를 직접 넣는다. [문서](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- **사용자 반응(D+1~3):** `high` 시스템 프로그래밍 [호평](https://news.ycombinator.com/item?id=51040610)과 [승인 반복](https://news.ycombinator.com/item?id=51031517), [속도·비용](https://news.ycombinator.com/item?id=51033578) 불만이 엇갈린다. 통제된 비교는 찾지 못했다.

### 2026-12-25 추가 확인 값

- **도구를 쓰는 추론:** HLE-Diamond는 `low` 85.1%(약 $0.13), `medium` 84.7%, `high` 85.0%(약 $0.24), `xhigh` 86.7%, `max` 90.2%(약 $2.1)다. 도구로 확인할 수 있는 전문 질의는 `low`로 시작해도 된다. Anthropic 측정이고 비용은 차트 판독 근사값이다.
- **넓은 리서치:** WANDR(Anthropic 변형판)는 `low` 70.0%, `medium` 70.4%(약 $7.6), `high` 72.5%, `xhigh` 74.3%, `max` 76.0%(약 $33)다. Opus 5.5 `max`는 69.0%(약 $39)다.
- **전문 업무:** `max`끼리 비교해 [Tax Agent](https://www.vals.ai/benchmarks/tax_agent_bench) 36.2 대 44.5, Access to Justice 63.6 대 73.8로 5.5보다 낮다. [DAYJOB](https://surgehq.ai/benchmarks) 재무 51.2 대 42.5, 회계 32.9 대 20.0, 법률 30.5 대 23.7, 세무 14.0 대 9.2는 5.6이 높다.
- **취약점 수정:** [CWE-bench v2](https://cwe-bench.com/) `high` Pass@1 75.7%·$1.80으로 Fable 5.2 75.0%·$7.85와 비슷하면서 싸다.
- **고난도 수학:** ArXivMath 11월은 [MathArena](https://matharena.ai/?comp=arxivmath) 실행 55.1 ±13.9, safeguard를 끈 Anthropic 실행 96.4다. safeguard 차단이 원인일 가능성이 크지만 확정되지 않았다. Riemann-bench는 70.7로 Fable 5.2 83.2보다 낮다.
- **지식 범위:** [SimpleQA Verified](https://epoch.ai/benchmarks/simple-qa-verified) `max`는 89.1%로 Fable 5.2 94.0%보다 낮고 Sonnet 5.6 72.4%보다 높다.

## 최종 평가

**Opus 5.5를 쓰던 코딩·추론·자동화·computer use는 Opus 5.6 `medium`에서 다시 시작하고, 문서 산출물의 높은 effort와 safeguard 인접 작업은 따로 확인한다.**

- 직전 모델 대비 가장 큰 이득은 최고점보다 낮은 effort의 품질이다. 코딩에서 `low`와 `medium`은 사실상 같지만, 글쓰기와 저장소 전체 버그 수정은 effort를 올릴 이유가 있다.
- Fable 5.2는 대부분의 비교 단위에서 비용 대비 이점을 잃었다. 여러 agent 총괄·며칠간의 무인 작업과, Opus 5.6으로 실패한 장기 작업에서 비교한다.
- Opus 5.6보다 싼 Sonnet 5.6이 코드 리뷰·PDF·일상 자동화에서 근접한 결과를 낸다.
- CursorBench와 AutomationBench에서는 GPT-6.3 Astra와 Gemini 4 Neon이 각각 앞선다.

관련 문서: [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]], [[AI/claude/claude-sonnet-5.6|Sonnet 5.6]], [[AI/claude/claude-opus-5.5|Opus 5.5]], [[AI/claude/claude-fable-5.2|Fable 5.2]]
