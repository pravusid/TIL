---
title: GPT-6.2 Sol 보고서
tags:
  - chatgpt
  - ai/model
  - ai/benchmark
aliases:
  - 6.2 Sol 보고서
---

# GPT-6.2 Sol 보고서

#chatgpt

> [!abstract] TLDR
>
> - **출처:** [OpenAI 출시 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/), [API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-sol), [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), [Artificial Analysis Sol](https://artificialanalysis.ai/models/gpt-6-2-sol), [Zapier AutomationBench 1.0.6](https://zapier.com/benchmarks), [Vals AI](https://www.vals.ai/benchmarks/vals_index), [ARC Prize Sol](https://arcprize.org/results/openai-gpt-6-2-sol), [Hacker News 출시 토론](https://news.ycombinator.com/item?id=50535230), [Cognition FrontierCode](https://cognition.com/frontiercode), [AA 출시 분석](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/), [Plotly 평가](https://plotly.com/blog/gpt-6-2-sol-plotly-data-analytics-bench/), [X 사용자 후기](https://x.com/asindexai/status/2123052113370681693), [X 지시 준수 퇴행 주장](https://x.com/Howaboua/status/2124154099264348534), [Bug Hunt 실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md#gpt-62-sol-max-effort---mean-of-3)
> - **원문 기준:** 2026-11-17 출시, 2026-11-18 KST 초판 및 추가 확인(D+1, 달력일). AA Intelligence Index v5.0.1, Zapier AutomationBench 1.0.6, Vals Index v2.2, ARC-AGI-2·3. 2026-12-25 갱신(D+38, 권장 D+7~14보다 늦음). 갱신값은 13절에 따로 둔다.
> - **주제:** GPT-6.2 Sol의 API·구독 운영, 공식·독립 평가, effort별 비용과 승격 기준
> - **핵심 결론:** 범용 시작은 Sol `medium`, 검증 실패 시 `high`를 비교한다. Cognition에서 추가 코딩 품질이 필요하면 Sol `max`를 비교한다. 장기 코딩도 `medium`에서 시작하고, 코드베이스 질의응답이 중심일 때만 직전 모델과 비교한다. 터미널은 `high`, 글쓰기는 `low`에서 시작한다.
> - **적용 조건:** API Standard 비용, 벤치마크별 harness·fallback·표본 조건을 확인한다. Work·Codex의 기본 effort와 최종 산출물 검증은 별도로 적용한다.

## 결론

**Sol은 GPT-6.1 Sol과 같은 단가로 범용 시작점을 대체할 후보이며, 고정된 상위 effort의 효용은 작업별로 확인한다.**

- Vals Index v2.2는 63.94% → 66.06%(+2.12%p), $3.61 → $3.18/테스트다. Vals Science Index v1은 59.63% → 57.76%로 표시 구간이 겹친다.
- Vals Terminal-Bench 4.0 `max`는 직전 Sol 대비 +5.56%p, 평균 비용 $1.72 → $1.13, 평균 시간 45분 12초 → 23분 21초다. 하위 effort의 경로 선택은 별도 검증이 필요하다.
- Zapier에서는 `medium` 40.18%·$0.18, `high` 41.25%·$0.21이다. 높은 비용의 `xhigh`·`max`는 `high`에 지배당한다.
- AA v5.0.1에서 `medium` 53점·$0.41, `high` 55점·$0.56이다. `max` 57점·$1.01은 Astra `medium`과 표시 점수가 같고 $0.61 저렴하다.
- Cognition FrontierCode 2.0에서 Sol `medium`은 직전 Sol `medium`보다 rubric +8.0%p, rollout당 $0.69 대 $0.49다. 같은 보드에서 Sol `max`는 Astra `max`와 완전 통과율이 같아 검증 실패가 남은 일반 코딩의 최후 승격으로 둔다.
- 이번 system card에서 Astra와 같은 Cyber Critical·Bio/Chemical High 분류를 받았다. 완료 보고는 파일·테스트·최종 상태로 확인한다.

## 1. 기본 사양과 가격

| 항목 | 값 |
| --- | --- |
| API 모델 ID | `gpt-6.2-sol` |
| 제공 환경 | Responses·Chat Completions, ChatGPT Work·Codex의 Plus·Pro·Business·Enterprise·Edu. 도구 호출은 Responses API |
| 입력·출력 | 텍스트·이미지 입력, 텍스트 출력 |
| 컨텍스트·최대 입력·최대 출력 | 1,050,000 · 922,000 · 128,000토큰 |
| Knowledge cutoff | 2026-06-01 |
| API effort | 공개 평가에서 `low`·`medium`·`high`·`xhigh`·`max` 확인. `none` 요청 거절. 마이그레이션 가이드는 신규에 `medium`, 기존 `none`·`minimal` 이전에 `low` 권장. API 생략 시 기본값 미확인 |
| Work·Codex | 소비자 새 Work 채팅은 6.2 Sol Light로, 모델이 켜진 Enterprise는 Sol Medium으로 시작. Codex에서는 client 기본값을 따르거나 effort를 명시한다. Ultra는 subagent를 쓰는 제품 설정 |

[API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-sol), [API 마이그레이션 가이드](https://developers.openai.com/api/docs/guides/latest-model), [Work 출시 노트](https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol), [Codex 모델 문서](https://learn.chatgpt.com/docs/models), [플랜별 제공 범위](https://learn.chatgpt.com/docs/pricing).

### 토큰 가격

Standard, 요청 입력 272K 이하, 100만 토큰당 USD. 캐시 쓰기는 30분 / 12시간 순서다.

| 모델 | 입력 | 캐시 읽기 | 캐시 쓰기 | 출력 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol | $2.00 | $0.10 | $2.50 / $5.00 | $10.00 |
| GPT-6.1 Sol | $2.00 | $0.10 | $2.50 / 미대조 | $10.00 |
| GPT-6.2 Astra | $8.00 | $0.40 | $10.00 / $20.00 | $40.00 |

- 272K 초과 요청은 전체 입력·캐시 2배, 출력 1.5배. GPT-6.2 Sol은 $4 입력·$0.20 캐시 읽기·$5/10 캐시 쓰기·$15 출력.
- API Batch 0.5배, Fast 2배. Ultrafast는 2027-02-28까지 Standard의 3배, 2027-03-01부터 6배(태평양 시간). Standard·Fast·Batch는 US/EU residency, Ultrafast는 US만 지원한다. [API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- 구독의 Fast는 6.2 두 모델에 포함 사용량과 credit/PAYG 모두 2배다. Ultrafast는 포함 사용량 6배, credit/PAYG는 API와 같은 일정으로 3배 → 6배다. 최대 4.5배 생성 속도는 OpenAI 설명이다. Pro $200은 Sol, Pro $500은 두 모델에서 Ultrafast를 쓸 수 있고 적격 Enterprise·Edu는 관리자 설정이 필요하다. [Speed](https://learn.chatgpt.com/docs/agent-configuration/speed), [구독 가격](https://learn.chatgpt.com/docs/pricing#speed-multipliers)

## 2. OpenAI 공식 벤치마크

### 비용 대비 성능 주장

| 평가 | OpenAI 발표 본문에서 확인한 비교 | 지표와 제약 |
| --- | --- | --- |
| FrontierCode 2.0 | OpenAI 본문은 두 모델 `max`가 0.5%p 차이·약 1/5 비용이라고 발표했다 | Cognition의 현재 표는 0.4%p 차이·48.2% 동률 통과율이다. 5절 참조 |
| Agents’ Last Exam | Astra는 GPT-6 Astra 대비 +5.2%p·1/3 미만 비용, Fable 5.2 대비 +5.5%p·약 5% 비용 | 장기 전문 업무. 발표의 Fable 결과는 fallback이 실행된 9과제 제외 |
| GDPval v2 | Astra +6.2%p 및 출력 토큰 22% 감소. Sol +5.3%p | 각 직전 모델 대비. OpenAI 내부 지표 |
| LifeVal | Sol이 GPT-6 Astra보다 높은 점수, 비용 약 1/7 | 일상 과제 평가. effort별 값은 13절 |
| Terminal-Bench-Science 0.1 | Astra가 GPT-6 Astra 대비 +9%p, 비용 1/3 미만 | OpenAI chart 기준. Vals·AA의 별도 harness 결과와 분리 |
| Harvey LAB-AA v1.1 | Astra가 Claude Fable 5.2 대비 완전 통과율 2배 초과, 비용 약 1/6 | 중대한 환각 없이 모든 채점 기준을 충족하는 비율 |
| AA-3D(출시 시점) | Astra 1,318 · Fable 5.2 1,271 · Sol 1,259 Elo | 12월 25일 현재 Fable 5.2 1,208 · Sol 1,281이고 6.2 Astra 행은 없다. AA-3D v1.0, 오프라인 Stirrup·55과제·사람의 블라인드 선호 투표. 95% 구간은 Astra [1286, 1349], Sol [1231, 1288]로 겹친다. [AA 원표](https://artificialanalysis.ai/evaluations/aa-3d) |
| AA-AnalystAgent | Astra 62.5% | OpenAI 본문 단일 사례의 5회 모두 맞힌 문항 비율 |

[OpenAI 출시 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/)의 설명과 [LifeVal 평가 소개](https://openai.com/index/lifeval/)를 확인했다. OpenAI 출시 차트의 절대 점수·작업당 비용은 접근 확인 화면에서 확보하지 못했다. Cognition과 AA 원표를 확인한 항목은 4~6절에 반영했다. 본문에 없는 effort·harness·예산·CI는 확인하지 못했다. 공개 ALE 리더보드는 v1.1이며 두 6.2 모델의 행을 확보하지 못했다. 원문에 인용된 Fable 결과를 공개 v1.1 행과 합산하지 않았다.

## 3. 공식 사례와 초기 테스터 평가

OpenAI는 직원들이 기술·비기술 작업의 기본값으로 Sol을 썼고, 다단계 workflow와 자연스러운 문장 작성을 장점으로 들었다. LifeVal의 높은 점수는 출시 발표가 제시한 일상 과제 근거다. 상용 저장소의 리뷰나 한국어 집필은 다른 평가가 필요하다. [OpenAI 출시 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

## 4. 종합 지수: effort별 성능과 비용

[Artificial Analysis Sol](https://artificialanalysis.ai/models/gpt-6-2-sol) 및 [AA OpenAI 제공자 표](https://artificialanalysis.ai/providers/openai)의 2026-11-18 Standard 표시값. v5.0.1은 AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode-AA 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 Hard Subset, Terminal-Bench-Science 0.1을 합친다. 아래 비용은 구성 평가를 합산한 가중 평균이며, 공개 차트의 지수는 반올림됐다. effort별 CI, 반복 수, OpenAI 행의 fallback 처리와 별도 구성 점수·비용의 동일 조건 표는 미확보다.

| effort | AA 지수 | USD/과제 | 분/과제 |
| --- | ---: | ---: | ---: |
| `low` | 41 | $0.18 | 1.4 |
| `medium` | 53 | $0.41 | 3.1 |
| `high` | 55 | $0.56 | 4.3 |
| `xhigh` | 56 | $0.65 | 5.1 |
| `max` | 57 | $1.01 | 7.9 |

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

Sol 단독 참고값은 Daily=Hard `medium`, 최후 `max`다. `high`의 +1.4%p는 동급 기준 안이므로 중간 비용 실험에 둔다. `xhigh`의 통과율은 `high`와 같고 비용은 $0.10 높다. `max`는 `medium`보다 rubric +5.5%p·통과율 +6.0%p다.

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

[ARC Prize Sol](https://arcprize.org/results/openai-gpt-6-2-sol)의 semi-private 검증 결과와 ARC-AGI-3 harness별 결과다. ARC-AGI-1은 포화 여부를 판단하는 참고로만 쓴다.

| effort | ARC-AGI-1 | ARC-AGI-2 | ARC-AGI-3 Standard | ARC-AGI-3 Provider Adapter |
| --- | ---: | ---: | ---: | ---: |
| `low` | 84.0% | 57.9% | 8.2% | 54.4% |
| `medium` | 94.5% | 82.9% | 22.1% | 84.8% |
| `high` | 97.5% | 85.8% | 31.1% | 90.1% |
| `xhigh` | 97.0% | 85.8% | 40.1% | 97.4% |
| `max` | 97.5% | 85.8% | 54.9% | 98.2% |

Sol 기록은 v1/v2 2과제·v3 게임 8개가 미완료다. 점수 분모는 전체이고 비용은 완료 과정에서 보고된 사용량이다. effort별 동일 비용 단위를 확보하지 못해 점수만 기록했다. Adapter 결과를 Standard 실무 성능으로 일반화하기 어렵다.

### 데이터 분석·실무 산출물

Plotly Studio Embedded의 다중 도구 호출로 OpenRouter에서 모델당 43문항을 한 번 실행했다. 데이터 분석 시험 전체 비용은 Sol 6.2 40/43·$1.22, Astra 6.2 41/43·$4.11, Sol 6.1 43/43·$2.61이다. 숨은 패턴 5개에서 각각 2·3·5개를 맞혔다. 문항당 중앙 시간은 각각 10.5초·12.4초·17.6초였다. Plotly가 다른 모델을 재실행했을 때 최대 3문항 차이를 관측했다. effort·fallback·신뢰구간은 공개 본문에서 확인하지 못했다. 분석 workflow의 지연·비용 비교에만 쓰고, 문서 산출물이나 대량 작업의 기본 effort는 이 결과로 바꾸지 않는다. [Plotly Astra](https://plotly.com/blog/gpt-6-2-astra-plotly-data-analytics-bench/), [Plotly Sol](https://plotly.com/blog/gpt-6-2-sol-plotly-data-analytics-bench/)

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

- **Codex·브라우저 작업과 사용량 체감.** @asindexai는 Sol `high`와 Ultrafast로 에이전트·Codex CLI·브라우저 작업을 했고 사용량 소진이 예상보다 적었다고 적었다. 작업 횟수·계정 한도·측정 기간이 없어 구독 사용량 배수의 근거로 쓸 수 없다. [@asindexai 게시물](https://x.com/asindexai/status/2123052113370681693)
- **스프레드시트 지시 준수.** RanThis가 40행의 합성 매출 CSV로 `medium`과 `high`를 각각 3회 실행했다. Sol은 6회 모두 가격을 올바르게 해석하고도 같은 행을 임의로 제외해 9/10, Astra는 6회 모두 그 행을 집계해 10/10이었다. `high`의 실행당 API 정가 환산 중앙값은 Sol $0.0085, Astra $0.0337이었다. 한 입력에 대한 반복 사례이므로 같은 유형의 업무에서는 포함된 행과 소계를 직접 대조한다. [@ranthishq 게시물](https://x.com/ranthishq/status/2123051870579249456), [실행 기록](https://ranthis.com/guides/gpt-6-2-sol-vs-astra-test)
- **저장소 전체 버그 탐색·수정.** X의 Bug Hunt Bench 게시물에서 연결된 실행 기록에 Sol도 확인했다. `xhigh`는 평균 49.0/105·$3.89, `max`는 54.7/105·$7.00으로 각각 3회 평균이다. 비용은 장문 요청 할증을 포함한 API 정가 환산치다. [@PawelHuryn 게시물](https://x.com/PawelHuryn/status/2123011354843902128), [Sol 실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md#gpt-62-sol-max-effort---mean-of-3)
- **초기 테스트 불만.** Matt Shumer는 두 모델이 자신의 테스트에서 쓰기 어려웠다고 평가했다. 해당 글은 입력·effort·채점 기준을 공개하지 않았다. [@mattshumer_ 게시물](https://x.com/mattshumer_/status/2122752192226406421)

### X 1주차 반응: 지시 준수 퇴행 주장

2026-11-25 KST(D+8) 공개 API로 Howaboua의 2026-11-21 게시물(답글 27개·좋아요 141·조회 약 1.5만)과 답글 thread 46개를 확인했다. 작성자의 self-thread는 본문 하나뿐이다. 3rd-party harness Pi에서 쓰는 한 사용자의 자기 측정이므로 모델 간 오류율로 환산하지 않는다. [@Howaboua 게시물](https://x.com/Howaboua/status/2124154099264348534)

**원문 주장.** 작성자는 OpenAI 모델의 장점이 강한 지시 준수(instruct bias)였는데 6.2 두 모델이 이를 잃었다고 주장했다.

- 요청을 잘못 해석하고, 요청에 없는 범위를 만들고, 작업 대신 계획을 길게 쓴다. "싸고 단순하게, 그냥 만들라"고 명시해도 과잉 설계된 결과나 앞으로 할 일의 설명이 돌아온다.
- 오류가 누적된다. orchestrator가 의도를 잘못 읽으면 같은 모델의 subagent에 잘못된 brief를 넘겨 전체 작업이 무너진다. 답글에서는 계획이 subagent로 내려가면 쓰인 대로 실행되지 않는다고 덧붙였다.
- 자기 세션의 후속 메시지 중 분노 표현 비율을 측정했다. 측정 도구는 작성자의 [pi-profile](https://github.com/IgorWarzocha/pi-profile)이며, 작성자도 세션 관리 방식 때문에 정확도를 확신하지 못한다고 밝혔다.

| 모델 | GPT-6 | 6.1 | 6.2 |
| --- | ---: | ---: | ---: |
| Sol | 6.5% | 8.7% | 9.9% |
| Astra | 10.4% | — | 16.9% |

**OpenAI 측 응답.** Codex DX 담당 Eric Provencher(@pvncher)는 세션 feedback ID를 요청했고, 두 모델의 system prompt를 정확한 문구로 diff하라고 권했다. 이 모델은 system prompt로 조정하기가 더 어렵고 Codex 팀이 이를 많이 다듬었으므로 Codex를 직접 쓰거나, Codex system prompt의 구절을 Pi에 넣으라고 답했다. [@pvncher 답글](https://x.com/pvncher/status/2124487842852131199), [OpenAI latest-model 가이드](https://developers.openai.com/api/docs/guides/latest-model)

작성자는 일반 지침을 GPT-5.6에서 0줄, GPT-6에서 약 2줄, 6.1에서 4줄, 6.2에서 5줄(74 tokens)로 늘렸고 같은 toolkit에서 이전 모델은 effort와 무관하게 문제가 없었다고 반박했다. 6.1 prompting 가이드의 "Initiative and follow-through" 절이 6.2 가이드에서 빠졌는데, 문제가 해결돼 없앤 것인지 6.1 지침에 누적해야 하는지 불분명하다며 모델 버전 간 차이를 정리한 가이드를 요청했다. [@Howaboua 답글](https://x.com/Howaboua/status/2124502619066384805)

**동조 답글.**

- 6.2는 짧은 단일 난제에만 좋고, 여러 흐름을 다루는 장기 에이전트 작업에서는 신뢰하기 어렵다. [@dcapitella](https://x.com/dcapitella/status/2124422946252784055)
- custom instructions를 따르지 않는다. 작성자도 "`AGENTS.md`와 system instructions에 있는데 규칙을 어겼다"는 모델의 사과를 이렇게 많이 본 적이 없다고 답했다. [@SiveEmergentAI](https://x.com/SiveEmergentAI/status/2124460828237627876), [작성자 답글](https://x.com/Howaboua/status/2124485887702843846)
- 상위 agent를 Opus로 바꿨는데, 명확한 acceptance criteria가 있어도 Sol·Astra가 작업을 완전히 끝내지 않았다는 지적을 Opus가 남겼다. [@JJdoesTech](https://x.com/JJdoesTech/status/2124166041609654551)
- 보안·안전 쪽으로 과하게 조정돼 anti-cheat·DRM reverse engineering 같은 저수준 작업에 근거 없는 악의를 가정하고 거절한다. [@efff12323](https://x.com/efff12323/status/2124547069566128552)
- GPT-5.6으로 돌아갔다는 답글에 작성자는 GPT-5.6 `max` orchestrator가 Astra보다 나았다고 답했다. 6.1로 되돌리거나 Claude 구독을 하나 더 쓰겠다는 답글도 있었다. [@KVentz](https://x.com/KVentz/status/2124248263788556674), [작성자 답글](https://x.com/Howaboua/status/2124249422745792968), [@pablonpedrotti](https://x.com/pablonpedrotti/status/2124194036386803921)
- 작성자는 6.2 문제가 없어 보이는 Terra를 코드에 손대지 않는 orchestrator로만 쓰고 subagent가 작업하게 하는 구성을 검토했다. 다만 6.2 Sol·Astra가 subagent로서도 같은 문제를 보일지는 확신하지 못했다. [작성자 답글](https://x.com/Howaboua/status/2124207806249373926)

**반론.**

- 6.2가 6.0보다 훨씬 낫고, 지시 준수가 오히려 강해져 숙련된 조정에 유리하다. [@Gravipy](https://x.com/Gravipy/status/2124323401288630642)
- GPT-6 Sol은 6.1보다 훨씬 나빴으므로 작성자의 지표가 틀렸다. [@Curious_Beats](https://x.com/Curious_Beats/status/2124414550170652775)
- git 없는 monorepo에서도 6.2에 문제가 없다는 사용자, 단어·역할 표현의 salience가 지시 해석을 바꾼다는 사용자가 있었다. [@WhySoLivid](https://x.com/WhySoLivid/status/2124264188788805992)
- 범위 확장은 GPT-5.3 무렵부터 있던 성향이다. 출시마다 불만이 커진다면 새 weight보다 harness와 context가 결과를 더 좌우한다는 의견도 나왔다. [@JimRatVideo](https://x.com/JimRatVideo/status/2124224688247427075), [@ollmecagent](https://x.com/ollmecagent/status/2124623333211922448)

**운영 시사점.** OpenAI 측 답변대로 Codex 밖의 harness에서는 Codex system prompt 반영 여부를 먼저 확인한다. 같은 모델로 orchestrator와 subagent를 구성하면 상위 brief를 사람이나 별도 모델이 검증한다. 장기·다중 흐름 에이전트 작업은 [[AI/gpt/gpt-6-1-sol|GPT-6.1 Sol]] 경로와 같은 입력으로 비교한다는 기존 결론과 일치한다.

## 10. 목적별 effort 운영안

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `medium` | 동일 입력에서 테스트·요구사항 실패 시 `high`를 비교하고, 실패가 계속되면 `max` | Cognition의 Daily=Hard는 `medium`, 최후는 `max`. `high`는 벤더 권장 용도와 고정 `max` 대비 비용을 고려한 중간 실험 |
| 업무 자동화·도구 사용 | `medium` | 단계 실패 원인을 확인한 뒤 `high` 비교. 최종 assertion 미충족이 반복되면 Astra `high` | Zapier 단독 Daily=Hard `medium`. `high`는 1.07%p 차이로 동급 기준 안의 조건부 실험 |
| 터미널·환경 구축 | `high` | verifier 실패가 남으면 6.3 Astra `high`. Sol에 머물러야 하면 `max` | AA TB 4.1 단독 Daily=Hard `high`. `max` 60.1%·$1.29는 6.3 Astra `medium` 60.6%·$1.26에 지배당한다 |
| 장기 자율 코딩·대규모 저장소 | `medium` | 테스트·요구사항 실패 시 `xhigh`, 이후 6.3 Astra `high` | VulcanBench `medium`이 6.1 Sol보다 높고 싸고 빠르다. 코드베이스 질의응답이 중심이면 6.1 Sol과 비교한다 |
| 글쓰기 | `low` | 반려되면 effort 대신 6.3 Astra `medium` | ToneBench에서 `low`가 가장 높고 싸다 |
| 긴 문서·다수 PDF 종합 | `xhigh`(Terra `medium` 실패 후) | — | GDP.pdf v1.1 단독 Daily=Hard `xhigh` 45.2%·$0.12 |
| 복합 추론·설계 | `medium` | 증거·테스트 실패 시 `high`, 이후 `max`를 실패 과제에서 비교 | AA 단독 참고 Daily `medium`·Hard `high`·최후 `max`. ARC Standard는 별도 확인 |
| 대량·단순·자동 검증 처리 | `low` 비용 실험, 일반 승격 `medium` | Terra `medium`에서 검증 실패한 과제로 `low`의 형식·내용 통과를 비교 | AA 지수 41·$0.18 대 Terra `medium` 38·$0.17. Zapier에서 `low`는 `medium`보다 8.98%p 낮아 자동화 Daily는 `medium` |
| 저장소 전체 결함 탐색·수정 | `xhigh`(기존 Sol 경로와 같은 저장소에서 비교) | 확인된 결함이 남으면 `max` 비교 | Bug Hunt 단독 규칙 참고값은 `max`이나 두 설정만 측정했다. 저비용 시작은 `xhigh`, 일반 diff 리뷰는 직접 근거 부족 |
| 주어진 diff 리뷰 | `high`(Terra를 쓰지 않을 때) | 미탐지가 확인되면 6.2 Astra `high` | Frontier Review 2.57개·$0.34는 Terra `high` 2.78개·$0.16과 구간이 겹치고 더 비싸다 |
| 문서 산출물 | `high` | 근거·인용 누락 시 `xhigh`, 이후 6.3 Astra `high`. 단일 산출물·데이터 분석은 6.1 Sol `high`와 비교 | Briefcase 전 effort와 GDPval v2 `high` 이상에서 6.1 Sol보다 높다. GDPval-AA `max`는 6.1이 높다 |
| computer use·장기 도구 세션·사실성 | 기본으로 쓰지 않음 | 장기 도구 세션은 6.3 Astra `medium`, 사실성은 6.1 Sol `high` | Agent Arena `max` 12.2·$1.06이 6.3 Astra `medium` 21.1·$0.79에 지배당함. Omniscience 환각률이 6.1보다 높음. OSWorld 미등재 |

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
| AA 구성 평가·Epoch | 복합 추론·문서·PDF·사실성 | v5.1.1 전 effort 점수·비용 확보. GDPval-AA는 `max`만, AA-LCR는 미등재 | 2026-12-25 |
| ToneBench·Agents’ Last Exam | 글쓰기·장기 세션 | 확보(전 effort) | 2026-12-25 |
| Zapier 1.5.3·OSWorld·Agent Arena `max` 외 effort | 업무 자동화·computer use·장기 세션 | Zapier·OSWorld 미등재. Agent Arena는 [Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)으로 재확인했으며 `max`만 있음 | 2026-12-25 |
| Reddit·GeekNews·Lobsters | 사용자 반응 | 이번에도 본문 미확인(차단) | 2026-12-25 |

정기 갱신은 끝났다. 다음 실행은 위 미등재 결과의 게시나 가격 변경 때의 **재계산**이다.

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-12-25 | 벤치마크 목록 보강 | 문서 산출물을 비교 후보에서 모델군 Daily `high`·Hard `xhigh`로 올렸다. 문서·일상 과제에는 `low`를 쓰지 않는다 | 아래 갱신 근거, [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.14절 |
| 2026-12-25 | D+38 늦은 갱신 | 장기 코딩 Daily를 6.1 Sol에서 6.2 Sol `medium`으로, 터미널 시작을 `high`로, 글쓰기 시작을 `low`로, 긴 PDF 승격을 `xhigh`로 정했다. 저장소 전체 결함 수정은 `xhigh`부터 쓴다 | 아래 갱신 근거, [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.13절 |
| 2026-11-26 | 구독 한도 정정 | 출시 때의 과금 실수를 고친 뒤 한도에 25% 더 빨리 도달한다. 11월 17~25일의 사용량 후기는 현재 근거로 쓰지 않는다 | [직원 게시물](https://x.com/thsottiaux/status/2125784147889393806) |

### 2026-12-25 갱신 근거

AA는 v5.1.1이라 본문의 v5.0.1과 점수를 빼지 않는다. AA 구성 평가 비용은 과제당 반복 전체의 합이다. 각 칸은 점수 / 비용이다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| AA Intelligence Index v5.1.1 | 35.9 / $0.22 | 47.9 / $0.47 | 51.1 / $0.65 | 51.8 / $0.73 | 53.8 / $1.14 |
| AA CAI v2.1 (Codex 0.166.0) | 37.2 / $0.33 | 45.4 / $0.57 | 47.5 / $0.76 | 49.8 / $0.90 | 48.6 / $1.22 |
| AA Terminal-Bench 4.1 | 37.9 / $0.35 | 53.5 / $0.68 | 58.1 / $0.77 | 55.1 / $0.93 | 60.1 / $1.29 |
| AA-Briefcase Elo | 1229 / $0.18 | 1491 / $0.52 | 1539 / $0.79 | 1571 / $1.01 | 1607 / $1.57 |
| GDP.pdf v1.1 All-pass | 40.0 / $0.03 | 41.2 / $0.06 | 42.8 / $0.09 | 45.2 / $0.12 | 44.8 / $0.16 |
| VulcanBench v4 | 88.44 / $0.23 | 88.94 / $0.33 | 88.86 / $0.41 | 89.01 / $0.46 | 88.74 / $0.55 |
| Frontier Review(PR당 버그) | 1.40 / $0.10 | 2.32 / $0.23 | 2.57 / $0.34 | 2.70 / $0.42 | — |
| Bug Hunt(105개 중 수정) | 36.0 / $1.96 | 45.7 / $3.22 | 49.7 / $4.14 | 49.0 / $3.89 | 54.7 / $7.00 |
| ToneBench Elo | 1,994 / $0.053 | 1,961 / $0.057 | 1,948 / $0.073 | 1,935 / $0.099 | 1,930 / $0.27 |

- **6.1 Sol 대비:** VulcanBench `medium`에서 6.1 Sol은 86.44·22/23·$0.40·10.6분이고 6.2 Sol은 23/23·4.4분이다. [tbench.ai](https://www.tbench.ai/?version=4.1) `max`는 61.5% ±2.8 대 60.9% ±3.0으로 동급이고 비용은 $1.06 대 $1.92다.
- **6.1 Sol이 나은 영역:** CAI의 코드베이스 질의응답(SWE-Atlas) `max`는 46.24 대 59.95다. GDPval-AA `max`는 1552 대 1613, Omniscience `high` 환각률은 60.0% 대 49.0%다.
- **글쓰기:** effort를 올려도 ToneBench 점수가 오르지 않는다. 창작 선호 투표인 Arena Creative Writing에서는 `max` 1389로 6.1 Sol 1420보다 낮다.
- **OpenAI 출시 차트의 effort별 값(내부 측정, CI 없음):**

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| GDPval v2 / 출력 토큰 | 23.1 / 2.0k | 34.8 / 4.7k | 42.7 / 12.4k | 45.0 / 18.8k | 46.9 / 33.4k |
| 6.1 Sol GDPval v2 / 출력 토큰 | 28.8 / 4.7k | 35.1 / 10.9k | 40.2 / 19.7k | 40.0 / 24.4k | 41.5 / 40.4k |
| LifeVal / 비용 | 25.3 / $0.09 | 70.3 / $0.38 | 80.8 / $0.65 | 82.6 / $0.88 | 83.8 / $1.27 |
| 6.1 Sol LifeVal / 비용 | 66.8 / $0.52 | 75.5 / $0.73 | 77.1 / $0.88 | 77.8 / $0.96 | 79.5 / $1.27 |

- **실제 저장소 코딩:** [Ramp SWE-Bench v2](https://labs.ramp.com/swebench/v2) `high`는 native harness 73.4%·$1.05, 6.1 Sol 59.6%·$0.74다. 500과제 1회다.

## 최종 평가

**검증 가능한 일반 코딩·업무 자동화는 `medium`에서 시작하고, 누락이나 테스트 실패가 남으면 `high`를 비교한다.** 장기 코딩은 `medium`, 터미널은 `high`, 글쓰기는 `low`에서 시작한다. 문서 산출물은 `high`에서 시작한다. 코드베이스 질의응답, 단일 산출물·데이터 분석, 사실 질의는 6.1 Sol이 나은 평가가 있어 같은 입력으로 비교한다.

관련 문서 [[AI/gpt/gpt-model-selection|ChatGPT 모델·effort 선택 가이드]], [[AI/gpt/gpt-6-1-sol|GPT-6.1 Sol]], [[AI/gpt/gpt-6-2-astra|GPT-6.2 Astra]], [[AI/ai-benchmarks|AI Benchmarks]]
