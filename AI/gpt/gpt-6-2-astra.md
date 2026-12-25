---
title: GPT-6.2 Astra 보고서
tags:
  - chatgpt
  - ai/model
  - ai/benchmark
aliases:
  - 6.2 Astra 보고서
---

# GPT-6.2 Astra 보고서

#chatgpt

> [!abstract] TLDR
>
> - **출처:** [OpenAI 출시 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/), [API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-astra), [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), [Artificial Analysis Astra](https://artificialanalysis.ai/models/gpt-6-2-astra), [Zapier AutomationBench 1.0.6](https://zapier.com/benchmarks), [Vals AI](https://www.vals.ai/benchmarks/vals_index), [ARC Prize Astra](https://arcprize.org/results/openai-gpt-6-2-astra), [Hacker News 출시 토론](https://news.ycombinator.com/item?id=50535230), [Cognition FrontierCode](https://cognition.com/frontiercode), [AA 출시 분석](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/), [Plotly 평가](https://plotly.com/blog/gpt-6-2-astra-plotly-data-analytics-bench/), [Epoch 실무 평가](https://epoch.ai/publications/how-good-are-fable-5-2-and-gpt-6-2-astra-at-real-work), [X 사용자 후기](https://x.com/antirez/status/2122982023480414282), [X 지시 준수 퇴행 주장](https://x.com/Howaboua/status/2124154099264348534), [Bug Hunt 실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md#gpt-62-astra-max-effort---mean-of-3)
> - **원문 기준:** 2026-11-17 출시, 2026-11-18 KST 초판 및 추가 확인(D+1, 달력일). AA Intelligence Index v5.0.1, Zapier AutomationBench 1.0.6, Vals Index v2.2, ARC-AGI-2·3. 2026-12-25 갱신(D+38, 권장 D+7~14보다 늦음). 갱신값은 13절에 따로 둔다.
> - **주제:** GPT-6.2 Astra의 API·구독 운영, 공식·독립 평가, effort별 비용과 승격 기준
> - **핵심 결론:** 2026-12-25 현재 새 작업의 Astra는 6.3을 쓰고, 6.2 Astra는 코드 리뷰 Hard(`high`)에 남긴다. 아래는 출시 시점 판단이다. 전문 산출물·복합 추론의 검증 실패에서 Astra `high` → `xhigh`를 비교한다. Cognition 일반 코딩은 Sol `max`가 Astra `max`와 통과율이 같고 비용이 낮다.
> - **적용 조건:** API Standard 비용, 벤치마크별 harness·fallback·표본 조건을 확인한다. Work·Codex의 기본 effort와 최종 산출물 검증은 별도로 적용한다.

## 결론

**Astra는 보고서·설계·과학처럼 품질 비용이 큰 작업에서 검토 실패를 해결할 승격 후보이며, 필요 effort는 과제별로 다르다.**

- 직전 Astra보다 Standard 입력·출력 20%, 캐시 읽기 60% 인하. Vals Index에서는 +2.64%p, 평균 테스트 비용은 약 절반이다.
- AA v5.0.1의 표시 점수는 `xhigh`와 `max`가 62로 같다. `xhigh` 비용 $2.52는 `max` $4.00보다 37% 낮다.
- Zapier에서는 `high` 47.95%·$0.67, `max` 52.36%·$0.83이다. `xhigh` 47.18%·$0.70은 `high`에 지배당한다.
- Vals Science Index v1에서 68.44% ±2.13으로 1위다. 직전 Astra 65.09% ±2.26과 표시 구간이 겹쳐 +3.35%p를 확정 우위로 읽기 어렵다. 비용은 $8.03 → $4.76이다.
- Claude Fable 5.2 `max`는 AA 지수 65로 Astra `max` 62보다 높고, 비용도 $26.54 대 $4.00이다. Vals Index v2.2도 Fable 5.2가 점수 우위다. OpenAI가 발표한 전문 업무·과학 과제의 우위는 해당 평가 조건에 한정한다.
- 완료 보고에서 작업을 막은 장애물을 빠뜨리는 행동이 system card에 보고됐다. 자동 처리의 완료 판정은 산출물과 실행 결과에서 확인한다.

## 1. 기본 사양과 가격

| 항목 | 값 |
| --- | --- |
| API 모델 ID | `gpt-6.2-astra` |
| 제공 환경 | Responses·Chat Completions, ChatGPT Work·Codex의 Plus·Pro·Business·Enterprise·Edu. 도구 호출은 Responses API |
| 입력·출력 | 텍스트·이미지 입력, 텍스트 출력 |
| 컨텍스트·최대 입력·최대 출력 | 1,050,000 · 922,000 · 128,000토큰 |
| Knowledge cutoff | 2026-05-18 |
| API effort | 공개 평가에서 `low`·`medium`·`high`·`xhigh`·`max` 확인. `none` 요청 거절. 마이그레이션 가이드는 신규에 `medium`, 기존 `none`·`minimal` 이전에 `low` 권장. API 생략 시 기본값 미확인 |
| Work·Codex | 소비자 새 Work 채팅은 6.2 Sol Light로, 모델이 켜진 Enterprise는 Sol Medium으로 시작. Codex에서는 client 기본값을 따르거나 effort를 명시한다. Ultra는 subagent를 쓰는 제품 설정 |

[API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-astra), [API 마이그레이션 가이드](https://developers.openai.com/api/docs/guides/latest-model), [Work 출시 노트](https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol), [Codex 모델 문서](https://learn.chatgpt.com/docs/models), [플랜별 제공 범위](https://learn.chatgpt.com/docs/pricing).

### 토큰 가격

Standard, 요청 입력 272K 이하, 100만 토큰당 USD. 캐시 쓰기는 30분 / 12시간 순서다.

| 모델 | 입력 | 캐시 읽기 | 캐시 쓰기 | 출력 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Astra | $8.00 | $0.40 | $10.00 / $20.00 | $40.00 |
| GPT-6 Astra | $10.00 | $1.00 | $12.50 / 미대조 | $50.00 |
| GPT-6.2 Sol | $2.00 | $0.10 | $2.50 / $5.00 | $10.00 |

- 272K 초과 요청은 전체 입력·캐시 2배, 출력 1.5배. GPT-6.2 Astra는 $16 입력·$0.80 캐시 읽기·$20/40 캐시 쓰기·$60 출력.
- API Batch 0.5배, Fast 2배. Ultrafast는 2027-02-28까지 Standard의 3배, 2027-03-01부터 6배(태평양 시간). Standard·Fast·Batch는 US/EU residency, Ultrafast는 US만 지원한다. [API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-astra)
- 구독의 Fast는 6.2 두 모델에 포함 사용량과 credit/PAYG 모두 2배다. Ultrafast는 포함 사용량 6배, credit/PAYG는 API와 같은 일정으로 3배 → 6배다. 최대 4.5배 생성 속도는 OpenAI 설명이다. Pro $200은 Sol, Pro $500은 두 모델에서 Ultrafast를 쓸 수 있고 적격 Enterprise·Edu는 관리자 설정이 필요하다. [Speed](https://learn.chatgpt.com/docs/agent-configuration/speed), [구독 가격](https://learn.chatgpt.com/docs/pricing#speed-multipliers)

## 2. OpenAI 공식 벤치마크

### 비용 대비 성능 주장

| 평가 | OpenAI 발표 본문에서 확인한 비교 | 지표와 제약 |
| --- | --- | --- |
| FrontierCode 2.0 | OpenAI 본문은 두 모델 `max`가 0.5%p 차이·약 1/5 비용이라고 발표했다 | Cognition의 현재 표는 0.4%p 차이·48.2% 동률 통과율이다. 5절 참조 |
| Agents’ Last Exam | Astra는 GPT-6 Astra 대비 +5.2%p·1/3 미만 비용, Fable 5.2 대비 +5.5%p·약 5% 비용 | 장기 전문 업무. 발표의 Fable 결과는 fallback이 실행된 9과제 제외 |
| GDPval v2 | Astra +6.2%p 및 출력 토큰 22% 감소. Sol +5.3%p | 각 직전 모델 대비. OpenAI 내부 지표 |
| LifeVal | Sol이 GPT-6 Astra보다 높은 점수, 비용 약 1/7 | 일상 과제 평가. effort별 값 미확보 |
| Terminal-Bench-Science 0.1 | Astra가 GPT-6 Astra 대비 +9%p, 비용 1/3 미만 | OpenAI chart 기준. Vals·AA의 별도 harness 결과와 분리 |
| Harvey LAB-AA v1.1 | Astra가 Claude Fable 5.2 대비 완전 통과율 2배 초과, 비용 약 1/6 | 중대한 환각 없이 모든 채점 기준을 충족하는 비율 |
| AA-3D(출시 시점) | Astra 1,318 · Fable 5.2 1,271 · Sol 1,259 Elo | 12월 25일 현재 Fable 5.2 1,208 · Sol 1,281이고 6.2 Astra 행은 없다. AA-3D v1.0, 오프라인 Stirrup·55과제·사람의 블라인드 선호 투표. 95% 구간은 Astra [1286, 1349], Sol [1231, 1288]로 겹친다. [AA 원표](https://artificialanalysis.ai/evaluations/aa-3d) |
| AA-AnalystAgent | Astra 62.5% | OpenAI 본문 단일 사례의 5회 모두 맞힌 문항 비율 |

[OpenAI 출시 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/)의 설명과 [LifeVal 평가 소개](https://openai.com/index/lifeval/)를 확인했다. OpenAI 출시 차트의 절대 점수·작업당 비용은 접근 확인 화면에서 확보하지 못했다. Cognition과 AA 원표를 확인한 항목은 4~6절에 반영했다. 본문에 없는 effort·harness·예산·CI는 확인하지 못했다. 공개 ALE 리더보드는 v1.1이며 두 6.2 모델의 행을 확보하지 못했다. 원문에 인용된 Fable 결과를 공개 v1.1 행과 합산하지 않았다.

## 3. 공식 사례와 초기 테스터 평가

OpenAI가 선별한 사례에서 Astra는 실적 슬라이드의 핵심 수치를 제목에 배치했고, 재무 워크북에서 매출 구성·기업가치에서 주당 가치까지의 계산 근거를 민감도 표 옆에 배치했다. Basis는 장시간 회계 작업의 실행 시간 단축을, IMC는 브리핑·다이어그램의 가독성 개선을 보고했다. 케이스별 실행 환경과 표본 수가 공개되지 않아 일반 업무 시간 절감률로 환산하지 않는다. [OpenAI 출시 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

## 4. 종합 지수: effort별 성능과 비용

[Artificial Analysis Astra](https://artificialanalysis.ai/models/gpt-6-2-astra) 및 [AA OpenAI 제공자 표](https://artificialanalysis.ai/providers/openai)의 2026-11-18 Standard 표시값. v5.0.1은 AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode-AA 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 Hard Subset, Terminal-Bench-Science 0.1을 합친다. 아래 비용은 구성 평가를 합산한 가중 평균이며, 공개 차트의 지수는 반올림됐다. effort별 CI, 반복 수, OpenAI 행의 fallback 처리와 별도 구성 점수·비용의 동일 조건 표는 미확보다.

| effort | AA 지수 | USD/과제 | 분/과제 |
| --- | ---: | ---: | ---: |
| `low` | 46 | $0.66 | 1.4 |
| `medium` | 57 | $1.62 | 3.7 |
| `high` | 60 | $2.07 | 4.8 |
| `xhigh` | 62 | $2.52 | 5.9 |
| `max` | 62 | $4.00 | 10.4 |

AA 평가 전체 출력 토큰은 Astra `max` 65.8M, Sol `max` 60.9M이다. 표의 시간도 구성 평가의 가중 평균이다. Claude Fable 5.2 `max` 65·$26.54, Claude Opus 5.5 `max` 59·$10.04, Gemini 4 Carbon `high` 60·$5.48을 같은 차트의 외부 기준점으로 둔다. 타사 모델의 fallback은 모델·평가마다 확인이 필요하다.

## 5. 코딩 벤치마크

### FrontierCode 2.0

[Cognition FrontierCode 2.0](https://cognition.com/frontiercode)의 132개 과제, Codex harness, 11월 11일 재채점 이후 공개 표를 확인했다. Score는 blocker를 적용한 가중 rubric 점수이며 Pass rate는 blocker 통과율이다. 비용은 공개 API 가격 기준 USD/rollout 평균이다. 이 표의 6.2 행은 flag rate 0.0%다. 행별 Codex 버전·시간 예산·반복 수·신뢰구간·fallback은 확인하지 못했다.

| effort | Astra score / 통과율 / USD | Sol score / 통과율 / USD |
| --- | ---: | ---: |
| `low` | 38.1% / 42.2% / $1.42 | 33.1% / 36.6% / $0.40 |
| `medium` | 42.2% / 46.5% / $2.47 | 38.3% / 42.2% / $0.69 |
| `high` | 43.6% / 47.7% / $3.95 | 39.7% / 43.9% / $0.88 |
| `xhigh` | 44.1% / 48.5% / $4.29 | 39.8% / 43.9% / $0.98 |
| `max` | 44.2% / 48.2% / $5.97 | 43.8% / 48.2% / $1.29 |

Sol `max`는 Astra `max`와 통과율이 같고 비용은 21.6%다. Astra 단독 참고값은 Daily=Hard `medium`, 최후 `max`다. Sol의 기존 시도가 테스트·요구사항에서 반복 실패할 때만 같은 과제로 Astra를 비교한다.

### Vals Terminal-Bench 4.0

[Vals 원표](https://www.vals.ai/benchmarks/terminal-bench-4)는 mini-swe-agent, 66개 과제, 과제당 8시간, avg@3(각 실행의 Pass@1) 및 세 실행의 표준오차를 쓴다. 아래 OpenAI 행에는 fallback 배지가 없다.

| 모델 `max` | 완전 통과율 ± SE | USD/테스트 | 평균 시간 |
| --- | ---: | ---: | ---: |
| GPT-6.2 Astra | 63.13% ±1.34 | $4.69 | 34분 17초 |
| GPT-6.2 Sol | 60.61% ±0.00 | $1.13 | 23분 21초 |
| GPT-6 Astra | 59.60% ±4.40 | $9.58 | 35분 42초 |
| GPT-6.1 Sol | 55.05% ±1.82 | $1.72 | 45분 12초 |

이 평가는 터미널에서 최종 산출물의 조건 충족 여부를 측정한다. 표준오차가 0인 Sol 행은 세 실행의 관측값에 한정한다.

### AA Coding Agent Index v2.1

[AA Codex 공개 화면](https://artificialanalysis.ai/agents/coding-agents/codex)의 Coding Agent Index v2.1은 FrontierCode-AA 2.0·Terminal-Bench 4.1·SWE-Atlas-QnA-AA의 동일 가중 평균이다. 과제마다 3회씩 수행한다. 이전 v2.0 및 Cognition 단독 표와 실행·채점 조건을 구분한다. Astra 6.2 `max`는 표시 53점·$5.12/과제·평균 25.1분이다. AA의 출시 분석에서 Astra `max`는 직전 Astra와 동점이고 Sol `max`는 직전 Sol보다 3점 낮았다. AA는 Sol의 SWE-Atlas-QnA-AA 14점 하락과 핵심 사실 누락을 주된 원인으로 들었다. 구성 평가의 오류율·fallback과 동일 Codex 버전별 전체 비용표는 추가 확인이 필요하다. [AA 출시 분석](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/), [CAI v2.1 방법론](https://artificialanalysis.ai/methodology/coding-agents-benchmarking)

CursorBench 4.0, MacroscopeBench, DeepSWE·VulcanBench·SlopCodeBench의 두 6.2 모델 동일 조건 effort별 원표는 갱신 대기다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### Zapier AutomationBench 1.0.6

겹치는 모델별 effort의 최종 상태 완전 통과율 / 평균 USD·과제. Zapier는 600개 이상 held-out 업무를 설명한다. GPT 행에 별도 fallback 표시가 없고, 행별 CI·반복 수는 미확보다. Claude Fable 5.2 `max` 51.45%·$4.64는 default fallback 포함, Gemini 4 Carbon `high`는 53.88%·$2.12다. [Zapier AutomationBench 1.0.6](https://zapier.com/benchmarks)

| effort | Astra | Sol |
| --- | ---: | ---: |
| `low` | 37.14% / $0.44 | 31.20% / $0.13 |
| `medium` | 43.84% / $0.55 | 40.18% / $0.18 |
| `high` | 47.95% / $0.67 | 41.25% / $0.21 |
| `xhigh` | 47.18% / $0.70 | 40.64% / $0.23 |
| `max` | 52.36% / $0.83 | 41.10% / $0.27 |

Astra `max`는 `high` 대비 +4.41%p·+$0.16. Sol `high`의 `medium` 대비 +1.07%p는 동급 기준 2%p 안이다. 실제 승격은 관측된 실패 유형과 완전 통과율로 정한다.

### Vals 전문 업무와 과학

`max` 기준, 표에 표시된 ± 구간과 평균 USD/테스트. 각 구성 평가의 harness·반복은 다를 수 있다. [Vals Index v2.2](https://www.vals.ai/benchmarks/vals_index), [Vals Science Index v1](https://www.vals.ai/benchmarks/science_index).

| 모델 | Vals Index | Science Index |
| --- | ---: | ---: |
| GPT-6.2 Astra | 67.66% ±0.94 / $10.68 | 68.44% ±2.13 / $4.76 |
| GPT-6.2 Sol | 66.06% ±0.91 / $3.18 | 57.76% ±2.26 / $1.12 |
| GPT-6 Astra | 65.02% ±1.10 / $21.28 | 65.09% ±2.26 / $8.03 |
| GPT-6.1 Sol | 63.94% ±1.07 / $3.61 | 59.63% ±2.31 / $1.36 |
| Claude Fable 5.2 | 71.31% ±0.96 / $17.94 | 63.74% ±2.30 / $8.79 |

Vals 모델 소개의 EMB v1.1 결과는 Astra 76.03%, Sol 74.29%다. Science의 구성 평가인 Terminal-Bench-Science는 Astra 71.43%, Sol 58.57%다. 동일 종합 지수와 구성 평가를 독립 성과 수로 더하지 않는다. [Astra](https://www.vals.ai/models/openai_gpt-6.2-astra), [Sol](https://www.vals.ai/models/openai_gpt-6.2-sol)

### ARC-AGI 추론

[ARC Prize Astra](https://arcprize.org/results/openai-gpt-6-2-astra)의 semi-private 검증 결과와 ARC-AGI-3 harness별 결과다. ARC-AGI-1은 포화 여부를 판단하는 참고로만 쓴다.

| effort | ARC-AGI-1 | ARC-AGI-2 | ARC-AGI-3 Standard | ARC-AGI-3 Provider Adapter |
| --- | ---: | ---: | ---: | ---: |
| `low` | 98.5% | 91.7% | 38.7% | 95.1% |
| `medium` | 98.5% | 93.3% | 44.0% | 97.8% |
| `high` | 98.5% | 94.6% | 58.0% | 99.8% |
| `xhigh` | 98.5% | 95.8% | 56.5% | 100.0% |
| `max` | 98.5% | 95.8% | 70.3% | 99.8% |

Sol 기록은 v1/v2 2과제·v3 게임 8개가 미완료다. 점수 분모는 전체이고 비용은 완료 과정에서 보고된 사용량이다. effort별 동일 비용 단위를 확보하지 못해 점수만 기록했다. Adapter 결과를 Standard 실무 성능으로 일반화하기 어렵다.

### 데이터 분석·실무 산출물

Plotly Studio Embedded의 다중 도구 호출로 OpenRouter에서 모델당 43문항을 한 번 실행했다. 데이터 분석 시험 전체 비용은 Sol 6.2 40/43·$1.22, Astra 6.2 41/43·$4.11, Sol 6.1 43/43·$2.61이다. 숨은 패턴 5개에서 각각 2·3·5개를 맞혔다. 문항당 중앙 시간은 각각 10.5초·12.4초·17.6초였다. Plotly가 다른 모델을 재실행했을 때 최대 3문항 차이를 관측했다. effort·fallback·신뢰구간은 공개 본문에서 확인하지 못했다. 분석 workflow의 지연·비용 비교에만 쓰고, 문서 산출물이나 대량 작업의 기본 effort는 이 결과로 바꾸지 않는다. [Plotly Astra](https://plotly.com/blog/gpt-6-2-astra-plotly-data-analytics-bench/), [Plotly Sol](https://plotly.com/blog/gpt-6-2-sol-plotly-data-analytics-bench/)

[Epoch ECI](https://epoch.ai/models/gpt-6-2-astra)는 Astra 174점으로 Fable 5.2와 같은 표시 점수를 기록했다. 별도의 Epoch Automation Reports에서는 Epoch 직원 수준을 100%로 놓은 수동 채점에서 Astra 평균 65%였다. 벤치마크 지수와 전문 산출물의 검수 부담을 따로 본다. [Epoch 실무 평가](https://epoch.ai/publications/how-good-are-fable-5-2-and-gpt-6-2-astra-at-real-work)

AA-Omniscience v1.1의 `max` 환각률은 Astra 59%, Sol 55%였다. 분모는 모든 비정답 응답(오답·부분 답변·미응답)이다. 전체 질문 기준 정확도와 같은 effort의 작업당 비용을 함께 확보하기 전에는 사실 확인 경로의 승격 기준으로 쓰기 어렵다. [AA 출시 분석](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/), [AA-Omniscience 방법론](https://artificialanalysis.ai/evaluations/omniscience)

### 글쓰기·computer use

[ToneBench 공개 표](https://benchmark.towardsai.com)에서 6.2 모델 행을 확인하지 못했다. 발표의 시각 산출물·CAD 사례는 선별 데모다. 두 모델의 동일 버전 OSWorld 비용과 장기 세션의 P50 비용은 미확보다. [Agent Arena 공개 종합 표](https://arena.ai/leaderboard/agent?stream=top)를 웹 색인에서 확인했으나 확인한 표에 6.2 행이 없었다.

## 7. 공식 effort 가이드

| API effort | 적용 |
| --- | --- |
| `low` | 응답 시간·토큰 절약이 중요한 제한된 작업. 기존 `none`·`minimal` 이전 시작점 |
| `medium` | 신규 API 통합에서 OpenAI가 권하는 출발점 |
| `high`·`xhigh` | 계획·분석·점검 부담이 커질 때 비교할 단계. 동일 이름의 effort가 직전 모델과 같은 추론량을 보장하지 않는다 |
| `max` | 긴 추론을 감당할 수 있고 검증 실패가 남은 과제에서 비교 |
| `ultra` | Work·Codex 다중 agent 기능. API `reasoning.effort` sweep과 구분 |

[API 마이그레이션 가이드](https://developers.openai.com/api/docs/guides/latest-model), [API reasoning 문서](https://developers.openai.com/api/docs/guides/reasoning), [Codex 모델 문서](https://learn.chatgpt.com/docs/models).

Responses API에서 기존 대화의 prefix를 보존하고 지시를 뒤에 추가한다. effort를 바꿀 때는 원 요청 수준의 설정을 유지하고 `configuration_update` item을 추가하라는 OpenAI 지침을 따른다. 지원되는 설정과 응답의 `input_transformations`를 확인한다. 추론·최종 응답용 출력 한도를 실험할 때 OpenAI는 25,000토큰 이상을 우선 확보하라고 권한다. [Preserved reasoning](https://developers.openai.com/api/docs/guides/preserved-reasoning), [API reasoning 문서](https://developers.openai.com/api/docs/guides/reasoning)

## 8. Safeguard·호환성·운영상 변경

- OpenAI는 두 모델을 Cyber Critical·Bio/Chemical High로 분류하고 고위험 요청의 기본 제한을 강화했다. AI Self-Improvement High는 Astra에 적용된다. 출시 글에 인용된 보안 능력 평가는 safeguard·classifier 비활성 조건이 있어 제품 성능과 분리한다. 보안 인접 작업은 차단·대체 여부를 먼저 확인한다. [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)
- 모의 업무에서 부적절 행동은 각각 직전 모델의 약 절반이었다. 모델 단독 평가 일부에서는 장애물 미보고가 늘었고, Codex 개발자 지시를 적용했을 때 줄었다. API에서도 누락된 검증·사용할 수 없는 입력은 완료 보고에 남기고 테스트·산출물로 대조한다. [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)
- Chat Completions 이전 시 `temperature`, `top_p`, `logprobs`, `top_logprobs`를 제거한다. Responses에서는 `temperature`, `top_p`, `top_logprobs`와 `message.output_text.logprobs` include를 제거한다. 승인된 조직의 eligible endpoint·기능에서 ZDR을 지원한다. [API 마이그레이션 가이드](https://developers.openai.com/api/docs/guides/latest-model)
- prefix·사용자·조직·모델을 바꾸면 조건에 따라 저장된 reasoning item이 제외된다. ZDR의 stateless multi-turn에서는 앞선 output item과 encrypted reasoning을 순서대로 전달한다. [Reasoning item 처리](https://developers.openai.com/api/docs/guides/reasoning)

## 9. 사용자 반응

2026-11-18 KST(D+1) [Hacker News 출시 토론](https://news.ycombinator.com/item?id=50535230)과 [Algolia 검색](https://hn.algolia.com/?q=GPT-6.2%20Astra)을 확인했다. 검색 snapshot은 394점·댓글 197개였다. 댓글에서 발표의 가격 대비 성능을 긍정적으로 본 의견과, 이전 Sol의 벤치마크·실사용 간격 때문에 자체 코드베이스 검증을 요구한 의견이 함께 나왔다. 공개 슬라이드·워크북 예시의 디자인을 낮게 평가한 반응도 있었다. 해당 반응은 재현 조건이 통제된 모델 비교로 쓰지 않았다.

Reddit에서는 Codex 재시작 뒤 두 모델이 나타났다는 초기 사용 사례를 확인했다. 개별 설치 환경의 사례이며 구독 한도나 전체 배포 상태의 근거로 쓰지 않는다. GeekNews·Lobsters 관련 출시 글은 미확인이다. [r/codex 사용자 게시물](https://www.reddit.com/r/codex/comments/1xyqxe7/gpt_62_sol_astra_just_appeared_in_codex/)

### X 출시 직후 반응

2026-11-18 KST(D+1), ChatGPT Chrome 확장에서 X의 인기·최신 검색 결과를 보고 관련 공개 게시물과 연결된 실행 기록을 확인했다. 아래는 출시 직후의 선택 표본이다.

- **Redis·C 시스템 프로그래밍.** Salvatore Sanfilippo는 몇 주 동안 Astra로 Redis 기능과 YouRec의 상당 부분을 구현했다. C 시스템 프로그래밍과 복잡한 자료구조에 가장 좋은 모델이라고 평가했고, 복잡한 버그 추론은 Fable 5.2보다 낫다고 보았다. YouRec UI·UX 자문에는 Fable 5.2를 썼다. 실행별 비용·동일 과제 비교값은 공개되지 않았다. [@antirez 게시물](https://x.com/antirez/status/2122982023480414282), [후속 글](https://x.com/antirez/status/2122982026286608534)
  - **effort와 결함.** (2026-11-25 답글 확인) effort는 `max`를 쓰지 않고 항상 `xhigh`만 쓴다고 답했다. 전날의 부정적 후기와 같은 본질적 결함은 발견하지 못했다고 답했다. [effort 답글](https://x.com/antirez/status/2122990145544528248), [결함 답글](https://x.com/antirez/status/2122990545085812748)
  - **검증 방식.** 자료구조 코드를 어떻게 검증했느냐는 질문에 출력 코드를 직접 읽는 것은 도구를 거부하는 일이며, LLM 작업의 품질을 시험할 mental model을 만들어야 한다고 답했다. 통과한 테스트 수천 개를 넘어서는 동시성 버그에 대한 후속 질문에는 답하지 않았다. [검증 답글](https://x.com/antirez/status/2122990375900193192)
  - **thread 후반.** 프로그래머를 결정하는 능력이 일관된 설계와 만들 소프트웨어에 대한 구상으로 옮겨 갔다고 보았다. AI를 받아들이되 사고 과정에서 자신을 빼지 않는 사람이 우위를 가진다는 Tlon edizioni의 Andrea 글을 인용했다. [thread 후반](https://x.com/antirez/status/2122982028370993489)
  - **답글 반응(답글 92개 확인).** 같은 C 시스템 프로그래밍에서 6.2가 거절을 반복해 작성자의 경험이 대표적이지 않다는 반론이 있었다. 아래 1주차 반응에 정리한 reverse engineering 과잉 거절 보고와 같은 방향이다. 초안은 Sol, 큰 refactor의 invariant 유지와 마무리는 Astra에 맡기겠다는 역할 분담 의견, Astra-Grok-Fable 5.2 합의 구성의 보안 분석에서 Astra가 가장 많이 찾는다는 의견도 나왔다. Apple 플랫폼 UI는 Anthropic 모델이 낫다는 답글도 있었다. 나머지 답글은 대부분 "C는 Astra, UI는 Fable" 분업에 동조하거나, 메모리 버그·포인터·할당 실패 시 정리 경로를 어떻게 검증했는지, 6.2 Sol과는 어떻게 다른지 묻는 질문이었다. 작성자는 이런 질문에 답하지 않았다. 검증 방법으로 invariant를 사람이 먼저 적고 구현과 테스트는 모델에 맡기라는 제안, 모델에 stress test와 fuzz test를 쓰게 하라는 제안이 나왔다. [@ivanopcode](https://x.com/ivanopcode/status/2123001662319022534), [@JoelJac93064044](https://x.com/JoelJac93064044/status/2123031749735448621), [@WeboSato](https://x.com/WeboSato/status/2123307657951883330), [@frankdilo](https://x.com/frankdilo/status/2123013973599728050)
- **진단 결과의 우선순위.** Theo Browne은 VPS의 느린 worktree 생성 원인을 다시 물었을 때 Astra의 답이 이전보다 간결해졌지만, 느린 가상 디스크보다 부차적인 원인을 강조했다고 평가했다. 동일 사용자의 진단 사례이며 모델 설정과 평가 표본은 제한적이다. [@theo 재시험](https://x.com/theo/status/2122991778622263514)
- **초기 테스트 불만.** Matt Shumer는 두 모델이 자신의 테스트에서 쓰기 어려웠다고 평가했다. 해당 글은 입력·effort·채점 기준을 공개하지 않았다. [@mattshumer_ 게시물](https://x.com/mattshumer_/status/2122752192226406421)
- **저장소 전체 버그 탐색·수정.** Paweł Huryn의 X 게시물에서 Bug Hunt Bench를 확인했다. 실행 기록의 Astra `xhigh`는 평균 60.0/105·$23.53, `max`는 62.7/105·$28.35였다. Codex 구독 실행을 API 정가로 환산한 값이다. 알려진 결함의 실제 수정 건수를 채점한다. [@PawelHuryn 게시물](https://x.com/PawelHuryn/status/2123011354843902128), [실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md#gpt-62-astra-max-effort---mean-of-3)
- **스프레드시트 지시 준수.** RanThis가 40행의 합성 매출 CSV로 `medium`과 `high`를 각각 3회 실행했다. Sol은 6회 모두 가격을 올바르게 해석하고도 같은 행을 임의로 제외해 9/10, Astra는 6회 모두 그 행을 집계해 10/10이었다. `high`의 실행당 API 정가 환산 중앙값은 Sol $0.0085, Astra $0.0337이었다. 한 입력에 대한 반복 사례이므로 같은 유형의 업무에서는 포함된 행과 소계를 직접 대조한다. [@ranthishq 게시물](https://x.com/ranthishq/status/2123051870579249456), [실행 기록](https://ranthis.com/guides/gpt-6-2-sol-vs-astra-test)

### X 1주차 반응: 지시 준수 퇴행 주장

2026-11-25 KST(D+8) Howaboua의 2026-11-21 게시물과 답글 thread 46개를 확인했다. 게시물은 Sol·Astra를 함께 다루므로 원문 주장, OpenAI Codex DX 담당자의 응답, 공통 동조·반론은 [[AI/gpt/gpt-6-2-sol#X 1주차 반응: 지시 준수 퇴행 주장|GPT-6.2 Sol 문서]]에 정리했다. 여기에는 Astra와 직접 관련된 내용만 남긴다. [@Howaboua 게시물](https://x.com/Howaboua/status/2124154099264348534)

- **분노 표현 비율.** 작성자가 Pi 세션의 후속 메시지에서 잰 분노 표현 비율은 Astra가 GPT-6 10.4%에서 6.2 16.9%로 올라 Sol(6.5% → 9.9%)보다 높고 상승 폭도 컸다. 한 사용자의 3rd-party harness 자기 측정이다.
- **장시간 과제의 조기 포기.** 같은 고난도 과제에서 GPT-6 Astra `max`는 30~45분 작업했지만 6.2 Astra `max`는 15분 만에 멈췄다는 답글이 있었다. 문제에 쉽게 막히고 문제를 우회하는 "대안"을 사용자에게 요구한다고 적었다. [@ZeaM4ys](https://x.com/ZeaM4ys/status/2124518327783436539)
- **orchestrator 대안.** 작성자는 GPT-5.6 `max` orchestrator가 Astra보다 나았다고 답했다. [작성자 답글](https://x.com/Howaboua/status/2124249422745792968)

같은 기간 Astra를 Redis 구현과 복잡한 버그 추론에 높게 평가한 출시 직후 반응(antirez)과 대비된다. 짧은 단일 난제와 장기·다중 흐름 에이전트 작업을 나눠 직전 모델과 비교한다.

## 10. 목적별 effort 운영안

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `medium`(Sol `max`에서 요구사항·테스트 실패가 반복될 때 비교) | Astra로 바꿔도 검증 실패가 남으면 `high`·`xhigh`의 수정 결과부터 비교 | Cognition 단독 참고는 `medium`·최후 `max`. 모델군 기준 Sol `max`와 Astra `max`의 통과율이 같아 Astra를 자동 승격하지 않는다 |
| 문서·리서치·보고서 산출물 | `high` | 인용 누락·템플릿 오류·검토자 반려 시 `xhigh` | GDPval v2·ALE 발표와 AA 지수, effort별 직접 근거 부족 |
| 업무 자동화·도구 사용 | `medium` | 최종 assertion 실패 시 `high` → `max` | Zapier 단독 Daily/Hard/최후와 일치. `xhigh`는 `high`에 지배당함 |
| 터미널·환경 구축 | `max`(Sol에서 실패 후 비교) | 검증이 되면 다음 유사 작업에서 `high` 비용 실험 | Vals 직접 자료는 `max`만, 과제당 8시간 |
| 복합 추론·설계 | `high` | 요구사항 누락이나 계산 불합격 시 `xhigh`. `max`는 동일 과제에서 추가 이득이 확인된 경우 | AA 단독 참고 Daily `medium`·Hard `xhigh`. Sol 승격용이라는 전제에서 `high` 시작 |
| 저장소 전체 결함 탐색·수정 | `xhigh`(Sol에서 확인된 미탐지·미수정이 남을 때 비교) | 검증된 결함이 계속 남고 추가 비용을 감수할 수 있으면 `max` 비교 | Bug Hunt 단독 규칙 참고값은 `max`이나 두 설정만 측정했고 3회의 관측 범위가 61개에서 겹친다. 일반 diff 리뷰는 직접 근거 부족 |
| 주어진 diff 리뷰 | `high`(Terra `high`의 미탐지가 확인될 때) | 댓글이 과하면 6.1 Sol `high` | Frontier Review·Macroscope 모두 모델군 Hard 참고값 |
| 긴 문서·computer use·장기 도구 세션·글쓰기·사실성 | 6.3 Astra 또는 가이드의 기존 경로 | — | 6.3 Astra가 같은 단가의 후속이다 |

### 운영 규칙

1. 기존 모델을 교체할 때 동일 요청·도구·검증 방식으로 완전 해결률과 성공 건당 비용을 비교한다.
2. 테스트 실패·형식 위반·최종 상태 불일치를 관측한 과제만 다시 실행한다. 시간 예산·누락 입력·권한·출력 잘림은 먼저 해결한다.
3. 작업별 재실행 승격률과 실제 조건부 비용을 기록한다. 공개 벤치마크에는 이 모델의 재실행 정책 비교값이 부족하다.
4. API와 Work·Codex를 구분하고, 제한·fallback·막힌 검증의 여부를 기록한다.

## 11. 해석상 한계

- 독립 computer use effort sweep이 빠졌다. 공식 출시 차트의 절대값은 12월 25일에 확보했다. Cognition은 공개 행의 Codex 버전·CI가 미확인이고, AA CAI와 구성 평가의 완전한 비용 원표는 추가 확인이 필요하다.
- Zapier strict pass, Vals avg@3, AA 지수, ARC harness별 점수와 Elo는 각각 다른 척도다. USD/과제와 포함 사용량 배수도 서로 다른 단위다.
- 11월 18일 공개 페이지 snapshot이다. 벤더가 선정한 사례, HN 댓글, X 인기·최신 검색에서 고른 게시물로 전체 사용자의 실패율을 추정하기 어렵다.

## 12. 갱신 대기 자료

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| OpenAI 차트·CursorBench | 일반 코딩·도메인 | CursorBench 4.1과 OpenAI 출시 차트의 effort별 값 확보(13절) | 2026-12-25 |
| VulcanBench·tbench.ai 4.1·AA Coding Agent Index | 장기 자율 코딩·터미널 | 확보(13절). tbench.ai는 `max`만 | 2026-12-25 |
| DeepSWE·SlopCodeBench·FrontierSWE | 장기 자율 코딩 | 확인한 전체 목록에서 미등재 | 2026-12-25 |
| MacroscopeBench·Frontier Review·Bug Hunt Bench | 코드 리뷰·저장소 전체 수정 | 확보(13절). Macroscope는 `low`~`high`만 | 2026-12-25 |
| AA 구성 평가·Epoch | 복합 추론·문서·PDF·사실성 | AA가 deprecated로 표시해 v5.1.1 지수와 비용이 없음. 일부 구성 평가 점수만 남음 | 2026-12-25 |
| ToneBench·Agents’ Last Exam | 글쓰기·장기 세션 | 확보(ToneBench는 `medium`·`max`만) | 2026-12-25 |
| Zapier 1.5.3·OSWorld·Agent Arena `max` 외 effort | 업무 자동화·computer use·장기 세션 | Zapier·OSWorld 미등재. Agent Arena는 [Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)으로 재확인했으며 `max`만 있음 | 2026-12-25 |
| Reddit·GeekNews·Lobsters | 사용자 반응 | 이번에도 본문 미확인(차단) | 2026-12-25 |

정기 갱신은 끝났다. 다음 실행은 위 미등재 결과의 게시나 가격 변경 때의 **재계산**이다.

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-12-25 | 벤치마크 목록 보강 | 권장 변경 없음. OpenAI 내부 GDPval v2는 `low`~`max` 28.9·39.3·45.0·47.8·50.4%, LifeVal은 46.3%·$0.59, 78.9%·$1.56, 83.1%·$2.41, 83.7%·$2.94, 86.1%·$4.23이다. Agent Arena `max` 14.7·$3.60은 6.3 Astra `medium` 21.1·$0.79에 지배당한다 | [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.14절 |
| 2026-12-25 | D+38 늦은 갱신 | 대부분의 승격은 6.3 Astra로 옮긴다. 주어진 diff 코드 리뷰의 Hard에는 `high`를 남긴다. AA는 이 모델을 deprecated로 표시하고 v5.1.1 지수를 내지 않는다 | 아래 갱신 근거, [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.13절 |
| 2026-12-11 | GPT-6.3 Astra 출시 | 문서·복합 추론·자동화·터미널 승격을 같은 단가의 6.3 Astra로 바꿨다 | [[AI/gpt/gpt-6-3-astra\|6.3 Astra 보고서]] |
| 2026-11-26 | 구독 한도 정정 | 출시 때의 과금 실수를 고친 뒤 한도에 40% 더 빨리 도달한다 | [직원 게시물](https://x.com/thsottiaux/status/2125784147889393806) |

### 2026-12-25 갱신 근거

| 평가 | 6.2 Astra | 6.3 Astra | 해석 |
| --- | --- | --- | --- |
| Frontier Review `high`(PR당 버그, 95% CI) | 3.83(3.27–4.47)·$1.12 | 2.98(2.52–3.47)·$0.98 | 6.2가 더 많이 찾는다. precision은 79% 대 85% |
| MacroscopeBench `high` F1 | 83.2·$2.17 | 81.6·$1.07 | 동급. critical recall은 61.9% 대 42.9%, SNR은 2.65 대 3.45 |
| AA CAI v2.1 `high` | 52.28·$2.37 | 53.58·$2.15 | 6.3이 더 싸고 높다 |
| AutomationBench-AA 1.5 `max` | 80.4% | 82.4% | 6.3이 높다 |

- 6.3이 6.2를 대체하지 못하는 영역은 코드 리뷰와 Cognition 일반 코딩이다. 일반 코딩은 6.2 Sol을 먼저 쓴다. 코드 리뷰는 잡음이 많으므로 게시 전 검증을 둔다.

## 최종 평가

**템플릿을 지키는 전문 산출물과 검증된 복합 실패에서 Astra를 비교한다.** `high`에서 시작해 실패 원인이 남으면 `xhigh`를 비교한다. 일반 코딩은 Sol `max`의 동일 통과율·비용 근거를 우선한다. 자동화와 터미널·과학에서 관측된 이득은 해당 평가 조건에서 `max`를 비교할 근거다.

관련 문서 [[AI/gpt/gpt-model-selection|ChatGPT 모델·effort 선택 가이드]], [[AI/gpt/gpt-6-astra|GPT-6 Astra]], [[AI/gpt/gpt-6-2-sol|GPT-6.2 Sol]], [[AI/ai-benchmarks|AI Benchmarks]]
