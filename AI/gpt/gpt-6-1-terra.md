---
title: GPT-6.1 Terra 보고서
tags:
  - chatgpt
  - ai/model
  - ai/benchmark
aliases:
  - GPT-6.1 Terra 보고서
---

# GPT-6.1 Terra 보고서

#chatgpt

> [!abstract] TLDR
>
> - **출처:** [OpenAI 출시 발표](https://openai.com/ko-KR/index/introducing-gpt-6-1-terra/), [모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-terra), [공식 가이드](https://developers.openai.com/api/docs/guides/latest-model), [System Card](https://deploymentsafety.openai.com/gpt-6-1-terra), [Artificial Analysis](https://artificialanalysis.ai/models/gpt-6-1-terra)·[출시 분석](https://artificialanalysis.ai/articles/gpt-6-1-terra-pushes-the-cost-efficiency-frontier), [AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents), [Vals AI](https://www.vals.ai/models/openai_gpt-6.1-terra), [VulcanBench](https://vulcanbench.com/benchmarks/swe-v4-gpt61-terra-v329.html), [MacroscopeBench](https://macroscope.com/benchmark), [ToneBench](https://benchmark.towardsai.com/thinking/codex-gpt-6-1-terra.html), [Hacker News](https://news.ycombinator.com/item?id=50248124)·[Ted Sanders의 모델 선택 설명과 답글](https://news.ycombinator.com/item?id=50249160), [GeekNews](https://news.hada.io/topic?id=36059), [Reddit 출시 토론](https://www.reddit.com/r/codex/comments/1xg4eqq/introducing_gpt61_terra/), [Bug Hunt Bench](https://bughunt.productcompass.pm/)·[공개 원자료](https://bughunt.productcompass.pm/data/benchmark.json)
> - **원문 기준:** 2026-10-26 출시, 2026-10-27 초판(D+1), 같은 날 `agent-browser` 재조회 후 Browser Use Chrome 확장으로 공식 차트 6종 확보. AA Intelligence Index v4.3.2, AA Coding Agent Index v2.0, Vals Index v2.2. 2026-10-28(D+2) HN 발언·답글 보강, 2026-11-10(D+15) 갱신. 최신 AA Intelligence Index는 v5.0.1이므로 초판 v4.3.2와 분리했다.
> - **주제:** GPT-5.6 Terra의 후속 모델을 현 GPT 모델군과 비교하고, effort별 비용·품질 및 작업별 운영안을 정리한다.
> - **핵심 결론:** Terra는 시각 작업·computer use·입력이 주어진 글쓰기의 비용 절감 후보다. 범용 코딩의 Sol `medium`·`high`는 유지한다. 일반 작업은 Terra `medium`, 검증 가능한 computer use는 `high`를 비교한다. 코드 리뷰 medium은 한정 diff의 비용 실험에만 적용한다. Bug Hunt의 저장소 전체 탐색·수정은 낮은 effort 조기 종료가 있어 Sol을 기본으로 두고 Terra max만 자체 평가 후보로 남긴다. ToneBench와 같은 제공 자료 기반 대본 초안은 low 근거를 확보했다. 범용 Sol 권장은 유지한다.
> - **적용 조건:** 11월 10일 원출처 재조회에서 확인한 범위만 갱신했다. 공식 차트 재접근은 403·실제 Chrome 500으로 막혀 초판 값을 유지했다. 공식 computer use 결과는 벤더 측정이다. AA의 API 평가와 Codex 결과를 분리했고, OSWorld 2.1을 이전 2.0과 연결하지 않았다. 운영안은 자체 결과 검증이 가능한 업무를 전제로 한다.

## 결론

**GPT-6.1 Terra는 화면 조작과 범위가 정해진 작업의 비용을 줄이는 중간 등급이며, 갱신에서 코드 리뷰와 저가 대본 초안의 근거가 추가됐다.**

- Standard 입력·출력·캐시 읽기는 Sol의 절반이다. GPT-5.6 Terra 대비 출력 단가는 $12 → $5다.
- Chrome 확장으로 공식 차트 6종의 표시값 143개를 확보했다. Agents’ Last Exam v1 `medium`은 57.6%·$0.29로 직전 Terra 42.6%·$0.84보다 15.0%p 높다. 속도가 3배 이상 빠르다는 설명은 벤더 주장이고 독립 재현은 미확보다.
- OSWorld 2.1의 Terra `high`는 68.7%·$0.51로 `medium` 66.7%·$0.50보다 2.0%p 높다. 결과 검증 가능한 computer use의 시작점을 `medium` → `high`로 조정했다. Sol `medium`은 73.5%·$0.65여서 같은 품질이라고 주장하지 않는다.
- 과학 연구의 Terra `max` 58.3%·$4.15는 Sol `max` 57.0%·$5.47보다 높고 싸다. 범용 `max` 비권장의 예외로 과학 작업 승격 경로에 추가한다.
- AA 종합 지수에서 Terra `medium`은 41.32점·$0.0953, Sol `low`는 42.08점·$0.1308이다. 같은 비교 단위에서 동급 기준 안의 차이지만, 복잡한 작업의 기존 Daily 품질 하한에는 못 미친다.
- Terra `max` 48.11점·$0.4035는 Sol `high` 50.24점·$0.3191에 지배당한다. 토큰 단가 절반을 작업당 비용 절반으로 읽으면 안 된다.
- AA Coding Agent Index v2.0에서 Terra `xhigh` 48.22는 `max` 48.10보다 높고 싸다. `high`와 `xhigh` 차이는 1.95점으로 CI 없는 동급 기준(2점) 안이다.
- AA 사실성 평가는 직전 Terra보다 개선됐지만, `max` 정확도 49.13%는 환각률 38.04%와 따로 읽어야 한다. Sol 수준의 지식 회수 능력을 보장하지 않는다.
- Vals는 법률·세무 질문에서 필요한 결론을 확정하지 않는 행동을 약점으로 보고했다. 가격만으로 전문 업무의 기존 모델을 교체하지 않는다.
- 11월 10일 MacroscopeBench에서 Terra `medium`은 81.2점·$0.35로 Sol `high` 76.7점·$0.56보다 높고 싸다. 같은 harness의 3회 평균으로, Terra를 선택한 한정 diff 리뷰의 비교 시작점을 medium으로 둔다. Bug Hunt·SNR를 반영한 범용 모델군 기본값은 Sol high다. `high` 82.3점과의 1.1점 차이는 CI 없는 동급 기준 안이다.
- ToneBench의 모든 Terra effort는 Elo 범위가 겹친다. 제공 자료 기반 대본 초안은 `low`로 내리고, 높은 품질의 글쓰기 모델을 일괄 교체하지 않는다. 아래 4·5절 AA 값은 초판 snapshot이며, 최신 버전과 신규 독립 평가는 14절에서 분리한다.

## 1. 기본 사양과 가격

| 항목 | 내용 |
| --- | --- |
| 모델 ID / 출시 | `gpt-6.1-terra` / 2026-10-26 |
| 위치 | GPT-5.6 Terra 후속. 현 세대는 Astra → Sol → Terra → Luna |
| 제공 경로 | OpenAI API, ChatGPT Work·Codex의 Plus·Pro·Business·Enterprise·Edu(11월 10일 공식 가격 문서) |
| 모달리티 | text·image 입력, text 출력. 영상 편집 사례가 native video 입력 지원을 뜻하지 않는다 |
| 컨텍스트 / 최대 출력 | 1,050,000 / 128,000토큰 |
| Knowledge cutoff | 2026-06-01 |
| effort | `none`, `low`, `medium`(API 기본), `high`, `xhigh`, `max` |
| Tool 호출 | Responses API 필요. Chat Completions는 tool 호출 없이 사용 |

사양·아래 가격 조건은 [모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-terra)·[가격 문서](https://developers.openai.com/api/docs/pricing)에서 2026-11-10 재확인했다. API 기본 effort와 Codex client 기본값은 다르다(8절).

### 토큰 가격

100만 토큰당 USD, Standard, 입력 272K 이하. 직전 가격은 출시 분석과 [[AI/gpt/gpt-5-6|GPT-5.6 보고서]]의 7월 30일 인하 이후 기준이다.

| 모델 | 입력 | 캐시 읽기 | 캐시 쓰기(30분) | 출력 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.1 Terra | $1 | $0.05 | $1.25 | $5 |
| GPT-5.6 Terra | $2 | $0.20 | $2.50 | $12 |
| GPT-6.1 Sol | $2 | $0.10 | $2.50 | $10 |

- 12시간 캐시 쓰기는 $2.50다. 입력 272K 초과 요청은 전체 입력·캐시 단가 2배, 출력 1.5배다.
- Batch·Flex는 Standard 대비 50% 할인, Fast는 2배, Regional processing은 지원 지역에서 10% 할증이다.
- 구독에서는 같은 사용량으로 더 많은 작업을 처리한다는 공식 설명만 확인했다. API 가격에서 메시지 수나 quota 배수를 환산하지 않는다.

## 2. OpenAI 공식 벤치마크

2026-10-27 **Browser Use Chrome 확장 연결**로 [한국어 발표](https://openai.com/ko-KR/index/introducing-gpt-6-1-terra/)와 언어 메뉴로 이동한 [영문 발표](https://openai.com/index/introducing-gpt-6-1-terra/)를 읽었다. 앞선 `agent-browser` 조회의 500·Cloudflare 제한은 이 경로에서 해소됐다. 아래는 원본 Vega 차트의 접근성 label에서 읽은 값이며 좌표 추정이 아니다.

각 칸은 `점수 / 작업당 USD`다. 사실성 표만 `오류율 / 비용`이고 낮을수록 좋다. OpenAI 자체 측정이며 세부 harness·시간/토큰 예산·CI·반복 수·대부분의 fallback 처리는 공개된 본문·label에서 확인하지 못했다. 경쟁 모델은 기준점으로만 두며, 폴백 포함 표시가 있는 결과는 모델 단독 성능으로 읽지 않는다. `—`는 해당 차트의 미측정이다.

### Agents’ Last Exam v1

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Terra | 55.9% / $0.16 | 57.6% / $0.29 | 57.2% / $0.39 | 58.5% / $0.66 | 60.0% / $1.01 |
| GPT-6.1 Sol | 52.4% / $0.7 | 53.8% / $1.31 | 55.3% / $1.45 | 56.5% / $1.45 | 58.6% / $2 |
| GPT-6 Astra | 53.4% / $3.55 | 57.6% / $4.82 | 57.8% / $5.15 | 58.3% / $5.91 | 59.3% / $7.24 |
| GPT-6 Luna | 36.3% / $0.022 | 46.8% / $0.093 | 43.6% / $0.087 | 47.9% / $0.093 | 50.9% / $0.14 |
| GPT-5.6 Terra | 40.2% / $0.59 | 42.6% / $0.84 | 46.6% / $1.72 | 48.5% / $2.5 | 50.7% / $3.58 |
| Claude Opus 5.5 | — | — | — | — | 63.2% / $8.82 |

Terra `medium`은 직전 Terra보다 +15.0%p, 비용은 34.5%다. Astra `medium`과 표시 점수 57.6%가 같고 작업당 비용은 6.0%다. 이는 토큰 단가 1/10과 다른 비율이다. Terra `high`는 `medium`보다 낮고 비싸며 원인은 미공개다.

### MMMU-Pro (Vision)

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Terra | 83.7% / $0.0038 | 84.6% / $0.0041 | 85.0% / $0.0045 | 85.4% / $0.0055 | 85.5% / $0.012 |
| GPT-6.1 Sol | 84.0% / $0.0076 | 84.7% / $0.0079 | 85.8% / $0.0088 | 85.8% / $0.01 | 86.3% / $0.013 |
| GPT-6 Astra | 85.3% / $0.038 | 85.3% / $0.039 | 86.4% / $0.044 | 86.5% / $0.051 | 86.7% / $0.065 |
| GPT-6 Luna | 73.5% / $0.00049 | 75.1% / $0.00061 | 76.5% / $0.00074 | 77.9% / $0.00095 | 79.9% / $0.0021 |
| GPT-5.6 Terra | 74.9% / $0.011 | 76.4% / $0.012 | 77.5% / $0.014 | 78.7% / $0.02 | 81.7% / $0.079 |

Terra `medium` 84.6%는 Sol `medium` 84.7%와 CI 없는 동급 기준 안이고 비용은 약 52%다. Vision 이해 평가를 desktop workflow 성공률로 대체하지 않는다.

### OSWorld 2.1, offline set

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Terra | 53.8% / $0.36 | 66.7% / $0.5 | 68.7% / $0.51 | 71.3% / $0.62 | 74.2% / $1.19 |
| GPT-6.1 Sol | 60.9% / $0.38 | 73.5% / $0.65 | 75.5% / $0.9 | 75.9% / $0.95 | 78.0% / $1.15 |
| GPT-6 Astra | 63.3% / $2.32 | 75.4% / $4.37 | 78.3% / $5.76 | 79.0% / $6.6 | 80.9% / $8.17 |
| GPT-6 Luna | 7.5% / $0.02 | 26.3% / $0.079 | 39.7% / $0.14 | 44.6% / $0.19 | 55.5% / $0.3 |
| GPT-5.6 Terra | 24.1% / $0.44 | 27.4% / $0.59 | 37.7% / $1.19 | 48.4% / $2.25 | 57.1% / $4.76 |
| Claude Sonnet 5.5 | 57.8% / $0.68 | 65.9% / $0.93 | 73.3% / $1.39 | 81.0% / $2.22 | 83.9% / $5.74 |

이전 보고서의 OSWorld 2.0과 별도 비교 단위다. Terra `high`는 `medium`에서 $0.01를 더 써 +2.0%p이고, `max`는 Sol `max`보다 낮고 비싸다. Sol `medium` 73.5%·$0.65는 Terra `xhigh` 71.3%·$0.62보다 $0.03에 +2.2%p다. 까다로운 화면 작업은 Terra effort를 끝까지 올리기 전에 Sol을 비교한다.

### Factual error rate on difficult prompts

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Terra | 16.7% / $0.024 | 10.1% / $0.029 | 7.7% / $0.036 | 5.0% / $0.05 | 4.3% / $0.12 |
| GPT-6.1 Sol | 14.7% / $0.048 | 12.0% / $0.056 | 6.6% / $0.079 | 5.5% / $0.099 | 4.4% / $0.12 |
| GPT-6 Astra | 13.3% / $0.26 | 9.7% / $0.29 | 5.9% / $0.43 | 4.6% / $0.55 | 4.2% / $0.66 |
| GPT-6 Luna | 44.3% / $0.0025 | 31.2% / $0.0035 | 27.6% / $0.0047 | 24.5% / $0.0061 | 18.4% / $0.013 |
| GPT-5.6 Terra | 53.6% / $0.055 | 51.5% / $0.061 | 41.1% / $0.078 | 33.9% / $0.11 | 22.3% / $0.25 |

오류 유도 내부 평가의 오류율이다. 일반 사용 환각률·AA-Omniscience와 다르다. 모델군 계산에는 `100 − 오류율`을 넣었다. Sol 수치가 9월 출시 차트와 달라 이전 표를 덮어쓰거나 직접 증감을 계산하지 않았다.

### Terminal-Bench 4.0

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Terra | 24.8% / $0.24 | 35.8% / $0.46 | 41.8% / $0.65 | 46.4% / $0.99 | 50.3% / $1.84 |
| GPT-6.1 Sol | 47.1% / $0.76 | 52.7% / $1.02 | 53.0% / $1.28 | 53.4% / $1.28 | 55.9% / $1.98 |
| GPT-6 Astra | 50.6% / $4.93 | 54.4% / $6.06 | 58.1% / $7.18 | 57.9% / $7.45 | 58.2% / $10.34 |
| GPT-5.6 Terra | — | — | — | — | 21.5% / $5.25 |
| Claude Sonnet 5.5 | 20.0% / $0.62 | 28.8% / $0.68 | 43.0% / $1.46 | 61.5% / $4.34 | 70.6% / $10.44 |

Terra `max` 50.3%·$1.84는 Sol `medium` 52.7%·$1.02보다 낮고 비싸다. 공식 본문도 복잡한 코딩에 Sol·Astra를 계속 권한다. AA 표준·Codex·Vals와 같은 비용 frontier로 합치지 않는다.

### Terminal-Bench-Science 0.1

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| GPT-6.1 Terra | 24.3% / $0.47 | 34.3% / $0.95 | 39.7% / $1.24 | 43.4% / $1.72 | 58.3% / $4.15 |
| GPT-6.1 Sol | 43.7% / $1.79 | 47.6% / $2.34 | 51.1% / $2.76 | 53.7% / $2.89 | 57.0% / $5.47 |
| GPT-6 Astra | 55.4% / $11.41 | 57.4% / $12.34 | 62.0% / $14.95 | 60.9% / $15.76 | 68.1% / $23.8 |
| Claude Opus 5.5 w/ fallbacks | — | — | — | — | 63.3% / $23.21 |

Terra `max` 58.3%·$4.15는 Sol `max` 57.0%·$5.47을 지배한다. Opus 5.5의 폴백 포함 63.3%와는 표시 정밀도에서 5.0%p 차이이고 비용은 17.9%다. 낮은 비용의 시작점 Sol `xhigh` 53.7%·$2.89, 그다음 Terra `max`, 품질 우선 Astra `high`·`max`를 별도 비교한다.

### 비용 대비 성능 주장

ALE의 Terra `max` $1.01는 Opus 5.5 $8.82의 11.5%(약 1/8.7)다. 공식 본문의 “약 1/9”과 부합하지만 Opus의 fallback 세부 조건은 이 차트에 표시되지 않았다. 타사 값은 OpenAI 모델군 계산에서 제외했다. 공식 6종의 모델군·Terra 단독 곡선 12개를 `frontier.py`로 계산했으며, 모델군 결과와 최종 판단 차이는 [[AI/gpt/gpt-model-selection|선택 가이드]]에 적었다.

## 3. 공식 사례와 초기 테스터 평가

별도 고객별 정량 평가는 미확보(2026-10-27). 출시 페이지의 예시는 제안서 작성, 도면 해석, 양식 입력, 영상 편집이다. 활용 예시를 독립 성공률로 해석하지 않는다.

## 4. 종합 지수: effort별 성능과 비용

[AA 모델 페이지](https://artificialanalysis.ai/models/gpt-6-1-terra)의 공개 페이지 데이터에서 추출했다(2026-10-27). Intelligence Index v4.3.2는 아래 구성 평가 10개를 포함한다. 비용은 지수의 가중 평균 작업당 비용이며, 출력은 평가 전체 토큰이다. 모델별 fallback 여부·전체 반복 수·지수 CI는 미공개 범위로 남겼다.

| effort | AA 지수 | 작업당 비용 | 평가 전체 출력(M tokens) | 첫 답변 토큰(초) |
| --- | --- | --- | --- | --- |
| [`none`](https://artificialanalysis.ai/models/gpt-6-1-terra-non-reasoning) | 33.49 | $0.1069 | 8.28 | 1.07 |
| [`low`](https://artificialanalysis.ai/models/gpt-6-1-terra-low) | 36.21 | $0.0546 | 7.88 | 1.29 |
| [`medium`](https://artificialanalysis.ai/models/gpt-6-1-terra-medium) | 41.32 | $0.0953 | 14.48 | 1.65 |
| [`high`](https://artificialanalysis.ai/models/gpt-6-1-terra-high) | 43.87 | $0.1343 | 22.51 | 5.66 |
| [`xhigh`](https://artificialanalysis.ai/models/gpt-6-1-terra-xhigh) | 45.36 | $0.1937 | 40.82 | 17.50 |
| [`max`](https://artificialanalysis.ai/models/gpt-6-1-terra) | 48.11 | $0.4035 | 128.15 | 133.64 |

AA가 측정한 출력 속도는 약 90.9 tokens/s다. 전체 과제 완료 시간과 첫 토큰 지연을 혼동하지 않는다. `max`의 첫 답변 토큰 지연은 약 134초다.

### 구성 평가

각 칸은 `점수 / 해당 평가의 작업당 USD`다. Elo·지수 이외는 %. GDP.pdf는 All-pass, AA-Omniscience는 별도 지수다. 가중 평균 비용을 구성 평가에 재사용하지 않았다.

| 평가 | `none` | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- | --- |
| GDPval-AA v2.1 | 1286.51 / $0.0919 | 1204.16 / $0.0444 | 1325.12 / $0.1058 | 1353.15 / $0.1602 | 1415.29 / $0.2565 | 1476.05 / $0.5020 |
| AA-Briefcase v1.1 | 1227.40 / $0.2202 | 1029.93 / $0.0848 | 1190.59 / $0.1837 | 1263.50 / $0.2756 | 1332.90 / $0.4059 | 1401.68 / $0.8078 |
| AutomationBench-AA | 51.04 / $0.0875 | 56.25 / $0.0783 | 57.80 / $0.0957 | 58.46 / $0.1082 | 59.93 / $0.1276 | 60.17 / $0.1853 |
| Terminal-Bench 4.0 | 26.77 / $0.3788 | 15.15 / $0.1066 | 32.32 / $0.2757 | 41.92 / $0.4375 | 46.46 / $0.6570 | 55.56 / $1.4853 |
| SciCode | 47.80 / $0.0037 | 52.43 / $0.0037 | 51.62 / $0.0052 | 51.62 / $0.0080 | 53.36 / $0.0151 | 55.09 / $0.0732 |
| HLE | 21.13 / $0.0010 | 35.82 / $0.0030 | 40.22 / $0.0072 | 43.28 / $0.0136 | 43.74 / $0.0287 | 46.25 / $0.0954 |
| GDP.pdf | 23.20 / $0.1645 | 25.60 / $0.1644 | 28.40 / $0.1667 | 28.00 / $0.1712 | 26.60 / $0.1823 | 28.60 / $0.2352 |
| CritPt | 4.86 / $0.0078 | 15.14 / $0.0094 | 21.43 / $0.0185 | 25.71 / $0.0328 | 26.57 / $0.0646 | 28.00 / $0.2308 |
| AA-Omniscience | 3.85 / $0.0002 | 23.72 / $0.0008 | 27.10 / $0.0016 | 28.38 / $0.0030 | 28.70 / $0.0076 | 29.78 / $0.0381 |
| AA-LCR v1.1 | 67.67 / $0.0946 | 81.00 / $0.0949 | 80.67 / $0.0953 | 82.33 / $0.0959 | 81.67 / $0.0971 | 82.67 / $0.1026 |

### 모델군 기준점

같은 날·같은 AA 지수 데이터다. 비교 모델마다 최상위 effort만 골라 우열을 확정하지 않고, 선택 가이드에서 전체 곡선을 계산했다.

| 설정 | AA 지수 | 작업당 비용 |
| --- | --- | --- |
| GPT-6 Astra (Max) | 52.67 | $3.2575 |
| GPT-6 Luna (Max) | 38.12 | $0.0678 |
| GPT-6.1 Sol (Medium) | 47.78 | $0.2137 |
| GPT-6.1 Sol (Low) | 42.08 | $0.1308 |
| GPT-6.1 Sol (High) | 50.24 | $0.3191 |

## 5. 코딩 벤치마크

### AA Coding Agent Index v2.0 — Codex

[AA 공개 데이터](https://artificialanalysis.ai/agents/coding-agents), 2026-10-27. FrontierCode 1.1 Main 100과제, Terminal-Bench 4.0 66과제, SWE-Atlas-QnA-AA 124과제의 3회 실행 평균을 같은 가중치로 결합한다. 과거 v1.5와 구성·점수가 달라 직접 증감을 계산하지 않는다.

Terra는 Codex 0.163.0이며 fallback·hard stop은 0건이다. `xhigh` 기록은 총 869회로 다른 설정 870회보다 1회 적다. CI는 미확보. 점수는 완전 해결률이 아닌 구성 평가 평균이다.

| effort | 지수 | 작업당 비용 | 평균 시간(분) | 평균 output tokens | 평균 steps |
| --- | --- | --- | --- | --- | --- |
| none | 39.22 | $0.4543 | 9.54 | 13,906 | 81.51 |
| low | 34.86 | $0.1988 | 6.32 | 8,679 | 42.75 |
| medium | 42.05 | $0.3950 | 10.18 | 18,597 | 58.00 |
| high | 46.28 | $0.5440 | 12.65 | 26,971 | 66.78 |
| xhigh | 48.22 | $0.6908 | 16.36 | 36,527 | 71.96 |
| max | 48.10 | $1.2404 | 26.15 | 72,966 | 100.43 |

Terra 단독 규칙 참고값은 Daily=Hard `high`다. `xhigh`는 최고점이지만 `high`와 동급 기준 안이며, `max`는 더 낮고 비싸다. Sol `max` 54.13·$1.5046, Astra `max` 54.66·$7.0362는 각각 Codex 0.154.0, 0.151.0~0.153.4로 측정됐다. 같은 harness 버전으로 맞추지 못해 Terra와 합친 frontier를 만들지 않았다.

### Terminal-Bench 4.0

Terra `max`는 OpenAI 50.3%, AA 표준 평가 55.56%, AA Codex 48.48%, Vals 49.49%다. 같은 모델·effort라도 harness·예산이 다르므로 별도 결과다. AA 표준 평가에서 Terra `max`는 $1.4853이며 Sol `xhigh` 54.04%·$1.0265보다 비싸다.

### 초판 시점의 코딩 자료 공백

[CursorBench 4.0](https://cursor.com/cursorbench)의 확인 가능한 표에는 Terra 6.1이 없었다(2026-10-27). DeepSWE·VulcanBench·MacroscopeBench의 신규 결과는 이번에 확보하지 못했다. 미측정을 낮은 성능으로 처리하지 않는다. 11월 10일 VulcanBench·MacroscopeBench의 결과를 확보했으며 14절에 추가했다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### 전문 업무 — Vals

[Vals 출시 평가](https://www.vals.ai/models/openai_gpt-6.1-terra), OpenAI API `max`, 128K 출력 한도, 2026-10-27 확인. Vals Index v2.2는 60.17%, 테스트당 $2.92다. Finance Agent v2.1 55.96%, Legal Research 25.96%, Tax Agent 15.17%, HLAB-Vals-1.1 1.67%를 기록했다. Vals는 법률·세무에서 사실로 뒷받침되는 결론에도 확답하지 않아 필요한 진술을 놓치는 사례를 설명했다. 평가별 CI·반복 수·fallback 상세는 미확보다.

[Excel Modeling Benchmark v1.1](https://www.vals.ai/benchmarks/emb-v1-1)은 Terra 73.33%·$0.56/테스트, Sol 71.09%·$1.14다. Excel 재무 모델 작성은 Terra의 별도 비용 우위 후보이며, 일반 금융 리서치의 약점을 모든 재무 작업에 확대하지 않는다. 해당 표의 모델별 실행 조건·오차를 확인한 뒤 도입한다.

### 문서·업무 자동화

AA 표의 Terra `medium` GDP.pdf 28.4%·$0.1667은 Sol `high` 32.0%·$0.3494보다 싸지만 3.6%p 낮다. AutomationBench-AA `medium` 57.80%·$0.0957도 Sol `medium` 62.57%·$0.1963보다 낮다. 기존 품질 하한을 유지해야 하는 업무는 Sol을 유지한다.

### 사실성

| effort | AA-Omniscience 정확도 | 환각률 |
| --- | --- | --- |
| `none` | 44.03% | 71.80% |
| `low` | 47.75% | 46.00% |
| `medium` | 49.38% | 44.02% |
| `high` | 49.97% | 43.14% |
| `xhigh` | 49.62% | 41.52% |
| `max` | 49.13% | 38.04% |

환각률 분모는 모르는 질문이다. 전체 답변의 오류율이 아니며, OpenAI 내부 오류 유도 평가와도 다르다. AA 출시 분석은 직전 Terra `max` 대비 정확도 약 +2%p·환각률 −50%p를 보고했다.

### 글쓰기·computer use

OSWorld 2.1 공식 effort별 점수·비용은 2절에서 확보했다. 독립 글쓰기 effort sweep과 독립 computer use 비용 곡선은 초판에 미확보였다(2026-10-27). 글쓰기·장기 세션·ALE의 11월 10일 후속 확인은 14절을 따른다. 벤더 수치만으로 창작·장문 글쓰기나 무인 컴퓨터 작업의 기본값을 교체하지 않는다. 입력 자료에 기반한 짧은 글과 저장 결과를 확인할 수 있는 화면 조작부터 비교한다.

## 7. 공식 effort 가이드

[GPT-6 guide](https://developers.openai.com/api/docs/guides/latest-model)는 Terra를 `medium`에서 시작하고 품질 개선이 시간·토큰 증가를 정당화할 때 올리도록 안내한다. 직전 Terra와 같은 effort·대표 이미지·workflow로 비교하라고 권한다.

| effort | 확인한 의미·용도 |
| --- | --- |
| `none` | 추론을 끌 수 있음. AA에서는 `low`보다 작업당 비용이 커지는 경우가 있어 최저 비용으로 가정하지 않음 |
| `low` | 지연시간·비용을 줄이는 선택지 |
| `medium` | 공식 시작점·API 기본값 |
| `high` | 어려운 코딩 등에서 품질 개선을 검증하며 비교 |
| `xhigh`·`max` | 추가 시간·토큰을 감수할 가치가 있는지 과제별 확인. 기본값으로 올리지 않음 |

Terra 전용 최소 출력 예약량, 대화 중 effort 변경의 cache 영향은 미확보다. Codex UI의 `ultra`를 API effort 목록에 추가하지 않는다.

## 8. Safeguard·호환성·운영상 변경

[System Card](https://deploymentsafety.openai.com/gpt-6-1-terra)는 Cyber Critical, Biological/Chemical High, AI Self-Improvement High 미만으로 취급하며 Sol·Astra와 같은 safeguard stack을 적용한다고 설명한다. 거절이 나오면 effort를 올리기 전에 원인을 확인한다. 같은 stack이라는 사실이 이전 모델의 개별 거절률을 그대로 뜻하지는 않는다.

Tool 호출은 Responses API를 사용한다. `none` 지원 여부가 Sol과 다르므로 모델 ID만 교체하는 이전은 피한다. ZDR·지역별 지원, 현재 Codex 기본 effort, Fast 구독 배수는 초판에는 미확보였고 11월 10일 아래 범위에서 보강했다.

- [공개 Codex catalog](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json)와 로컬 Codex 0.167.0의 11월 10일 캐시는 Terra 기본 effort를 `low`, 선택지를 `low`·`medium`·`high`·`xhigh`·`max`·`ultra`로 표시한다. `ultra`는 자동 위임을 더하는 Codex 단계다. 공식 API의 기본값 `medium`과 구분한다. 이 로컬 관찰을 모든 client의 기본값으로 일반화하지 않는다([Codex 모델 문서](https://learn.chatgpt.com/docs/models)).
- [공식 Codex 가격 문서](https://learn.chatgpt.com/codex/pricing)는 Terra를 Plus·Pro·Business·Enterprise·Edu의 Work·Codex에서 제공하고 일반 Chat에서는 제공하지 않는다고 명시한다. Plus·Standard Business의 5시간 메시지 범위는 Terra 35~285, Sol 15~160이다. 작업 크기에 따른 범위이며 고정 메시지 배수가 아니다. Standard 구매 credit은 100만 토큰당 입력 25·캐시 1.25·출력 125 credit으로 Sol의 절반이다. 포함 한도 자체는 바뀌지 않는다.
- [공식 Speed 문서](https://learn.chatgpt.com/docs/agent-configuration/speed)는 Terra Fast의 포함 사용량 배수를 2.5배, 구매 credit·Enterprise 종량제를 2배로 명시한다. Ultrafast 지원 모델은 Sol·Astra다. API Fast 가격 2배와 구독 포함량 배수를 구분한다.
- [공식 데이터 문서](https://developers.openai.com/api/docs/guides/your-data)는 Terra의 지역 지원을 US·EU로 한정하며, EU Standard·Flex·Batch·Fast를 지원한다. UAE inference residency는 지원하지 않는다. ZDR은 승인·endpoint·기능 제약이 있고, background mode와 extended prompt caching 등 예외를 확인해야 한다. 지역 지원을 Terra 전용 무조건 ZDR 보장으로 읽지 않는다.

## 9. 사용자 반응

2026-10-27(D+1) 확인. [HN 본문](https://news.ycombinator.com/item?id=50248124)은 조회 시 566점·353댓글이었다. 낮은 비용의 화면 조작·기술 문서용이라는 기대와, 코딩에서는 Sol보다 선택 이유가 약하다는 반응이 함께 있었다. 출시 직후의 자기선택 표본이며 성능 수치로 일반화하지 않는다.

### 9.1 Ted Sanders의 모델 선택 설명과 한계

[원 댓글](https://news.ycombinator.com/item?id=50249160)은 OpenAI 직원이라고 밝힌 `tedsanders`(Ted Sanders)의 2026-10-26 발언이다. 2026-10-28에 원문과 이어지는 답글을 확인했다. **벤더 관계자의 정성 설명이며, 독립 벤치마크나 모든 작업의 성능 순위는 아니다.**

- Sanders는 모델이 커질수록 대체로 성능·신뢰도·희귀 사실의 회수 능력이 높고 토큰 단가도 높아진다고 설명했다. `Luna < Terra < Sol < Astra`는 일반적인 선택의 출발점이다.
- 모델 성능은 다차원적이다. 나중에 학습한 모델의 데이터·기법·아키텍처 차이 때문에 작은 최신 모델이 일부 작업에서 큰 이전 모델보다 나을 수 있다고 설명했다. 모델 등급·버전 번호를 모든 작업에서의 일렬 순위로 읽지 않는다.
- Terra는 기술 커뮤니케이션에서 Sol·Astra보다 나을 **가능성**, vision·computer use에서는 비슷하면서 훨씬 빠를 가능성을 제시했다. 나머지 대부분의 작업에서는 다소 약하다는 평가다. 이를 일반 코딩·지식 질의의 동급 근거로 확대하지 않는다.

| 선택 기준 | Sanders가 제시한 일반적인 출발점 |
| --- | --- |
| 품질을 최우선 | Astra |
| 비용도 고려 | Sol |
| 비용에 매우 민감 | Terra·Luna |

API 개발자에게 Terra는 Sol보다 저렴하면서 Luna보다 높은 능력이 필요한 중간 선택지라는 설명이다. 구독자에게는 큰 변화라기보다, 사용량 한도에 닿을 때의 여유·더 명확한 의사소통·빠른 computer use를 위한 선택지로 설명했다. 실제 구독 사용량 배수를 제시한 것은 아니다.

**모델 크기, reasoning effort, multi-agent 수는 서로 다른 조절 축**이라는 설명도 덧붙였다. 이를 하나의 지능 단계로 합치면 비용·능력·실행 방식의 차이를 사용자가 알기 어려워진다는 취지다. [버전 번호에 관한 답글](https://news.ycombinator.com/item?id=50250804)은 번호가 출시 순서·다른 출시와의 관계·개선 폭을 함께 표현하며, 같은 세대끼리 학습 데이터·성격의 유사성이 있을 수 있다고 설명한다. 번호만으로 모델 크기나 작업별 우열을 확정하지 않는다.

### 기술 문서에서는 일반 권고를 유보

[기술 문서 질문에 대한 답글](https://news.ycombinator.com/item?id=50250664)에서 Sanders는 예산·문서 종류가 불명확하고 충분히 테스트하지 않아 특정 모델을 추천하기 어렵다고 답했다. Terra가 더 읽기 쉬운 문장을 쓸 수 있지만, Astra는 버그·오류 지적, 드문 언어·상황, 긴 문서 작성 지침 준수에서 유리할 수 있다는 가설이다. “Terra가 기술 문서를 가장 잘 쓴다”는 검증 결과가 아니다.

[이어지는 설명](https://news.ycombinator.com/item?id=50252944)은 본인이 아는 주제에서 선호하는 결과를 고르는 것과, 다른 사용자·언어·문서 형식에도 일반화되는 우위를 입증하는 것은 다르며 이를 판단할 데이터가 없다고 명확히 했다. 따라서 기술 문서는 가독성·기술 정확도·지침 준수·수정 부담을 나눠 같은 입력으로 비교한다. 이 확인 기준은 이 보고서의 운영 해석이다.

[독자 답글](https://news.ycombinator.com/item?id=50251253)은 실제 데이터의 쉬운·어려운·드문 사례로 자체 평가를 만들고 오류·비용·지연시간을 비교하자고 제안했다. 다른 독자들은 개인 사용자에게 매번 평가·모델 선택을 요구하는 부담을 지적했다. 이 보고서는 그 부담을 고려해 범용 Sol 기본값을 유지하고, Terra는 검증 가능한 목적별 경로로 둔다.

### 9.2 그 밖의 초기 반응


같은 날 `agent-browser`의 일반 브라우저 창으로 재조회해 [GeekNews 출시 글](https://news.hada.io/topic?id=36059)의 본문·metadata·댓글을 확인했다. 조회 시 9점·댓글 1개였으며, 댓글은 GN⁺가 HN 의견을 요약한 내용이다. 별도의 국내 사용자 후기나 HN과 독립된 표본으로 세지 않는다.

[Reddit 출시 토론](https://www.reddit.com/r/codex/comments/1xg4eqq/introducing_gpt61_terra/)의 본문과 화면에 로드된 댓글도 읽었다(조회 시 댓글 396개 표시). 전체 댓글을 전수 확인하지 않았다.

- [RayKam](https://www.reddit.com/r/codex/comments/1xg4eqq/comment/19rozkpmb9mkg/)은 Sol보다 조금 저렴하고 약한 중간 모델보다 더 강하고 빠른 flagship을 원한다며 모델의 위치에 의문을 제기했다. 사용 비교 실측이 없는 선호 의견이다.
- [Careless_Visit7021](https://www.reddit.com/r/codex/comments/1xg4eqq/comment/19rp2rjwxh6rm/)은 Terra `medium`과 Sonnet의 코드 수정에서 모두 테스트 19개를 통과했으나, Terra가 빈 목록과 미변경 상태를 구별하고 하위 호환성 문제를 짚었다고 보고했다. 토큰은 54K 대 약 95K라고 적었다. 비교 Sonnet 버전·effort와 원본 patch·harness를 확인하지 못한 단일 사례이므로 일반 성능 근거로 쓰지 않는다.

Reddit 상단의 GPT 생성 댓글 요약은 독립 사용자 의견으로 집계하지 않았다. Lobsters는 Browser Use Chrome 확장으로 [검색 화면](https://lobste.rs/search?q=GPT-6.1+Terra&what=stories)과 `Terra` 재검색에 접근했다. 모델명 검색은 구두점·짧은 검색어를 제거해 무관한 과거 글만 표시했고, `Terra`는 68개 결과 중 표시된 최신 글이 10월 15일이었다. 확인한 검색 화면에서는 관련 출시 글·댓글을 찾지 못했다. 사이트 전체에 글이 없다고 단정하지 않는다. X 직접 원문은 미확보다.

## 10. 목적별 effort 운영안

Terra에 한정한 운영안이다. 모델군 선택은 [[AI/gpt/gpt-model-selection|모델·effort 선택 가이드]]를 따른다. 참고값은 AA 단독 10개·Codex v2.0·공식 차트 6개의 단독 곡선에서 계산했다.

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `medium`(범위가 정해진 수정) | 테스트 실패·요구사항 누락 시 `high`, 이후 Sol 비교 | 벤더 가이드·비용 외 제약: Codex 참고값 `high`보다 낮게 시작하되 명확한 검증 조건을 둠 |
| 장기 자율 코딩·대규모 저장소 | 근거 부족, Sol 유지 | Terra를 쓰면 `high` 별도 평가 | Codex 참고값 Daily=Hard `high`; 대규모 저장소 전용 근거 부족 |
| 터미널·환경 구축 | `medium`(검증 가능한 간단한 과제) | `high` → `xhigh`, 어려운 과제는 Sol | AA 표준 단독 Daily `medium`·Hard `xhigh`, Codex는 `high` |
| 코드 리뷰 | `high` | 미탐지가 확인되면 6.2 Astra `high`, 잡음이 문제면 6.1 Sol `high`. 저장소 전체 탐색·수정에는 쓰지 않는다 | Frontier Review `high` 2.78개·$0.16, `medium` 2.40개·$0.12. Macroscope F1 82.3 대 81.2, critical recall 54.8% 대 50.0%. SNR 3.45는 Sol `high` 6.93보다 낮다. Bug Hunt는 `high` 9.7/105로 전체 수정에 부족하다 |
| 문서·리서치·보고서 산출물 | `medium`(초안) | 근거·인용 누락 시 `xhigh`보다 Sol을 먼저 비교 | Terra 단독 GDPval·Briefcase는 `medium`/`xhigh`이나 모델군 품질 하한 미달 |
| 긴 문서·다수 PDF 종합 | `medium` | 전체 기준 누락 시 6.2 Sol `xhigh` | GDP.pdf v1.1 `medium` 41.8%·$0.037, `max` 42.6%·$0.139. effort를 올려도 이득이 작다 |
| 사실 정확성이 중요한 질의 | Sol 유지 | 입력 자료 기반의 제한된 비교는 Terra `medium` → `xhigh`+외부 검증 | 벤치마크 충돌: AA-Omniscience v1.1 단독 `low`/`xhigh`, 공식 오류 유도 단독 `medium`/`xhigh`다. 오류율과 지식 회수 능력을 구분한다 |
| 글쓰기 | `low`(제공 자료 기반 대본 초안) | 독자·문체·기술 정확도 기준 미달 시 기존 글쓰기 모델 비교 | ToneBench 10개 대본×5회에서 전 effort Elo 범위 겹침. 단독 규칙 `max` 대신 평가자의 `low` 선택을 채택. 일반 기술 문서는 같은 입력으로 별도 검증 |
| 업무 자동화·도구 사용 | `medium`(결과 검증 가능) | assertion 실패 시 Sol, 비용 실험은 `xhigh` | 단독 AA `medium`/`xhigh`, ALE v1 Daily=Hard `medium`. SaaS 자동화의 기존 품질 하한은 Sol |
| computer use | `high`(결과 검증 가능한 작업) | 오류 반복 시 Sol `medium` → `high`·`max`, Terra 안에서는 `xhigh` 비교 | 공식 OSWorld 2.1 단독 Daily `high`·Hard `xhigh`. 독립 검증은 대기 |
| 장기 도구 세션·역할 분리 | 비용 우선이면 `medium` 자체 평가 | 미완료가 남으면 6.3 Astra `medium` | Agent Arena 12월 23일 IPS `medium` 6.7·$0.18, `max` 13.6·$0.97. `max`는 6.3 Astra `medium` 21.1·$0.79에 지배당한다 |
| 복합 추론·설계 | Sol 유지 | Terra 비용 실험은 `medium` → `high` | 새 AA Index v5.0.1 단독 `medium`/`xhigh`(+최후 `max`), 모델군에서는 Terra `max`가 Sol `xhigh`에 지배당함. 종합 지수·공식 시작점 채택 |
| 대량·단순·자동 검증 처리 | `low` 또는 `medium` | Luna에서 검증 실패가 반복될 때 Terra `medium` 비교 | Luna는 더 저렴함. Terra를 일괄 대체 기본값으로 두지 않음 |

### 운영 규칙

1. 같은 입력·effort·검증 기준으로 이전 모델과 비교한다. 모델 간 같은 effort 이름을 같은 추론량으로 가정하지 않는다.
2. 실패한 작업을 다시 실행하는 정책의 실제 승격률·조건부 비용·검증 비용을 기록한다. 벤치마크 실패율로 기대 비용을 추정하지 않는다.
3. 범용 작업의 `max`는 자동 승격 단계에 두지 않는다. 지수·Codex에서 상위 모델 또는 낮은 effort에 지배당한다. 과학 연구는 예외로 Sol `xhigh` 이후 Terra `max`를 비교한다. VulcanBench의 23과제 재구현도 Terra `max` 예외 후보지만, Sol `high`가 같은 23/23을 더 싸게 달성해 범용 승격 순서는 바꾸지 않는다.
4. timeout·환경 권한·출력 잘림은 원인부터 고친다. 실제 저장 결과와 완료 보고를 따로 확인한다.

공식 차트의 Terra 단독 추가 참고값은 ALE·MMMU-Pro Daily=Hard `medium`, OSWorld 2.1 `high`/`xhigh`, 오류 유도 평가 `medium`/`xhigh`, Terminal-Bench 4.0 `medium`/`xhigh`, 과학 연구 `high`/`xhigh`(+최후 `max`)다. 과학에서는 기존 Sol `xhigh`의 53.7% 품질 하한에 Terra `high`·`xhigh`가 못 미치므로, 실무 승격 후보는 58.3%의 `max`로 한정한다. 이는 품질 요구를 반영해 단독 규칙 참고값과 다르게 판단한 것이다.

## 11. 해석상 한계

- 공식 차트 6종은 Browser Use Chrome 확장으로 확보했다. CI·반복 수·상세 harness·예산·표시되지 않은 fallback 처리는 미확보다. 모든 결론을 벤더 자체 측정 범위로 한정한다. 차트 간 같은 모델의 점수가 달라도 버전·문항·harness 차이를 복원하기 전에는 성능 변화로 읽지 않는다.
- AA 지수 구성 평가의 세부 harness·예산·반복 수를 전부 복원하지 못했다. 공개된 동일 평가 단위 안에서만 계산했다.
- CAI는 Codex 버전 차이 때문에 Terra 단독 곡선만 계산했다. v1.5와 v2.0, AA 표준 Terminal-Bench와 Codex 결과를 혼합하지 않았다.
- Elo는 비교 집단과 시점에 따라 달라진다. 이전 보고서와 점수 차를 모델 개선으로 해석하지 않는다.
- fallback·거절 상세가 없는 지식 업무 평가는 단독 모델 성능과 서비스 구성을 완전히 분리하지 못했다. 종합 지수와 구성 평가를 별도 승리로 세지 않는다.
- Sanders의 기술 커뮤니케이션 평가는 정성 의견이고, 본인도 기술 문서의 일반화·통계적 우위를 판단할 데이터가 없다고 밝혔다. 이 의견만으로 글쓰기 기본값이나 effort 권장을 바꾸지 않았다.
- 초판에는 독립 글쓰기·장기 세션·리뷰·computer use 비용 근거가 부족했다. 14절의 새 리뷰·글쓰기·Agent Arena·ALE는 각자의 평가 조건에서만 이 공백을 일부 채운다. 커뮤니티는 D+1 자기선택 표본이다. GeekNews 댓글은 HN 요약과 중복되며, Reddit은 로드된 일부 댓글만 확인했다.

## 12. 갱신 대기 자료

2026-11-10(D+15)에 전 행을 재조회했다. 권장 기간(11월 2~9일)보다 하루 늦은 갱신이다. 다음 실행은 아래 남은 공백의 게시·접근 해소, 가격 변경 또는 같은 모델군 신규 모델 출시 시 재계산이다. 접근 실패는 미게시 판정이 아니다.

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| 공식 차트 점수·작업당 비용 | computer use·시각 작업·과학 | 초판 6종·143개 표시값 보존. 재조회는 Defuddle 403, 실제 Chrome 한국어 redirect 후 500으로 변경 여부 확인 못 함 | 2026-11-10 |
| 공식 CI·반복 수·harness·예산·fallback 상세 | computer use·시각 작업·과학 | System Card 재확인. 출시 성능 차트의 상세는 위 접근 실패로 미확보 | 2026-11-10 |
| 독립 OSWorld 2.1·Agents’ Last Exam 버전별 결과 | computer use | ALE owner·실제 Chrome에서 v1.1, Codex Terra max Pass Rate 41.8%·Score 69.8% 확인. 비용곡선 미확보. OSWorld 조회 범위에서는 Terra 2.1 비교 곡선 미확보 | 2026-11-10 |
| DeepSWE·VulcanBench·MacroscopeBench·CursorBench | 코딩·리뷰 | Vulcan v4 5 effort·Macroscope low/medium/high 확보. DeepSWE·CursorBench 조회 표에서는 Terra 6.1 행을 확인 못 함 | 2026-11-10 |
| 같은 Codex 버전의 Sol·Astra effort sweep | 장기 코딩 | AA CAI는 Terra 0.163.0·Sol 0.154.0·Astra 0.151.0~0.153.4 차이 유지. Vulcan은 Terra·Sol 0.159.0을 별도 비교 | 2026-11-10 |
| 독립 글쓰기·장기 세션 결과 | 글쓰기·역할 분리 | ToneBench 5 effort·Agent Arena max 행 확보. 장기 세션 effort 곡선은 미확보 | 2026-11-10 |
| Sanders의 기술 문서 일반 권고 유보에 대응하는 비교 평가 | 기술 문서 | HN 답글 재확인. ToneBench는 제공 자료 기반 YouTube 대본이며 일반 기술 문서 비교 공백은 유지 | 2026-11-10 |
| Vals CI·fallback·거절 상세 | 전문 업무 | 모델 요약과 Index·Finance·EMB·Legal·Tax·HLAB·Terminal-Bench 원문 확인. TB4 avg@3·SE·8시간 조건 확보, Terra별 CI·거절 건수·fallback 상세는 미확보 | 2026-11-10 |
| Codex 기본 effort·구독 배수·ZDR·지역 지원 | 운영 | 로컬 Codex catalog low, 공식 Fast 포함량 2.5배·credit 2배, US/EU 지역 지원 확인. ZDR은 일반 승인·기능 제약까지 확인, 계정별 적용 여부 미확인 | 2026-11-10 |
| GeekNews 본문·metadata·댓글 | 사용자 반응 | Defuddle 403 후 실제 Chrome 확인 완료. 10점·댓글 1개, GN⁺의 HN 요약 | 2026-11-10 |
| Reddit 출시 토론 원문 | 사용자 반응 | Defuddle로 본문·공개 댓글 추출. 실제 Chrome은 humanity challenge로 전체 댓글 확인 못 함. 초판 일부 댓글 snapshot 보존 | 2026-11-10 |
| Lobsters·X 원문 | 사용자 반응 | 실제 Chrome Lobsters 모델명 검색은 무관한 과거 글 1개. X Whats_AI 원문·ToneBench 연결 확인, 사이트 전체 관련 글 부재로 일반화하지 않음 | 2026-11-10 |
| [Bug Hunt Bench](https://bughunt.productcompass.pm/data/benchmark.json) | 코드 리뷰 인접·버그 탐색/수정 | **확인됨.** 전 effort 3회 평균·고정 Codex 0.159.0·Grok 4.7 blind judge·조기 종료·max 장문 할증 대조. 추가 반복·다른 저장소 재현은 미확보 | 2026-11-10; 원자료 갱신 2026-10-27 |

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-12-25 | 벤치마크 목록 보강 | 장기 도구 세션 Hard였던 `max`를 뺐다. Ramp SWE-Bench v2 `high`는 native harness 70.4%·$0.46으로 6.2 Sol 73.4%·$1.05에 가깝지만 bash harness에서는 60.6% 대 72.4%다. Codex에서의 비용 우선 코딩 후보로 한정한다 | [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.14절 |
| 2026-10-27 | 초판의 차단 출처를 `agent-browser` 일반 창으로 재조회 | GeekNews·Reddit 확인 범위 보강. 공식 차트는 500·Cloudflare로 미확보, Lobsters 관련 글 미확보. 수치·모델 권장 변경 없음 | [GeekNews](https://news.hada.io/topic?id=36059), [Reddit](https://www.reddit.com/r/codex/comments/1xg4eqq/introducing_gpt61_terra/), 9·11·12절 |
| 2026-10-27 | Browser Use Chrome 확장으로 공식 차트 6종·Lobsters 재조회 | 143개 점수·비용 표시값, 공식 모델군·Terra 단독 12개 단위 계산. 검증 가능한 computer use Terra `medium` → `high`, 과학 승격에 Terra `max` 추가 | 2·10절, [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.7절 |
| 2026-10-28 | HN 모델 선택 설명·후속 답글 보강 | 모델 크기·effort·multi-agent 수 구분, API·구독 관점과 기술 문서 권고 유보를 추가. 벤치마크 수치·목적별 모델/effort 권장 변경 없음 | [원 댓글](https://news.ycombinator.com/item?id=50249160), [기술 문서 답글](https://news.ycombinator.com/item?id=50250664), [일반화 한계](https://news.ycombinator.com/item?id=50252944) |
| 2026-11-10 | D+15 갱신, 12절 전 행 재조회 | Macroscope 직접 리뷰 `medium` 추가, ToneBench 대본 초안 `medium` → `low`. AA v5.0.1은 초판 v4.3.2와 분리. Codex·Fast·구독·지역 조건 보강. 범용 Sol·computer use `high` 유지 | 14절, [MacroscopeBench](https://macroscope.com/benchmark), [ToneBench](https://benchmark.towardsai.com/thinking/codex-gpt-6-1-terra.html), [VulcanBench](https://vulcanbench.com/benchmarks/swe-v4-gpt61-terra-v329.html) |
| 2026-11-10 | Bug Hunt Bench와 Macroscope SNR를 반영한 리뷰 재검토 | Terra medium의 역할을 한정 diff 비용 실험으로 축소. 범용 리뷰는 Sol high, Terra max는 전체 탐색·수정의 별도 자체 평가 후보 | 14절 Bug Hunt, [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.8절 |
| 2026-12-25 | GPT-6.3 갱신에 맞춘 재계산. Frontier Review, AA v5.1.1, tbench·ARC 재확인 | 코드 리뷰를 비용 실험에서 모델군 Daily `high`로 올렸다. Frontier Review에서 PR당 2.78개(95% CI 2.32–3.27)·$0.16으로 6.1 Sol `high` 1.75개(1.42–2.08)·$0.32보다 많이 찾는다. 긴 PDF Daily는 `medium`이다(GDP.pdf v1.1 41.8%·$0.037). Zapier 1.5.3 pass^5는 `max` 24%·$0.19로 낮아 자동화 기본값으로 쓰지 않는다. ARC 결과와 OSWorld 독립 결과는 없다 | [Frontier Review](https://capy.ai/research/frontier-review), [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.13절 |

## 14. 2026-11-10 갱신 근거

### AA Intelligence Index v5.0.1 — 초판과 별도 비교 단위

[AA 모델 페이지](https://artificialanalysis.ai/models/gpt-6-1-terra) 공개 데이터의 최신 지수는 v5.0.1이다. AA-Briefcase v1.1·AutomationBench-AA·Terminal-Bench 4.0·FrontierCode 2.0·AA-Omniscience v1.1·GDP.pdf·HLE-Diamond·CritPt v2 Hard Subset·Terminal-Bench-Science 0.1의 9종으로 바뀌었다. 기존 4절의 v4.3.2 점수를 덮어쓰거나 전후 개선폭으로 읽지 않는다. 지수 CI·모델별 fallback·반복 수는 확보하지 못했다.

| effort | 지수 v5.0.1 | 가중 평균 작업당 USD |
| --- | ---: | ---: |
| `none` | 30.52 | $0.2259 |
| `low` | 29.42 | $0.0713 |
| `medium` | 38.17 | $0.1688 |
| `high` | 42.43 | $0.2593 |
| `xhigh` | 45.25 | $0.4007 |
| `max` | 51.33 | $0.9611 |

Terra 단독 규칙 참고값은 Daily `medium`, Hard `xhigh`, 최후 `max`다. 모델군에서는 Terra `max`가 Sol `xhigh`(52.46·$0.7640)에 지배당하므로 범용 기본값은 바꾸지 않는다. 구성 평가의 작업당 비용을 따로 사용한 단독 참고값은 Briefcase `medium`/`xhigh`(+`max`), AutomationBench `medium`/`xhigh`, Terminal-Bench `medium`/`xhigh`(+`max`), FrontierCode 2.0 `medium`/`high`(+`max`), Omniscience v1.1 `low`/`xhigh`, GDP.pdf Daily=Hard `medium`, HLE-Diamond `low`/`xhigh`(+`max`), CritPt v2 Hard `low`/`high`(+`max`), 과학 `medium`/`xhigh`(+`max`)다. 괄호는 최후 승격 참고값이며 목적별 도입을 강제하지 않는다.

[AA CAI v2.0](https://artificialanalysis.ai/agents/coding-agents)의 Terra 점수·비용은 5절과 같은 반올림 값이었다. 최신 공개 safety 기록에서는 `low`의 Terminal-Bench 실행 198회 중 hard stop 1건이 표시되고, 전 effort fallback은 0건이다. 초판의 “hard stop 0건”은 10월 27일 snapshot에만 해당한다. Terra·Sol·Astra의 Codex 버전 차이는 남아 있어 같은 모델군 곡선으로 합치지 않았다.

### VulcanBench Frontier v4 — 재구현의 `max` 예외

[10월 30일 보고서](https://vulcanbench.com/benchmarks/swe-v4-gpt61-terra-v329.html)는 10월 27일 Codex CLI 0.159.0·ChatGPT 구독에서 23과제를 effort별 한 번씩 실행했다. Code quality protocol v3.29이며 조합 점수는 기능 50%·lint/complexity 8.5%·security 8.5%·Code quality 33%다. 두 judge는 Muse Spark 1.3·Grok 4.6이다.

| effort | 조합 점수 ±SE | 완전 통과 | API 환산 USD/과제 | 분/과제 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 74.95 ±3.90 | 13/23 | $0.11 | 2.8 |
| `medium` | 80.10 ±2.61 | 12/23 | $0.14 | 3.1 |
| `high` | 79.19 ±3.38 | 15/23 | $0.13 | 3.2 |
| `xhigh` | 83.68 ±2.09 | 16/23 | $0.24 | 4.9 |
| `max` | 90.00 ±0.39 | 23/23 | $0.36 | 6.9 |

SE는 과제 간 표준오차이며 CI·반복 실행 오차가 아니다. 3시간 과제 한도, solver·judge fallback 0건이다. `max` 1건은 judge의 escape 표기 복구 후 포함됐다. 비용은 cache를 반영한 solver inference의 API 환산이며 구독 청구액·judge 비용이 아니다.

Terra 단독 Daily `high`·Hard `xhigh`·최후 `max`다. `max`의 완전 통과 23/23은 이 평가에서의 예외 후보지만, 같은 Codex 0.159.0의 Sol `high`도 23/23·$0.33이고 조합 점수 88.23이다. 원문은 두 결과가 같은 judge·rubric을 쓴다고 설명하지만 Sol을 Terra의 v3.29로 재채점했다고 밝히지는 않는다. Sol v3.18과 Terra v3.29의 조합 점수 frontier는 cross-protocol 참고 비교로만 계산하고 엄격한 모델군 권장 근거에서는 제외했다. 완전 통과는 judge와 별개인 같은 23과제의 결과지만 단일 실행이라는 한계를 둔다. Astra는 다른 Codex 버전이므로 이 비교에서도 제외했다. 이 결과만으로 범용 Sol 권장을 바꾸지 않는다.

### MacroscopeBench — 직접 코드 리뷰 근거

[리더보드](https://macroscope.com/benchmark)와 [방법론](https://macroscope.com/blog/macroscopebench), 11월 10일 기준이다. 실제 결함이 유입된 commit의 diff를 공통 prompt·tool·harness·judge로 3회 독립 리뷰한다. 공개 SII subset은 195개 commit(결함 144·control 51)이며 전체 자체 dataset과 구분한다. 아래 score는 recall과 precision의 조화평균을 실행별로 구한 뒤 평균한 값이다. CI·fallback은 미확보다.

| Terra effort | Score | Recall | Precision | USD/리뷰 | 중앙 시간 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 76.1 | 67.6% | 87.0% | $0.18 | 41초 |
| `medium` | 81.2 | 73.6% | 90.6% | $0.35 | 1분 23초 |
| `high` | 82.3 | 75.0% | 91.2% | $0.57 | 2분 35초 |

비용은 cache를 반영한 모델 inference이며 judge·setup을 제외한다. 같은 표의 Sol `high` 76.7점·$0.56, `max` 78.5점·$1.05보다 Terra `medium`이 높고 싸다. 모델군·Terra 단독 규칙값은 Daily=Hard `medium`이다. `high`의 1.1점 상승은 동급 기준 안이므로 자동 승격 단계로 보장하지 않는다. 실제 미탐지와 오탐을 함께 확인한다.

### ToneBench — 제공 자료 기반 대본의 저가 시작점

[effort 비교](https://benchmark.towardsai.com/thinking/codex-gpt-6-1-terra.html)·[개별 설정](https://benchmark.towardsai.com/models/gpt-6-1-terra-medium.html)·[방법론](https://benchmark.towardsai.com/methodology.html), 11월 10일 현재 표다. Codex CLI 구독에서 동일한 10개 YouTube 대본 brief를 각각 5회 생성했다(설정당 50 drafts). 약 13K token의 style guide·목표 길이·research packet만 제공하며 도구 없는 closed-book 생성이다. judge 4개(Opus 5.5·Sol 6.1·GLM 5.3 Flash·Jev 1.13)와 코드 지표를 결합한다. 정확한 rubric 일부는 비공개다.

| effort | Writing Elo ±표시 범위 | Writing Score | API 환산 USD/대본 | 분/대본 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 1897 ±38 | 80.2 | $0.027 | 0.5 |
| `medium` | 1878 ±37 | 79.9 | $0.027 | 0.5 |
| `high` | 1903 ±38 | 80.3 | $0.027 | 0.5 |
| `xhigh` | 1887 ±37 | 80.1 | $0.028 | 0.5 |
| `max` | 1908 ±32 | 80.3 | $0.079 | 1.8 |

페이지는 95% Elo 범위가 모두 겹친다고 설명한다. 개별 범위는 비대칭일 수 있으며, 위 ±는 effort 표의 표시값이다. 비용은 provider가 센 output·thinking과 고정 prompt 1회를 list price로 환산한 값이다. 구독 청구액·judge 비용과 구분한다. 단독 `frontier.py`의 Daily=Hard `max`는 표시 비용·점수로 계산한 참고값이다. 최종 선택은 표본 한계·시간/비용 제약에 따라 평가자가 권한 `low`로 둔다. `max`는 `low`의 약 2.93배 비용인데 Elo 범위가 겹친다. 특정 화자의 대본 평가를 일반 기술 문서나 모든 글쓰기의 우열로 확장하지 않는다.

[Whats_AI의 X 원문](https://x.com/Whats_AI/status/2114839910234591717)도 실제 Chrome에서 확인했다. 10월 27일 게시물의 순위·Elo 집단과 현재 ToneBench 집단은 달라 당시 순위로 현재 Elo를 덮어쓰지 않았다. Sanders의 기술 문서 일반 권고 유보는 그대로 유지한다.

### 독립 ALE·장기 세션과 자료 접근 범위

- [ALE owner](https://snorkel.ai/leaderboard/agents-last-exam/)·[실제 leaderboard](https://agents-last-exam.org/leaderboard)는 v1.1, 122개 전체 과제, 11월 5일 갱신·10월 27일 benchmark reference를 표시한다. Codex Terra `max`는 Pass Rate 41.8%, 부분 Score 69.8%, 총 runtime 124시간 36분·출력 5.5M이다. 비용·CI·반복 수·Codex 세부 버전은 미확보다. 공식 출시 ALE v1의 60.0%와 다른 버전·지표이므로 직접 증감을 계산하지 않는다.
- [Agent Arena](https://arena.ai/leaderboard/agent)의 11월 8일 표는 Terra `max` Net Improvement 12.10% ±1.36%·23,276세션·P50 $0.82·8.9분이다. Sol `max` 12.53% ±1.12%·P50 $1.03과 범위가 겹친다. 관찰 자료이며 Net Improvement는 성공률이 아니다. effort 곡선·같은 과제 배정의 인과 비교가 없어 장기 역할 분리 기본값은 유지한다.
- 공식 발표는 Defuddle 403 후 실제 Chrome에서도 한국어 페이지의 500을 확인했다. Help Center는 실제 Chrome의 Cloudflare challenge로 본문을 확인하지 못했고, 공개 Codex 가격·Speed 문서로 운영 조건을 교차 확인했다. Reddit은 Defuddle 공개 댓글 추출에 성공했지만 실제 Chrome은 humanity challenge였다. GeekNews는 실제 Chrome에서 10점·댓글 1개를 확인했다. Lobsters 모델명 검색 결과는 무관한 과거 글 1개였다. 이 실패·검색 범위를 신규 결과 미게시나 전체 사이트의 부재로 읽지 않는다.

### Bug Hunt Bench — diff 리뷰와 전체 저장소 탐색을 구분

[공개 board](https://bughunt.productcompass.pm/)·[원자료 JSON](https://bughunt.productcompass.pm/data/benchmark.json), 2026-11-10 확인·원자료 갱신 10월 27일이다. superseded 행을 제외했다. 두 production 저장소의 **105개 심은 버그 중 실제 diff에서 수정된 수**만 blind 채점한다. 단순 보고·부분 수정·심지 않은 실제 결함은 점수에 더하지 않는다. Macroscope의 commit diff 탐지율·precision과 다른 과제다.

모든 Terra 설정은 Codex CLI 0.159.0·ChatGPT 구독·code mode off·Grok 4.7 blind judge이며 `gpt-6.1-terra`·effort를 session 기록으로 확인했다. 아래 모두 3회 평균이다. 비용·시간은 리뷰 1건이 아닌 **두 저장소·105개 버그 전체 실행**의 평균이며 비용은 API 정가 환산값이다.

| 모델·effort | 평균 수정 수 /105 | 반복 수 | 전체 실행 API 환산 비용 | 전체 실행 평균 시간 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 6.0 | 3 | $0.30 | 10.1분 |
| `medium` | 7.3 | 3 | $0.31 | 9.6분 |
| `high` | 9.7 | 3 | $0.56 | 12.6분 |
| `xhigh` | 11.3 | 3 | $0.75 | 15.9분 |
| `max` | 40.7 | 3 | $3.88 | 37.3분 |

medium 관측값은 8·6·8, high 11·8·10, xhigh 11·9·14, max 34·42·46이다. 낮은 effort는 오류·timeout·질문 반환 없이 보고와 요약을 쓰고 조기 종료했다. medium reasoning token은 max의 약 2%였다. max의 점수 폭 12는 3회에서 본 범위일 뿐 CI나 변동성의 상한이 아니다. max는 6개 leg 중 5개에서 272K 초과 요청을 보내 요청별 장문 할증까지 반영한 $3.88이다. ultra도 지원하므로 max를 최고 가능한 설정으로 부르지 않는다. 6개 leg가 한 laptop에서 동시 실행돼 wall time은 contention을 포함한다.

Terra 단독 계산은 fixed/105×100의 pct로 두고 종전 리뷰 시작점 medium을 하한으로 삼으면 Daily medium·Hard high·최후 max다. 그러나 이 참고값은 낮은 절대 해결률·조기 종료를 보장하지 않는다. **범용 전체 탐색·수정은 Sol을 우선**하고 Terra 고정 사용 시 max를 자체 검증할 별도 후보로 둔다. 3회 Sol xhigh 42.7/105·$4.35와 Terra max 40.7/105·$3.88은 관측 범위가 겹쳐 작은 차이로 우열을 단정하지 않는다. Sol high 36.5/105는 2회 평균이라 3회 단위와 분리했다. 모델군·단독 계산 출력은 [[AI/gpt/gpt-model-selection|선택 가이드]] 3.8절을 따른다.

Macroscope의 Terra medium F1/비용 우세는 유지되지만 SNR는 3.69 대 Sol high 6.93이다. SNR는 Medium 이상 유효 결함 / (invalid+Low 지적)으로 단순 오탐률과 다르다. 따라서 Terra medium은 한정 diff 비용 실험으로만 두고 범용 리뷰 Daily는 Sol high로 조정한다. Bug Hunt의 false_positive_fixes=0은 잘못된 수정 수일 뿐 오탐 보고가 없다는 뜻이 아니다. 두 평가 점수·비용을 합산하지 않는다.

## 최종 평가

**Terra는 일반 작업·한정 diff 리뷰 medium, 검증 가능한 computer use high, 제공 자료 기반 대본 초안 low의 비용 절감 후보다. 범용 코드 리뷰는 Sol high를 쓰고 전체 탐색·수정의 Terra max는 별도 검증한다.**

- 직전 Terra보다 사실성과 터미널 작업이 개선됐다.
- Sol 대비 토큰 단가는 절반이지만 높은 effort의 작업당 비용은 역전될 수 있다.
- 타사 대비 비용 우위는 공식 주장과 독립 측정을 구분한다. Opus·Sonnet 전체 대체 결론은 내리지 않는다.
- computer use·글쓰기는 대표 업무를 직접 검증한 뒤 도입한다. 과학 작업에서 Sol `xhigh` 이후에는 Terra `max`가 별도 승격 후보다.

관련 문서: [[AI/gpt/gpt-model-selection|ChatGPT 모델·effort 선택 가이드]], [[AI/gpt/gpt-5-6|GPT-5.6]], [[AI/gpt/gpt-6-1-sol|GPT-6.1 Sol]], [[AI/gpt/gpt-6-astra|GPT-6 Astra]]
