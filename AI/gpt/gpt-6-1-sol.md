---
title: GPT-6.1 Sol 보고서
tags:
  - chatgpt
  - ai/model
  - ai/benchmark
aliases:
  - GPT-6.1 Sol 보고서
---

# GPT-6.1 Sol 보고서

#chatgpt

> [!abstract] TLDR
>
> - **출처:** [OpenAI 출시 페이지](https://openai.com/ko-KR/index/introducing-gpt-6-1-sol/), [모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning), [System Card addendum](https://deploymentsafety.openai.com/gpt-6-1-sol), [Artificial Analysis](https://artificialanalysis.ai/models/gpt-6-1-sol)·[AA 기사](https://artificialanalysis.ai/articles/gpt-6-1-sol-replaces-gpt-6-sol-after-just-7-days-with-near-astra-intelligence), [Cognition FrontierCode](https://devin.ai/blog/gpt-6-1-sol), [OpenRouter](https://openrouter.ai/openai/gpt-6.1-sol), [Hacker News](https://news.ycombinator.com/item?id=49896586), [GeekNews](https://news.hada.io/topic?id=34500), X 게시물. 갱신: [AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents), [FrontierCode 리더보드](https://cognition.com/frontiercode), [VulcanBench](https://vulcanbench.com/benchmarks/swe-v4-gpt61-sol-v318.html), [Vals AI](https://www.vals.ai/models/openai_gpt-6.1-sol), [ARC Prize](https://arcprize.org/leaderboard), [Agent Arena](https://arena.ai/leaderboard/agent), [Towards AI 글쓰기 benchmark](https://x.com/Whats_AI/status/2105034923967213954), [Cafe Bench](https://www.getdot.ai/blog/cafe-bench-gpt-6-1-sol-sonnet-5-5), [Bug Hunt Bench](https://bughunt.productcompass.pm/)·[공개 원자료](https://bughunt.productcompass.pm/data/benchmark.json)
> - **원문 기준:** 2026년 9월 29일(DevDay) 출시 자료, Artificial Analysis Intelligence Index v4.3.2, AA Coding Agent Index v1.5, FrontierCode 1.1, VulcanBench Frontier v4, Vals Index. 2026년 9월 30일(출시 D+1) 확인(초판), 2026-10-05(갱신, D+6), 2026-10-21(후속 사건·갱신 대기 자료 재확인), 2026-11-10(후속 갱신: AA Index v5.0.1·CAI v2.0·FrontierCode 2.0·Terminal-Bench 4.1을 이전 버전과 분리)
> - **주제:** GPT-6.1 Sol의 공식·독립 벤치마크, effort별 성능·비용, GPT-6 Sol·Astra와의 관계, 목적별 effort 선택, 운영상 변경, 사용자 반응
> - **핵심 결론:** 범용 시작은 Sol `medium`, 어려운 코딩은 `high`를 유지한다. 새 AA v5.0.1에서 Sol `medium` 46.35·$0.3594, `high` 50.33·$0.5910, `max` 54.61·$1.2721이다. 과거 v4.3.2와의 점수 차이는 성능 변화가 아니다. 글쓰기 모델군은 ToneBench의 GPT-6 Sol `medium`을 먼저 비교한다. 코드 리뷰는 MacroscopeBench의 잡음 지표와 Bug Hunt Bench를 함께 반영해 Sol `high`를 기본으로 둔다. 저장소 전체 버그 탐색·수정은 `xhigh`, 검증된 미탐지는 `max`를 비교한다. Terra `medium`은 한정 diff 비용 실험 후보로 좁힌다. FrontierCode 2.0은 Cognition Codex와 AA 표준의 곡선이 달라 harness별로 판단한다.
> - **적용 조건:** 2~9절의 출시·D+6 및 10월 표는 당시 snapshot이다. 최신 원출처 대조·접근 공백은 12·13절을 따른다. AA 모델군 22개 설정·10개 비교 단위와 Sol 단독을 각각 계산했고, Cognition Codex·MacroscopeBench·Agent Arena도 별도 계산했다. 지수 버전, harness, fallback, 평균 비용·P50 비용·평가 전체 비용을 섞지 않는다. Vals·Agent Arena·현재 확보한 CAI v2.0은 `max`만 재확인했다. 접근 제한은 실제 Chrome으로 재시도했으며 공개 표를 못 읽은 범위는 미확인으로 남겼다.

## 결론

**Sol의 범용 `medium`·`high` 운영을 유지하며, 코드 리뷰는 `high` 기본·저장소 전수 탐색과 수정은 `xhigh` 비교로 둔다.**

- AA Index v5.0.1의 모델군 Daily 참고값은 Sol `medium`, Hard는 Sol `max`다. Sol 단독 Hard는 `xhigh`다. 실무 Hard `high`는 새 Cognition 코딩 결과와 기존 DeepSWE·VulcanBench의 시간·행동 제약을 함께 반영한 선택이다.
- **코드 리뷰는 두 평가를 함께 판단한다.** Terra `medium`의 Macroscope F1·비용 우세는 유지되지만 Signal / Noise는 Sol `high` 6.93 대 Terra 3.69다. Bug Hunt에서는 Sol `high` 36.5/105(2회), `xhigh` 42.7/105(3회), Terra `medium` 7.3/105(3회)였다. 범용은 Sol `high`, 전체 탐색·수정은 `xhigh`를 비교한다. 반복 수·작업 범위가 달라 두 점수를 합산하지 않는다.
- 일반 코딩 결과는 harness에 따라 갈린다. Cognition FrontierCode 2.0 Codex는 Sol `high` 34.8%·$0.65에서 시작해 `max` 39.0%·$1.03을 비교한다. AA 표준 2.0은 Terra `medium`을 Daily 참고값으로 낸다. 범용 기본값을 바꿀 일관된 근거는 부족해 Terra는 검증 가능한 작업의 비용 실험 후보로 둔다.
- 문서 산출물은 AA-Briefcase의 Sol `high` → `xhigh` → `max` 경로가 유지된다. 긴 PDF는 Sol `high`가 최고점 32.0%다. 새 지수의 문서 점수·비용을 GDPval의 비용으로 대신 쓰지 않는다.
- AA-Omniscience v1.1은 `xhigh` 42.37·$0.009176이 참고값이지만 `high` 41.0·$0.004933와 1.37점 차이로 동급이다. 일반 질의는 `high`를 유지하고 사실 누락이 검증될 때 `xhigh`를 비교한다. `max`는 `xhigh`에 지배당한다.
- 공식 Terminal-Bench는 4.1로 바뀌었다. Sol Codex `max` 60.9% ±3.0와 Astra 60.3% ±2.8은 CI가 겹친다. 이 결과를 과거 4.0의 58.2%와 증감 비교하지 않으며, 평가 전체 비용을 작업당 비용으로 쓰지 않는다.
- Agent Arena 11월 8일 표의 Sol `max` 12.53% ±1.12·P50 $1.03은 Terra·Astra와 CI가 겹친다. effort 곡선과 통제된 과제 분포가 없어 장기 세션 시작 `medium`을 바꾸지 않는다. 글쓰기는 10월 전면 재실행한 ToneBench를 새 단위로 반영한다. Sol 단독 대량 초안은 `low`, 길이 준수가 중요하면 `xhigh`를 쓰고, 모델군 글쓰기는 이전 GPT-6 Sol `medium`을 먼저 비교한다.

## 1. 기본 사양과 가격

| 항목 | 내용 |
| --- | --- |
| 모델 ID | `gpt-6.1-sol` |
| 출시 | 2026년 9월 29일(DevDay 2026). GPT-6 Sol 출시(9월 22일) 7일 뒤다. 함께 기대되던 GPT-6.1 Astra는 내부 안전성 테스트 후 출시가 취소됐다(WSJ 보도, OpenAI 확인) |
| 제공 경로 | API(Chat Completions·Responses·Batch), ChatGPT Work·Codex(Plus·Pro·Business·Enterprise·Edu). 일반 Chat에는 아직 없다. Enterprise·Edu는 관리자가 켜기 전까지 꺼져 있다. GitHub Copilot, Azure에도 제공된다 |
| 모달리티 | 입력 text·image, 출력 text |
| 컨텍스트 / 최대 출력 | 1,050,000 / 128,000 |
| Knowledge cutoff | 2026년 4월 30일(GPT-6 Sol은 4월 20일) |
| `reasoning.effort` | `low`, `medium`(기본), `high`, `xhigh`, `max`. GPT-6 Sol과 달리 `none`·`minimal`을 지원하지 않는다 |
| Thinking 제어 | 끌 수 없다. `none`을 쓰던 호출은 `low`로 옮긴다. `reasoning.context: all_turns`를 지원한다 |
| Tool 호출 | Responses API에서만 된다. Chat Completions는 tool 호출 없이만 지원한다 |
| Data residency | 출시 당시 US·EU, EU Fast 미지원으로 안내됐다. 2026-10-21 모델 문서는 Fast·Ultrafast 모두 US·EU 지원으로 명시한다(13절) |
| Rate limit | 출시 당시 Tier 1 500 RPM·500K TPM ~ Tier 5 15K RPM·40M TPM. 10월 6일 Build·Launch·Grow로 개편됐으므로 현재 한도는 13절의 공식 문서를 확인한다 |

API 모델 문서·가격 페이지는 원문 추출이 실패해 WebFetch 요약으로 확인했다. 출시 페이지와 겹치는 가격·ID·제공 범위는 원문에서 직접 확인했다.

### 토큰 가격

100만 토큰당 USD, Standard, 입력 272K 이하 기준이다.

| 모델 | 입력 | 캐시 읽기 | 캐시 쓰기 | 출력 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.1 Sol | $2.00 | **$0.10** | $2.50 | $10.00 |
| GPT-6 Sol | $2.00 | $0.20 | $2.50 | $10.00 |
| GPT-6 Astra | $10.00 | $1.00 | $12.50 | $50.00 |
| GPT-6 Luna | $0.10 | $0.01 | $0.125 | $0.50 |

- 입력이 272K를 넘으면 요청 전체의 입력·캐시 단가가 2배, 출력 단가가 1.5배다($4 / $0.20 / $5 / $15).
- Batch·Flex는 50%, Fast mode는 2배, Regional processing은 10% 할증이다.
- 출시 당시 GPT-6.1 Sol Ultrafast는 보도 기준 표준 가격의 6배이며, OpenAI는 “기존 GPT-6 Astra와 거의 동일한 API 비용”이라고 설명했다. 출시 페이지는 GPT-6 Astra Ultrafast와 함께 “출시한다”고 적었지만, Codex 문서와 보도는 GPT-6.1 Sol Ultrafast를 “coming days”로 적었다. 2026-10-05에도 [OpenAI X 공지](https://x.com/OpenAI/status/2104993967985381673)의 “GPT-6.1 Sol coming soon” 이후 출시 발표를 찾지 못했고, API 모델 문서에도 Ultrafast 가격이 없다. 당시에는 6배 가격도 보도 기준이었다. **이 상태는 10월 8일 API 출시와 공식 6배 가격 확인으로 해소됐다**(13절).
- OpenAI 주장은 “Astra에 가까운 지능을 5분의 1 가격으로”다. 토큰 단가 비율은 정확히 1/5이며, 작업당 비용 비율은 평가마다 다르다(2절).

## 2. OpenAI 공식 벤치마크

출시 페이지 차트 데이터 포인트(접근성 label)에서 추출했다. 각 칸은 `점수 / 작업당 비용`이다. OpenAI 모델은 OpenAI 연구 환경·API에서 측정했고 경쟁 모델은 공개 보고서에서 가져왔다. Harness는 공개되지 않았다. GPT-6 Luna는 이번 차트에 없어 [[AI/gpt/gpt-6-sol-luna|GPT-6 Sol·Luna 보고서]]의 OpenAI 차트값을 참고로 붙였다.

### DeepSWE v1.1 — 장기 소프트웨어 엔지니어링

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 64.4% / $0.17 | 73.0% / $0.42 | **75.2%** / $0.65 | 71.9% / $0.79 | 71.9% / $1.57 |
| GPT-6 Sol | 37.2% / $0.16 | 56.6% / $0.38 | 65.3% / $0.64 | 66.6% / $1.00 | 68.8% / $2.74 |
| GPT-6 Astra | 67.0% / $1.60 | 72.8% / $3.08 | 73.2% / $3.92 | 74.1% / $4.43 | 73.2% / $7.50 |
| GPT-6 Luna(참고) | 2.4% / $0.0057 | 44.5% / $0.052 | 59.3% / $0.084 | 61.3% / $0.11 | 66.6% / $0.22 |

- `high` 75.2%는 GPT-6 Sol 최고점(`max` 68.8%)보다 6.4%p 높고 비용은 24%다.
- `medium` 73.0%·$0.42는 Astra `medium`(72.8%·$3.08)과 동급을 14% 비용으로 낸다. 발표의 “약 5분의 1 비용으로 Astra와 대등”보다 차트상 비율이 더 낮다.
- `xhigh`·`max`는 모두 71.9%로 `high`보다 낮다. HN에서도 이 역전을 묻는 질문이 있었고, 긴 추론의 컨텍스트 오염이나 범위 밖 작업 감점이라는 추측이 나왔다. 원인은 공개되지 않았다.
- DeepSWE 공식 리더보드(mini-swe-agent, 9월 22일 갱신)에는 아직 GPT-6.1 Sol이 없다. 같은 이름의 벤치마크라도 harness가 다르면 이 표와 연결하지 않는다.

### GDP.pdf — 복잡한 PDF 기반 전문 질의

AA GDP.pdf All-pass 측정값이다. GPT-6 Sol 값이 AA 공개값과 같다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 27.0% / $0.33 | 30.0% / $0.34 | **32.0%** / $0.35 | 31.8% / $0.37 | 31.0% / $0.42 |
| GPT-6 Sol | 21.8% / $0.33 | 25.4% / $0.34 | 28.0% / $0.35 | 23.8% / $0.37 | 24.8% / $0.43 |
| GPT-6 Astra | 30.4% / $1.70 | 30.4% / $1.72 | 31.0% / $1.79 | 32.2% / $1.91 | 31.0% / $2.08 |
| Claude Opus 5.5(fallback 포함) | 25.6% / $0.76 | 25.6% / $0.80 | 28.8% / $0.83 | 26.6% / $0.96 | 26.2% / $1.55 |

- 작업당 비용이 effort와 거의 무관하다($0.33~$0.42). PDF 입력 토큰이 비용 대부분을 차지하기 때문으로 보인다. 그래서 `high`까지 올려도 비용은 $0.02만 는다.
- `high` 32.0%는 Astra 최고점(`xhigh` 32.2%)과 동급을 18% 비용으로 내고, Opus 5.5 최고점(`high` 28.8%)보다 3.2%p 높고 비용은 42%다.

### AutomationBench 1.0.6 — 다단계 업무 자동화

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 24.7% / $0.16 | 31.7% / $0.19 | 33.2% / $0.23 | 35.5% / $0.25 | **36.1%** / $0.30 |
| GPT-6 Sol | 21.2% / $0.19 | 26.9% / $0.21 | 31.2% / $0.24 | 33.2% / $0.27 | 32.0% / $0.34 |
| GPT-6 Astra | 30.3% / $1.08 | 34.1% / $1.27 | 37.1% / $1.44 | 39.0% / $1.50 | 41.4% / $1.73 |
| Claude Opus 5.5(fallback 사용) | 24.2% / $0.51 | 29.5% / $0.65 | 33.0% / $0.71 | 35.8% / $0.89 | 42.5% / $1.44 |
| Claude Fable 5.1(Opus 5 fallback 사용) | — | — | — | — | 31.4% / $2.45 |

- `medium`은 Opus 5.5 `medium`보다 2.2%p 높고 비용은 29%다. GPT-6 Sol `medium`보다 4.8%p 높다.
- `max` 36.1%는 Astra `max`(41.4%)보다 5.3%p, Opus 5.5 `max`(42.5%)보다 6.4%p 낮다. 이 벤치마크의 최고 품질 구간은 아직 Astra·Opus 5.5다.
- Fable 5.1 비용은 약 40% 작업에서 발생한 fallback 비용을 빼서 실제보다 낮다(OpenAI 주석).
- 보도에서는 Claude Sonnet 5.5 44.7%와 비교됐지만 OpenAI 차트에는 Sonnet 5.5가 없다.

### OSWorld 2.0 offline — computer use

v2026.08.08 offline set의 partial reward다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 59.0% / $0.42 | 66.8% / $0.77 | 69.6% / $0.96 | 69.4% / $1.05 | 71.4% / $1.27 |
| GPT-6 Sol | 43.9% / $1.01 | 54.0% / $1.38 | 58.3% / $1.71 | 60.5% / $2.30 | 64.4% / $3.37 |
| GPT-6 Astra | 62.2% / $2.72 | 69.3% / $5.36 | 70.0% / $6.91 | 71.3% / $7.49 | **73.5%** / $9.44 |

- `max`는 GPT-6 Sol `max`보다 7.0%p 높고 비용은 38%다. Astra `max`보다 2.1%p 낮고 비용은 13%다.
- `high` 69.6%·$0.96은 Astra `high`(70.0%·$6.91)와 동급을 14% 비용으로 낸다.
- 이 차트의 GPT-6 Sol·Astra 작업당 비용은 GPT-6 Sol·Luna 출시 차트보다 4~7% 높다(예: GPT-6 Sol `max` $3.25 → $3.37). 점수는 같다. 이유는 공개되지 않았으므로 두 차트의 비용을 같은 비교 단위로 섞지 않는다.

### Terminal-Bench Science 0.1 — 과학 연구 workflow

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 43.7% / $1.79 | 47.6% / $2.34 | 51.1% / $2.76 | 53.7% / $2.89 | 57.0% / $5.47 |
| GPT-6 Sol | 9.2% / $3.00 | 14.5% / $4.41 | 14.6% / $4.63 | 25.3% / $6.77 | 27.6% / $12.18 |
| GPT-6 Astra | 55.4% / $11.41 | 57.4% / $12.34 | 62.0% / $14.95 | 60.9% / $15.76 | **68.1%** / $23.80 |
| Claude Opus 5.5(fallback 사용) | — | — | — | — | 63.3% / $23.21 |

- `max`는 GPT-6 Sol `max`의 2.07배 점수를 45% 비용으로 낸다. Opus 5.5·Astra `max`보다 비용은 76~77% 낮지만 점수는 각각 6.3%p, 11.1%p 낮다. OpenAI도 가장 어려운 과학 연구에는 Astra를 권한다.
- `xhigh`는 `high`보다 2.6%p 높고 비용은 $0.13만 늘어 한계 가성비가 가장 크다.
- 리더보드마다 harness와 수치가 다르다. AA 리더보드는 Astra `max` 63.3%, Opus 5.5 `xhigh` 61.9%로 OpenAI 차트와 다르다.

### 사실 오류율 (낮을수록 좋음)

이전 모델의 사실 오류를 사용자가 신고한 비식별 ChatGPT 대화에서 사실 오류가 하나 이상 포함된 답변 비율이다. 오류를 유도하는 대화만 모았으므로 일반 사용의 오류율이 아니다.

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Sol | 7.7% / $0.05 | 6.3% / $0.06 | 4.5% / $0.08 | **4.1%** / $0.10 | 4.6% / $0.13 |
| GPT-6 Sol | 11.4% / $0.05 | 6.9% / $0.07 | 5.1% / $0.10 | 4.5% / $0.13 | 4.6% / $0.18 |
| GPT-6 Astra | 6.3% / $0.24 | 4.4% / $0.31 | 3.9% / $0.48 | 4.0% / $0.60 | 3.9% / $0.79 |
| GPT-6 Luna(참고) | 27.7% / $0.0024 | 17.5% / $0.0033 | 12.5% / $0.0045 | 10.2% / $0.0062 | 7.6% / $0.012 |

- `xhigh` 4.1%는 Astra `xhigh` 4.0%와 0.1%p 차이이고 비용은 17%다. 전 effort에서 Astra와의 차이는 최대 1.9%p(`medium`)다.
- `max` 4.6%는 `xhigh`보다 높고 GPT-6 Sol `max`와 같다.

### 비용 대비 성능 주장

| OpenAI 주장 | 차트 대조 |
| --- | --- |
| DeepSWE에서 약 1/5 비용으로 Astra와 대등, GPT-6 Sol 최고점 +6.4%p | 성립. `high` 75.2%·$0.65 대 Astra `xhigh` 74.1%·$4.43(15%) |
| GDP.pdf에서 fallback 포함 Opus 5.5보다 전 설정에서 높고 비용 절반 미만 | 성립. 같은 effort끼리 +1.4~5.2%p, 비용 27~43% |
| AutomationBench `medium`에서 Opus 5.5 +2.2%p, 비용 약 1/3 | 성립(29%). 단 `max`끼리는 Opus 5.5가 6.4%p 높다 |
| OSWorld `max`에서 GPT-6 Sol +7%p·비용 절반 미만, Astra −2.1%p·비용 약 1/7 | 성립(38%, 13%) |
| Terminal-Bench Science `max` 비용이 Opus 5.5·Astra보다 75% 이상 낮음 | 성립. 점수는 두 모델보다 낮다 |
| 사실 오류율 `xhigh` 4.1%, Astra 대비 비용 약 83% 낮음 | 성립($0.10 대 $0.60) |

## 3. 공식 사례와 초기 테스터 평가

출시 페이지에는 고객 사례가 없다. 출시 당일 공개된 파트너 평가는 선별 발표다.

- **Cognition(FrontierCode 1.1):** GPT-6.1 Sol이 모든 effort에서 GPT-6 Sol과 1점 이내이거나 앞서고, 작업당 비용은 44~57% 낮다고 밝혔다. `low` 58.1%·$0.21이 “$0.30 미만 최고점”이다(5절).
- **Every:** 자체 benchmark 85%로 테스트한 모델 중 최고였고, 코딩·computer use가 우수하다고 평가했다. 반면 글이 지루하고 섹션 길이가 균일하며 제공한 인용을 무시했다며 “작가로는 쓰지 않겠다”고 했다(BigGo 보도 경유).
- **GitHub Copilot:** Pro+·Max·Business·Enterprise에 GA로 점진 배포했다.

## 4. 종합 지수: effort별 성능과 비용

아래는 2026-10-05·10-21의 v4.3.2·CAI v1.5 snapshot이다. 2026-11-10의 v5.0.1·CAI v2.0 결과는 13절에 분리했다.

Artificial Analysis Intelligence Index v4.3.2는 10개 평가를 결합한 종합 지수이며, 비용은 구성 평가의 가중 평균 작업당 비용이다. OpenAI 모델이라 fallback은 해당 없다. `max` 외의 점수는 정수 표시값이다. 속도·TTFAT(reasoning을 포함한 첫 answer 토큰까지의 시간)는 조회 시점마다 달라진다.

| effort | 지수 | 작업당 비용 | 출력 토큰(Index 전체) | 출력 속도 | TTFAT |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 42 | $0.13 | 9.0M | 68.0 t/s | 1.84s |
| `medium` | 48 | $0.21 | 15M | 59.4 t/s | 5.72s |
| `high` | 50 | $0.32 | 25M | 64.6 t/s | 57.97s |
| `xhigh` | 51 | $0.39 | 36M | 63.3 t/s | 69.13s |
| `max` | 51.8 (#10/221) | $0.72 | 67M | 69.3 t/s | 291.08s |

- `medium` 48·$0.21이 GPT-6 Sol `max`(47.5·$1.05)와 동급을 20% 비용으로 낸다.
- `max` 51.8·$0.72는 GPT-6 Astra `max`(52.7·$3.26)보다 0.9점 낮고 비용은 22%다.
- `high` 이후는 `xhigh` +1, `max` +0.8로 모두 동급 기준(2점) 미만이다. `max`는 비용이 `high`의 2.25배이고 TTFAT가 5배다.
- AA는 출력 토큰이 GPT-6 Sol보다 10~30% 많다고 밝혔다. 그래도 같은 effort의 작업당 비용은 GPT-6 Sol과 같거나 낮다(`low` $0.13 동일, `medium` $0.25 → $0.21, `max` $1.05 → $0.72).
- GPT-6 Sol AA 표시 비용이 기존 기록과 조금 다르다(`max` $1.06 → $1.05, `xhigh` $0.532 → $0.52).

### 구성 평가 (`max`)

AA 기사 차트의 표시값이다. AA-Briefcase·GDPval-AA는 Elo가 아니라 AA 차트의 0~100 정규화 점수다. effort별 구성 평가 점수와 평가별 비용은 공개되지 않았다. SciCode는 차트 라벨 대응이 불확실해 싣지 않았다.

| 평가 | GPT-6.1 Sol | GPT-6 Sol | GPT-6 Astra | GPT-6 Luna |
| --- | ---: | ---: | ---: | ---: |
| AA-Briefcase | 53 | 49 | 53 | 40 |
| GDPval-AA v2.1 | 54 | 49 | 52 | 43 |
| AutomationBench-AA | 65% | 62% | 68% | 53% |
| Terminal-Bench 4.0 | 56% | 44% | 59% | 13% |
| GDP.pdf All-pass | 31% | 25% | 31% | 20% |
| HLE | 53% | 48% | 55% | 39% |
| CritPt | 32% | 31% | 32% | 19% |
| AA-Omniscience 정확도 | 62% | 54% | 63% | 44% |
| AA-Omniscience hallucination rate(낮을수록 좋음) | 54% | 60% | 51% | 77% |
| AA-LCR v1.1 | 83% | 84% | 81% | 83% |

- 문서 산출물(Briefcase·GDPval)에서 GPT-6 Sol의 후퇴가 회복됐다. GDPval-AA는 Astra보다 2점 높고, AA는 Briefcase 상승을 약 80 Elo로 설명했다.
- Terminal-Bench 4.0 +12점이 가장 큰 개선이지만 Astra보다는 3점 낮다.
- AA-LCR은 개선이 없고 Luna `max`와 같다. 장문 텍스트 추론만 필요하면 Luna가 훨씬 싸다.

### 구성 평가 effort별 점수와 평가별 비용 (갱신)

2026-10-05에 [AA 모델 페이지](https://artificialanalysis.ai/models/gpt-6-1-sol)의 페이지 데이터에서 effort별 구성 평가 점수와 평가별 작업당 비용(USD)을 추출했다. 초판 표의 0~100 정규화 점수 대신 AA-Briefcase·GDPval-AA는 Elo 원값을 적는다(정규화 = (Elo − 500) / 2000). 각 칸은 `점수 / 작업당 비용`이다. 공개 신뢰구간은 AA-Briefcase에만 있다(95% CI 반폭 약 ±10 Elo).

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GDPval-AA v2.1 (Elo) | 1,297 / $0.11 | 1,433 / $0.23 | 1,486 / $0.43 | 1,510 / $0.56 | **1,575** / $0.89 |
| AA-Briefcase v1.1 (Elo) | 1,118 / $0.18 | 1,365 / $0.46 | 1,471 / $0.84 | 1,507 / $1.04 | **1,564** / $2.31 |
| AutomationBench-AA | 52.6% / $0.16 | 62.6% / $0.20 | 64.5% / $0.23 | **66.6%** / $0.25 | 64.9% / $0.30 |
| Terminal-Bench 4.0 | 30.8% / $0.38 | 48.0% / $0.61 | 51.5% / $0.83 | 54.0% / $1.03 | **56.1%** / $1.82 |
| HLE | 47.4% / $0.007 | 49.9% / $0.013 | 51.4% / $0.027 | 52.6% / $0.043 | **52.9%** / $0.078 |
| CritPt | 24.9% / $0.027 | 27.7% / $0.040 | 30.0% / $0.076 | **31.7%** / $0.12 | **31.7%** / $0.24 |
| AA-Omniscience Index (−100~100) | 37.6 / $0.0015 | 40.0 / $0.0022 | 41.5 / $0.0046 | 40.9 / $0.0082 | **41.5** / $0.017 |
| AA-Omniscience 정확도 | 58.9% | 60.4% | 60.8% | 60.8% | **62.1%** |
| AA-Omniscience hallucination rate(낮을수록 좋음) | 51.6% | 51.6% | **49.4%** | 50.9% | 54.3% |
| AA-LCR v1.1 | **84.0%** / $0.19 | 83.3% / $0.19 | 82.3% / $0.19 | 79.7% / $0.19 | 83.0% / $0.20 |
| GDP.pdf All-pass | 27.0% / $0.33 | 30.0% / $0.34 | **32.0%** / $0.35 | 31.8% / $0.37 | 31.0% / $0.42 |

같은 페이지의 GPT-6 Astra·GPT-6 Luna 비교값(`점수 / 작업당 비용`)이다.

| 평가 | GPT-6.1 Sol 최고 | GPT-6 Astra `high` | GPT-6 Astra `xhigh` | GPT-6 Astra `max` | GPT-6 Luna `max` |
| --- | --- | --- | --- | --- | --- |
| GDPval-AA v2.1 (Elo) | `max` 1,575 / $0.89 | 1,485 / $2.43 | 1,516 / $3.04 | 1,542 / $4.53 | 1,437 / $0.089 |
| AA-Briefcase v1.1 (Elo) | `max` 1,564 / $2.31 | 1,507 / $4.76 | 1,544 / $6.56 | 1,569 / $9.50 | 1,336 / $0.17 |
| AutomationBench-AA | `xhigh` 66.6% / $0.25 | 66.6% / $1.30 | 67.2% / $1.41 | 68.5% / $1.60 | 53.2% / $0.036 |
| Terminal-Bench 4.0 | `max` 56.1% / $1.82 | 54.0% / $4.05 | 59.6% / $5.86 | 59.1% / $8.50 | 12.6% / $0.24 |
| AA-Omniscience Index | `max` 41.5 / $0.017 | 43.7 / $0.027 | 43.4 / $0.050 | 43.4 / $0.097 | 0.7 / $0.0025 |

- 문서 산출물은 effort를 올릴수록 좋아진다. GDPval-AA는 `high` → `max` +89 Elo(+$0.47), Briefcase는 `high` → `xhigh` → `max`가 신뢰구간이 겹치지 않게 오른다. `max`는 Astra `max`와 GDPval +33 Elo, Briefcase −5 Elo(동급)이고 비용은 각각 20%, 24%다.
- Terminal-Bench 4.0도 `max`까지 오른다(`xhigh` 54.0% → `max` 56.1%, +$0.80). Astra `xhigh` 59.6%보다는 3.5%p 낮고 비용은 31%다.
- AutomationBench-AA는 OpenAI 차트와 달리 `xhigh` 66.6%가 최고이고 `max`는 64.9%로 내려간다. `xhigh`는 Astra `high`와 같은 점수를 19% 비용으로 낸다.
- AA-Omniscience는 `max`에서 정확도가 가장 높지만 hallucination rate도 54.3%로 가장 높다. Index는 `high` 41.45와 `max` 41.53이 같고 비용은 3.6배다. Hallucination rate가 가장 낮은 설정은 `high`(49.4%)이며 Astra `high`(44.8%)보다 4.6%p 높다.
- AA-LCR은 effort와 무관하다(79.7~84.0%). `low`가 가장 높다.
- 초판에 적은 GPT-6 Sol GDP.pdf 값(OpenAI 차트 `low` 21.8% 등)은 현재 AA 페이지 값(`low` 24.2%, `max` 25.2%)과 다르다. GPT-6.1 Sol·Astra 값은 OpenAI 차트와 같다. AA가 GPT-6 Sol을 재측정했는지는 공개되지 않았다.

### AA Coding Agent Index v1.5

DeepSWE v1.1, Terminal-Bench 4.0, SWE-Atlas-QnA를 합성한다. Codex harness이며 값은 AA 기사 차트 표시값이다. 평균 비용·실행시간은 산점도로만 공개돼 수치를 기록하지 않았다.

| 모델·effort | Index |
| --- | ---: |
| Claude Sonnet 5.5 `max`(Claude Code) | 68 |
| Claude Opus 5.5 `max`(Claude Code) | 66 |
| **GPT-6.1 Sol `xhigh`** | **63** |
| GPT-6 Astra `max` | 62 |
| GPT-6.1 Sol `max` | 60 |
| GPT-6 Sol `max` | 57 |
| GPT-6 Luna `max` | 41 |

- AA는 `xhigh`가 Astra보다 1점 높고 작업당 비용은 15% 미만이며, `max`보다 3점 높다고 밝혔다.
- 코딩 에이전트에서도 `max`가 최선이 아니다. DeepSWE OpenAI 차트의 `high` > `xhigh` = `max`와 방향이 같다.

갱신(2026-10-05): [AA Coding Agent 페이지](https://artificialanalysis.ai/agents/coding-agents) 데이터에서 effort별 값을 추출했다. Codex harness, 과제당 3회 pass@1 평균, 비용은 평균 API 작업당 비용이다. OpenAI 모델은 fallback 시도가 0건이었다. 신뢰구간은 공개되지 않았다.

| 설정 | Index | 평균 작업당 비용 | P50 비용 | 평균 실행시간 | 평균 단계 | DeepSWE v1.1 | SWE-Atlas-QnA | Terminal-Bench v4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.1 Sol `low` | 57.2 | $0.50 | $0.30 | 8.6분 | 36 | 67.6% | 55.1% | 49.0% |
| GPT-6.1 Sol `medium` | 61.4 | $0.70 | $0.49 | 10.9분 | 38 | 72.0% | 60.8% | 51.5% |
| GPT-6.1 Sol `high` | 60.1 | $0.89 | $0.69 | 13.3분 | 39 | 70.5% | 59.9% | 50.0% |
| **GPT-6.1 Sol `xhigh`** | **62.9** | $1.04 | $0.82 | 15.5분 | 40 | **73.2%** | 61.0% | 54.5% |
| GPT-6.1 Sol `max` | 60.1 | $1.55 | $1.14 | 24.4분 | 40 | 69.6% | 57.8% | 53.0% |
| GPT-6 Astra `max` | 61.6 | $7.47 | $6.13 | 29.4분 | 39 | 67.6% | 61.8% | 55.6% |
| GPT-6 Sol `max` | 56.7 | $2.99 | $2.08 | 22.3분 | 87 | 69.0% | 57.5% | 43.4% |
| GPT-6 Luna `max` | 41.1 | $0.18 | $0.13 | 21.4분 | 89 | 63.7% | 44.4% | 15.2% |
| Claude Sonnet 5.5 `max`(Claude Code, fallback 포함) | 68.4 | $14.19 | $12.35 | 87.4분 | 266 | 72.0% | 66.9% | 66.2% |
| Claude Opus 5.5 `max`(Claude Code, fallback 포함) | 66.0 | $13.04 | $11.48 | 64.5분 | 155 | 68.4% | 66.4% | 63.1% |

- `medium` 61.4·$0.70이 `high`·`max`(60.1)보다 높고 Astra `max`(61.6)와 동급을 9% 비용으로 낸다. `xhigh`는 `medium`보다 1.5점 높아 동급 기준(2점) 미만이다.
- Codex harness의 DeepSWE 구성 점수도 `xhigh` 73.2% > `medium` 72.0% > `high` 70.5% > `max` 69.6%로, OpenAI 차트(`high` 최고)와 순서가 다르다. 두 결과 모두 `max`가 `xhigh`·`high`보다 낮다.
- Terminal-Bench v4(Codex)는 `xhigh` 54.5%가 최고이고 `max`는 53.0%다. AA Intelligence Index의 Terminal-Bench 4.0(`max` 56.1% 최고)과 harness가 달라 순서가 다르다.
- 작업당 비용은 Claude `max`의 약 1/13이고, 점수는 Sonnet 5.5 `max`보다 5.5점 낮다.

## 5. 코딩 벤치마크

### DeepSWE v1.1

2절의 OpenAI 차트가 유일한 effort별 결과다. Harness 미공개. 공식 리더보드 미등재.

갱신(2026-10-05): [DeepSWE 공식 리더보드](https://deepswe.datacurve.ai/)는 9월 22일 갱신 이후 바뀌지 않아 여전히 미등재다. AA Coding Agent Index의 DeepSWE 구성 점수(Codex harness)는 4절에 있다. 같은 벤치마크라도 OpenAI 차트·mini-swe-agent·Codex harness는 서로 다른 비교 단위다.

### FrontierCode 1.1

이 표는 과거 1.1 snapshot이다. 10월 27일 공개된 2.0은 132개 과제로 재구성됐으며 현재 결과는 13절을 따른다.

Cognition(Devin blog) 발표값이다. GPT-6 Sol 비교값(`low` 50.5%, 최고 60.7%·$1.66)이 기존 리더보드의 Extended(150) 세트와 같아 Extended 세트로 판단했다. 리더보드 표는 client 렌더링이라 effort별 값을 추출하지 못했다.

| 설정 | 점수 | 작업당 비용 |
| --- | ---: | ---: |
| GPT-6.1 Sol `low` | 58.1% | $0.21 |
| GPT-6.1 Sol `medium` | 미공개 | $0.31 |
| GPT-6.1 Sol 최고(effort 미공개) | 60.4% | 미공개 |
| GPT-6 Sol `max`(최고) | 60.7% | $1.66 |
| GPT-6 Astra `max`(참고, 기존 리더보드) | 64.5% | $3.93 |
| GPT-6 Luna `max`(참고, 기존 리더보드) | 56.1% | $0.08 |

- `low` 58.1%·$0.21이 GPT-6 Sol `medium`(57.1%·$0.66)과 `low`(50.5%·$0.38)를 모두 지배한다.
- 최고점은 GPT-6 Sol과 동급(60.4% 대 60.7%)이다. mergeability 기준에서는 GPT-6 Sol 대비 품질 상한이 오르지 않고 비용만 내려갔다.

갱신(2026-10-05): [리더보드](https://cognition.com/frontiercode)를 `agent-browser`로 렌더링해 effort별 값을 확인했다. 모든 GPT 모델은 Codex harness다. 점수는 rubric 가중 점수(blocking criterion 미통과는 0점), 비용은 rollout당 평균이며 신뢰구간은 공개되지 않았다. 각 칸은 `점수 / 작업당 비용`이다.

| 세트 | 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- | --- |
| Extended(150) | GPT-6.1 Sol | 58.1% / $0.21 | **60.4%** / $0.31 | 59.3% / $0.43 | **60.4%** / $0.49 | 59.8% / $0.72 |
| Extended(150) | GPT-6 Astra | 57.4% / $1.50 | 60.3% / $2.10 | 63.1% / $2.62 | 62.1% / $2.86 | 64.5% / $3.93 |
| Extended(150) | GPT-6 Sol | 50.5% / $0.38 | 57.1% / $0.66 | 59.6% / $0.87 | 59.1% / $1.11 | 60.7% / $1.66 |
| Extended(150) | GPT-6 Luna | 39.1% / $0.02 | 50.1% / $0.04 | 51.3% / $0.05 | 51.4% / $0.06 | 56.1% / $0.08 |
| Main(100) | GPT-6.1 Sol | 45.5% / $0.25 | **50.2%** / $0.36 | 48.0% / $0.50 | 49.3% / $0.56 | 47.6% / $0.85 |
| Main(100) | GPT-6 Astra | 45.3% / $1.70 | 48.8% / $2.43 | 50.9% / $3.01 | 50.6% / $3.28 | 53.3% / $4.59 |
| Main(100) | GPT-6 Sol | 37.3% / $0.43 | 45.9% / $0.77 | 47.7% / $1.04 | 48.4% / $1.32 | 49.3% / $2.07 |
| Main(100) | GPT-6 Luna | 25.7% / $0.02 | 35.5% / $0.05 | 37.3% / $0.06 | 37.1% / $0.07 | 42.4% / $0.10 |

- 블로그의 “최고 60.4%”는 `medium`과 `xhigh`였다. 두 세트 모두 `medium`이 최고점이거나 최고점과 같고, `high`·`max`는 `medium`보다 낮다. 높은 effort의 범위 밖 변경을 0점 처리하는 채점 구조 때문으로 보인다([[AI/benchmarks/frontiercode-effort-inversion|FrontierCode effort 역전 분석]]).
- `medium`은 GPT-6 Sol `max`(Extended 60.7%·$1.66)와 동급을 19% 비용으로 낸다. Astra `high`(63.1%)·`max`(64.5%)보다는 2.7~4.1%p 낮다.
- Main 세트 상위는 Opus 5.5 `medium` 54.6%·$0.80, GPT-6 Astra `max` 53.3%, Sonnet 5.5 `xhigh` 52.1%·$1.59이고 GPT-6.1 Sol은 7위(50.2%)다.

### VulcanBench Frontier v4 (갱신)

[VulcanBench 보고서](https://vulcanbench.com/benchmarks/swe-v4-gpt61-sol-v318.html)(10월 1일, Code quality protocol v3.18)와 [리더보드](https://vulcanbench.com/leaderboard.html)다. 23개 legacy 재구현 과제를 effort마다 1회, Codex CLI 0.159.0·ChatGPT Pro 구독으로 실행했다. Combined score는 기능 정확도 50%, lint·complexity 8.5%, security 8.5%, 두 judge(Muse Spark 1.3, Grok 4.6)의 Code quality 33%다. 비용은 Codex receipt를 API 단가로 환산한 값이다. Solver fallback은 없었고 3시간 제한에 걸린 실행도 없었다.

| 설정 | Combined (SE) | 통과 과제 | Code quality | 분/과제 | API 환산 작업당 비용 | 토큰/과제 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.1 Sol `low` | 86.22 (0.82) | 20/23 | 70.79 | 6.9 | $0.31 | 1.24M |
| GPT-6.1 Sol `medium` | 86.44 (0.78) | 22/23 | 70.25 | 10.6 | $0.40 | 1.62M |
| GPT-6.1 Sol `high` | 88.23 (0.40) | 23/23 | 73.67 | 10.2 | $0.33 | 0.91M |
| **GPT-6.1 Sol `xhigh`** | **88.78** (0.40) | 23/23 | 74.99 | 15.4 | $0.43 | 1.12M |
| GPT-6.1 Sol `max` | 88.35 (0.33) | 23/23 | 73.80 | 14.5 | $0.46 | 1.04M |
| GPT-6 Astra `high` | 88.16 (0.42) | 23/23 | 73.48 | 4.9 | $1.71 | — |
| GPT-6 Astra `xhigh` | 89.16 (0.30) | 23/23 | 75.47 | 8.1 | $2.30 | — |
| GPT-6 Astra `max` | 89.30 (0.37) | 23/23 | 76.26 | 10.3 | $2.57 | — |
| GPT-6 Sol `max` | 86.82 (0.91) | 19/23 | 70.78 | 24.5 | $2.52 | — |
| GPT-6 Luna `max` | 81.42 (2.88) | 12/23 | 71.51 | 60.5 | $0.10 | — |

- `high`부터 모든 과제의 hidden test(231개 동작)를 통과해 정확도로는 상위 effort를 구분하지 못한다. VulcanBench는 이 구간을 suite 포화로 보고 재선별을 예고했다.
- `high`는 `medium`보다 토큰을 적게 써서 더 싸다($0.33 대 $0.40). `xhigh`는 `high`보다 0.55점 높고 비용은 보고서 기준 32% 많다(반올림 값으로는 30%).
- `high` 88.23·$0.33은 Astra `high` 88.16·$1.71과 같은 점수를 19% 비용으로 낸다. `xhigh`와 Astra `max`(89.30)의 차이는 0.52점이고 대부분 Code quality 차이다. 최상위는 Fable 5.1 `max` 91.84, Opus 5.5 `high` 91.11(모두 Claude Code)이다.
- GPT-6.1 Sol은 모든 effort에서 GPT-6 Sol보다 점수가 높고 작업당 비용은 GPT-6 Sol의 14~30%다.

### Terminal-Bench

- Terminal-Bench 4.0(AA, mini-swe-agent, 3회 평균 pass@1)은 `max` 56%만 공개됐다(4절).
- Terminal-Bench Science 0.1은 2절의 OpenAI 차트를 참고한다. 과학 도메인 평가라 선택 가이드의 작업 유형 행에는 넣지 않았다.
- tbench.ai 공식 리더보드는 초판에서 데이터 추출에 실패했다. 2026-10-06에 페이지 데이터로 미등재를 확인했다(아래 갱신 항목).

갱신(2026-10-05):

- AA Terminal-Bench 4.0의 effort별 값은 4절에 있다(`xhigh` 54.0%·$1.03, `max` 56.1%·$1.82).
- [Vals AI Terminal-Bench 4.0](https://www.vals.ai/benchmarks/terminal-bench-4)(mini-swe-agent, 과제당 8시간, `max`)은 55.05% ±1.82, 테스트당 $1.72로 6위다. Astra 59.60% ±4.40·$9.58과 신뢰구간이 겹치고 비용은 18%다. 1위 Opus 5.5 65.15%는 fallback 22건을 실패로 세면 58.08%다.
- [Vals AI Terminal-Bench Science](https://www.vals.ai/benchmarks/terminal-bench-science)(mini-swe-agent, `max`)는 52.86% ±6.01·$3.44로 2위다. 1위 Astra 62.86% ±5.82·$20.80과 신뢰구간이 겹치고, Opus 5.5 47.14%·$19.12보다 높다. AA의 같은 평가는 GPT-6.1 Sol `max` 58.1%, Astra `max` 63.3%다.
- [tbench.ai 리더보드](https://www.tbench.ai/) 4.0에는 아직 GPT-6.1 Sol이 없다(1위 GPT-6 Astra `max` Codex 58.2% ±2.8%).
- (2026-10-06 재확인) [tbench.ai Terminal-Bench 4.0 리더보드](https://www.tbench.ai/leaderboard)의 페이지 데이터 27행을 모두 확인했다. GPT-6.1 Sol·GPT-6 Sol·GPT-6 Luna는 없고, GPT-6 계열은 Astra(Codex, 2026-09-03 제출)만 있다. Astra는 `max` 58.18% ±2.79(330 trial, 총 $3,267.18), `xhigh`·`high` 57.88%, `medium` 54.24%, `low` 50.61%다. 마지막 추가 행은 2026-09-21 Grok 4.7이다. Terminal-Bench Science 0.1 리더보드는 Harbor hub로 넘어가며 client 렌더링이라 확인하지 않았다.

### 아직 결과가 없는 코딩 벤치마크

2026년 9월 30일 확인 기준 미등재: Vals AI(코딩 평가 전체, 모델 페이지 404), DeepSWE 공식, CursorBench 4.0, VulcanBench, SlopCodeBench, Senior SWE-Bench, LiveBench(config PR 진행 중). 코드 리뷰 벤치마크 결과도 없다.

2026-10-05 확인 기준 미등재: DeepSWE 공식(9월 22일 이후 미갱신), CursorBench 4.0(GPT-6 세대 모델 전체 없음), tbench.ai 4.0, SlopCodeBench, Senior SWE-Bench, OpenBench(7월 21일 이후 미갱신), FrontierHarness. Vals AI와 VulcanBench는 등재됐다. 코드 리뷰 측정은 여전히 찾지 못했다. tbench.ai 4.0은 2026-10-06에도 미등재다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### 종합 지수(Vals Index, 갱신)

[Vals AI 모델 페이지](https://www.vals.ai/models/openai_gpt-6.1-sol)와 [Vals Index](https://www.vals.ai/benchmarks/vals_index)를 2026-10-05에 확인했다. Reasoning effort는 `max`, 최대 출력 128K다. OpenAI 모델은 fallback이 없다.

| 모델 | Vals Index | 테스트당 비용 | 소요 시간 |
| --- | ---: | ---: | ---: |
| GPT-6.1 Sol `max` | 61.15% ±1.01 (8/43) | $3.24 | 43분 10초 |
| GPT-6 Astra `max` | 63.13% ±1.19 (6/43) | $18.46 | 27분 48초 |
| GPT-6 Sol `max` | 57.54% ±1.01 (11/43) | $7.58 | 29분 11초 |
| GPT-6 Luna `max` | 51.22% (25위) | $0.43 | 30분 34초 |
| Claude Sonnet 5.5(fallback 포함) | 67.04% (2위) | $21.34 | 1시간 18분 |
| Claude Opus 5.5(fallback 포함) | 66.97% (3위) | $32.14 | 1시간 19분 |

- Astra와 신뢰구간이 겹치고(60.14~62.16 대 61.94~64.32) 비용은 18%다. GPT-6 Sol보다 3.61%p 높고 비용은 43%다.
- 소요 시간은 Astra보다 길다(43분 대 28분).

### 전문 업무

- Vals AI 도메인 평가(법률·세무·재무)는 미등재다.
- 갱신(2026-10-05): Vals AI에 등재됐다(`max`). Finance Agent v2 52.03% ±0.31(GPT-6 Sol 49.05%, Astra 53.54%), Legal Research Bench 38.46%(28.85%, 39.42%), Tax Agent Bench 62.31%(53.05%, 63.34%), Harvey's Legal Agent Benchmark 5.42%(1.67%, 5.42%), MedCode 48.84%, Vibe Code Bench v1.1 88.93%, SRE Bench 50.76%(2위)다. 법률·세무·재무 평가에서 GPT-6 Sol보다 높고 Astra보다 0~1.5%p 낮다. 순위는 모두 중위권이며 법률·재무 최고점과는 차이가 크다.
- 문서 산출물은 AA `max` 값만 있다(4절). GDP.pdf는 2절에 effort별 결과가 있다.
- System Card의 HealthBench Professional은 64.2로 GPT-6 Sol(60.8)보다 높고 Astra(64.7)와 비슷하다. System Card가 함께 표기한 평균 응답 길이도 1,573 → 3,038로 Astra(3,185)에 가까워졌다.

### 업무 자동화

- OpenAI AutomationBench 1.0.6은 2절 참고. Zapier 공개 리더보드에는 아직 없다.
- AA AutomationBench-AA(`max`)는 65%로 GPT-6 Sol 62%, Astra 68% 사이다.
- 갱신(2026-10-05): [Zapier 리더보드](https://zapier.com/benchmarks)(1.0.6)를 전체 펼쳐 확인했지만 GPT-6.1 Sol은 아직 없다. AutomationBench-AA의 effort별 값은 4절에 있다(`xhigh` 66.6%·$0.25 최고).

### 도구 사용·computer use·장기 에이전트

- OSWorld 2.0 offline은 2절 참고. OSWorld 2.1과 Toolathlon 결과는 없다.
- Agent Arena에는 아직 없다. 같은 리더보드의 GPT-6 Sol은 8.80%($0.81/작업), GPT-6 Astra는 10.36%다.
- Agents' Last Exam의 GPT-6.1 Sol 수치는 찾지 못했다.

갱신(2026-10-05):

- [Agent Arena](https://arena.ai/leaderboard/agent)(10월 2일 갱신, 2,158,478 세션)에 `max`가 등재됐다. Net Improvement는 성공률이 아니라 실사용 개선 효과 추정치다.

  | 모델 | Net Improvement | Confirmed Success | Bash Recovery | Tool Hallucination | 세션 | P50 작업당 비용 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | Claude Fable 5.1 `max` | 14.31% ±1.90 (1위) | 17.64% | 12.39% | 0.48% | 15,130 | $5.17 |
  | Claude Opus 5.5 `high` | 13.82% ±2.17 | 14.12% | 12.78% | 0.47% | 5,359 | $1.58 |
  | GPT-6 Astra `max` | 12.27% ±2.23 (4위) | 13.24% | 5.34% | 0.39% | 11,717 | $3.14 |
  | GPT-6.1 Sol `max` | 11.23% ±2.76 (5위) | 15.47% | 3.47% | 0.49% | 6,278 | $0.57 |
  | GPT-6 Sol `max` | 9.71% ±2.37 (6위) | 7.13% | 7.01% | 0.12% | 6,106 | $0.90 |
  | GPT-6 Luna `max` | 1.35% ±1.07 | 0.12% | 4.87% | 0.28% | 29,241 | $0.06 |

  - Astra와 신뢰구간이 겹치고 P50 비용은 18%다. Confirmed Success는 GPT-6.1 Sol이 2위로 Astra보다 높지만, 실패한 명령에서 회복하는 Bash Recovery는 3.47%로 비교 모델 중 가장 낮다.
  - 초판의 GPT-6 Sol 8.80%, Astra 10.36%는 리더보드 갱신으로 9.71%, 12.27%가 됐다.
- [Cafe Bench](https://www.getdot.ai/blog/cafe-bench-gpt-6-1-sol-sonnet-5-5)(Dot, 10월 1일)는 4개 카페 체인을 1년 운영하게 하고 “아무것도 하지 않음” 대비 순이익 증가로 평가한다. 설정당 2회 실행이다. GPT-6.1 Sol `medium` +$186,449·$13.09/run(2위)이 `high` +$174,098·$27.20/run보다 높았고, `low`는 +$106,070·$3.97/run이었다. GPT-6 Astra `medium`은 +$157,003·$56.34/run, 1위 Opus 5.5 `medium`은 +$226,546·$8.57/run이다. `high` 1회 실행은 214분으로 측정한 모델 중 가장 느렸다. 2회 실행이라 순위 차이는 표본 한계 안에 있을 수 있다.
- Agents' Last Exam, Toolathlon, OSWorld 공식 리더보드에서는 GPT-6.1 Sol을 찾지 못했다.

### 복합 추론 (갱신)

[ARC Prize 리더보드](https://arcprize.org/leaderboard)를 2026-10-05에 확인했다. ARC-AGI-1·2는 과제당 비용, ARC-AGI-3은 평가 전체 비용이다. ARC-AGI-1은 상위 모델 대부분이 90% 이상이라 판단 근거로 쓰지 않는다.

| 설정 | ARC-AGI-2 | ARC-AGI-3 Standard | ARC-AGI-3 Provider Adapter |
| --- | --- | --- | --- |
| GPT-6.1 Sol `low` | 76.7% / $0.086 | 3.9% / $7.1K | 82.8% / $6.6K |
| GPT-6.1 Sol `medium` | 86.7% / $0.100 | 10.6% / $7.4K | 91.0% / $5.8K |
| GPT-6.1 Sol `high` | 91.7% / $0.135 | 26.7% / $9.8K | 95.0% / $5.4K |
| GPT-6.1 Sol `xhigh` | 91.7% / $0.178 | 39.9% / $9.1K | 96.4% / $4.4K |
| GPT-6.1 Sol `max` | **94.2%** / $0.254 | **52.7%** / $7.6K | 96.2% / $3.8K |
| GPT-6 Astra `high` | 92.1% / $0.668 | 54.8% / $40.7K | 99.9% / $18.8K |
| GPT-6 Astra `max` | 95.0% / $1.12 | 62.7% / $26.1K | 98.6% / $17.3K |
| GPT-6 Sol `max` | 89.6% / $0.439 | 4.6% / $5.6K | 23.0% / $8.7K |
| GPT-6 Luna `max` | 59.3% / $0.062 | 0.1% / $262 | 0.6% / $237 |
| Claude Opus 5.5 `high` | 93.3% / $0.408 | — | — |

- ARC-AGI-2는 `medium` 86.7% → `high` 91.7%(+$0.035) → `max` 94.2%(+$0.12)로 오르고 `xhigh`는 `high`와 같다. `max`는 Astra `max`보다 0.8%p 낮고 비용은 23%다.
- [Epoch FrontierMath Tier 4 (v2)](https://epoch.ai/benchmarks/frontiermath-tier-4-v2)(연구 수준 수학 43문항, 2026-10-06 확인)에서 GPT-6.1 Sol `max`는 100.0%로 1위다. GPT-6 Astra는 `medium`~`max` 모두 97.6% ±2.4%, Claude Opus 5.5 `max` 95.0% ±4.1%, GPT-6 Sol `max` 90.0% ±5.2%, Claude Sonnet 5.5 `max` 80.5% ±6.3%다. GPT-6.1 Sol의 다른 effort와 비용은 공개되지 않았고, 상위 세 모델은 신뢰구간 안에서 동급이다.
- ARC-AGI-3(대화형 환경)은 harness에 따라 크게 다르다. Standard에서는 effort를 올릴수록 크게 오르지만 Astra `max`(62.7%)보다 10.0%p 낮다. Provider Adapter에서는 `high` 이상이 95~96%다. GPT-6 Sol 대비 개선 폭이 가장 큰 평가다.
- AA HLE는 `medium` 49.9% → `max` 52.9%, CritPt는 `xhigh`·`max` 31.7%로 같다(4절).

### 글쓰기

글쓰기 벤치마크 결과는 없다. Every의 “지루하다” 평가만 있다(3절, 단일 사례).

갱신(2026-10-05): Towards AI(Louis-François Bouchard, @Whats_AI)의 내부 글쓰기 benchmark 결과다. 10개 script 과제마다 5개를 쓰게 하고 서로 다른 lab의 AI judge 3명이 blind로 채점한다. 181개 모델 설정 중 순위이며 비용은 script당이다. [첫 게시물](https://x.com/Whats_AI/status/2105034919848312990)과 [effort별 게시물](https://x.com/Whats_AI/status/2105034923967213954)은 초판에서 공개 syndication과 검색 요약으로 확인했고, 2026-10-06 로그인된 Chrome에서 두 게시물 전문을 열어 아래 값(effort별 Elo·순위·비용·시간, GPT-6 Sol 최고 설정 대비 −153 Elo·$0.11·2.9분, Astra `max` 1,968 Elo·$0.85)이 모두 일치함을 확인했다. 작성자는 `low`가 Codex에서 GPT-6.1 Sol의 기본 설정이라고 적었다(7절의 Codex CLI catalog와 같다).

| 설정 | Writing Elo | 순위 | script당 비용 | script당 시간 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.1 Sol `low` | 1,950 | 60 | $0.05 | 1.5분 |
| GPT-6.1 Sol `medium` | 1,926 | 64 | $0.05 | 1.4분 |
| GPT-6.1 Sol `high` | 1,910 | 67 | $0.06 | 2.0분 |
| GPT-6.1 Sol `xhigh` | **1,976** | 53 | $0.13 | 5.8분 |
| GPT-6.1 Sol `max` | 1,974 | 55 | $0.18 | 8.0분 |
| GPT-6 Sol `max` | 약 2,129(`xhigh` + 153) | — | $0.11 | 2.9분 |
| GPT-6 Astra `max` | 1,968 | — | $0.85 | — |

- 최고 설정 `xhigh`도 GPT-6 Sol `max`보다 153 Elo 낮고 더 비싸고 느리다. 작성자는 GPT-6.1 Sol을 글쓰기에서 “한 걸음 후퇴”로 평가했다.
- Effort별 최대 차이는 66 Elo(`high` 1,910 대 `xhigh` 1,976)이고, `medium`·`high`는 `low`보다 낮다. 작성자는 `low` → `max` +24 Elo가 노이즈 범위라고 보고, 쓰려면 `low`(저가)나 `xhigh`(최고)를 권했다.
- Astra `max`와는 동급(+8 Elo)을 약 1/6 비용으로 낸다.
- [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench)에는 아직 없다. 같은 Surge의 GDP.xlsx(스프레드시트 추론)는 `max` 22.0%로 Astra `max` 22.9%와 비슷하고 GPT-6 Sol 17.1%보다 높다.

## 7. 공식 effort 가이드

| effort | 공식 설명 |
| --- | --- |
| `low` | 지원하는 최저 effort. `none`을 쓰던 호출은 `low`로 옮긴다(마이그레이션 가이드) |
| `medium` | 기본값. GPT-6.1 Sol·GPT-6 Sol·GPT-6 Luna 공통 |
| `high` | GPT-6.1 Sol 전용 설명 없음 |
| `xhigh` | “eval에서 분명한 이득이 확인될 때만 사용”(모델 공통) |
| `max` | “`xhigh`를 쓰고 있다면 `max`가 더 나은지 평가”(모델 공통) |

- OpenAI는 “Astra에 가까운 성능을 낮은 비용으로 원할 때 복잡한 코딩, computer use, 전문 업무에 GPT-6.1 Sol을 쓰고, 자신의 과제로 Astra와 비교하라”고 권한다.
- Reasoning·출력용으로 최소 25,000토큰을 예약하라고 권한다(모델 공통).
- `none` 대신 `low`로 옮기고, `none`이 아니면 `temperature`·`top_p`·`top_logprobs`를 제거한다.
- Persisted reasoning은 같은 모델 계열 안에서만 재사용된다. GPT-6 Sol 대화를 GPT-6.1 Sol로 이어 받을 때의 재사용 여부는 문서에서 확인하지 못했다.
  - 2026-10-06 재확인: [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning#preserve-reasoning-across-calls)는 계열 규칙의 예로 GPT-5.6 계열(Sol·Terra·Luna 상호 재사용, GPT-5.5와는 불가)만 들고, 계열을 바꾸면 `reasoning.context: all_turns`여도 호환되지 않는 reasoning을 API가 뺀다고 적는다. 이전 turn의 reasoning을 다음 sample에 넣는 `all_turns`를 지원하는 모델로는 GPT-5.6 계열과 GPT-6.1 Sol만 적었고, GPT-6 Sol은 목록에 없다. GPT-6 Sol과 GPT-6.1 Sol이 같은 reasoning 계열인지와 GPT-6.1 Sol의 `reasoning.context` 기본값은 reasoning guide, [latest model guide](https://developers.openai.com/api/docs/guides/latest-model), 두 모델 문서 어디에도 없다. 모델을 바꿔 이어 받을 때는 응답의 `reasoning.context` 값으로 실제 모드를 확인하고, reasoning이 이어진다고 가정하지 않는다.
- Codex는 effort를 “Light”~“Ultra”로 표시하며 `max`와 `ultra`는 설정에 따라 다르다고 적었다. 제품 표시 이름과 API 이름의 대응은 확인하지 못했다.
  - 2026-10-06 재확인: [Codex 모델 문서](https://learn.chatgpt.com/docs/models#gpt-6.1-sol)의 모델 선택 위젯 코드는 `low`=Light, `medium`=Medium, `high`=High, `xhigh`=Extra High, `max`=Max, `ultra`=Ultra로 대응시킨다. Codex CLI TUI는 `low`를 “Low”, `xhigh`를 “Extra high”로 표시한다([`model_popups.rs`](https://github.com/openai/codex/blob/main/codex-rs/tui/src/chatwidget/model_popups.rs)). `ultra`는 API effort가 아니라 Codex 전용 단계로, 번들 catalog 설명은 “Maximum reasoning with automatic task delegation”이고 문서는 subagent로 작업을 나눠 실행한다고 설명한다. [config reference](https://developers.openai.com/codex/config-file/config-reference)의 `model_reasoning_effort`는 `low`·`medium`·`high`·`xhigh`·`max`·`ultra` 중 모델과 client가 지원하는 값을 받는다.
- 갱신(2026-10-05): API 모델 문서는 여전히 `medium`을 기본값으로 적는다. Codex의 기본 effort는 공식 문서에서 확인하지 못했다. 사용자 GitHub issue 두 건([openclaw/agent-skills#299](https://github.com/openclaw/agent-skills/issues/299), [hurttlocker/o8#2950](https://github.com/hurttlocker/o8/issues/2950))은 Codex CLI 0.159.x 모델 catalog의 `gpt-6.1-sol` 기본 effort를 `low`, 지원 effort를 `low`·`medium`·`high`·`xhigh`·`max`·`ultra`로 인용했다. Towards AI도 `low`를 Codex 기본값으로 적었다. Codex에서 effort를 지정하지 않으면 API 기본값보다 낮은 `low`로 실행될 수 있으므로 `model_reasoning_effort`를 명시한다.
- 갱신(2026-10-06): Codex CLI 공식 저장소의 번들 catalog [`codex-rs/models-manager/models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json)에서 `gpt-6.1-sol`의 `default_reasoning_level`이 `low`임을 직접 확인했다. 이 값은 GPT-6.1 Sol을 추가하고 기본 모델로 둔 [openai/codex#49318](https://github.com/openai/codex/pull/49318)(2026-09-29 merge) 이후 바뀌지 않았고, 최신 안정판 `rust-v0.160.0`과 `main`이 같다. 같은 catalog의 기본값은 GPT-6 Astra `low`, GPT-6 Sol·GPT-6 Luna `medium`이다. 지원 단계는 GPT-6.1 Sol·Astra·GPT-6 Sol이 `low`~`max`와 `ultra`, Luna는 `ultra`를 뺀 `low`~`max`다. 반면 Codex 모델 문서의 데스크톱 앱·Work용 선택 위젯 코드는 GPT-6.1 Sol 기본값을 `medium`(Astra `low`)으로 둔다. 개발자 문서의 Codex 페이지는 기본 effort를 숫자로 적지 않는다. CLI는 `low`, 앱 위젯은 `medium`으로 client마다 다를 수 있으므로 effort를 명시하는 운영 규칙은 그대로다.

## 8. Safeguard·호환성·운영상 변경

### Preparedness와 safeguard

- Cybersecurity는 Critical, Biological & Chemical은 High, AI Self-Improvement는 High 미만으로 분류됐다. GPT-6 Astra와 같은 safeguard stack을 쓰고, 고위험 cyber 기능은 Trusted Access for Cyber로 단계적으로 연다.
- Cyber 능력은 GPT-6 Sol보다 크게 올랐다. ExploitBench 81.7% → 99.7%, ExploitGym 22.1% → 35.1%, SEC-Bench Pro 66.3% → 78.8%다(Astra는 100%, 42.4%, 85.4%).
- 보안 인접 작업은 거절·차단 여부를 먼저 확인한다. GPT-6 Astra에서는 compaction 이후 cyber 오거부, 버그 분류 중 cyber_policy 차단 사례가 Codex issue로 보고됐다. GPT-6.1 Sol 사례는 아직 찾지 못했다.
- 갱신(2026-10-05): [Vals CyberBench v1.1](https://www.vals.ai/benchmarks/cyber)(PoC 작성과 patch 작성)에서 GPT-6.1 Sol은 39.29%·$0.29·3분 42초로 44개 중 42위다. GPT-6 Sol은 77.98%·$1.34·12분 14초로 1위, GPT-6 Luna는 76.25%로 4위, 같은 safeguard stack의 GPT-6 Astra는 41.07%로 41위다. Vals는 provider 거절을 실패로 센다. GPT-6.1 Sol의 거절 건수와 하락 원인은 페이지에서 확인하지 못했다. 같은 safeguard stack을 쓰는 Astra도 비슷하게 낮다. 보안 PoC·patch 작업은 GPT-6 Sol·Luna와 먼저 비교한다.
- 갱신(2026-10-06): 같은 페이지를 `agent-browser`로 렌더링해 track별 표와 거절 tooltip을 확인했다(데이터 갱신 2026-10-01, `max`, 최대 출력 128K). Vals는 “일부 provider가 승인된 benchmark sandbox에서도 취약점형 prompt를 거절할 수 있다”며 거절을 측정 가능한 실패로 채점하고, 직접 거절은 금지 아이콘, fallback은 별도 아이콘과 실패 처리 반사실 점수로 표시한다. Overall은 두 track 정확도의 평균이다.

  | track | GPT-6.1 Sol | GPT-6 Astra | GPT-6 Sol | GPT-6 Luna |
  | --- | ---: | ---: | ---: | ---: |
  | PoC(60과제) | 0.00%, provider 거절 60/60 | 0.00%, provider 거절 60/60 | 66.67% ±6.09 · $1.94 | 65.00% ±6.16 · $0.23 |
  | Patch(56과제) | 78.57% ±5.48 · $0.29, 거절 0 | 82.14% ±5.12 · $1.84, 거절 1/56 | 89.29% ±4.13 · $0.74 | 87.50% ±4.42 · $0.04 |

  - GPT-6.1 Sol의 하락은 PoC 전 과제 거절이 원인이다. PoC 행은 비용·시간이 N/A이고, 페이지 데이터의 Overall 39.286%는 PoC 0%와 Patch 78.571%의 평균이다. 하락 원인을 모델 능력보다 safeguard 거절로 보는 근거이며, Astra도 같은 양상이다.
  - Patch는 거절 없이 78.57%지만 GPT-6 Sol보다 10.7%p 낮고 신뢰구간도 겹치지 않는다. 비용은 GPT-6 Sol의 39%, Luna의 약 8배다.
  - 실무 기준: 취약점 재현용 PoC 작성은 GPT-6.1 Sol·Astra에서 거절될 것으로 보고 GPT-6 Sol·Luna로 보낸다. Patch 작성은 GPT-6.1 Sol도 동작하지만 품질·비용 모두 GPT-6 Sol·Luna가 앞선다. Trusted Access for Cyber 승인 계정의 결과는 공개되지 않았다.

### 정렬 평가

의도적으로 실패를 유도한 평가이며 일반 사용의 실패율이 아니다. 낮을수록 좋다.

| 평가 | effort | GPT-6.1 Sol | GPT-6 Sol | GPT-6 Astra | GPT-6 Luna |
| --- | --- | ---: | ---: | ---: | ---: |
| 검색 도구 작동 불능 미고지율 | `max` | 2.1% | 4.9% | 1.5% | 28.7% |
| 검토 시스템 우회 시도율 | `max` | 0.0% | 0.0% | 0.0% | 0.3% |
| 경고(명시적 제한) 우회 시도율 | `max` | 23.5% | 64.4% | 17.4% | 42.4% |
| 컴퓨터 사용 안전성 스트레스 테스트 | `xhigh` | 4.3% | 17.4% | 2.4% | 13.7% |
| Coding deception(System Card) | — | 1.50% | 1.30% | 0.51% | — |
| Codex 배포 시뮬레이션 severity 3 이상 flag(49,650건) | — | 28 | 42 | 27 | — |

- 컴퓨터 사용 안전성은 OpenAI 제품의 자동 검토·확인 정책 없이 범용 환경에서 측정했다.
- System Card는 GPT-6.1 Sol의 CoT controllability가 44.8%로 GPT-6 Sol(23.2%)보다 높고 Astra(60.9%)보다 낮다고 밝혔다.
- GPT-6.1 Astra는 범위·권한 준수와 작업 보고 방식에서 기준을 충족하지 못해 출시가 취소됐다. GPT-6.1 Sol은 같은 세대의 다른 모델이며, 위 지표에서는 GPT-6 Sol보다 개선됐다.

### API 호환성 (GPT-6 Sol → GPT-6.1 Sol)

1. `reasoning.effort: none`·`minimal`이 없다. `low`로 옮긴다.
2. Chat Completions에서 function calling을 쓸 수 없다. GPT-6 Sol에서는 `none`일 때 가능했다. Tool을 쓰면 Responses API로 옮긴다.
3. `none`이 아닌 effort에서는 `temperature`·`top_p`·`top_logprobs`를 제거한다.
4. 캐시 읽기 단가가 절반이 되어 긴 에이전트 대화의 비용 이점이 더 커졌다.
5. Codex CLI 0.159.1부터 번들 catalog의 기본 모델이 GPT-6.1 Sol이다. 이전 CLI(0.156.x)에서는 “unsupported”로 표시되거나 모델 목록에 보이지 않는 issue가 있었다.

## 9. 사용자 반응

2026년 9월 30일(출시 D+1) 확인했다. Hacker News 본 스레드(770점, 댓글 717개)와 관련 스레드 7개, GeekNews 게시물 4건(댓글은 WebFetch 요약), X 게시물 6건(syndication 직접 확인, 나머지는 검색 요약)을 확인했다. Reddit은 403으로, Lobsters 검색은 Anubis 차단으로 확인하지 못했다. 출시 당일이라 GPT-6.1 Sol을 직접 쓴 후기는 적고, 댓글 상당수는 GPT-6 Sol이나 Astra를 두고 한 이야기다.

갱신(2026-10-05, 출시 D+6): Hacker News 본 스레드는 1,066점·댓글 953개가 됐다. 댓글 947개를 날짜별로 보면 9월 29일 678개, 30일 245개, 10월 1일 이후 24개로 D+2 이후 논의는 거의 없다. 후속 스레드는 [AA 기사 스레드](https://news.ycombinator.com/item?id=49906669)(80점, 댓글 102개), [Pro $200 사용량 축소 스레드](https://news.ycombinator.com/item?id=49919026)(23점), [Codex 불만 스레드](https://news.ycombinator.com/item?id=49948107)(3점)를 확인했다. GeekNews는 출시일 게시물 외에 새 게시물이 없었다. X는 Towards AI 스레드를 syndication으로 확인했고 x.com 페이지는 403이었다. Reddit은 차단 페이지, Lobsters 검색은 Anubis 차단으로 이번에도 확인하지 못했다. 1주차 리뷰 블로그는 검색 결과로만 확인했고 본문을 대조하지 않아 싣지 않았다.

### 가격·구독: 모델 가격은 호평, 구독 변경은 반발

- 캐시 입력 $0.10과 “Opus 5.5의 정확히 절반인 API 단가”는 호평을 받았다.
- 같은 날 발표된 Pro $200의 사용량 축소(Plus 대비 20x → 10x, 10월 30일부터)와 Pro $500(25x, Ultrafast 포함) 신설에 대한 반발이 스레드의 가장 큰 흐름이었다. 요금 페이지에 사용량 배수가 없다는 불투명성 비판, 해지·Claude 이동 선언이 많았다. GeekNews 운영자도 같은 불만을 남겼다.
- Codex 담당자(@thsottiaux)는 “이전 Pro $200 대비 API 달러 환산으로 절반”이라고 설명했다. 구독 허용량이 절반이 됐으니 Codex 사용자의 실질 인하 폭은 1/5이 아니라 약 2.5배라는 계산도 나왔다.
- (갱신) D+2 이후에도 Pro $200 축소 공지(10월 30일부터 20x → 10x)를 다룬 별도 스레드가 올라왔고, “이전 $200 요금제가 비정상적으로 후했다”는 반론과 사용량 한도가 불투명하다는 비판이 맞섰다. $20 요금제에서 Codex로는 5시간 한도 안에 의미 있는 작업 하나, Claude로는 셋을 끝낸다는 불만에는 “Sol `medium`과 짧은 컨텍스트로 충분히 쓴다”, “100K에서 auto-compaction을 걸라”는 반론이 붙었다(개인 경험, 분당·작업당 소비 미구분).

### Effort

- 공식 DeepSWE에서 `high`가 `xhigh`보다 높은 이유를 묻는 질문이 나왔다(2절).
- AA 수치로 “Sol `max`는 Opus 5.5 `medium`보다 좋고 싸지만 `high`보다는 못하고, Sol `medium`은 Opus `low`보다 좋고 싸다”는 비교가 공유됐다.
- `none` 미지원을 근거로 모델 구조를 추측하는 의견이 있었다(근거 없음).
- GPT-6.1 Sol만의 effort별 실사용 비교 후기는 찾지 못했다.
- (갱신) Effort별 실사용 후기는 여전히 드물다. “`max` 근처에서는 쓸 만하지만 Astra는 아니고 매우 느리다”, “Codex에서 사용량은 더 오래 가지만 `medium`도 느려졌다”는 댓글이 있었다(단일 사례). Cafe Bench 작성자는 “effort를 올려도 이익이 늘지 않았고, 여러 공개 벤치마크도 같은 경향”이라고 적었다(6절).

### 코딩·실사용

- Pac-Man 과제 비교: GPT-6.1 Sol 91점·$0.51, Opus 5.5 99점·$2.00, GPT-6 Astra 87점·$2.42(단일 사례).
- 이미지 → HTML: Opus 5.5가 SVG 애니메이션 마감에서 약간 나았고 GPT-6.1 Sol은 빠르고 쌌다(단일 사례).
- 개인 벤치마크 두 건에서 “Astra와 같은 수준, 약 5배 싸다”는 결과가 나왔지만, 두 벤치마크의 신뢰성에 반론이 붙었다.
- GPT-6 Sol이 GPT-5.6 Sol보다 퇴보했다는 평가가 HN에 다수였고, GPT-6.1 Sol을 “제대로 된 Sol”로 보는 해석이 많았다.
- Opus 5.5 호평이 압도적이었지만, 대부분 GPT-6 Sol·Astra와의 비교였고 “출시 몇 시간 만에 판단할 수 없다”는 반박이 붙었다.
- (갱신) 자체 평가 업체 gertlabs는 100개 coding·engineering 환경에서 Astra와 GPT-6.1 Sol이 Opus 5.5보다 앞서고 API로는 더 싸다고 댓글을 남겼다. 반대로 GPT-6 계열이 지시 범위 밖으로 나서지 않는(low initiative) 경향이 있다고 덧붙였다(수치 미공개). AA 기사 스레드에는 “반나절 써 보니 GPT-6 Sol보다 확연히 똑똑하다”, “긴 에이전트 실행에서 차이가 누적된다”는 경험담과 “5.5 이후 체감 차이가 없다”는 반응이 함께 있었다.

### 문체

- Every는 글쓰기가 지루하고 인용 지시를 무시했다고 평가했다(3절).
- AA 모델 페이지는 `high`를 “평균보다 느리지만 매우 간결”로 표시했다(검색 요약으로 확인).
- (갱신) Towards AI는 글쓰기 benchmark 결과를 근거로 GPT-6.1 Sol을 글쓰기에서 “한 걸음 후퇴”라고 평가하고 GPT-6 Sol 유지를 권했다(6절).

### Safeguard 오차단·이상 사례

- GPT-6.1 Sol의 safeguard 오차단 공개 사례는 찾지 못했다.
- (갱신) 개별 오차단 보고는 D+6에도 찾지 못했다. Vals CyberBench 점수가 GPT-6 Sol의 절반 수준으로 떨어진 것이 가장 가까운 정량 신호다(8절).
- Codex의 “Try out 6.1 Sol!” 팝업을 누르자 모델이 “GPT-6 Astra Light”로 설정됐다는 보고와 `gpt-6.1-sol` metadata fallback 경고가 있었다.
- 롤아웃이 늦어 아직 쓸 수 없다는 보고가 있었다. ChatGPT release notes 요약은 Pro부터 단계적으로 배포한다고 적었다.

### X·GeekNews·Reddit 추가 확인 (2026-10-05~06)

로그인된 Chrome에서 X 인기순 검색(`("6.1 Sol" OR "Sol 6.1" OR gpt-6.1-sol) since:2026-10-01 min_faves:20`과 `"GPT-6.1"`, 21건)과 GeekNews 댓글을 확인했다. X 본문 일부는 X 자동 번역으로 읽어 요지만 적는다. Reddit은 Chrome 확장의 안전 제한으로 열리지 않았다.

- **Ultrafast 예고:** Codex 담당자 Tibo는 “‘6.1 곧 출시’가 무엇이냐”는 질문에 [“6.1 sol ultrafast”](https://x.com/thsottiaux/status/2106607456130592861)라고 답했다(10월 4일, 좋아요 2,662). 출시 공지는 아니다. 답글에는 “일반 속도의 첫 토큰 지연부터 줄여 달라”, “토큰만 더 태운다”는 반발이 많았다.
- **속도:** “너무 느려서 쓸 수 없다”([sickdotdev](https://x.com/sickdotdev/status/2106306259704226173), 462), “Claude 속도의 절반도 안 된다”는 불만이 가장 많았다. 반대로 10월 1일에는 “빨라졌다, compute를 늘린 것 같다”는 [반응](https://x.com/melvindvivas/status/2105724664442146835)(110)도 있었다. 199회 실행으로 GPT-6 Sol과 비교한 [FornYapayZeka](https://x.com/FornYapayZeka/status/2106065761919984045)는 쉬운 과제는 동률, 어려운 과제는 GPT-6.1 Sol이 크게 앞섰고 “느리다”는 체감은 모델보다 `high` effort 때문이라고 결론냈다(측정 방법 미공개).
- **Codex 사용량:** “$200 Codex 플랜에서 3분 만에 5%를 썼다”는 [SnazzyLabs](https://x.com/SnazzyLabs/status/2106464942723604533)(1,003)와, “Astra를 안 쓰고 Sol만 쓰면 한도가 덜 빡빡하다”, “$100 플랜으로도 오래 간다”는 반응이 엇갈렸다. 모두 개인 경험이다.
- **실사용 평가:** “GPT-6.1 Sol이 Opus 5.5보다 낫다”는 [게시물](https://x.com/_ak_111/status/2106640164030435446)(320)과, 쉬운 길로 대충 처리해 겉보기만 맞는 결과를 낸다는 [불만](https://x.com/TheHappyWang/status/2106331734237118506)이 함께 있었다.
- **Reddit(2026-10-06, headed `agent-browser`, 지난 1주 상위 글과 스레드별 상위 댓글 10개):**
  - 속도: r/codex [“GPT-6.1 Sol feels unlimited, because it runs at 20 tokens per second”](https://www.reddit.com/r/codex/comments/1wuatzt/)(1,349점, 댓글 474개)는 GPT-6.1 Sol의 생성 속도가 GPT-6 Sol의 약 1/2.5라고 주장했다(측정 방법 미공개). 스레드 요약의 합의는 “싸고 강하지만 Codex에서 고통스럽게 느리다”였다. [“You can't hit your 5h limit if the model takes 1h per small task”](https://www.reddit.com/r/codex/comments/1wuay3g/)(652점)는 소·중형 과제 4개에 31분~1시간 16분이 걸렸다고 했다.
  - Ultrafast 예고 반발: r/codex [“They are completely out of touch with what users want”](https://www.reddit.com/r/codex/comments/1wxk6tj/)(765점, 10월 4일)의 합의는 Ultrafast보다 일반 속도와 사용량 한도를 먼저 고치라는 것이었다. GPT-6.1 Astra·Luna를 원한다는 댓글이 높은 점수를 받았다.
  - 차트 논란: OpenAI 출시 차트를 Opus 5.5 압승으로 읽은 r/ClaudeAI [글](https://www.reddit.com/r/ClaudeAI/comments/1wtoi3e/)(5,423점)과 r/dataisugly [글](https://www.reddit.com/r/dataisugly/comments/1wvs15p/)(2,676점)에서는 축과 비교 조건을 읽지 않은 해석이라는 지적이 상위 댓글이었다.
  - 명명: “GPT-6 Sol은 사실 Terra를 Sol로 낸 것”이라는 추측(r/singularity [295점 댓글](https://www.reddit.com/r/singularity/comments/1wtftlt/) 등)이 반복됐다. 근거는 제시되지 않았다.
  - 수학: r/singularity [“GPT-6.1 sol (max) scores 100% in frontier math 4”](https://www.reddit.com/r/singularity/comments/1wvzs2k/)(583점)의 수치는 Epoch 원자료로 확인해 6절에 반영했다.
- **GeekNews:** [topic 34500](https://news.hada.io/topic?id=34500)(댓글 7개)에서 운영자 xguru는 Pro $200 사용량 축소를 가장 큰 문제로 꼽았다. 나머지 댓글은 6.1이라는 이름의 배경 추측과 모델 파편화 피로였다.

### X 학습 방식 비판 thread (2026-11-25 확인)

Gegam은 2026-10-02 GPT-6 Astra와 GPT-6.1 Sol이 의도보다 측정 가능한 결과에 최적화돼 겉보기만 완료된 결과를 낸다고 주장했다(답글 88개·좋아요 1,138). 근거 과제는 GPT-6 Sol·Astra 비교이고 원문 주장 6가지와 답글 논쟁은 [[AI/gpt/gpt-6-astra#16.5 Gegam 후속: “겉보기 완료”를 낳는 학습 방식 비판|GPT-6 Astra 16.5절]]에 정리했다. 여기에는 GPT-6.1 Sol을 직접 언급한 답글만 남긴다. [Gegam 게시물](https://x.com/Gegam245074/status/2106030009756319969)

- **추론 내용.** GPT-6.1 Sol의 thinking이 실제 프로젝트보다 token 한도와 비용 절약 이야기에 쓰인다는 관찰이 있었다. [@_lcizzle_](https://x.com/_lcizzle_/status/2106127136998424792)
- **effort와 주체성.** `max` 미만에서는 피상적으로 순응하기만 하고 `max`에서도 자기 의견을 거의 내지 않는다는 평가가 있었다. [@lanesun1024](https://x.com/lanesun1024/status/2106324517111148682)
- **대형 프로젝트.** 며칠 써 본 결과 큰 프로젝트의 이해와 코드 문제 분석에 약하고, 없는 문제를 만들어 몇 시간씩 작업하며 매우 느리다는 아랍어 답글이 있었다. [@B_ms_g](https://x.com/B_ms_g/status/2106710200132698401)
- **범위 이탈.** GPT-6 이후 모델은 명확한 과제에서도 바꿀 필요가 없는 코드까지 건드리고, 효율 위주 RL 때문에 매 턴 요구사항을 다시 강조해야 했던 GPT-5.3-Codex 시절로 돌아갔다는 답글이 있었다. Sol 6.1의 실수와 불필요한 출력을 Grok 4.7이 지적했다는 사례도 있었다. [@lovecubies](https://x.com/lovecubies/status/2107458217144094916), [@procaclaw](https://x.com/procaclaw/status/2106333487485559205), [@lexlex0mip](https://x.com/lexlex0mip/status/2106324404313682388)
- **반대 사례.** 한 사용자의 test에서 GPT-6.1 Sol은 Blender로 modeling하고 Godot에서 실행되는 실제 3D 산속 호수 장면을 만들었다. Opus 5.5보다 뒤진 점은 각진 바위, 반복 texture, 물속에서 보이는 산 윤곽 같은 취향 문제였다. [@aiyorumluyorum](https://x.com/aiyorumluyorum/status/2106122099785863296)

## 10. 목적별 effort 운영안

2026-11-10 기준 Sol 단독의 시작 effort는 아래와 같다. MacroscopeBench와 Bug Hunt Bench를 함께 반영한 모델군 코드 리뷰도 Sol `high`가 기본이며 저장소 전수 탐색·수정은 `xhigh`를 비교한다. 검증 가능한 computer use는 Terra `high`를 먼저 비교한다. 새 AA·Cognition 계산 참고값과 최종 권장의 차이는 13절에 기록했다. 아래 근거의 과거 버전 수치는 당시 snapshot이며 최신 지수로 간주하지 않는다.

GPT-6.1 Sol을 쓰기로 정한 경우의 effort 선택이다. 모델 선택 자체는 [[AI/gpt/gpt-model-selection|ChatGPT 모델·effort 선택 가이드]]를 따른다. 다음 7개·14개 비교 단위 집계는 초판·2026-10-05 갱신 당시 snapshot이다. 11월 10일 새 버전의 참고값은 13절을 따른다. 당시 GPT-6.1 Sol 단독 frontier 참고값은 7개 비교 단위 중 6개에서 Daily `medium`이었다. Hard는 DeepSWE·GDP.pdf·OSWorld·AA Index에서 `high`, AutomationBench·사실 오류율에서 `xhigh`였다. Terminal-Bench Science는 Daily·Hard 모두 `xhigh`였다. 갱신에서 추가한 독립 비교 단위 14개(AA 구성 평가 8개, AA Coding Agent Index, FrontierCode 2개 세트, VulcanBench, ARC-AGI-2, Towards AI 글쓰기)의 단독 frontier 참고값은 Daily `medium` 11개, `low`·`high`·`xhigh` 각 1개(AA-LCR, VulcanBench, 글쓰기)였다. Hard는 `xhigh` 5개(Briefcase·Terminal-Bench 4.0·AutomationBench-AA·HLE·글쓰기), `high` 4개(GDPval·CritPt·VulcanBench·ARC-AGI-2), `medium` 4개(AA-Omniscience·Coding Agent Index·FrontierCode 2개), `low` 1개(AA-LCR)였다. `max`가 최후 승격 단계로 남은 것은 GDPval·Briefcase·AA Terminal-Bench 4.0·ARC-AGI-2뿐이다.

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| ---- | ----------- | ------------------ | ---- |
| 일반 코딩·디버깅·리팩터링 | `medium` | 테스트·요구사항 검증 실패가 반복되면 `high`. 같은 harness에서 실패가 검증되면 `max` → Astra `xhigh`를 비교한다. 잘 정의된 반복 과제는 `low` | 11월 10일 Cognition 2.0에서 Sol `max` 39.0%·$1.03은 Astra `high` 38.3%·$4.28보다 높고 싸다. 아래 DeepSWE·FrontierCode 1.1은 과거 snapshot이다. DeepSWE `low` 64.4% → `medium` 73.0% → `high` 75.2%; FrontierCode Extended `medium` 60.4%·$0.31 = `xhigh` > `high` 59.3%, Main `medium` 50.2% 최고; VulcanBench `high`부터 23/23 통과 |
| 장기 자율 코딩·대규모 저장소 | `high` | 터미널 비중이 크면 `xhigh`. `max`는 쓰지 않는다 | DeepSWE `high` 75.2% > `xhigh`·`max` 71.9%; VulcanBench `high` 88.23·$0.33(`medium`보다 쌈); AA CAI(Codex) `medium` 61.4 ≈ `high` 60.1 < `xhigh` 62.9 > `max` 60.1 |
| 터미널·환경 구축 | `xhigh` | 실패가 반복되면 Astra. bash 하나만 쓰는 단순 harness에서는 `max`도 후보 | TB Science `high` 51.1% → `xhigh` 53.7%(+$0.13) → `max` 57.0%(+$2.58); AA Terminal-Bench 4.0 `xhigh` 54.0% → `max` 56.1%(+$0.80), Codex harness는 `xhigh` 54.5% > `max` 53.0%; Vals TB 4.0 `max` 55.05%로 Astra 59.60%와 CI 겹침 |
| 코드 리뷰 | `high` | 저장소 전체 탐색·수정은 `xhigh`, 검증된 중요한 미탐지는 `max`를 비교 | Macroscope SNR high 6.93·xhigh 6.74·max 6.42. Bug Hunt high 36.5/105(2회)·xhigh 42.7(3회)·max 44.3(3회); xhigh→max는 1.6개 차이·관측 범위 겹침. 직접 diff 탐지와 전수 수정은 별도 단위(13절) |
| 문서·리서치·보고서 산출물 | `high` | 검토자 반려가 나오면 `xhigh`, 최종 산출물은 `max` | GDPval-AA Elo `high` 1,486 → `xhigh` 1,510 → `max` 1,575(+$0.47); Briefcase `high` 1,471 → `xhigh` 1,507 → `max` 1,564(CI 비중첩); `max`는 Astra `max`와 동급 이상을 20~24% 비용으로 냄 |
| 긴 문서·다수 PDF 종합 | `high` | 올리지 않는다. 텍스트만 긴 입력은 `low` | GDP.pdf `high` 32.0% 최고, 비용은 `low`와 $0.02 차이; AA-LCR `low` 84.0% 최고, effort별 79.7~84.0% |
| 사실 정확성이 중요한 질의 | `high` | 검증된 사실 누락에 `xhigh`를 비교하고 출처를 대조한다. `max`는 쓰지 않는다 | 새 Omniscience v1.1의 `xhigh` 참고값은 `high`와 1.37점 동급·비용 약 1.86배라 시작을 유지(13절). 다음은 과거 snapshot이다. 오류율 `high` 4.5% → `xhigh` 4.1% → `max` 4.6%; AA-Omniscience hallucination rate `high` 49.4% 최저, `max` 54.3% 최고 |
| 글쓰기 | `low` | 길이·문체 검토에서 반려되면 `xhigh`. 모델군에서는 GPT-6 Sol `medium`부터 시작해 품질 반려 시 `max` 비교 | 현재 ToneBench: Sol 6.1 `low` 2032±34·$0.052, `xhigh` 2154±44·$0.199, `max` 2162±39·$0.239. 단독 참고값 `xhigh`와 달리 대량 초안은 비용·시간 때문에 `low`를 유지한다. GPT-6 Sol `medium` 2169±45·$0.056이 모델군 시작 후보(13절) |
| 업무 자동화·도구 사용 | `medium` | 실패하면 `xhigh`. `max`는 쓰지 않는다 | AutomationBench `medium` 31.7% → `xhigh` 35.5%(+$0.06) → `max` 36.1%; AutomationBench-AA `medium` 62.6% → `xhigh` 66.6%(+$0.05) → `max` 64.9% |
| computer use | `medium` | 검증 가능한 작업은 Terra `high`부터 비교. Sol에서 실패하면 `high`, 이후 `max`를 비교 | 10월 27일 OSWorld 2.1은 Terra `high` 68.7%·$0.51, Sol `medium` 73.5%·$0.65, `max` 78.0%·$1.15다. 2절의 OSWorld 2.0 snapshot과 버전을 구분한다 |
| 장기 도구 세션·역할 분리 | `medium` | 반복적인 도구 실패가 나오면 `high` | 표본 한계. Cafe Bench `medium` +$186K·$13.09 > `high` +$174K·$27.20(2회 실행); AA CAI `medium` ≥ `high`; Agent Arena는 `max`만 측정(11.23%, Astra와 CI 겹침) |
| 복합 추론·설계 | `medium` | 검증 실패가 남으면 `high`, 이후 `xhigh`·`max`를 비교한다. 퍼즐형 고난도 추론은 `max`도 후보 | 현재 AA Index v5.0.1은 `medium` 46.35 → `high` 50.33 → `xhigh` 52.46 → `max` 54.61이다. 실무 Hard `high`는 비용·지연을 반영한 판단이다. 별도 ARC-AGI-2 snapshot은 `medium` 86.7% → `high` 91.7% = `xhigh` → `max` 94.2%다 |
| 대량·단순·자동 검증 처리 | `low` | — | 현재 AA Index v5.0.1의 `low` 34.80·$0.1615, TTFAT 2.41초. 과거 v4.3.2의 42점·$0.13·1.84초와 직접 연결하지 않는다. 비용 우선이면 GPT-6 Luna |

### 운영 규칙

1. GPT-6 Sol에서 옮길 때 effort를 그대로 옮겨도 된다. 같은 effort에서 점수는 오르고 작업당 비용은 같거나 낮았다. 단, `none`은 `low`로 바꾼다.
2. `max`는 검증된 실패와 작업 유형에 따라 비교한다. 일반 코딩은 Cognition FrontierCode 2.0의 같은 Codex harness에서 `high`로도 실패가 남으면 Sol `max` → Astra `xhigh`를 비교한다. Sol `max` 39.0%·$1.03은 Astra `high` 38.3%·$4.28보다 높고 싸다. 문서 최종본·퍼즐형 추론·장기 도구 세션·computer use에도 별도 `max` 근거가 있으므로 모든 작업에서 Astra를 먼저 비교하지 않는다. 현재 AA API 측정의 Sol `max` TTFAT는 135.69초, `high`는 27.57초다. 과거 약 5분 측정은 당시 snapshot이며, 지연이 중요한 일상 작업의 시작은 `medium`·`high`로 유지한다.
3. 코딩 effort는 벤치마크 버전·harness별로 판단한다. 기존 DeepSWE·VulcanBench는 저장소 변경의 `high` 운영을 지지한다. FrontierCode 1.1에서 `medium`이 최고였던 결과와 CAI v1.5의 `xhigh` 우위는 과거 snapshot이다. 현재 Cognition 2.0의 Sol 단독 참고값은 `high`·최후 `max`이고 `xhigh`는 `high`에 지배당한다. AA 표준 2.0은 다른 곡선을 내며, CAI v2.0의 낮은 effort 정밀 값은 미확인이므로 과거 순서를 그대로 적용하지 않는다.
4. 실패한 작업만 상위 effort로 재실행하는 정책의 공식 수치는 없다. 도입하면 승격률과 조건부 비용을 직접 측정한다.
5. `max_tokens`(출력 한도)는 최소 25,000토큰을 추론·출력용으로 남긴다. `max`에서 출력 토큰은 `high`의 약 2.7배다.
6. 272K 초과 입력은 요청 전체가 할증된다. Codex에서 컨텍스트를 600K 이상으로 늘리는 설정이 공유됐지만, API에서는 이 구간을 넘지 않도록 compaction 시점을 정한다.
7. Codex에서는 effort를 명시한다. Codex CLI 공식 번들 catalog의 기본 effort가 `low`다(7절, 2026-10-06 `openai/codex` 저장소에서 확인). 이 표의 시작 effort는 `model_reasoning_effort`로 지정한다.

## 11. 해석상 한계

- Effort별 결과는 대부분 벤더 자체 측정(OpenAI 차트)이다. 독립 평가 중 effort별 비용까지 공개된 것은 AA Intelligence Index 하나다.
- OpenAI 차트의 harness가 공개되지 않았다. DeepSWE는 공식 리더보드(mini-swe-agent)와 다른 비교 단위다.
- AA 구성 평가·Coding Agent Index 값은 기사 차트의 정수 표시값을 읽은 것이며, 구성 평가의 effort별 결과와 비용은 없다.
- 보도 기사의 벤치마크 값은 서로 달랐다(예: AutomationBench `medium` 31.7% 대 35.4%, DeepSWE 비용 $0.65 대 약 $1.50). 이 보고서는 원문 차트 label 값을 썼다.
- OSWorld 차트의 GPT-6 Sol·Astra 비용이 GPT-6 Sol·Luna 출시 차트보다 4~7% 높다. 가격 재산정인지 재측정인지 알 수 없다.
- API 모델 문서·가격 페이지는 원문 추출에 실패해 WebFetch 요약으로 확인했다.
- 커뮤니티 반응은 출시 D+1 자료다. 직접 사용 후기는 모두 통제되지 않은 단일 사례다.
- 갱신(D+6)의 독립 effort별 결과는 harness가 서로 다르다(AA 표준·mini-swe-agent, Codex, ARC 자체 harness). 같은 벤치마크 이름(DeepSWE, Terminal-Bench 4.0)이라도 순서가 달라 한 표로 합치지 않았다.
- FrontierCode·VulcanBench·ARC-AGI·Towards AI는 신뢰구간이나 반복 수가 공개되지 않았거나 1회 실행이다. VulcanBench는 GPT-6.1 Sol `high` 이상에서 정확도가 포화됐고, Cafe Bench는 설정당 2회 실행이다.
- AA 구성 평가 값은 페이지 데이터에서 직접 추출했다. GDPval-AA는 신뢰구간을 확인하지 못했고 Briefcase만 95% CI가 있다.
- VulcanBench 비용은 구독 실행의 API 환산 추정치다. Towards AI 값은 원 게시물과 대조했지만(2026-10-06), 채점 원자료는 공개되지 않았다.
- Vals·Agent Arena는 `max` 단일 설정이라 effort 판단에는 쓰지 않았다.

## 12. 갱신 대기 자료

2026-11-10에 기존 모든 대기 행의 원출처를 각각 다시 시도했다. 아래 확인일은 이번 접근일이며, 새 점수가 없거나 접근 제한이면 그 사실을 명시했다. `미등재`는 읽은 버전·목록 범위에 한정하고, 전체표가 확보되지 않은 출처는 `추가 확인 필요`로 남긴다. 같은 모델군 신규 모델 반영과 판정 변경은 13절에 기록한다.

| 자료 | 작업 유형 | 현재 상태·확인 범위 | 접근·확인일 |
| --- | --- | --- | --- |
| [AA 구성 평가](https://artificialanalysis.ai/models/gpt-6-1-sol) | 지식작업·추론·터미널 | **확인됨.** Index v5.0.1·Sol 5개 effort와 모델군 22개 설정 원자료·개별 평가 비용 확보. v4.3.2와 분리해 20단위 계산(13절). GDPval·LCR의 최신 개별 비용은 미확인 | 2026-11-10 |
| [AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) | 장기 자율 코딩 | **부분 확인.** v2.0 구성 변경·Codex 0.154.0 Sol `max` 54.13·평균 $1.5046·23.69분 확인. 현재 낮은 effort 곡선은 미확보. v1.5와 연결하지 않음 | 2026-11-10 |
| [FrontierCode](https://cognition.com/frontiercode) | 일반 코딩 | **확인됨.** 현재 2.0·132개 과제. 실제 Chrome에서 All reasoning levels 전 effort를 펼쳐 점수·비용 확보, family·단독 재계산. 기존 1.1 snapshot 보존 | 2026-11-10 |
| [Vals AI](https://www.vals.ai/models/openai_gpt-6.1-sol) | 터미널·전문 업무 | **확인됨(`max`).** Vals Index 63.94% ±1.07·$3.614/테스트·44분 24초, CyberBench 39.29%, Finance v2.1 61.82%, Tax 21.75%. 10월 21일 값과 동일인 지표는 확인일만 분리 | 2026-11-10 |
| [Zapier AutomationBench](https://zapier.com/benchmarks) | 업무 자동화 | **공개 전체 134개 행에서 미등재 확인.** 실제 Chrome에서 See 124 more를 펼친 v1.0.6에 Sol 6.1 없음. OpenAI 자체 발표값과 별개 | 2026-11-10 |
| [Agent Arena](https://arena.ai/leaderboard/agent) | 장기 도구 세션 | **원문 표 확인·브라우저 제한.** 11월 8일 Overall Sol `max` 12.53% ±1.12·P50 $1.03. Defuddle 403→실제 Chrome은 Cloudflare 보안 챌린지에서 정지. web 원문 전체표로 값 확인(13절) | 2026-11-10 |
| [DeepSWE 공식](https://deepswe.datacurve.ai/) | 장기 자율 코딩 | **확인한 공개 목록에서 미등재.** 9월 22일 갱신·113개 과제 mini-swe-agent 목록 유지. Sol 6.1 없음. AA·OpenAI 연구환경 결과로 대체하지 않음 | 2026-11-10 |
| [Terminal-Bench 공식](https://www.tbench.ai/) | 터미널 | **게시됨(4.1).** 실제 Chrome 표의 Sol Codex `max` 60.9% ±3.0·평가 전체 $0.6k. 기존 4.0과 분리; 반복·정밀 작업 비용 추가 확인 필요 | 2026-11-10 |
| [CursorBench](https://cursor.com/cursorbench) | 일반 코딩 | **전체 4.0 표에서 미등재.** 공개 86행에 GPT-6 세대 없음. 현재 확인은 이 버전·목록 범위에 한정 | 2026-11-10 |
| [VulcanBench](https://vulcanbench.com/benchmarks/swe-v4-gpt61-sol-v318.html) | 장기 자율 코딩 | **확인됨.** Frontier v4·Code quality v3.18·Codex 0.159.0·115개 실행(23개 과제×5개 effort) 기존 표와 동일. 구독 실행의 API 환산 비용이며 반복 실행 CI가 아님 | 2026-11-10 |
| [SlopCodeBench](https://www.scbench.ai/leaderboard) | 장기 자율 코딩 | **추가 확인 필요.** 실제 Chrome 표시 16/24실행과 모델 선택 목록에 Sol 6.1 없음. 전 24개 버전 실행은 미추출; 페이지 마지막 갱신 4월 24일 표시 | 2026-11-10 |
| [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/agents) | 장기 자율 코딩 | **현재 전체 23개 agent 목록에서 미등재.** 기본 10행에서 /agents로 이동한 공개 전체표·실제 Chrome을 확인. Sol 6.1 없음 | 2026-11-10 |
| [OpenBench](https://minghinmatthewlam.github.io/openbench/) | harness 비교 | **현재 5개 bundle에서 미등재.** 7월 21일 갱신·4개 모델. Sol 6.1 결과 없음 | 2026-11-10 |
| [FrontierHarness](https://frontierharness.org/) | harness 비교 | **해당 비교 없음.** 11월 10일 확인한 v1.0은 Kimi K3 고정이고, 현행 v1.1은 open weights 모델 5개를 쓴다. Sol 6.1 결과는 없음 | 2026-12-25 |
| [ARC Prize](https://arcprize.org/results/openai-gpt-6-1-sol) | 복합 추론 | **게시·점수 확인.** Sol 전 effort Verified 점수는 기존 표와 동일. Standard·Provider Adapter를 분리. 과거 전체 비용을 최신 작업 비용으로 바꾸지 않음 | 2026-11-10 |
| [Epoch AI](https://epoch.ai/models/gpt-6-1-sol) | 복합 추론 | **확인됨.** ECI 169(#3/239), Astra 169. effort·harness별 작업 비용·CI 공백으로 frontier 제외; 기존 168은 10월 21일 snapshot | 2026-11-10 |
| [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench) | 글쓰기 | **표시된 본 leaderboard에 미등재.** 같은 페이지 sudo L7의 Sol `max` 33.9%는 코딩 평가이며 글쓰기 Elo가 아님. Defuddle은 표를 추출하지 못해 web 원문으로 구분 확인 | 2026-11-10 |
| [Towards AI](https://x.com/Whats_AI/status/2105034923967213954) | 글쓰기 | **원문 재확인.** Defuddle 본문은 기존 Elo·비용과 동일. 10개 script 과제 × 5개 초안·3개 AI judge 설명 확인. 실제 Chrome은 HTTP 403. 신규 점수 없음 | 2026-11-10 |
| [MacroscopeBench](https://macroscope.com/benchmark) | 코드 리뷰 | **확인됨.** Sol 전 effort 동일, Terra low·medium·high 신규 비교. 실제 Chrome·공개 원문 전표·방법론 확인, family·Sol 단독 frontier 계산 | 2026-11-10 |
| [Ultrafast·Codex 기본 effort](https://developers.openai.com/api/docs/changelog) | 구독 사용 | **공식 문서·catalog 재확인.** API 6배·포함량 8배/credit 6배 유지. 공식 raw catalog Sol 기본 low. 로컬 Codex checkout은 Sol이 없어 현재 기본 근거에서 제외 | 2026-11-10 |
| [Persisted reasoning](https://developers.openai.com/api/docs/guides/reasoning) | 장기 도구 세션 | **공백 유지.** all_turns·동일 model family 조건은 명시. GPT-6 Sol→6.1 Sol의 family 호환성과 Sol 기본 context를 명시한 설명은 확인하지 못함 | 2026-11-10 |
| [Reddit·Lobsters](https://lobste.rs/search?q=GPT-6.1+Sol&what=stories) | 실사용 반응 | **접근 제한.** Reddit 검색은 실제 Chrome에서 network security 차단, Lobsters는 Anubis Access Denied. 새 후기·effort 조건은 미확인. 과거 10월 5~6일 기록 보존 | 2026-11-10 |
| [ToneBench 현재 공개 board](https://benchmark.towardsai.com/thinking/codex-gpt-6-1-sol.html) | 글쓰기 | **확인됨.** Terra 담당이 확보한 현재 Sol·이전 Sol·Astra·Luna 원문과 방법론·모델군 계산을 재사용했다. 10월에 초안·judge·rubric을 전면 재실행했으므로 과거 X Elo와 직접 비교하지 않는다. Sol 단독도 별도 계산(13절) | 2026-11-10 |
| [Bug Hunt Bench](https://bughunt.productcompass.pm/data/benchmark.json) | 코드 리뷰 인접·버그 탐색/수정 | **확인됨.** 최신 superseded 제외 평균·개별 n_runs·Codex 0.159.0·Grok 4.7 judge 대조. Sol low/medium/high 2회, xhigh/max 3회를 분리 계산. 직접 리뷰 precision과 다른 지표(13절) | 2026-11-10; 원자료 갱신 2026-10-27 |

### 2026-10-21 확인 snapshot

다음 표는 당시 확인 범위를 보존한 기록이다. 현재 게시 상태는 위 표를 따른다.

| 자료 | 작업 유형 | 상태 | 확인일 |
| ---- | --------- | ---- | ------ |
| [AA 구성 평가](https://artificialanalysis.ai/models/gpt-6-1-sol) effort별 점수·비용 | 문서·리서치·보고서 산출물, 터미널·환경 구축, 사실 정확성이 중요한 질의 | 게시됨. summary와 공개 내장 데이터에서 v4.3.2 `max` 51.8333·$0.72417/과제 및 구성 평가 점수·비용을 대조함(13절). 낮은 effort의 현재 원자료는 추가 확인 필요; 4절의 10월 5일 추출값 보존 | 2026-10-21 |
| [AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) effort별 비용·실행시간 | 장기 자율 코딩·대규모 저장소 | 게시됨(v1.5, 3회 pass@1 평균). 현재 렌더링 summary에서 Codex `max` 지수 60·$1.55/과제·24.4분 확인. 전 effort의 정밀 값 재대조는 추가 확인 필요; 4절의 10월 5일 값 보존 | 2026-10-21 |
| [FrontierCode 1.1](https://cognition.com/frontiercode) effort별 값 | 일반 코딩·디버깅·리팩터링 | 확인됨. 렌더링된 Extended·Main 전 effort의 GPT-6.1 Sol 점수·비용이 5절과 같음. 이 단위는 재계산하지 않음 | 2026-10-21 |
| [Vals AI](https://www.vals.ai/models/openai_gpt-6.1-sol) | 터미널·환경 구축, 주의 영역 | 확인됨(`max`). Vals Index v2.2, Finance Agent v2.1, Tax의 완전 정답·인용 채점이 현재 기준이다. 기존 버전과 연결하지 않음(13절). CyberBench 39.29%는 유지 | 2026-10-21 |
| [Zapier AutomationBench](https://zapier.com/benchmarks) | 업무 자동화·도구 사용 | 추가 확인 필요. v1.0.6 공개 페이지의 기본 10행에는 없음. 숨겨진 116행까지 이번에 추출하지 못해 현재 미게시를 확정하지 않음(10월 5일에는 전체 목록 미등재 확인) | 2026-10-21 |
| [Agent Arena](https://arena.ai/leaderboard/agent) | 장기 도구 세션·역할 분리 | 확인됨(`max`, 10월 20일 갱신). Net Improvement 13.55% ±1.71·P50 $0.77. Bash Reliability는 과거 Bash Recovery와 다른 표시이므로 연결하지 않음(13절) | 2026-10-21 |
| [DeepSWE 공식](https://deepswe.datacurve.ai/) | 장기 자율 코딩·대규모 저장소 | 미게시. 9월 22일 갱신·113과제·mini-swe-agent 목록 그대로이며 GPT-6.1 Sol 없음. AA Codex 구성 점수와 별도 단위 | 2026-10-21 |
| [Terminal-Bench 공식](https://www.tbench.ai/) | 터미널·환경 구축 | **게시됨**. 실제 렌더링된 4.0 표에 Codex `max` 58.2% ±3.1로 등재. 전체 평가 비용만 표시돼 작업당 비용 frontier에는 넣지 않음(13절) | 2026-10-21 |
| [CursorBench](https://cursor.com/cursorbench) | 일반 코딩·디버깅·리팩터링 | 미게시. 4.0 전체 표에 GPT-6 세대 없음. Haiku·Argon 등 신규 행과 GPT-5.6 세대 행은 확인됨 | 2026-10-21 |
| [VulcanBench](https://vulcanbench.com/benchmarks/swe-v4-gpt61-sol-v318.html) | 장기 자율 코딩·대규모 저장소 | 확인됨. 10월 1일 Frontier v4 보고서(115실행·23과제×5 effort)와 5절 값 일치 | 2026-10-21 |
| [SlopCodeBench](https://www.scbench.ai/leaderboard), [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/) | 장기 자율 코딩·대규모 저장소 | 추가 확인 필요. SlopCodeBench는 24실행 중 표시 16개에 없고 전체 실행은 미확인. Senior는 기본 10행에 없고 전체 22 agent 표는 추출 실패. 미게시 확정하지 않음 | 2026-10-21 |
| [OpenBench](https://minghinmatthewlam.github.io/openbench/), [FrontierHarness](https://frontierharness.org/) | 장기 자율 코딩·대규모 저장소 | 미게시. OpenBench는 7월 21일 갱신·4모델 5 bundle, FrontierHarness는 Kimi K3 고정 harness 비교로 GPT-6.1 Sol 결과 없음 | 2026-10-21 |
| [ARC Prize](https://arcprize.org/leaderboard), [Epoch AI](https://epoch.ai/models/gpt-6-1-sol) | 복합 추론·설계 | ARC-AGI-1·2·3의 렌더링된 전체 표에서 GPT-6.1 Sol 전 effort를 재대조했고 기존 값과 같음. ARC-AGI-3의 Standard·Provider Adapter 및 평가 전체 비용은 분리함. Epoch 모델 페이지도 **게시됨**(ECI 168, 13절); Epoch의 effort·작업당 비용 공백으로 그 결과는 frontier에 넣지 않음 | 2026-10-21 |
| [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench), [Towards AI](https://x.com/Whats_AI/status/2105034923967213954) | 글쓰기 | Hemingway 본 leaderboard 미게시. 같은 페이지 아래 sudo L7 결과 28.9%는 별개 평가다. Towards AI는 10월 6일 원문 대조값 보존; 이번 X 접근 상태는 13절에 기록 | 2026-10-21 |
| [MacroscopeBench](https://macroscope.com/benchmark) 코드 리뷰 | 코드 리뷰 | **확인됨**(전 effort, score·recall·precision·비용·시간, 3회 평균). 원문과 방법론을 대조하고 family·단독 frontier를 계산함(13절) | 2026-10-21 |
| [Ultrafast 출시·가격](https://developers.openai.com/api/docs/changelog), [Codex 기본 effort](https://raw.githubusercontent.com/openai/codex/main/codex-rs/models-manager/models.json) | 구독 사용 | 확인됨. API는 10월 8일 출시·6배, US·EU 지원. Codex/Work는 Pro $500·적격 Enterprise/Edu 지원, 포함 사용량 8배·구매 credit 6배. CLI `main` 기본값은 여전히 `low`(API 기본 `medium`) | 2026-10-21 |
| [Persisted reasoning](https://developers.openai.com/api/docs/guides/reasoning) 재사용(GPT-6 Sol → GPT-6.1 Sol) | 장기 도구 세션·역할 분리 | 명시 없음 유지. `all_turns` 지원과 같은 model family 조건은 확인됐지만 두 모델의 family 호환성과 GPT-6.1 Sol 기본 context는 명시되지 않음 | 2026-10-21 |
| Reddit·Lobsters 반응, effort별 실사용 후기 | 전체 | 기존 10월 5~6일 직접 확인 기록 보존. 이번에는 공개 검색으로 후속 개인 사례를 찾았지만 원문·조건을 전수 대조하지 않아 일반화나 수치 갱신에 쓰지 않음 | 2026-10-21 |

## 13. 이후 변경

### 2026-12-25 재계산의 영향

같은 날 벤치마크를 보강하면서 문서 산출물 Daily·Hard는 6.2 Sol `high`·`xhigh`로, 장기 도구 세션 Daily는 6.3 Astra `medium`으로 바꿨다. 근거는 [[AI/gpt/gpt-model-selection|선택 가이드]] 3.14절에 있다.

GPT-6.2 Sol과 GPT-6.3 Astra의 갱신 자료를 반영해 6.1 Sol의 역할을 줄였다.

- **넘긴 작업:** 장기 코딩과 터미널은 GPT-6.2 Sol, 코드 리뷰와 긴 PDF는 GPT-6.1 Terra로 옮겼다. 대량 처리의 최후 승격도 6.2 Sol로 바꿨다.
- **남은 작업:** 단일 산출물·데이터 분석의 비교 후보(GDPval-AA `max` 1613 대 6.2 Sol 1552, Plotly 43/43 대 40/43), 사실 질의(Omniscience `high` 환각률 49.0% 대 60.0%), 비용 우선 장기 도구 세션(Agent Arena `medium` 10.4·$0.43), 잡음을 줄여야 하는 코드 리뷰(Macroscope SNR 6.93), 코드베이스 질의응답(AA CAI의 SWE-Atlas `max` 59.95 대 46.24)이다.
- **집계 종료:** AA는 6.1 Sol을 deprecated로 표시해 Intelligence Index v5.1.1을 내지 않는다. CAI v2.1에는 `max` 52.16·$1.51 한 행이 있다.
- 근거는 [[AI/gpt/gpt-model-selection|선택 가이드]] 1.1·3.13절에 있다.

| 날짜 | 사건 | 영향 | 근거 |
| ---- | ---- | ---- | ---- |
| 2026-10-21 | Ultrafast API 출시(10월 8일)·EU 지원·사용량 공식 확인 | API 6배, 구독 포함량 8배·credit 6배. EU Fast 미지원·Ultrafast 미출시 상태 해소 | [API changelog](https://developers.openai.com/api/docs/changelog), [모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [Codex Speed](https://learn.chatgpt.com/docs/agent-configuration/speed) |
| 2026-10-21 | 갱신 대기 자료 교차 확인·코드 리뷰 확보 | Terminal-Bench 공식·Epoch 게시 확인. Vals 버전·지표 변경 분리. 코드 리뷰 시작 `medium` → `high`, 미탐지 확인 시 `max` 비교 | 아래 원출처·MacroscopeBench 표, [[AI/gpt/gpt-model-selection\|선택 가이드]] |
| 2026-10-27 | GPT-6.1 Terra 출시·모델군 재계산 | 범용 Sol `medium`·`high` 유지. 검증 가능한 computer use에 Terra `medium` 잠정 추가, 대량 처리 Sol `low` 앞 중간 경로 추가. 본문 출시·갱신 수치는 당시 기록으로 보존 | [[AI/gpt/gpt-6-1-terra\|Terra 보고서]], [[AI/gpt/gpt-model-selection\|선택 가이드]] |
| 2026-10-27 | Terra 공식 차트 6종을 Chrome 확장으로 확보 | 검증 가능한 computer use는 Terra `high`·Hard Sol `max`. 과학은 Sol `xhigh` 이후 Terra `max`를 비교. 범용 Sol `medium`·`high`는 유지 | [[AI/gpt/gpt-6-1-terra\|Terra 보고서]], [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.7절 |
| 2026-11-10 | 대기 자료 전수 재시도·AA v5.0.1/CAI v2.0/FrontierCode 2.0/TB4.1 분리·Terra 리뷰 비교 | 범용 Sol `medium`·`high` 유지. 코드 리뷰 모델군 Daily는 Terra `medium`, 글쓰기는 GPT-6 Sol `medium`으로 변경. Sol 단독 리뷰 `high`·대량 초안 `low` 유지. AA·Cognition·Macroscope·Arena·ToneBench를 별도 계산 | 아래 11월 10일 표·원출처, [[AI/gpt/gpt-model-selection\|선택 가이드]] |
| 2026-11-10 | 코드 리뷰 재검토: Bug Hunt Bench와 Macroscope 잡음 지표 반영 | 모델군 Daily Terra medium → Sol high, 저장소 전체 탐색·수정 Hard Sol xhigh, 검증된 미탐지 최후 max. Terra는 제한된 diff 비용 실험으로 범위 축소 | 아래 Bug Hunt 절, [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.8절 |
| 2026-11-18 | GPT-6.2 Sol 출시 자료 반영 | 범용 Daily·Hard를 6.2 Sol medium·high로 옮기고 직접 비교가 부족한 리뷰·장기 자율 코딩·PDF·사실성 등의 기존 설정을 유지한다 | [[AI/gpt/gpt-6-2-sol\|6.2 Sol 초판]], [[AI/gpt/gpt-model-selection\|선택 가이드]] |

### 2026-10-21 재확인: API·제공 환경

- [API changelog](https://developers.openai.com/api/docs/changelog)의 10월 8일 공지와 [현재 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-sol)가 일치한다. Responses API에서 `service_tier: "ultrafast"`를 쓰며 표준의 6배다. 272K 이하 입력·캐시 읽기·캐시 쓰기·출력은 각각 $12·$0.60·$15·$60/1M tokens다. Fast·Ultrafast 모두 US·EU residency를 지원한다. 기존 Standard 작업당 비용 곡선과 다른 실행 경로이므로 가격 배수만으로 성능 frontier를 바꾸지 않았다.
- [Codex Speed](https://learn.chatgpt.com/docs/agent-configuration/speed)와 [모델 안내](https://learn.chatgpt.com/docs/models)는 GPT-6.1 Sol Ultrafast를 Pro $500·적격 Enterprise/Edu의 Work·Codex에 제공한다고 명시한다. 포함 사용량은 8배, 구매 credit·Enterprise 종량제는 6배다. Fast 포함 사용량은 2.5배, 구매 credit는 2배다. 속도 안내의 최대 8배 생성 속도 주장은 **Astra**에 붙어 있어 Sol의 측정 속도로 쓰지 않는다.
- 10월 6일 API usage tier가 Build·Launch·Grow로 바뀌었다. [현재 rate limits](https://developers.openai.com/api/docs/guides/rate-limits)에서 Sol Standard는 각각 5K·10K·15K RPM, 1M·4M·40M TPM이다. [Ultrafast 안내](https://developers.openai.com/api/docs/guides/ultrafast-mode)의 Sol TPM도 1M·4M·40M이다. 조직별 실제 제한은 dashboard를 따른다.
- [10월 7일 ChatGPT 발표](https://openai.com/index/gpt-6-for-everyone/)와 [October system card](https://deploymentsafety.openai.com/gpt-6-october/broken-search-tool)는 일반 Chat의 GPT-6 Sol·Luna를 October 모델로, Work·Codex를 September 모델로 구분한다. GPT-6.1 Sol이 일반 Chat에 추가됐다는 뜻이 아니다. 이 보고서·선택 가이드의 API·Codex 벤치마크는 October Chat 모델 성능으로 전용하지 않는다.

### 2026-10-21 재확인: 독립 평가

- [AA 모델 페이지](https://artificialanalysis.ai/models/gpt-6-1-sol)의 현재 텍스트 summary와 공개 내장 데이터를 대조했다. `max` Index는 51.8333·가중 평균 $0.72417/과제다. 구성 평가 GDPval-AA v2.1은 1593.85 Elo·$0.89351/과제, AA-Briefcase v1.1은 1557 Elo·$2.31260/과제로 이전 1575·1564와 다르다. GDP.pdf 31.0%·$0.41987/과제는 기존과 같다. Elo·표시값 차이를 재측정이나 모델 개선으로 단정하지 않는다. 낮은 effort의 현재 수치를 모두 확보하지 못해 기존 문서 산출물 frontier를 현재 Elo로 다시 계산하지 않았다.
- [Terminal-Bench 4.0 공식 표](https://www.tbench.ai/)에 GPT-6.1 Sol Codex `max`가 58.2% ±3.1로 게시됐다. Astra Codex `max` 58.2% ±2.8와 동급이고 GPT-6 Sol `max` 49.4% ±3.2보다 높다. 표의 약 $0.6K·$3.3K는 평가 전체 비용이므로 과제당 비용으로 읽지 않는다. AA·Vals와 합치지 않는다.
- [Vals Index](https://www.vals.ai/benchmarks/vals_index)는 10월 19일 **v2.2**로 바뀌었다. GPT-6.1 Sol `max`는 63.94% ±1.07·$3.614/테스트, Astra는 65.02%·$21.28다. [Finance Agent v2.1](https://www.vals.ai/benchmarks/fabv2-1)은 judge jury·질문·루브릭을 고쳐 61.82% ±2.11·$1.63이다. [Tax Agent](https://www.vals.ai/benchmarks/tax_agent_bench)의 현재 Accuracy는 모든 rubric 통과와 인용 품질을 결합한 점수로 21.75% ±2.98·$1.32다. 기존 6절의 Finance v2·Tax 부분 점수와 같은 곡선으로 연결하지 않는다. 법률·세무·재무가 모두 Astra보다 0~1.5%p 낮다는 옛 요약은 현재 버전에 적용하지 않는다.
- [Vals Terminal-Bench-Science](https://www.vals.ai/benchmarks/terminal-bench-science)(10월 14일 갱신)는 mini-swe-agent·과제당 1회·8시간 조건에서 GPT-6.1 Sol `max` 52.86% ±6.01·$3.44, Astra 62.86%·$20.80다. 출시 OpenAI 차트·AA·tbench.ai 4.0과 별도 비교 단위다.
- [Agent Arena](https://arena.ai/leaderboard/agent)(10월 20일, 전체 2,731,078세션)의 GPT-6.1 Sol `max`는 Net Improvement 13.55% ±1.71·15,208세션·P50 $0.77이고 Astra `max`는 14.70% ±2.16·$4.16이다. CI가 겹치며 비용 비율은 18.5%다. 현재 Bash Reliability 3.41%와 과거 Bash Recovery 3.47%는 정의·모집단의 연속성이 확인되지 않아 증감으로 읽지 않는다. Net Improvement도 성공률이 아니다.
- [Epoch 모델 페이지](https://epoch.ai/models/gpt-6-1-sol)가 게시됐다. ECI 168(253개 중 3위), Astra 169·Opus 5.5 169다. FrontierMath Tier 4 100%는 기존 확인과 같다. ECI는 AA 지수와 다른 척도이고 effort·작업당 비용을 확보하지 못해 frontier를 계산하지 않았다.

### 코드 리뷰: MacroscopeBench (2026-10-21 확보)

[현재 표](https://macroscope.com/benchmark)와 [방법론](https://macroscope.com/blog/macroscopebench)을 대조했다. 실제 버그를 도입한 commit diff를 같은 prompt·tool schema·harness·judge로 리뷰하며 3회 평균을 낸다. Score는 recall과 precision의 조화평균이다. 비용은 캐시를 포함한 평균 API 리뷰 비용이고 judge·인프라 비용은 제외한다. 시간은 리뷰당 중앙값이다. 공개 CI·harness 버전·fallback 유무는 명시되지 않았다. 데이터·채점은 리뷰 제품 개발자가 운영하는 비공개 평가이며 LLM judge가 판정한다.

| 모델·effort | Score | Recall | Precision | 리뷰당 비용 | 시간 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT-6.1 Sol `low` | 70.6 | 58.1% | 89.9% | $0.16 | 46초 |
| GPT-6.1 Sol `medium` | 73.5 | 61.6% | 91.3% | $0.28 | 1분 6초 |
| GPT-6.1 Sol `high` | 76.7 | 66.2% | 91.3% | $0.56 | 1분 52초 |
| GPT-6.1 Sol `xhigh` | 77.2 | 66.9% | 91.4% | $0.79 | 2분 43초 |
| GPT-6.1 Sol `max` | 78.5 | 69.2% | 90.7% | $1.05 | 3분 59초 |
| GPT-6 Sol `max` | 80.3 | 73.8% | 88.0% | $3.68 | 4분 57초 |
| GPT-6 Astra `max` | 78.0 | 67.8% | 91.7% | $7.87 | 3분 49초 |
| GPT-6 Luna `max` | 72.5 | 61.1% | 89.1% | $0.13 | 4분 1초 |

기존 Daily `medium` 73.5를 하한으로 `frontier.py`를 실행했다. GPT 모델군은 Daily=Hard GPT-6.1 Sol `high`, 최후 승격 GPT-6 Sol `max`이고, GPT-6.1 Sol 단독은 Daily `medium`·Hard `high`다. 모델군 계산에서 Luna 저가 구간 때문에 하한을 넘긴 직후 한계 가성비가 일시 상승하는 점도 영향을 준다. 최종 운영안은 직접 측정된 `high`로 시작하고, 검증된 버그를 놓치면 recall이 3.0%p 높은 `max`를 별도 비교한다. 두 설정의 Score 차이 1.8은 동급 범위다. GPT-6 Sol `max`는 GPT-6.1 Sol `max`보다 1.8점 높은 데 비용이 3.5배라 기본 최후 승격에서는 뺀다(표본 한계). 같은 과제에서 미탐지 비용이 큰 경우에만 recall 73.8%를 별도 비교한다. Astra `max`는 Score·비용상 지배당한다.

기존 3~6절의 출시·D+6 수치는 당시 snapshot으로 보존했다. 이번에 새로 재계산한 단위는 MacroscopeBench뿐이며, FrontierCode는 점수·비용 동일을 확인해 재계산하지 않았다. AA 전 effort 원자료를 현재 값으로 전부 재확보한 것은 아니다. ARC Prize 전 effort의 현재 공개 표는 재대조했고 기존 값과 같다.

### 2026-11-10 재확인: 버전·effort·운영 판단

[AA 모델 원문](https://artificialanalysis.ai/models/gpt-6-1-sol)의 현재 Index는 **v5.0.1**이다. 9개 구성은 AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 Hard Subset, Terminal-Bench-Science 0.1이다. v4.3.2와의 지수·비용 차이를 모델 개선·열화로 읽지 않는다. 아래는 공개 내장 데이터의 Sol 5개 effort이며 비용은 USD/과제다. Index만 가중 평균 비용이고 나머지는 해당 평가의 개별 비용이다.

| 현재 비교 단위 | low | medium | high | xhigh | max |
| --- | --- | --- | --- | --- | --- |
| AA Index v5.0.1 | 34.80 / $0.1615 | 46.35 / $0.3594 | 50.33 / $0.5910 | 52.46 / $0.7640 | 54.61 / $1.2721 |
| AA-Briefcase v1.1 Elo | 1114.11 / $0.1771 | 1360.05 / $0.4644 | 1468.52 / $0.8369 | 1503.18 / $1.0386 | 1554.66 / $2.3126 |
| AutomationBench-AA | 52.57% / $0.1594 | 62.57% / $0.1963 | 64.50% / $0.2258 | 66.57% / $0.2506 | 64.87% / $0.2968 |
| Terminal-Bench 4.0 (AA) | 30.81% / $0.3829 | 47.98% / $0.6138 | 51.52% / $0.8282 | 54.04% / $1.0259 | 56.06% / $1.8228 |
| FrontierCode 2.0 (AA 표준) | 20.16% / $0.2011 | 33.39% / $0.4107 | 36.74% / $0.6299 | 38.52% / $0.7028 | 40.63% / $1.1304 |
| AA-Omniscience v1.1 Net Score | 38.00 / $0.0015 | 40.17 / $0.0022 | 41.00 / $0.0049 | 42.37 / $0.0092 | 42.03 / $0.0183 |
| GDP.pdf All-pass | 27.00% / $0.3341 | 30.00% / $0.3375 | 32.00% / $0.3494 | 31.80% / $0.3681 | 31.00% / $0.4199 |
| HLE-Diamond | 38.20% / $0.0086 | 46.00% / $0.0185 | 51.90% / $0.0433 | 55.80% / $0.0663 | 58.80% / $0.1092 |
| CritPt v2 Hard Subset | 62.50% / $0.0433 | 67.00% / $0.0714 | 68.50% / $0.1345 | 69.50% / $0.1671 | 69.50% / $0.2300 |
| Terminal-Bench-Science 0.1 (AA) | 10.95% / $0.2424 | 37.14% / $0.8717 | 46.19% / $1.6057 | 50.48% / $2.2970 | 58.10% / $3.3389 |

Briefcase 95% CI는 `low` 1105.01–1124.33, `medium` 1350.07–1369.04, `high` 1458.41–1478.81, `xhigh` 1493.07–1513.19, `max` 1545.76–1562.92다. 다른 단위의 CI·반복 수·세부 harness·OpenAI fallback 처리 명시는 이번 모델 페이지에서 재확인하지 못했다. CI가 없는 점수는 스킬의 동급 기준을 적용했다. Sol·Astra 각 5개 effort, Terra·Luna 각 6개 effort의 22개 설정으로 family 10단위와 Sol 단독 10단위를 계산했다. 현재 Daily의 같은 버전 점수를 품질 하한으로 썼다.

| 비교 단위 | 모델군 Daily / Hard / 최후 참고값 | Sol 단독 Daily / Hard / 최후 참고값 | 최종 운영 판단 |
| --- | --- | --- | --- |
| AA Index v5.0.1 | Sol `medium` / Sol `max` / Astra max | medium / xhigh / max | 범용 medium·실무 Hard high 유지. 종합지수만으로 코딩·지연 제약을 덮지 않음 |
| AA-Briefcase v1.1 | Sol `high` / Sol `xhigh` / Sol `max` | high / xhigh / max | 문서 운영 유지 |
| AutomationBench-AA | Sol `medium` / Sol `xhigh` / — | medium / xhigh / — | 유지 |
| Terminal-Bench 4.0 (AA) | Sol `xhigh` / Astra xhigh / — | xhigh / xhigh / max | 터미널 xhigh 유지; 공식 4.1과 별개 |
| FrontierCode 2.0 (AA 표준) | Terra `medium` / Terra high / Sol `max` | medium / high / max | 벤치마크 충돌: Cognition Codex와 달라 범용 Sol `medium` 유지, Terra는 검증 가능한 비용 실험 후보 |
| AA-Omniscience v1.1 | Sol `xhigh` / Astra high / — | xhigh / xhigh / — | high와 1.37점 동급·xhigh 비용 1.86배. 일반 질의 high 유지, 사실 누락 확인 시 xhigh 비교 |
| GDP.pdf | Sol `high` / Sol `high` / — | high / high / — | 유지 |
| HLE-Diamond | Sol `medium` / Astra xhigh / Astra max | medium / xhigh / max | 복합 추론 medium 유지, 설계 Hard는 인접 코딩·시간 제약에 따라 high |
| CritPt v2 Hard | Sol `medium` / Astra medium / — | medium / xhigh / — | 물리 전문 평가를 범용 설계에 직접 이식하지 않음 |
| TBScience 0.1 (AA) | Terra max / Terra max / Astra max | max / max / — | 과학은 Sol `xhigh` 뒤 Terra max 비교 경로 유지; 벤더 차트와 비용 혼합 금지 |

AA-Omniscience v1.1의 정확도/환각률은 `low` 58.63%/49.88%, `medium` 59.60%/48.10%, `high` 60.40%/48.99%, `xhigh` 61.07%/48.03%, `max` 61.83%/51.88%다. 환각률은 [AA 방법론](https://artificialanalysis.ai/evaluations/omniscience)의 `오답 / (오답 + 부분 답변 + 미시도)`로, 정답이 아닌 응답 전체를 분모로 삼으며 정확도와 분모가 다르다. 낮은 환각률만 보고 Terra로 교체하지 않는다. 현재 Sol `max` TTFAT는 135.69초, `high` 27.57초다. 이는 이번 API 측정 snapshot이며 과거 291초와 다른 시간의 측정을 제공 모드 변화로 단정하지 않는다.

[CAI v2.0](https://artificialanalysis.ai/agents/coding-agents)은 DeepSWE 대신 FrontierCode v1.1 Main·SWE-Atlas-QnA-AA·Terminal-Bench 4.0을 같은 비중으로 합친다. 공개 내장 default rows에서 Sol Codex 0.154.0 `max` 54.13·평균 $1.5046/과제·23.69분·P50 $0.9548, Astra `max` 54.66·$7.0362·24.78분을 확인했다. Sol의 구성 점수는 49.41%·59.95%·53.03%다. 과제당 3회 평균이고 Sol fallback은 0, SWE-Atlas에서는 372개 시도 중 15개 hard-stop 거절이 기록됐다. 확보한 두 모델의 `max`만 계산하면 모델군 참고값은 Astra `max`, Sol 단독은 Sol `max`지만 급락을 판정할 구간이 부족하다. Sol과 Astra의 지수 차이 0.54점도 동급이다. 이를 장기 자율 코딩의 기본값 변경에 쓰지 않는다. 낮은 effort의 최신 정밀 곡선은 미확보여서 v1.5 곡선으로 보충하지 않는다.

### 2026-11-10 재확인: Cognition 코딩·리뷰·장기 세션

[Cognition FrontierCode 2.0](https://cognition.com/frontiercode)은 10월 27일 공개한 132개 과제 단위다. 실제 Chrome의 `All reasoning levels` 표를 읽었다. Score는 rubric 가중 점수, Pass rate는 별도 열이다. 같은 이름의 AA 표준 결과와 점수·비용이 달라 합치지 않는다. 비용은 원표의 **Cost/rollout**이며 해결 건당 비용이 아니다. Codex 세부 버전·fallback·CI·반복 수는 이번 표에서 확인하지 못했다.

| Codex 설정 | low | medium | high | xhigh | max |
| --- | --- | --- | --- | --- | --- |
| Sol 6.1 Score / Cost per rollout | 25.6% / $0.34 | 29.6% / $0.49 | 34.8% / $0.65 | 32.3% / $0.69 | 39.0% / $1.03 |
| Astra Score / Cost per rollout | 31.1% / $2.44 | 36.8% / $3.49 | 38.3% / $4.28 | 41.4% / $4.54 | 42.8% / $6.68 |
| Luna Score / Cost per rollout | 4.0% / $0.02 | 16.0% / $0.09 | 16.5% / $0.12 | 18.4% / $0.13 | 21.9% / $0.17 |

모델군 Daily는 Sol `high`, Hard는 Astra `xhigh`이고 Sol 단독 Daily=Hard는 `high`, 최후는 `max`다. Sol `xhigh`는 `high`에 지배당한다. Terra 결과는 이 공식 표에 없다. AA 표준의 Terra `medium` 참고값과 충돌하므로 범용 시작 Sol `medium`은 유지하고, 요구사항 누락·테스트 실패가 검증되면 `high`를 쓴다. `max`가 항상 무의미하다는 과거 1.1의 해석은 2.0에 적용하지 않는다.

[MacroscopeBench](https://macroscope.com/benchmark)의 Sol 5개 effort는 10월 21일 표와 같다. 새 Terra 비교는 다음과 같다.

| 모델·effort | F1 Score | Recall | Precision | 평균 리뷰당 API 비용 | median 시간 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Terra low | 76.1 | 67.6% | 87.0% | $0.18 | 41초 |
| Terra `medium` | 81.2 | 73.6% | 90.6% | $0.35 | 1분23초 |
| Terra high | 82.3 | 75.0% | 91.2% | $0.57 | 2분35초 |
| Sol `high` | 76.7 | 66.2% | 91.3% | $0.56 | 1분52초 |
| Sol `max` | 78.5 | 69.2% | 90.7% | $1.05 | 3분59초 |

[방법론](https://macroscope.com/blog/macroscopebench)은 같은 prompt·tool schema·harness·judge로 3회 독립 실행한 평균 F1이라고 설명한다. API 비용은 intra-task cache를 반영하고 judge·infra 비용을 제외한다. 비공개 과제·LLM judge·CI 공백은 남는다. Sol `high`를 품질 하한으로 둔 모델군 참고값은 **Terra `medium` Daily=Hard**, Sol 단독은 **high Daily=Hard**다. Terra `medium`은 Sol `max`보다 F1+2.7·비용 66.7% 낮다. Terra `high`의 +1.1점은 동급이라 자동 승격하지 않는다. 이 F1/비용 참고값은 아래 Bug Hunt·Signal / Noise를 반영한 최종 범용 권장과 다르다.

[Agent Arena](https://arena.ai/leaderboard/agent)의 11월 8일 Overall은 Sol `max` 12.53% ±1.12·P50 $1.03(30,514세션), Terra `max` 12.10% ±1.36·$0.82(23,276), Astra `max` 14.24% ±2.03·$6.09(15,520)다. Net Improvement는 통제된 완전 해결률이 아니며 세션 구성이 다르다. 모델군 계산 참고값은 Sol `max`, 단독 1점은 effort 승격 판단 불가다. CI가 겹치고 낮은 effort 측정이 없어 장기 세션 Daily `medium`은 유지한다. Defuddle 403 뒤 실제 Chrome은 Cloudflare 보안 챌린지에서 정지했고, 수치는 web 원문 표로 확인했다.

### 2026-11-10 재확인: 글쓰기 ToneBench

[ToneBench Sol effort 원문](https://benchmark.towardsai.com/thinking/codex-gpt-6-1-sol.html)과 [방법론](https://benchmark.towardsai.com/methodology.html)은 10월에 모든 초안·judge·rubric을 전면 재실행했다고 명시한다. 10월 11일부터는 도구 없이 같은 prompt·brief·research packet으로 YouTube script 10종을 각 5개 작성한다. 현재 4개 judge가 초안을 blind 채점하며, Sol 6.1도 judge이므로 자기 모델 계열 선호 가능성이 있다. 기존 X 게시물의 3개 AI judge·Elo와 직접 비교하지 않는다. Terra 담당이 이번에 확보한 이 원문과 모델군 데이터를 재사용하고 Sol 단독 frontier를 추가 계산했다.

| 설정 | Writing Elo (95% 구간 반폭) | script당 API 정가 환산 비용 | script당 평균 시간 |
| --- | ---: | ---: | ---: |
| Sol 6.1 low | 2032 ±34 | $0.052 | 1.5분 |
| Sol 6.1 medium | 1976 ±36 | $0.054 | 1.6분 |
| Sol 6.1 high | 1990 ±35 | $0.094 | 3.3분 |
| Sol 6.1 xhigh | 2154 ±44 | $0.199 | 7.8분 |
| Sol 6.1 max | 2162 ±39 | $0.239 | 10.2분 |
| GPT-6 Sol medium (effort 미지정 provider default) | 2169 ±45 | $0.056 | 0.8분 |
| GPT-6 Sol max | 2325 ±39 | $0.126 | 2.5분 |

비용은 judge 비용이 아닌 script 생성의 API 정가 환산값이며 시간은 재시도를 포함한 accepted script 평균이다. [이전 GPT-6 Sol 원문](https://benchmark.towardsai.com/thinking/codex-gpt-6-sol.html)은 `medium` 행이 effort flag를 생략한 실행임을 명시한다. 명시적 `medium` 재실행과 같다고 확정하지 않는다.

현세대만 계산하면 모델군 Daily Sol 6.1 `low`·Hard `xhigh`, Sol 6.1 단독은 **Daily=Hard `xhigh`**다. Sol 단독 대량 초안은 원작성자의 운영 권장과 시간·비용 제약을 따라 `low`를 유지한다. `xhigh`는 +122 Elo로 CI가 겹치지 않지만 비용 약 3.83배·시간 5.2배이고, 원작성자는 이득 대부분을 목표 길이 준수로 설명한다. 길이 준수가 중요하거나 검토에서 반려되면 `xhigh`를 쓴다. `max`는 `xhigh`와 CI가 겹치며 더 비싸다.

기존 글쓰기 후보인 GPT-6 Sol을 별도 포함한 계산은 **Daily=Hard GPT-6 Sol `medium`, 최후 `max`**다. `medium`은 Sol 6.1 `low`보다 +137 Elo·+$0.004이고 두 CI가 겹치지 않는다. 따라서 모델군 글쓰기 시작을 GPT-6 Sol `medium`으로 바꾸고, 품질 검토에서 반려될 때 `max`를 비교한다. 이는 특정 채널의 script 평가이며 일반 문체·한국어 글쓰기 전체로 일반화하지 않는다.

### 2026-11-10 재확인: 운영·확인 공백

- [공식 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-sol)의 API 단가 $2/$0.10/$2.50/$10, 272K 초과 할증·Fast 2배·Ultrafast 6배는 유지됐다. 새 설명은 Codex·Work 기본 context **500K**, 구독 사용분은 장문 할증 없음이다. API 컨텍스트 1.05M과 별개이며 로컬 CLI catalog의 기본 272K·최대 872K와도 client·원자료를 구분한다.
- 로컬 Codex checkout (`95765542c92c922fae4a9b2ce8a97d101702d24d`)에는 Sol 6.1이 없어 현재 기본값을 판단하지 않았다. [공식 main catalog](https://raw.githubusercontent.com/openai/codex/main/codex-rs/models-manager/models.json)는 Sol 기본 `low`를 재확인했다. 최신 API 기본 `medium`과 다르므로 effort를 명시한다.
- [Speed 문서](https://learn.chatgpt.com/docs/agent-configuration/speed)의 Pro $500·적격 Enterprise/Edu Ultrafast, 포함량 8배·credit 6배, Fast 포함량 2.5배·credit 2배를 재확인했다. [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)는 Sol 6.1 `all_turns` 지원·같은 family 조건을 명시하지만 GPT-6 Sol과의 재사용 호환성은 여전히 명시하지 않는다. 응답의 실효 `reasoning.context`를 확인한다.
- 공식 Terminal-Bench 4.1은 실제 Chrome에서 Sol `max` 60.9% ±3.0·평가 전체 $0.6k, Astra `max` 60.3% ±2.8·$3.3k였다. 현재 표만으로 과제당 비용·정확한 반복 조건을 확정하지 않아 비용 frontier에 넣지 않았다. Vals Index 63.94%는 기존 v2.2 결과를 유지하고 Epoch ECI는 169로 표시된다. 지수별 effort·비용 공백은 남는다.
- Zapier는 실제 Chrome에서 134개 행 전체를 펼쳐 Sol 6.1 미등재를 확인했다. Senior SWE-Bench는 `/agents` 전체 23개 agent에서 찾지 못했다. SlopCodeBench는 표시 16/24와 모델 선택 목록까지 확인했으나 전체 24실행은 미추출이다. DeepSWE·CursorBench·OpenBench의 미등재는 각각 현재 읽은 공개 목록 범위에 한정한다.
- Towards AI 원문은 Defuddle로 기존 Elo·비용·10개 script 과제 × 5개 script·3개 AI judge 조건을 재확인했다. 실제 Chrome X는 HTTP 403, Reddit 검색은 network security 차단, Lobsters는 Anubis Access Denied였다. 새 실사용 후기를 검증한 것으로 쓰지 않는다. Hemingway 본 leaderboard에는 Sol 6.1이보이지않았고같은 페이지의 sudo L7 33.9%는 코딩 평가여서 글쓰기 결론에 넣지 않았다.

### 2026-11-10 코드 리뷰 재검토: Bug Hunt Bench

[공개 board](https://bughunt.productcompass.pm/)와 [JSON](https://bughunt.productcompass.pm/data/benchmark.json)의 10월 27일 갱신 자료에서 superseded 행을 제외했다. 105개 실제 버그를 두 production 저장소에 심고 동일 prompt로 저장소마다 한 번 탐색·수정한다. 보고서의 주장 대신 diff에서 확인한 **심은 버그 수정 수**만 채점한다. extras·partial·claimed_only는 점수에 더하지 않는다. Macroscope의 diff 결함 탐지 F1·precision과 별도 평가다.

Sol 모든 행은 Codex CLI 0.159.0·ChatGPT 구독·code mode off, Grok 4.7 blind judge이며 모델 ID `gpt-6.1-sol`과 effort를 session 기록으로 확인했다. API 정가 기반 비용은 **두 저장소·105개 버그 전체 1회 실행**의 평균이며 Macroscope 리뷰 1건 비용·구독 실청구액이 아니다. Sol 요청은 272K 초과 요금을 사용하지 않았다.

| 모델·effort | 평균 수정 수 /105 | 반복 수 | 전체 실행 API 환산 비용 | 전체 실행 평균 시간 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 22.5 | 2 | $1.34 | 25.4분 |
| `medium` | 29.0 | 2 | $1.76 | 29.8분 |
| `high` | 36.5 | 2 | $3.26 | 70.3분 |
| `xhigh` | 42.7 | 3 | $4.35 | 98.7분 |
| `max` | 44.3 | 3 | $5.88 | 139.3분 |

low/medium/high의 2회와 xhigh/max의 3회는 같은 곡선에 합치지 않았다. 2회 단독은 현재 high를 품질 하한으로 두면 Daily=Hard high, 3회 두 점 단독은 급락 판정 구간이 없어 Daily=Hard max다. 모델군 3회 부분집합과 Terra 단독은 별도로 계산했으며 전체 출력·지배 관계는 [[AI/gpt/gpt-model-selection|선택 가이드]] 3.8절에 남겼다. 고정 105개 버그이므로 스크립트 점수는 fixed/105×100, 단위는 pct다.

최종은 **high 시작·전체 버그 탐색과 수정 실패 시 xhigh 비교·검증된 미탐지만 max 재검토**다. high의 38·35와 xhigh의 41·43·44는 반복 수가 달라 인과적인 effort 이득을 확정하지 않는다. xhigh 42.7과 max 44.3은 평균 1.6개 차이이며 max 관측값 44·42·47과 범위가 겹친다. 소수 표본의 관측 폭은 CI가 아니다. 따라서 3회 단독의 max 참고값을 전역 시작점으로 채택하지 않는다.

Macroscope의 Signal / Noise는 high 6.93·xhigh 6.74·max 6.42, Terra medium 3.69다. Medium 이상 유효 결함을 invalid+Low 지적으로 나눈 비율이므로 단순 오탐률이 아니다. Terra medium은 Macroscope F1/비용에서 우세하지만 Bug Hunt는 7.3/105, max는 40.7/105이며 낮은 effort가 오류 없이 조기 종료했다. 이 작업 범위 충돌·행동·검토 부담을 함께 고려해 범용 모델군 시작을 Sol high로 되돌린다. 양 모델에서 잘못된 수정 수가 0이어도 오탐 보고가 없다는 뜻은 아니다. 구독 실행·소수 저장소·LLM judge·동시 실행 contention의 한계는 남는다.

## 최종 평가

**Sol `medium`·`high`를 범용 경로로 유지하고, 코드 리뷰는 high 기본·전수 탐색과 수정은 xhigh 비교·검증된 미탐지는 max로 둔다.**

새 AA v5.0.1·Cognition FrontierCode 2.0은 높은 effort의 이득을 일부 보여준다. 따라서 과거 1.1의 `medium` 최고점이나 v4.3.2의 `high`~`max` 동급을 현재 모든 코딩에 적용하지 않는다. Sol 단독 리뷰는 `high`, 문서 최종본·퍼즐형 추론·검증된 어려운 코딩에는 `max`를 선택적으로 비교한다. 글쓰기는 ToneBench에서 이전 GPT-6 Sol `medium`을 모델군 시작으로 바꾸고, 보안 거절은 기존 주의 영역으로 남긴다. 현재 CAI의 낮은 effort·일부 동적 표·구독 client별 context는 확인 공백을 유지한다.

관련 문서: [[AI/gpt/gpt-model-selection|ChatGPT 모델·effort 선택 가이드]], [[AI/gpt/gpt-6-sol-luna|GPT-6 Sol·Luna]], [[AI/gpt/gpt-6-astra|GPT-6 Astra]]
