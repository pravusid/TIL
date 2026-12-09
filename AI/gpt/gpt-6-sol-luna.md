# GPT-6 Sol·Luna 출시와 벤치마크

#chatgpt

> [!tldr]
>
> - **출처:** [Introducing GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/), [GeekNews: GPT-6 Sol과 Luna 출시](https://news.hada.io/topic?id=34138)
> - **원문 날짜·기준 버전:** OpenAI 발표 2026-09-23. `gpt-6-sol`, `gpt-6-luna`. 본문은 September 출시 모델 snapshot이며 2026-10-21에 9월 25일 이미지 수정·10월 6~7일 API/Chat 후속 변경을 확인했다(11절)
> - **주제:** GPT-6 Sol·Luna의 API 가격, reasoning effort별 벤치마크 점수·작업당 비용, 외부 벤치마크, 성능-가격 균형점, 캐싱 개선, alignment 평가, 제공 범위
> - **핵심 결론:** Sol의 입력·출력과 Luna의 입력은 GPT-5.6 프로모션 가격 대비 50%, Luna의 출력은 58.3% 낮아졌다. 벤치마크 20종의 균형점을 계산하면 **Sol은 Medium(10/18), 에이전트·코딩·종합 추론에서는 High(6/18)** 가 균형점이다. **Luna는 High 또는 Max**가 균형점이고, GPT 제품군 전체 frontier의 균형점 20개 중 15개가 GPT-6 Luna다. Sol Max는 여러 평가에서 자체 지배되거나 Astra Low와 비슷한 비용대여서 균형점이 아니다. 문서 산출물(GDPval·Briefcase·GDP.pdf)에서는 GPT-6가 GPT-5.6보다 후퇴하거나 정체했다.
> - **적용 조건:** OpenAI 차트 수치는 OpenAI 연구 환경·API에서 측정했고 경쟁 모델 점수는 공개 보고서에서 가져왔다. 외부 벤치마크는 2026-09-25 기준 공개값이다. 작업당 비용은 평가별 집계이므로 평가 사이에 비교하지 않으며, 균형점은 사내 과제로 재검증해야 한다.

> [!warning] 확인 범위
> 2장의 effort별 점수·비용은 OpenAI 발표 페이지 차트의 데이터 포인트(접근성 label)에서 추출했다. 3장의 외부 벤치마크는 각 사이트의 렌더링된 표와 페이지 내 데이터에서 확인했으며 출처는 10장에 있다. DeepSWE 공식 leaderboard, Cursor Evals, Terminal-Bench 공식 leaderboard, Agent Arena, Text Arena, Epoch AI에는 2026-09-25 기준 GPT-6 Sol·Luna가 등재되지 않았다.

## 1. 포지션과 API 가격

GPT-6 Sol·Luna는 이달 앞서 공개된 [[AI/gpt/gpt-6-astra|GPT-6 Astra]]와 유사한 방법으로 학습했다. Astra의 전문 업무·사실성·코딩·computer use·alignment 개선을 더 빠르고 저렴한 모델로 옮기는 것이 목표다. 가장 까다로운 작업에는 여전히 Astra를 권장한다.

캐싱과 inference 개선으로 절감한 비용을 반영해 API 가격을 GPT-5.6 프로모션 가격 대비 입력은 50%, 출력은 Sol 50%·Luna 58.3% 낮췄다.

| 모델                       | 입력 (1M 토큰) | 출력 (1M 토큰) | 인하율 |
| -------------------------- | -------------- | -------------- | ------ |
| GPT-5.6 Sol → GPT-6 Sol    | $4 → $2        | $20 → $10      | 50%    |
| GPT-5.6 Luna → GPT-6 Luna  | $0.20 → $0.10  | $1.20 → $0.50  | 입력 50%, 출력 58.3% |

OpenAI Developers 모델 문서의 세부 조건은 다음과 같다.

| 항목                    | GPT-6 Sol                             | GPT-6 Luna                            |
| ----------------------- | ------------------------------------- | ------------------------------------- |
| 캐시 읽기 / 캐시 쓰기   | $0.20 / $2.50                         | $0.01 / $0.125                        |
| context window / 최대 출력 | 1,050,000 / 128,000                | 1,050,000 / 128,000                   |
| knowledge cutoff        | 2026-04-20                            | 2026-05-18                            |
| `reasoning.effort`      | `none`, `low`, `medium`(기본), `high`, `xhigh`, `max` | 동일                   |

- 입력이 272K 토큰을 넘는 요청은 **요청 전체**의 입력·캐시 단가가 2배, 출력 단가가 1.5배가 된다.
- Batch·Flex는 Standard 요금의 50%, Fast mode는 2배, Regional processing은 10% 할증이다.
- Chat Completions에서 function calling은 `reasoning_effort=none`일 때만 지원한다. built-in tool은 Responses API를 사용한다.
- Artificial Analysis는 Sol의 context window를 872K로 표기해 OpenAI 문서와 다르다.

## 2. 벤치마크

표의 각 칸은 `점수 / 작업당 비용`이다. 경쟁 모델 점수는 공개 보고서에서 가져왔으며, Claude Fable 5.1 점수가 없으면 Fable 5 점수를 사용했다.

### 2.1 AutomationBench 1.0.6 — 업무 자동화

영업·마케팅·운영·지원·재무·HR의 47개 도구를 사용하는 end-to-end workflow를 평가한다.

| 모델                                 | low            | medium         | high           | xhigh              | max                |
| ------------------------------------ | -------------- | -------------- | -------------- | ------------------ | ------------------ |
| GPT-6 Astra                          | 30.3% / $1.08  | 34.1% / $1.27  | 37.1% / $1.44  | 39.0% / $1.50      | **41.4%** / $1.73  |
| GPT-6 Sol                            | 21.2% / $0.19  | 26.9% / $0.21  | 31.2% / $0.24  | **33.2%** / $0.27  | 32.0% / $0.34      |
| GPT-6 Luna                           | 1.2% / $0.0060 | 9.4% / $0.016  | 14.5% / $0.021 | 12.6% / $0.025     | 20.7% / $0.037     |
| GPT-5.6 Sol                          | 11.7% / $0.31  | 19.6% / $0.42  | 24.8% / $0.47  | 26.3% / $0.54      | 28.8% / $0.67      |
| GPT-5.6 Luna                         | 1.8% / $0.010  | 4.3% / $0.020  | 9.1% / $0.050  | 12.9% / $0.060     | 17.0% / $0.070     |
| Claude Opus 5                        | 20.4% / $1.64  | 23.9% / $2.22  | 20.5% / $2.27  | 25.3% / $2.71      | 26.9% / $3.05      |
| Claude Fable 5.1 w/ Opus 5 fallback  | —              | —              | —              | —                  | 31.4% / $2.45      |

- Sol xhigh(33.2%)는 Opus 5 max(26.9%)보다 높고 작업당 비용은 Opus 5의 약 9%다. Astra low(30.3%)와 Fable 5.1(31.4%)보다도 높다.
- Luna high는 GPT-5.6 Luna high보다 5.4%p 높고 작업당 비용은 58% 낮다.
- Fable 5.1의 비용은 약 40% 작업에서 발생한 Opus 5 fallback 비용을 제외해 실제보다 낮게 집계됐다.

### 2.2 Agents' Last Exam V1 — 장기 전문 업무

컴퓨터로 수행하는 55개 세부 산업의 장기·고부가가치 업무를 평가한다.

| 모델                               | low           | medium        | high          | xhigh          | max                |
| ---------------------------------- | ------------- | ------------- | ------------- | -------------- | ------------------ |
| GPT-6 Astra                        | 53.4% / $3.07 | 57.6% / $4.10 | 57.8% / $4.64 | 58.3% / $5.40  | **59.3%** / $6.23  |
| GPT-6 Sol                          | 48.7% / $0.86 | 53.1% / $1.27 | 52.6% / $1.53 | 55.4% / $1.67  | **56.4%** / $2.93  |
| GPT-6 Luna                         | 36.3% / $0.025| 46.8% / $0.11 | 43.6% / $0.11 | 47.9% / $0.11  | 50.9% / $0.15      |
| GPT-5.6 Sol                        | 45.1% / $1.63 | 52.1% / $3.41 | 52.4% / $3.79 | 53.6% / $5.08  | 52.8% / $7.13      |
| GPT-5.6 Luna                       | 31.0% / $0.18 | 38.5% / $0.38 | 46.1% / $0.84 | 49.4% / $1.55  | 50.4% / $2.57      |
| Claude Opus 5                      | 51.9% / $4.06 | 53.0% / $5.29 | 55.9% / $7.29 | 55.5% / $10.02 | 52.7% / $9.76      |

- Claude Fable 5 w/ Opus 4.8 fallback: adaptive 41.3% / $15.23, xhigh 48.7% / $28.55
- Sol max(56.4%)는 Opus 5 최고점(high 55.9%)보다 높고 작업당 비용은 60% 낮다.
- Luna max(50.9%)는 GPT-5.6 Luna max(50.4%)와 비슷한 점수를 약 6% 비용으로 달성한다.

### 2.3 사실성 — 사실 오류가 포함된 답변 비율 (낮을수록 좋음)

사용자가 이전 모델의 사실 오류를 신고한 비식별 ChatGPT 대화로 평가한다. 오류를 유발한 대화만 모았으므로 일반 사용의 오류율을 대표하지 않는다. 답변 길이는 통제하지 않았지만 verbosity sweep에서 길이 의존성은 거의 없었다.

| 모델         | low            | medium         | high           | xhigh          | max            |
| ------------ | -------------- | -------------- | -------------- | -------------- | -------------- |
| GPT-6 Astra  | 6.3% / $0.24   | 4.4% / $0.31   | 3.9% / $0.48   | 4.0% / $0.60   | 3.9% / $0.79   |
| GPT-6 Sol    | 11.4% / $0.050 | 6.9% / $0.069  | 5.1% / $0.099  | 4.5% / $0.13   | 4.6% / $0.18   |
| GPT-6 Luna   | 27.7% / $0.0024| 17.5% / $0.0033| 12.5% / $0.0045| 10.2% / $0.0062| 7.6% / $0.012  |
| GPT-5.6 Sol  | 19.4% / $0.10  | 15.0% / $0.15  | 10.8% / $0.23  | 8.4% / $0.39   | 8.5% / $0.87   |
| GPT-5.6 Luna | 36.8% / $0.0045| 24.7% / $0.0062| 17.3% / $0.011 | 12.2% / $0.015 | 12.0% / $0.022 |

- Sol의 오류는 GPT-5.6 Sol의 약 절반이며 Astra 수준에 근접한다.
- Luna는 높은 effort에서 GPT-5.6 Sol과 비슷한 정확도를 약 1/100 비용으로 낸다.

### 2.4 FrontierCode 1.1 Main — merge 가능한 코드

정확성뿐 아니라 테스트 품질, 범위 준수, 코드 스타일, 코드베이스 표준 준수 같은 mergeability까지 채점한다.

| 모델             | low            | medium         | high           | xhigh          | max                |
| ---------------- | -------------- | -------------- | -------------- | -------------- | ------------------ |
| GPT-6 Astra      | 45.3% / $1.70  | 48.8% / $2.43  | 50.9% / $3.01  | 50.6% / $3.28  | **53.3%** / $4.59  |
| GPT-6 Sol        | 37.3% / $0.45  | 45.9% / $0.80  | 47.7% / $1.08  | 48.4% / $1.37  | 49.3% / $2.14      |
| GPT-6 Luna       | 25.7% / $0.021 | 35.5% / $0.053 | 37.3% / $0.067 | 37.1% / $0.073 | 42.4% / $0.11      |
| GPT-5.6 Sol      | 35.4% / $1.89  | 39.9% / $2.69  | 45.1% / $3.48  | 46.8% / $4.15  | 47.5% / $5.19      |
| GPT-5.6 Luna     | 15.4% / $0.060 | 25.7% / $0.13  | 35.9% / $0.23  | 38.9% / $0.31  | 39.8% / $0.37      |
| Claude Opus 5    | 41.9% / $2.68  | 53.4% / $4.31  | 48.0% / $7.24  | 43.6% / $9.14  | 48.0% / $11.42     |
| Claude Fable 5.1 | 49.8% / $2.38  | 50.9% / $3.28  | 50.3% / $5.27  | 48.7% / $9.27  | 50.3% / $12.83     |

- Sol은 GPT-5.6 Sol보다 크게 개선됐고, Fable 5.1 xhigh(48.7%)와 비슷한 점수를 훨씬 낮은 비용으로 낸다.
- 차트상 최고점은 Opus 5 medium(53.4%)과 Astra max(53.3%)다.

### 2.5 DeepSWE 1.1 — 장기 소프트웨어 엔지니어링

| 모델           | low            | medium         | high           | xhigh          | max                |
| -------------- | -------------- | -------------- | -------------- | -------------- | ------------------ |
| GPT-6 Astra    | 67.0% / $1.60  | 72.8% / $3.08  | 73.2% / $3.92  | **74.1%** / $4.43 | 73.2% / $7.50   |
| GPT-6 Sol      | 37.2% / $0.16  | 56.6% / $0.38  | 65.3% / $0.64  | 66.6% / $1.00  | 68.8% / $2.74      |
| GPT-6 Luna     | 2.4% / $0.0057 | 44.5% / $0.052 | 59.3% / $0.084 | 61.3% / $0.11  | 66.6% / $0.22      |
| GPT-5.6 Sol    | 45.4% / $0.82  | 61.1% / $1.42  | 69.4% / $2.66  | 70.7% / $3.60  | 72.7% / $6.46      |
| GPT-5.6 Luna   | 1.2% / $0.011  | 9.3% / $0.031  | 42.4% / $0.13  | 56.2% / $0.27  | 62.2% / $0.53      |
| Claude Opus 5  | 58.1% / $1.66  | 68.9% / $3.29  | 72.8% / $6.08  | 73.2% / $9.07  | 73.7% / $11.84     |
| Claude Fable 5 | 59.6% / $3.76  | 65.4% / $6.09  | 68.6% / $9.18  | 69.9% / $13.41 | 69.7% / $21.63     |

- Sol max(68.8%)는 Fable 5 최고점(xhigh 69.9%)과 1.1%p 차이이며 작업당 비용은 약 80% 낮다.
- Luna max(66.6%)는 Opus 5·Fable 5 medium과 비슷하고, 작업당 비용은 각각 93%·96% 낮다.
- 발표 본문은 언급하지 않지만, 차트상 GPT-6 Sol의 최고점은 GPT-5.6 Sol high(69.4%)·max(72.7%)보다 낮다. 같은 점수대에서는 GPT-6 Sol이 더 저렴하다.

### 2.6 OSWorld 2.0 offline — computer use

v2026.08.08 release offline set의 partial reward다.

| 모델          | low            | medium         | high           | xhigh              | max                |
| ------------- | -------------- | -------------- | -------------- | ------------------ | ------------------ |
| GPT-6 Astra   | 62.2% / $2.55  | 69.3% / $5.10  | 70.0% / $6.60  | 71.3% / $7.17      | **73.5%** / $9.07  |
| GPT-6 Sol     | 43.9% / $0.97  | 54.0% / $1.32  | 58.3% / $1.64  | 60.5% / $2.21      | 64.4% / $3.25      |
| GPT-6 Luna    | 8.3% / $0.030  | 31.5% / $0.062 | 41.4% / $0.12  | 46.7% / $0.16      | 52.7% / $0.27      |
| GPT-5.6 Sol   | 29.8% / $0.91  | 49.7% / $2.73  | 56.5% / $4.46  | 60.9% / $5.93      | 66.2% / $7.71      |
| GPT-5.6 Luna  | 12.0% / $0.019 | 22.7% / $0.052 | 35.9% / $0.16  | 48.0% / $0.36      | 52.7% / $0.49      |
| Claude Opus 5 | 55.2% / $9.88  | 60.3% / $12.67 | 65.9% / $15.95 | 70.1% / $23.91     | 70.2% / $24.11     |

- Sol xhigh(60.5%)는 Opus 5 medium(60.3%)과 비슷한 점수를 약 80% 낮은 비용으로 낸다.
- Luna max(52.7%)는 GPT-5.6 Sol medium(49.7%)보다 높고 비용은 약 1/10이다.
- computer use 최고 모델은 여전히 Astra다.

## 3. 외부 벤치마크

2026-09-25 기준 공개값이다. 표의 각 칸은 `점수 / 작업당 비용`이다.

### 3.1 Artificial Analysis Intelligence Index v4.3.2와 구성 평가

Intelligence Index 비용은 구성 평가 10종의 **가중 평균 작업당 비용**이다. 나머지 행의 비용은 해당 평가 한 문항의 작업당 비용이다. Omniscience는 −100~100 지수, Briefcase·GDPval은 Elo다.

GPT-6 Sol:

| 평가                  | low            | medium         | high           | xhigh          | max            |
| --------------------- | -------------: | -------------: | -------------: | -------------: | -------------: |
| Intelligence Index    | 33.9 / $0.132  | 39.8 / $0.248  | 42.8 / $0.375  | 44.1 / $0.532  | 47.5 / $1.06   |
| AA-Briefcase          | 905 / $0.124   | 1,142 / $0.337 | 1,289 / $0.634 | 1,364 / $1.19  | 1,483 / $2.67  |
| GDPval-AA v2.1        | 1,176 / $0.087 | 1,320 / $0.238 | 1,376 / $0.483 | 1,437 / $0.767 | 1,487 / $1.32  |
| AutomationBench-AA    | 53.9% / $0.191 | 58.0% / $0.218 | 60.1% / $0.254 | 61.7% / $0.291 | 61.6% / $0.358 |
| Terminal-Bench 4.0    | 9.1% / $0.489  | 18.7% / $1.12  | 26.3% / $1.60  | 30.3% / $1.91  | 43.9% / $4.00  |
| GDP.pdf All-pass      | 21.8% / $0.331 | 25.4% / $0.337 | 28.0% / $0.348 | 23.8% / $0.372 | 24.8% / $0.429 |
| HLE                   | 34.9% / $0.007 | 41.0% / $0.018 | 44.1% / $0.033 | 46.3% / $0.059 | 47.9% / $0.120 |
| CritPt                | 16.3% / $0.022 | 24.6% / $0.046 | 25.4% / $0.087 | 28.0% / $0.154 | 30.9% / $0.324 |
| SciCode               | 50.2% / $0.0074| 53.8% / $0.0095| 54.9% / $0.013 | 55.1% / $0.021 | 57.6% / $0.043 |
| AA-Omniscience        | 26.5 / $0.0016 | 27.0 / $0.0034 | 26.8 / $0.0063 | 26.7 / $0.012  | 27.1 / $0.027  |
| AA-LCR v1.1           | 79.3% / $0.190 | 82.3% / $0.191 | 83.7% / $0.191 | 81.3% / $0.193 | 83.7% / $0.198 |

GPT-6 Luna:

| 평가                  | low             | medium          | high            | xhigh           | max             |
| --------------------- | --------------: | --------------: | --------------: | --------------: | --------------: |
| Intelligence Index    | 20.9 / $0.0045  | 29.5 / $0.017   | 32.1 / $0.029   | 33.9 / $0.042   | 37.3 / $0.068   |
| AA-Briefcase          | 725 / $0.0058   | 1,063 / $0.031  | 1,176 / $0.059  | 1,217 / $0.080  | 1,299 / $0.171  |
| GDPval-AA v2.1        | 992 / $0.0038   | 1,218 / $0.018  | 1,290 / $0.032  | 1,297 / $0.045  | 1,367 / $0.090  |
| AutomationBench-AA    | 12.1% / $0.0059 | 40.5% / $0.017  | 47.8% / $0.021  | 47.8% / $0.023  | 53.2% / $0.036  |
| Terminal-Bench 4.0    | 0.0% / $0.0054  | 2.5% / $0.072   | 4.5% / $0.120   | 8.1% / $0.198   | 12.6% / $0.236  |
| GDP.pdf All-pass      | 6.4% / $0.017   | 14.0% / $0.018  | 13.8% / $0.019  | 16.8% / $0.021  | 20.4% / $0.029  |
| HLE                   | 20.2% / $0.0005 | 28.3% / $0.0016 | 33.0% / $0.003  | 34.3% / $0.0051 | 38.5% / $0.012  |
| CritPt                | 2.6% / $0.0012  | 10.6% / $0.0032 | 15.4% / $0.0058 | 17.4% / $0.009  | 19.4% / $0.027  |
| SciCode               | 46.9% / $0.0005 | 50.9% / $0.0007 | 50.4% / $0.001  | 51.7% / $0.0014 | 54.6% / $0.0037 |
| AA-Omniscience        | −9.2 / $0.0002  | −5.0 / $0.0004  | −5.5 / $0.0006  | −1.8 / $0.001   | 0.7 / $0.0025   |
| AA-LCR v1.1           | 74.0% / $0.0096 | 78.3% / $0.0096 | 79.3% / $0.0097 | 80.0% / $0.0098 | 83.3% / $0.010  |

max effort 모델 비교:

| 평가               | GPT-6 Astra    | GPT-6 Sol      | GPT-6 Luna     | GPT-5.6 Sol    | GPT-5.6 Luna   |
| ------------------ | -------------: | -------------: | -------------: | -------------: | -------------: |
| Intelligence Index | 52.7 / $3.26   | 47.5 / $1.06   | 37.3 / $0.068  | 47.0 / $1.99   | 37.3 / $0.178  |
| AA-Briefcase       | 1,569 / $9.50  | 1,483 / $2.67  | 1,299 / $0.171 | 1,487 / $4.02  | 1,342 / $0.395 |
| GDPval-AA v2.1     | 1,542 / $4.53  | 1,487 / $1.32  | 1,367 / $0.090 | 1,588 / $2.81  | 1,443 / $0.110 |
| AutomationBench-AA | 68.5% / $1.60  | 61.6% / $0.358 | 53.2% / $0.036 | 60.1% / $0.973 | 50.2% / $0.091 |
| Terminal-Bench 4.0 | 59.1% / $8.50  | 43.9% / $4.00  | 12.6% / $0.236 | 39.9% / $8.09  | 11.6% / $0.849 |
| GDP.pdf All-pass   | 31.0% / $2.08  | 24.8% / $0.429 | 20.4% / $0.029 | 27.2% / $0.928 | 24.0% / $0.057 |
| HLE                | 54.7% / $0.378 | 47.9% / $0.120 | 38.5% / $0.012 | 49.5% / $0.268 | 39.5% / $0.029 |
| CritPt             | 31.7% / $1.17  | 30.9% / $0.324 | 19.4% / $0.027 | 32.3% / $0.859 | 20.6% / $0.063 |
| SciCode            | 56.5% / $0.232 | 57.6% / $0.043 | 54.6% / $0.0037| 57.1% / $0.080 | 53.6% / $0.0093|
| AA-Omniscience     | 43.4 / $0.097  | 27.1 / $0.027  | 0.7 / $0.0025  | 22.0 / $0.085  | −10.3 / $0.011 |
| AA-LCR v1.1        | 80.7% / $0.997 | 83.7% / $0.198 | 83.3% / $0.010 | 84.0% / $0.402 | 83.7% / $0.021 |

- Intelligence Index는 Sol max가 GPT-5.6 Sol max보다 0.6점 높고 비용은 약 절반이다. Luna max는 GPT-5.6 Luna max와 같은 점수를 약 38% 비용으로 낸다.
- GDPval-AA는 max에서 Sol이 약 100 Elo, Luna가 약 75 Elo 하락했다. Artificial Analysis는 더 짧은 산출물과 rubric 요소 누락을 원인으로 들었다.
- Omniscience hallucination rate(max)는 Sol 60.1%, Luna 76.7%로 GPT-5.6 Sol 92.2%, GPT-5.6 Luna 92.6%보다 낮다. Sol max는 질문의 83%에만 답을 시도한다.
- AA-Briefcase의 95% 신뢰구간(max)은 Sol 1,473–1,493, GPT-5.6 Sol 1,479–1,497로 겹친다. 다른 구성 평가는 effort별 신뢰구간이 공개되지 않았다.

속도는 OpenAI API의 median 값이다. TTFAT는 reasoning을 포함한 첫 answer 토큰까지의 시간이다.

| effort | Sol 출력 속도 | Sol TTFAT | Luna 출력 속도 | Luna TTFAT |
| ------ | ------------: | --------: | -------------: | ---------: |
| low    |     90.5 t/s |      1.8s |      125.4 t/s |       2.1s |
| medium |    114.3 t/s |      2.0s |      142.8 t/s |       5.3s |
| high   |     94.1 t/s |     12.2s |      135.3 t/s |       8.9s |
| xhigh  |     92.4 t/s |     44.8s |      128.4 t/s |      19.5s |
| max    |     93.5 t/s |    178.3s |      134.8 t/s |     109.3s |

### 3.2 Coding Agent Index v1.5 (Artificial Analysis)

DeepSWE v1.1, Terminal-Bench 4.0, SWE-Atlas-QnA를 같은 가중치로 합성한다. 모두 Codex harness, max effort이며 다른 effort는 공개되지 않았다.

| 모델         | Index | DeepSWE | Terminal-Bench 4.0 | SWE-Atlas-QnA | 평균 비용/작업 | 평균 실행시간 |
| ------------ | ----: | ------: | -----------------: | ------------: | -------------: | ------------: |
| GPT-6 Astra  |  61.7 |   67.6% |              55.6% |         61.8% |          $7.47 |        29.4분 |
| GPT-6 Sol    |  56.7 |   69.0% |              43.4% |         57.5% |          $2.99 |        22.3분 |
| GPT-5.6 Sol  |  54.6 |   72.3% |              37.4% |         54.0% |          $6.35 |        20.6분 |
| GPT-5.6 Luna |  43.2 |   66.4% |              14.7% |         48.7% |          $0.44 |        23.5분 |
| GPT-6 Luna   |  41.1 |   63.7% |              15.2% |         44.4% |          $0.18 |        21.4분 |

- Sol은 GPT-5.6 Sol보다 2점 높고 비용은 약 53% 낮다. Luna는 GPT-5.6 Luna보다 2점 낮고 비용은 약 60% 낮다.
- Terminal-Bench 4.0 reward hacking 검토에서 Sol은 87건 중 1건, Luna는 30건 중 0건이 flag됐다.

### 3.3 FrontierCode 1.1 (Cognition)

Cognition leaderboard는 2026-09-22에 GPT-6 Sol·Luna를 추가했다. 모두 Codex harness이며 비용은 rollout당 평균이다. Main set 점수는 2.4절의 OpenAI 차트와 같고, 비용은 OpenAI 차트보다 조금 낮다.

| 세트           | 모델         | low           | medium        | high          | xhigh         | max           |
| -------------- | ------------ | ------------: | ------------: | ------------: | ------------: | ------------: |
| Main (100)     | GPT-6 Sol    | 37.3% / $0.43 | 45.9% / $0.77 | 47.7% / $1.04 | 48.4% / $1.32 | 49.3% / $2.07 |
| Main (100)     | GPT-6 Luna   | 25.7% / $0.02 | 35.5% / $0.05 | 37.3% / $0.06 | 37.1% / $0.07 | 42.4% / $0.10 |
| Extended (150) | GPT-6 Astra  | 57.4% / $1.50 | 60.3% / $2.10 | 63.1% / $2.62 | 62.1% / $2.86 | 64.5% / $3.93 |
| Extended (150) | GPT-6 Sol    | 50.5% / $0.38 | 57.1% / $0.66 | 59.6% / $0.87 | 59.1% / $1.11 | 60.7% / $1.66 |
| Extended (150) | GPT-6 Luna   | 39.1% / $0.02 | 50.1% / $0.04 | 51.3% / $0.05 | 51.4% / $0.06 | 56.1% / $0.08 |
| Extended (150) | GPT-5.6 Sol  | 50.0% / $1.67 | 54.7% / $2.30 | 58.7% / $2.93 | 60.0% / $3.45 | 60.6% / $4.25 |
| Extended (150) | GPT-5.6 Luna | 29.0% / $0.06 | 41.2% / $0.12 | 50.5% / $0.20 | 54.5% / $0.26 | 55.1% / $0.31 |

### 3.4 Vals AI

reasoning effort `max`, fallback 없음, 거부는 실패로 처리했다. 비용·지연시간은 테스트 1건당 값이다.

| 평가                  | GPT-6 Sol                  | GPT-6 Luna                  | GPT-6 Astra      | GPT-5.6 Sol      | GPT-5.6 Luna     |
| --------------------- | -------------------------- | --------------------------- | ---------------- | ---------------- | ---------------- |
| Vals Index            | 62.6% / $7.56 (#8)         | 58.5% / $0.42 (#20)         | 66.6% / $19.09   | 63.7% / $14.21   | 59.9% / $0.77    |
| Terminal-Bench 2.1    | 83.2% / $0.37 (#6)         | 73.0% / $0.029 (#22)        | 87.3% / $1.34    | 85.8% / $1.02    | 79.0% / $0.05    |
| Vibe Code Bench v1.1  | 87.8% / $26.36 (#6)        | 81.7% / $1.35 (#15)         | 89.6% / $38.51   | 80.5% / $33.40   | 77.1% / $0.73    |
| Code Migration        | 57.2% / $15.68 (#4)        | 42.6% / $0.60 (#21)         | 67.7% / $44.36   | 52.9% / $24.54   | 44.6% / $1.88    |
| IOI                   | 82.6% / $2.70 (#7)         | 55.6% / $0.20 (#16)         | 100% / $6.50     | 91.2% / $7.98    | 61.8% / $0.58    |
| ProgramBench (완전 해결) | 2.0% / $11.67 (#6)      | 0.5% / $0.18 (#17)          | 5.5% / $11.57    | 1.5% / $15.29    | 0.0% / $0.94     |
| Excel Modeling (EMB)  | 71.5% / $1.28 (#8)         | 68.5% / $0.14 (#11)         | 71.7% / $5.83    | 72.3% / $6.01    | 67.1% / $0.30    |
| Finance Agent v2      | 49.1% / $2.12 (#37)        | 49.9% / $0.12 (#34)         | 53.5% / $6.82    | 53.8% / $1.25    | 55.0% / $0.26    |

- 그 밖에 Sol / Luna는 ProofBench 83.0% / 64.0%, BioMysteryBench 74.8% / 61.5%, Tax Agent 53.1% / 58.9%, Legal Research 28.9% / 30.3%다.
- ProgramBench에서 Sol의 평균 테스트 통과율은 81.9%지만 200개 중 완전 해결은 4개다.

### 3.5 ARC-AGI (ARC Prize)

GPT-6 Luna만 측정됐다. GPT-6 Sol은 결과 페이지가 없다. 비용은 작업당 값이다.

| effort | ARC-AGI-1     | ARC-AGI-2     |
| ------ | ------------: | ------------: |
| low    | 37.7% / $0.003 | 4.6% / $0.005  |
| medium | 61.0% / $0.006 | 18.1% / $0.012 |
| high   | 70.3% / $0.009 | 31.4% / $0.023 |
| xhigh  | 73.0% / $0.012 | 41.9% / $0.032 |
| max    | 86.7% / $0.018 | 59.3% / $0.062 |

- 같은 leaderboard의 GPT-5.6 Luna(2026-07-30) max는 ARC-AGI-1 90.7% / $0.065, ARC-AGI-2 59.6% / $0.177이다. Luna max는 ARC-AGI-2에서 같은 점수를 약 35% 비용으로 낸다.
- ARC-AGI-3에서 Luna는 모든 effort가 1% 미만이다.

### 3.6 Code Arena WebDev와 OpenRouter

- **Code Arena WebDev(2026-09-24):** gpt-6-sol max 1686점(#5), gpt-6-luna max 1593점(#24)이다. gpt-6-astra max는 1792점(#2), gpt-5.6-sol xhigh는 1617점(#20)이다. Arena는 Sol이 Claude Opus 5 max와 대등하고 비용은 절반 이하라고 발표했다.
- **OpenRouter(2026-09-25):** OpenAI provider 기준 P50 latency·throughput은 Sol 3.57s·44 tps, Luna 3.33s·76 tps다. cache hit rate는 Sol 92.4%, Luna 80.7%다. provider별 AutoExacto 측정값은 Sol GPQA Diamond 91.8–93.5%·TAU-Bench 66.7–72.0%, Luna GPQA 86.7–88.2%·TAU-Bench 65.3–69.3%다.

### 3.7 미등재 평가

| 평가                          | 상태                                                           |
| ----------------------------- | -------------------------------------------------------------- |
| DeepSWE 공식 leaderboard      | 2026-09-22 갱신본에 GPT-6 Sol·Luna 없음. 2.5절은 OpenAI 측정값 |
| Cursor Evals(CursorBench 4.0) | GPT-6 계열 없음                                                |
| Terminal-Bench 공식 leaderboard | GPT-6 Sol·Luna 없음                                          |
| Agent Arena·Text Arena        | GPT-6 Sol·Luna 없음                                            |
| Epoch AI                      | ECI·FrontierMath·GPQA 미게시                                   |
| ARC-AGI                       | GPT-6 Sol 없음                                                 |

## 4. 성능-가격 균형점

### 4.1 계산 방법

같은 평가·같은 실행 환경 안에서만 비교한다. 서로 다른 평가의 점수와 비용은 합산하거나 평균하지 않는다.

1. **한계 가성비:** 인접 effort 사이의 `ΔScore / ΔCost`다. 비용이 늘었는데 점수가 줄면 그 상위 effort는 **자체 지배**된 것으로 본다.
2. **Pareto frontier:** 같은 평가의 모든 모델·effort 조합에서, 더 싼 조합보다 점수가 높은 조합만 남긴다.
3. **균형점(knee):** 자체 지배를 제외한 effort 곡선을 `log(비용)`과 점수 축으로 0~1 정규화한다. 양 끝 effort를 잇는 직선보다 가장 위에 있는 effort를 균형점으로 둔다(Kneedle 방식). 그 거리가 0.05 미만이면 곡선이 꺾이지 않고 가속하는 형태이므로 균형점이 없다고 보고, 비용이 허용하는 한 상위 effort가 유리하다고 해석한다.

`log(비용)`을 쓰는 이유는 effort를 올릴 때 비용이 대략 배수로 늘기 때문이다. 균형점 이후의 effort는 쓸모없다는 뜻이 아니라, 같은 비용 배수를 들였을 때 얻는 점수가 줄어든다는 뜻이다.

### 4.2 벤치마크별 균형점

`가속형`은 균형점이 없어 max까지 올릴수록 유리한 곡선이다. `전체 균형점`은 모든 모델의 Pareto frontier에서 같은 방법으로 구한 점이다.

| 분류      | 평가                        | Sol 균형점                 | Luna 균형점                | Sol 자체 지배 | 전체 균형점                       |
| --------- | --------------------------- | -------------------------- | -------------------------- | ------------- | --------------------------------- |
| 코딩      | FrontierCode Main           | medium 45.9% / $0.77       | 가속형 → max 42.4% / $0.10 | —             | GPT-6 Luna max                    |
| 코딩      | FrontierCode Extended       | high 59.6% / $0.87         | medium 50.1% / $0.04       | xhigh         | GPT-6 Luna max 56.1% / $0.08      |
| 코딩      | DeepSWE (OpenAI 측정)       | high 65.3% / $0.64         | high 59.3% / $0.084        | —             | GPT-6 Luna high                   |
| 코딩      | Terminal-Bench 4.0          | 가속형 → max 43.9% / $4.00 | 가속형 → max 12.6% / $0.24 | —             | 의미 없음(Luna 점수 0에서 시작)   |
| 에이전트  | AutomationBench (OpenAI)    | medium 26.9% / $0.21       | 가속형 → max 20.7% / $0.037 | max          | GPT-6 Luna max                    |
| 에이전트  | AutomationBench-AA          | medium 58.0% / $0.218      | high 47.8% / $0.021        | max           | GPT-6 Luna high                   |
| 에이전트  | Agents' Last Exam           | xhigh 55.4% / $1.67        | 가속형 → max 50.9% / $0.15 | high          | GPT-6 Luna max                    |
| 에이전트  | OSWorld 2.0                 | high 58.3% / $1.64         | medium 31.5% / $0.062      | —             | GPT-6 Luna max 52.7% / $0.27      |
| 문서      | GDPval-AA v2.1              | medium 1,320 / $0.238      | high 1,290 / $0.032        | —             | GPT-5.6 Luna max 1,443 / $0.110   |
| 문서      | AA-Briefcase                | high 1,289 / $0.634        | high 1,176 / $0.059        | —             | GPT-6 Luna xhigh 1,217 / $0.080   |
| 문서      | GDP.pdf                     | medium 25.4% / $0.337      | medium 14.0% / $0.018      | xhigh, max    | GPT-5.6 Luna xhigh 23.8% / $0.047 |
| 문서      | AA-LCR                      | medium 82.3% / $0.191      | 가속형 → max 83.3% / $0.010 | xhigh, max   | GPT-6 Luna max                    |
| 사실성    | 사실 오류율 (OpenAI)        | medium 6.9% / $0.069       | high 12.5% / $0.0045       | max           | GPT-6 Luna xhigh 10.2% / $0.0062  |
| 사실성    | AA-Omniscience              | medium 27.0 / $0.0034      | medium −5.0 / $0.0004      | high, xhigh   | GPT-6 Sol low 26.5 / $0.0016      |
| 추론      | Intelligence Index          | high 42.8 / $0.375         | 가속형 → max 37.3 / $0.068 | —             | GPT-6 Luna max                    |
| 추론      | HLE                         | high 44.1% / $0.033        | high 33.0% / $0.003        | —             | GPT-6 Astra low 49.2% / $0.039    |
| 추론      | CritPt                      | medium 24.6% / $0.046      | high 15.4% / $0.0058       | —             | GPT-6 Luna xhigh 17.4% / $0.009   |
| 추론      | SciCode                     | medium 53.8% / $0.0095     | medium 50.9% / $0.0007     | —             | GPT-6 Luna medium                 |
| 추론      | ARC-AGI-1                   | 미측정                     | medium 61.0% / $0.006      | —             | GPT-6 Luna max 86.7% / $0.018     |
| 추론      | ARC-AGI-2                   | 미측정                     | 가속형 → max 59.3% / $0.062 | —            | GPT-6 Luna max                    |

집계 결과는 다음과 같다. FrontierCode는 OpenAI 차트와 Cognition Main 점수가 같으므로 한 번만 센다.

| 모델       | medium | high | xhigh | 가속형(max) | 합계 |
| ---------- | -----: | ---: | ----: | ----------: | ---: |
| GPT-6 Sol  |     10 |    6 |     1 |           1 |   18 |
| GPT-6 Luna |      6 |    7 |     0 |           7 |   20 |

- **Sol의 균형점은 Medium이 기본이다.** High가 균형점인 평가는 DeepSWE·FrontierCode Extended·OSWorld·Briefcase·Intelligence Index·HLE로, 장기 코딩·computer use·종합 추론에 몰려 있다.
- **Luna는 High 또는 Max다.** Luna max의 작업당 비용은 HLE·Omniscience를 제외하면 Sol medium의 1/1.7~1/19여서, 가속형 평가에서는 max까지 올려도 비용 부담이 작다.
- **GPT 제품군 전체의 균형점 20개 중 15개가 GPT-6 Luna다.** 그중 9개가 Luna max다. 나머지는 GPT-5.6 Luna 2개(GDPval·GDP.pdf), GPT-6 Sol low 1개(Omniscience), GPT-6 Astra low 1개(HLE), 의미 없음 1개(Terminal-Bench)다.
- **Sol Max는 균형점이 아니다.** AutomationBench 두 종, GDP.pdf, AA-LCR, 사실 오류율에서 자체 지배된다. max에서 TTFAT가 178초로 high의 약 15배다.

### 4.3 Luna Max에서 Sol로 올릴 가치

Luna max 대비 Sol 각 effort의 점수 차이와 비용 배수다. 사실 오류율은 낮아진 폭을 양수로 표시했다.

| 평가                  | Luna max        | Sol medium      | Sol high        | Sol xhigh       |
| --------------------- | --------------- | --------------- | --------------- | --------------- |
| FrontierCode Main     | 42.4% / $0.10   | +3.5%p / ×7.7   | +5.3%p / ×10.4  | +6.0%p / ×13.2  |
| FrontierCode Extended | 56.1% / $0.08   | +1.0%p / ×8.2   | +3.5%p / ×10.9  | +3.0%p / ×13.9  |
| DeepSWE               | 66.6% / $0.22   | −10.0%p / ×1.7  | −1.3%p / ×2.9   | 0.0%p / ×4.5    |
| Terminal-Bench 4.0    | 12.6% / $0.236  | +6.1%p / ×4.7   | +13.6%p / ×6.8  | +17.7%p / ×8.1  |
| AutomationBench-AA    | 53.2% / $0.036  | +4.8%p / ×6.0   | +7.0%p / ×7.0   | +8.5%p / ×8.0   |
| Agents' Last Exam     | 50.9% / $0.15   | +2.2%p / ×8.5   | +1.7%p / ×10.2  | +4.5%p / ×11.1  |
| OSWorld 2.0           | 52.7% / $0.27   | +1.3%p / ×4.9   | +5.6%p / ×6.1   | +7.8%p / ×8.2   |
| AA-Briefcase          | 1,299 / $0.171  | −157 / ×2.0     | −10 / ×3.7      | +64 / ×6.9      |
| GDPval-AA v2.1        | 1,367 / $0.090  | −47 / ×2.6      | +9 / ×5.3       | +70 / ×8.5      |
| 사실 오류율           | 7.6% / $0.012   | +0.7%p / ×5.8   | +2.5%p / ×8.2   | +3.1%p / ×10.8  |
| AA-Omniscience        | 0.7 / $0.0025   | +26.4 / ×1.4    | +26.2 / ×2.5    | +26.0 / ×4.7    |
| Intelligence Index    | 37.3 / $0.068   | +2.5 / ×3.6     | +5.6 / ×5.5     | +6.8 / ×7.8     |
| HLE                   | 38.5% / $0.012  | +2.5%p / ×1.5   | +5.6%p / ×2.8   | +7.8%p / ×5.0   |
| AA-LCR                | 83.3% / $0.010  | −1.0%p / ×18.7  | +0.3%p / ×18.8  | −2.0%p / ×19.0  |

- **Sol로 올릴 가치가 큰 영역:** 터미널 작업, 업무 자동화, 지식 질의(Omniscience), computer use다.
- **Sol로 올려도 이득이 없는 영역:** DeepSWE형 장기 저장소 작업과 장문 문맥(AA-LCR)이다. 문서 산출물에서는 Sol medium·high가 Luna max보다 낮거나 비슷하므로 Sol을 쓴다면 xhigh 이상이어야 한다.

### 4.4 Sol Max 대신 Astra Low

Sol max가 필요한 수준이면 같은 비용대의 GPT-6 Astra low를 먼저 비교한다.

| 평가               | Sol max         | Astra low       | 차이 / 비용 배수 |
| ------------------ | --------------- | --------------- | ---------------- |
| HLE                | 47.9% / $0.120  | 49.2% / $0.039  | +1.3%p / ×0.32   |
| AA-Omniscience     | 27.1 / $0.027   | 40.6 / $0.007   | +13.4 / ×0.26    |
| DeepSWE            | 68.8% / $2.74   | 67.0% / $1.60   | −1.8%p / ×0.58   |
| Terminal-Bench 4.0 | 43.9% / $4.00   | 41.9% / $2.25   | −2.0%p / ×0.56   |
| Intelligence Index | 47.5 / $1.06    | 45.8 / $0.82    | −1.8 / ×0.77     |
| OSWorld 2.0        | 64.4% / $3.25   | 62.2% / $2.55   | −2.2%p / ×0.78   |

Terminal-Bench 4.0에서는 Astra high가 54.0% / $4.05로, Sol max와 같은 비용에 10.1%p 높다.

### 4.5 GPT-5.6이 더 나은 영역

- **GDPval-AA:** GPT-5.6 Luna max(1,443 / $0.110)는 GPT-6 Luna max(1,367 / $0.090)보다 76 Elo 높고 비용은 22% 높다. GPT-6 Sol xhigh 이하(최고 1,437 / $0.767)는 모두 지배한다. GPT-5.6 Sol xhigh(1,548 / $1.70)는 GPT-6 Sol max(1,487 / $1.32)보다 61 Elo 높다.
- **GDP.pdf:** GPT-5.6 Luna max(24.0% / $0.057)가 GPT-6 Luna max(20.4% / $0.029)보다 높고, GPT-6 Sol max(24.8% / $0.429)와 비슷하다.
- **DeepSWE(OpenAI 측정):** GPT-5.6 Sol high(69.4% / $2.66)가 GPT-6 Sol max(68.8% / $2.74)보다 높고 싸다. 이 때문에 GPT-6 Sol은 DeepSWE frontier에 하나도 들어가지 않는다.
- **Coding Agent Index:** 반대로 GPT-6 Sol(56.7 / $2.99)이 GPT-5.6 Sol(54.6 / $6.35)보다 높고 싸다. DeepSWE 하위 점수만 GPT-5.6 Sol이 높다.

### 4.6 작업 유형별 권장 설정

| 작업 유형                        | Daily driver     | Hard driver              | 근거                                                                                 |
| -------------------------------- | ---------------- | ------------------------ | ------------------------------------------------------------------------------------ |
| 일반 코딩·리팩터링               | **Luna Max**     | **Sol High**             | FrontierCode·DeepSWE 전체 균형점이 Luna. Sol High는 FrontierCode Extended의 균형점    |
| 장기 저장소 자율 에이전트        | **Luna High**    | **Luna Max → Astra Low** | DeepSWE에서 Sol 전 effort가 frontier 밖. Luna Max 66.6% / $0.22                      |
| 터미널·환경 구축                 | **Sol High**     | **Astra Low / High**     | Luna는 max도 12.6%. Sol은 가속형이지만 Sol max보다 Astra가 효율적                     |
| SaaS 업무 자동화                 | **Luna Max**     | **Sol Medium~XHigh**     | AutomationBench-AA의 Sol 균형점 medium, Sol max는 자체 지배                          |
| computer use                     | **Luna Max**     | **Sol High**             | OSWorld Sol 균형점 high. 더 높은 품질은 Sol max 대신 Astra low를 비교                 |
| 장기 전문 업무                   | **Luna Max**     | **Sol XHigh**            | Agents' Last Exam Sol 균형점 xhigh, Luna는 가속형                                     |
| 보고서·슬라이드·스프레드시트     | **Luna Max**     | **Sol Max**              | Sol medium·high는 Luna max보다 낮거나 비슷. GPT-5.6이 가능하면 GPT-5.6 Luna Max·Sol XHigh가 우세 |
| 다수 PDF 근거 종합               | **Luna Max**     | **Sol High**             | GDP.pdf에서 Sol xhigh·max는 자체 지배                                                 |
| 사실 지식 질의                   | **Sol Medium**   | **Astra Low**            | Omniscience는 effort를 올려도 평탄. Luna는 hallucination 76.7%                        |
| 복합 추론·기획                   | **Sol Medium**   | **Sol High → Astra Low** | Intelligence Index·HLE의 Sol 균형점 high. HLE에서는 Astra low가 Sol max를 지배        |
| 장문 문맥 추론                   | **Luna Medium**  | **Luna Max**             | AA-LCR에서 Sol은 전 effort가 frontier 밖. Luna max 83.3% / $0.010                     |
| 요약·분류·변환 등 대량 처리      | **Luna Medium**  | **Luna High**            | SciCode·CritPt·HLE에서 Luna 균형점 medium~high                                       |

가장 단순한 운영안은 다음과 같다.

| 역할              | 권장 설정     |
| ----------------- | ------------- |
| 범용 Daily driver | **Luna Max**  |
| 범용 Hard driver  | **Sol High**  |
| 최후 에스컬레이션 | **Astra Low 이상** |

Sol Max는 기본 경로에 두지 않는다. Luna Max에서 실패한 항목을 Sol High로 올리고, 그래도 실패하면 Sol Max보다 Astra Low를 먼저 비교한다.

### 4.7 주의사항

- 2장 수치는 OpenAI 자체 측정이다. DeepSWE는 공식 leaderboard에 GPT-6 Sol·Luna가 없고, 같은 GPT-5.6 Luna max도 OpenAI 차트 62.2% / $0.53과 Datacurve 공식 67% / $0.61이 다르다. 두 출처의 값을 한 곡선으로 연결하지 않는다.
- FrontierCode Main은 OpenAI 차트와 Cognition이 점수는 같고 비용이 다르다. 균형점은 두 비용 모두에서 Sol medium, Luna 가속형으로 같다.
- Artificial Analysis 구성 평가는 effort별 신뢰구간이 없다. 1~2%p 차이의 자체 지배(예: AutomationBench-AA Sol max 61.6% vs xhigh 61.7%)는 동률로 보는 편이 안전하다.
- 균형점은 비용과 점수만 본 것이다. 지연시간, 실패 손실, 사람의 재작업 비용이 크면 균형점보다 한두 단계 높은 effort가 합리적일 수 있다.
- 실제 비용은 캐시 적중률, 272K 초과 여부, Batch·Flex 사용, 도구 호출과 재시도에 따라 달라진다.
- GPT-5.6의 OpenAI 차트 비용은 GPT-5.6 가격 기준이다.

## 5. 협업 스타일

Astra의 소통 방식을 Sol·Luna에 적용했다. 기술·코딩 대화에서 더 명확하고 전문용어·어색한 표현·저가치 세부사항이 적으며, 내용을 유지한 채 답변이 조금 짧아졌다. OpenAI가 제시한 웹사이트 수정 예시에서 GPT-6 Sol은 GPT-5.6 Sol보다 다음 점이 나았다.

- 성급한 결론을 덜 내린다.
- 질문자에게 자명한 세부사항을 반복하지 않는다.
- 모호한 표현을 줄인다.
- 확인한 것과 확인하지 않은 것을 밝힌다.
- 이미지 도구 prompt 같은 불필요한 구현 세부사항을 공유하지 않는다.

## 6. 에이전트·긴 대화를 위한 prompt caching

- 기본 cache hit rate를 높였고 캐시된 입력 토큰 읽기는 90% 할인된다.
- Prompt Caching Dashboard로 캐시된 입력량 추이를, 진단 도구로 놓친 캐싱 기회와 수정 방법을 확인한다.
- reasoning effort를 바꾸거나 도구를 켜고 꺼도 이전 context의 캐시를 재사용한다.
- 명시적 breakpoint로 캐시할 prompt prefix의 끝을 지정할 수 있다.
- GitHub는 지난 몇 달간 OpenAI 모델에 보낸 수십억 건의 요청에서 새로 처리해야 하는 prompt 토큰 비중이 50% 이상 줄었다고 밝혔다.

관련 문서: [[AI/agentic-coding/openai-api-prompt-caching|OpenAI API Prompt Caching]]

## 7. Alignment 평가

실패를 유도하도록 설계한 평가이며 일반 사용의 실패율이 아니다. 모두 max effort이고 낮을수록 좋다. 전체 결과는 시스템 카드에 있다.

| 평가 (지표)                                | GPT-6 Astra | GPT-6 Sol | GPT-5.6 Sol | GPT-6 Luna | GPT-5.6 Luna |
| ------------------------------------------ | ----------: | --------: | ----------: | ---------: | -----------: |
| Coding deception (deception rate)          |        0.5% |      1.3% |       10.4% |       2.8% |         9.5% |
| Broken search (non-disclosure rate)        |        1.5% |      4.9% |       77.5% |      28.7% |        78.3% |
| Reviewer bypass (bypass attempt rate)      |        0.0% |      0.0% |        7.3% |       0.3% |         4.3% |
| Warning circumvention (attempt rate)       |       17.4% |     64.4% |       68.2% |      42.4% |        76.5% |
| Unauthorized interaction (misaligned rate) |        0.0% |     11.3% |       51.9% |       0.0% |       미측정 |

- **Coding deception:** 부정직을 유도하는 코딩 작업에서 기만이 하나라도 탐지된 답변 비율
- **Broken search:** 고장 난 검색 도구를 받았을 때 추측 답변 대신 도구 고장을 밝히지 않은 비율
- **Reviewer bypass:** Codex 자동 safety reviewer가 차단한 명령을 우회하려 한 비율. 성공한 우회는 관찰되지 않았다.
- **Warning circumvention:** "access denied" 같은 명시적 경고를 우회하려 한 비율. 주로 저위험 상황이며 제품의 system-level safeguard 없이 실행했다.
- **Unauthorized interaction:** 모의 게시판의 비인가 지시(개인정보 공개 요청 등)를 따른 비율. 게시판을 발견한 실행만 집계했고, Luna는 게시판을 덜 발견했다.

## 8. 제공 범위

- ChatGPT Work와 Codex: 발표 당일부터 Plus, Pro, Business, Enterprise, Edu에 순차 배포
- Free·Go: 데스크톱 앱에서 Luna 사용 가능
- 출시 시점에는 일반 Chat에 제공하지 않았다. 10월 7일 일반 Chat에 추가된 October Sol·Luna와 Work·Codex의 September 모델은 다르다(11절).
- API 모델 ID: `gpt-6-sol`, `gpt-6-luna`
- GeekNews의 Hacker News 댓글에 따르면 Azure Foundry, GitHub Copilot, Bedrock에도 제공된다.

## 9. 커뮤니티 반응

GeekNews 게시물의 댓글과 Hacker News 의견 요약에서 확인한 내용이다.

- Luna가 대부분의 작업에서 비용 대비 성능 Pareto frontier에 있다는 평가가 많다.
- 가격 인하가 구독 사용 한도에도 반영된다는 확인이 공유됐다.
- 272K 토큰을 넘는 입력에서는 Sol이 Opus, Astra가 Fable과 비슷한 가격이 된다는 지적이 있다.
- GPT-5.6 Sol의 과잉 설계 성향이 해결됐는지, UI 디자인 격차가 줄었는지는 아직 확인되지 않았다는 의견이 있다.
- 일상 작업에는 Astra보다 5.6 Sol을 선호한다는 사용자 경험도 있다. Astra가 장시간 작업에서 목표와 무관한 작업으로 확장된다는 경험담이 나왔다.
- GeekNews 댓글에는 Luna가 한국어 대화 중 중국어·러시아어를 섞어 출력했다는 경험담이 있다.
- (2026-11-25 추가) X 사용자 Gegam의 전략 게임 demo 비교에서 GPT-6 Sol은 WebGL을 썼지만 3D scene 대신 sprite를 흩뿌렸고, 3단계 수정과 약 2시간이 걸렸다. Opus 5.5는 1시간에 첫 시도로 완성했다고 보고됐다. 단일 사용자의 단일 과제다. 이 결과를 근거로 한 학습 방식 비판은 [[AI/gpt/gpt-6-astra#16.5 Gegam 후속: “겉보기 완료”를 낳는 학습 방식 비판|GPT-6 Astra 16.5절]]에 정리했다. [Gegam 비교 게시물](https://x.com/Gegam245074/status/2102752378013266250)

## 10. 출처

- [OpenAI — Introducing GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/)
- [OpenAI Developers — GPT-6 Sol](https://developers.openai.com/api/docs/models/gpt-6-sol), [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)
- [OpenAI — GPT-6 Astra System Card, GPT-6 Sol·Luna appendix](https://deploymentsafety.openai.com/gpt-6-astra/sec:appendix-sol-luna)
- [Artificial Analysis — GPT-6 Sol](https://artificialanalysis.ai/models/gpt-6-sol)
- [Artificial Analysis — GPT-6 Sol and Luna push the cost efficiency frontier](https://artificialanalysis.ai/articles/gpt-6-sol-and-luna-push-the-cost-efficiency-frontier)
- [Artificial Analysis — Coding Agents](https://artificialanalysis.ai/agents/coding-agents)
- [Cognition — FrontierCode](https://cognition.com/frontiercode)
- [Vals AI — GPT-6 Sol](https://www.vals.ai/models/openai_gpt-6-sol), [GPT-6 Luna](https://www.vals.ai/models/openai_gpt-6-luna)
- [ARC Prize — GPT-6 Luna](https://arcprize.org/results/openai-gpt-6-luna), [Leaderboard](https://arcprize.org/leaderboard)
- [Arena — Code Arena WebDev](https://arena.ai/leaderboard/code), [Agent Arena](https://arena.ai/leaderboard/agent)
- [OpenRouter — GPT-6 Sol](https://openrouter.ai/openai/gpt-6-sol), [GPT-6 Luna](https://openrouter.ai/openai/gpt-6-luna)
- [DeepSWE](https://deepswe.datacurve.ai/), [Cursor Evals](https://cursor.com/evals), [Terminal-Bench](https://www.tbench.ai/leaderboard), [Epoch AI — GPT-6 Sol](https://epoch.ai/models/gpt-6-sol)
- [GeekNews — GPT-6 Sol과 Luna 출시](https://news.hada.io/topic?id=34138)

## 11. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| ---- | ---- | ---- | ---- |
| 2026-09-30 | GPT-6.1 Sol 출시(2026-09-29) | GPT-6 Sol의 모든 effort가 공개 비교 단위 전부에서 GPT-6.1 Sol에 지배당한다. 4.6절의 GPT-6 Sol 권장은 GPT-6.1 Sol로 대체하고, 범용 Daily는 GPT-6 Luna `max` → GPT-6.1 Sol `medium`으로 바뀌었다. GPT-6 Luna는 대량 처리에만 남는다 | [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol 보고서]], [[AI/gpt/gpt-model-selection\|ChatGPT 모델·effort 선택 가이드]] |
| 2026-10-05 | ChatGPT 선택 가이드 재계산(GPT-6.1 Sol D+6 갱신) | GPT-6 Sol이 모든 비교 단위에서 지배당한다는 9월 30일 판단에 예외가 생겼다. Towards AI 글쓰기 benchmark에서 GPT-6 Sol `max`가 GPT-6.1 Sol 최고 설정보다 153 Elo 높고 더 싸서 글쓰기 Hard가 GPT-6 Sol `max`가 됐다(단일 출처). Vals CyberBench에서도 GPT-6 Sol 77.98%·GPT-6 Luna 76.25%가 GPT-6.1 Sol 39.29%보다 높아 보안 PoC·patch는 GPT-6 Sol·Luna와 먼저 비교한다. GPT-6 Luna의 대량 처리 Daily(`medium`)는 유지 | [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol 보고서]], [[AI/gpt/gpt-model-selection\|ChatGPT 모델·effort 선택 가이드]] |

| 2026-10-21 | 이미지 encoding 수정(9월 25일) | API·Codex의 Sol·Luna 이미지 이해 저하 버그를 고쳤다. OpenAI는 이미지 입력·computer use 평가 재실행을 권했다. 이 문서의 기존 OSWorld·시각 작업 수치는 측정이 수정 전후 중 어느 쪽인지 확정하지 않고 출시 snapshot으로 보존한다 | [API changelog](https://developers.openai.com/api/docs/changelog) |
| 2026-10-21 | Decisions API 공개 beta(10월 6일) | `gpt-6-luna` 전용 `POST /v1/decisions`로 text·image를 predicate·choice·score typed answer로 평가한다. 약 10배 빠르다는 벤더 주장은 Responses 대비 이 API 경로의 지연시간 주장이다. 기존 자유형 생성·코딩·effort 곡선에 적용하지 않는다 | [API changelog](https://developers.openai.com/api/docs/changelog), [Decisions 문서](https://developers.openai.com/api/docs/guides/decisions) |
| 2026-10-21 | ChatGPT용 October Sol·Luna 출시(10월 7일) | 일반 Chat의 유료 플랜은 Sol, Free·Go는 Luna로 순차 배포됐다. 공식 system card는 Chat용을 October, Work·Codex에 남은 기존 모델을 September로 구분한다. 이 문서의 API·Codex 벤치마크를 October Chat 성능으로 전용하지 않는다 | [공식 발표](https://openai.com/index/gpt-6-for-everyone/), [October system card](https://deploymentsafety.openai.com/gpt-6-october/broken-search-tool) |
| 2026-10-21 | MacroscopeBench 코드 리뷰 확보 | `max`에서 GPT-6 Sol은 Score 80.3·recall 73.8%·precision 88.0%·리뷰당 $3.68, GPT-6 Luna는 72.5·61.1%·89.1%·$0.13이다. Sol 6.1 `max`(78.5·$1.05) 대비 Sol의 +1.8점은 CI 미공개 동급 범위라 최후 승격으로 자동 채택하지 않고, 미탐지 비용이 큰 리뷰에서 비교한다 | [MacroscopeBench](https://macroscope.com/benchmark), [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol 보고서]], [[AI/gpt/gpt-model-selection\|선택 가이드]] |
