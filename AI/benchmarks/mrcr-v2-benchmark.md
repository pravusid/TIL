---
title: 최신 LLM MRCR v2 벤치마크 결과
tags:
  - ai
  - ai-benchmark
  - long-context
---

# 최신 LLM MRCR v2 벤치마크 결과

**최초 조사: 2026년 8월 1일 · 보강: 2026년 8월 4일**

먼저 주의할 점이 있다. 현재 공개 자료에서 "MRCR v2"라는 명칭은 크게 두 가지 집계 방식으로 사용된다.

1. **OpenAI MRCR v2**
   - 특정 컨텍스트 구간만 평가한다: `64K–128K`, `128K–256K`, `512K–1M` 등
   - 보통 **Mean Match Ratio**를 쓴다
2. **Google GDM-MRCR v2**
   - `128K`: 128K 이하 샘플의 **누적 평균**
   - `1M`: 1M 지점의 **pointwise 점수**

따라서 예를 들어 OpenAI 방식의 `512K–1M 74%`와 Google 방식의 `1M pointwise 54%`는 **직접 비교하면 안 된다**. Google도 자사 방법론에서 이 차이를 명시한다. ([Google DeepMind][1])

MRCR는 긴 합성 대화 안에 같은 요청을 2·4·8회 숨겨 두고, 그중 "세 번째 요청의 답변"처럼 특정 순번의 내용을 정확히 반환하도록 요구하는 벤치마크다. 아래는 가장 어려운 **8-needle** 결과만 정리한 것이다. ([Hugging Face][2])

## 1. 벤치마크 정의와 채점 방식

점수를 해석하려면 데이터셋과 채점 규칙을 먼저 알아야 한다.

### 컨텍스트 구간

OpenAI 데이터셋은 프롬프트와 정답 토큰의 합을 기준으로 8개 구간을 두고, 각 구간에 100개 샘플을 배치한다. 구간 경계는 왼쪽 열림·오른쪽 닫힘이다. ([Hugging Face][2])

`[4096, 8192]` · `(8192, 16384]` · `(16384, 32768]` · `(32768, 65536]` · `(65536, 131072]` · `(131072, 262144]` · `(262144, 524288]` · `(524288, 1048576]`

Anthropic이 시스템 카드에서 쓰는 `256k` 표기는 `(128k, 256k]` 구간, `1M` 표기는 `(524k, 1024k]` 구간을 뜻한다. 아래 표의 `512K–1M`과 같은 구간이다. ([Anthropic][4])

### 채점

- 모델은 응답 맨 앞에 지정된 해시 문자열을 붙여야 한다. 해시가 없으면 **그 샘플은 0점**이다.
- 해시를 제거한 응답과 정답을 Python `difflib`의 `SequenceMatcher` 비율로 비교한다. 이 값이 Match Ratio다. ([Hugging Face][2])
- 즉 부분 일치도 점수를 받는다. Exact match로 바꾸면 최상위 모델도 약 6%p 떨어진다는 분석이 있다. 공개 점수는 실제 신뢰도보다 관대한 쪽이라는 뜻이다. ([nrehiew][17])

### v2 수정 내역

v1에는 생성 버그가 있었다. 데이터포인트의 약 10%에 목표 needle이 너무 많이 들어갔고, 약 5%는 정답 자체가 틀렸다. 2025년 12월에 약 15%를 수정했고, 수정된 샘플에는 `date_added` 필드가 붙었다. v1 점수와 v2 점수를 섞으면 안 되는 이유다. ([Hugging Face][2])

### 노이즈 하한

Google DeepMind의 공식 구현체는 무작위 응답의 기대 점수를 두 가지로 제시한다. ([GitHub][13])

- 아무 응답이나 고르는 전략: 약 **1%**
- 관련 needle 중에서만 고르는 전략: 약 `1 / needle 수` → 8-needle에서 약 **15%**

**이 하한 근처의 점수는 실질적으로 검색에 실패했다는 뜻이다.** 아래 표의 GLM-4.7 8.6%, Qwen3-Next-80B-A3B 10.9%, Claude Sonnet 4.5의 128–256K 10.8% 같은 값은 순위표의 하위권이 아니라 사실상 측정 하한이다. 이 구현체는 8M 토큰까지 평가할 수 있고, 기본 지표와 관대한(lenient) 지표를 함께 제공한다.

## 2. OpenAI MRCR v2: 컨텍스트 구간별 점수

### OpenAI 최신 모델

단위: %, `—`는 공개 점수 없음.

| 모델                 |     4–8K |    8–16K |   16–32K |   32–64K |  64–128K | 128–256K | 256–512K |  512K–1M |
| -------------------- | -------: | -------: | -------: | -------: | -------: | -------: | -------: | -------: |
| **GPT-5.6 Sol**      |        — |        — |        — |        — |        — |        — | **91.5** |     73.8 |
| **GPT-5.6 Terra**    |        — |        — |        — |        — |        — |        — |     89.6 |     72.5 |
| **GPT-5.6 Luna**     |        — |        — |        — |        — |        — |        — |     41.3 |     41.3 |
| **GPT-5.5**          | **98.1** | **93.0** |     96.5 |     90.0 |     83.1 | **87.5** |     81.5 | **74.0** |
| **GPT-5.4**          |     97.3 |     91.4 | **97.2** |     90.5 | **86.0** |     79.3 |     57.5 |     36.6 |
| **GPT-5.2 Thinking** | **98.2** |     89.3 |     95.3 | **92.0** |     85.6 |     77.0 |        — |        — |

GPT-5.6은 OpenAI가 256K 이상 구간만 공개했다. GPT-5.5는 GPT-5.4보다 64–128K에서는 낮지만, 128K를 넘어가면서 크게 앞서며 512K–1M에서는 74.0% 대 36.6%를 기록한다. ([OpenAI][3])

소형 모델인 GPT-5.4 mini는 33.6, GPT-5.4 nano는 33.1로 집계된다. 다만 이 두 값은 OpenAI 공개표가 아니라 집계 사이트가 구간 표기 없이 싣고 있는 단일 대표값이므로, 위 표의 어느 구간에 대응하는지는 확인되지 않는다. ([LLM Stats][11])

### 다른 회사 모델 및 외부 평가

| 모델·설정                                    | 64–128K | 128–256K |  512K–1M | 평가 출처               |
| -------------------------------------------- | ------: | -------: | -------: | ----------------------- |
| **Claude Opus 4.6, 64K extended thinking**   |       — |     91.9 | **78.3** | Anthropic, 5회 평균     |
| **Claude Opus 4.6, max thinking**            |       — | **93.0** |     76.0 | Anthropic, 5회 평균     |
| **Claude Sonnet 4.6, 64K extended thinking** |       — | **90.6** |     65.1 | Anthropic, 5회 평균     |
| **Claude Sonnet 4.6, max thinking**          |       — |     90.3 | **65.8** | Anthropic, 5회 평균     |
| **Claude Opus 4.7, max thinking**            |       — |     59.2 |     32.2 | Anthropic               |
| **Gemini 3.1 Pro, thinking high**            |       — |     59.1 |     25.9 | Anthropic/Context Arena |
| **Gemini 3 Flash, thinking**                 |       — |     58.5 |     32.6 | Anthropic/Context Arena |
| **Gemini 3 Pro, thinking**                   |       — |     45.4 |     24.5 | Anthropic/Context Arena |
| **Claude Sonnet 4.5, 64K thinking**          |       — |     10.8 |     18.5 | Anthropic               |
| **Kimi K2.5**                                |    26.9 |        — |        — | Context Arena           |
| **Grok 4.1 Fast, thinking**                  |    25.7 |        — |      7.9 | Context Arena           |
| **DeepSeek V3.2, thinking**                  |    21.2 |        — |        — | Context Arena           |
| **Qwen3-Next-80B-A3B, thinking**             |    10.9 |        — |        — | Context Arena           |
| **GLM-4.7**                                  |     8.6 |        — |        — | Context Arena           |

Claude Opus 4.6과 Sonnet 4.6 점수는 Anthropic이 기본 샘플링으로 5회 평가한 평균이다. Anthropic 토크나이저 기준으로는 일부 1M 샘플이 공개 API의 1M 한도를 넘는다는 제약도 있다. ([Anthropic][4])

Opus 4.7과 Gemini 3.1 Pro의 256K·1M 점수는 Anthropic 시스템 카드에 수록됐으며, Opus 4.7의 59.2%·32.2%는 OpenAI의 GPT-5.5 공개표와도 일치한다. ([Hugging Face][5])

Kimi·DeepSeek·Grok·Qwen·GLM 점수는 Context Arena 화면에서 전사해 EvalEval 데이터 저장소에 등록한 제3자 결과다. 공급자 공식 점수보다 신뢰도를 한 단계 낮게 보는 것이 적절하다. ([Hugging Face][6])

### OpenAI 방식에서의 선두

| 구간     | 현재 최고 공개 점수                     |
| -------- | --------------------------------------- |
| 64–128K  | GPT-5.4: **86.0%**                      |
| 128–256K | Claude Opus 4.6 max: **93.0%**          |
| 256–512K | GPT-5.6 Sol: **91.5%**                  |
| 512K–1M  | Claude Opus 4.6 64K thinking: **78.3%** |

다만 512K–1M에서 Claude Opus 4.6과 GPT-5.6은 서로 다른 회사의 평가 하네스에서 나온 값이므로, 완전한 동일 조건 비교라고 단정하기는 어렵다. ([OpenAI][3])

## 3. Google GDM-MRCR v2 결과

### 128K 누적 평균 및 1M pointwise

| 순위 | 모델                  | 128K 누적 평균 | 1M pointwise |
| ---: | --------------------- | -------------: | -----------: |
|    1 | **GPT-5.5**           |       **94.8** |            — |
|    2 | **Gemini 3.6 Flash**  |       **91.8** |     **54.0** |
|    3 | Gemini 3.1 Pro        |           84.9 |         26.3 |
|    3 | Claude Sonnet 4.6     |           84.9 |            — |
|    5 | Claude Opus 4.6       |           84.0 |            — |
|    6 | GPT-5.2               |           83.8 |            — |
|    7 | Grok 4.5              |           81.4 |            — |
|    8 | Gemini 3.5 Flash      |           77.3 |     **26.6** |
|    9 | Gemini 3 Pro          |           77.0 |         26.3 |
|   10 | GPT-5.6 Luna          |           74.8 |            — |
|   11 | Gemini 3.5 Flash-Lite |           72.2 |         21.3 |
|   12 | Claude Sonnet 5       |           71.6 |            — |
|   13 | Gemini 3 Flash        |           67.2 |         22.1 |
|   14 | Gemini 3.1 Flash-Lite |           60.1 |         12.3 |
|   15 | Claude Opus 4.7       |           59.3 |            — |
|   16 | GPT-5.4 mini          |           42.7 |            — |
|   17 | Claude Haiku 4.5      |           35.3 |            — |

Google의 2026년 7월 최신 비교표에는 Gemini 3.6 Flash, GPT-5.6 Luna, Grok 4.5, Claude Sonnet 5가 포함되어 있다. Gemini 모델과 Grok 4.5는 Google이 자체 평가했으며, 다른 회사 모델은 공개된 결과 또는 Context Arena 결과를 사용했다. ([Google DeepMind][7])

GPT-5.5·Claude Sonnet 4.6·Claude Opus 4.7 등의 128K 점수는 Gemini 3.5 Flash 모델 카드, Claude Opus 4.6·GPT-5.2 결과는 Gemini 3.1 Pro 모델 카드에서 확인된다. ([Google DeepMind][8])

Flash-Lite 계열과 GPT-5.4 mini·Claude Haiku 4.5 결과는 Gemini 3.5 Flash-Lite 공식 비교표에 수록돼 있다. ([Google DeepMind][9])

세대 간 낙차를 보려면 구세대 값이 참고가 된다. Gemini 2.5 Pro의 8-needle 점수는 128K 이하에서 54.3~58.0%, 1M pointwise에서 16.4%다. 흔히 인용되는 "Gemini 128K 91.5%"는 이 모델의 8-needle 점수가 아니다. 자세한 내용은 7.3절에서 다룬다. ([yage.ai][15])

### GDM 방식에서의 선두

- **128K 누적 평균:** GPT-5.5, 94.8%
- **최신 모델 중 128K:** Gemini 3.6 Flash, 91.8%
- **1M pointwise:** Gemini 3.6 Flash, 54.0%
- **다음 1M 결과:** Gemini 3.5 Flash 26.6%, Gemini 3.1 Pro·Gemini 3 Pro 26.3%

Gemini 3.6 Flash는 1M pointwise에서 직전 Gemini 3.5 Flash의 26.6%보다 약 두 배 높은 54.0%를 기록했다. ([Google DeepMind][7])

## 4. 오픈웨이트 모델 결과

### Gemma 4

Gemma 4 기술 보고서는 별도의 `MRCR v2 8-needle, 128k` 수치를 공개했다.

| 모델                     | MRCR v2 8-needle 128K |
| ------------------------ | --------------------: |
| **Gemma 4 31B**          |              **66.4** |
| Gemma 4 26B-A4B          |                  44.1 |
| Gemma 4 12B              |                  43.4 |
| Gemma 4 E4B              |                  25.4 |
| Gemma 4 E2B              |                  19.1 |
| Gemma 3 27B non-thinking |                  13.5 |

Gemma 4 모델은 thinking 모드이고, Gemma 3 27B만 non-thinking으로 표기되어 있다. 다만 보고서 표에는 이 128K 점수가 **누적 평균인지 64–128K 구간 점수인지 명확하게 적혀 있지 않으므로**, 위의 OpenAI·GDM 표와 분리해 보는 것이 안전하다. ([arXiv][10])

E2B의 19.1%와 Gemma 3 27B의 13.5%는 1절의 노이즈 하한(8-needle 약 15%)과 겹친다. 이 두 값의 차이는 성능 차이로 읽을 신호가 아니다.

### DeepSeek V4

DeepSeek V4 기술 보고서는 단일 점수 대신 컨텍스트 길이별 곡선을 공개했다. ([Hugging Face][14])

| 모델                    |  256K까지 |       1M |
| ----------------------- | --------: | -------: |
| **DeepSeek V4-Pro-Max** | 0.82 이상 | **0.59** |
| DeepSeek V4-Flash-Max   |         — |     0.49 |

- 128K까지는 검색 성능이 안정적이고, 그 이후부터 저하가 시작된다.
- 집계 사이트가 DeepSeek V4 Pro의 MRCR v2 점수로 싣는 **83.5%는 구간이 명시되지 않은 값**이다. 1M 결과인 0.59와 같은 지점이 아니다.
- 단일 needle 계열인 NIAH-2의 1M 결과에서는 V4-Pro가 78%로, GPT-5.5 96%·Gemini 3 99%·Claude Opus 4.7 89%보다 낮다. 200K에서 1M 사이 낙폭도 네 모델 중 가장 크다. 이 대비는 제3자 리뷰가 정리한 것이며, KV 캐시를 줄이는 어텐션 압축의 대가로 해석된다.

**현재 공개된 8-needle 결과 기준으로 오픈웨이트 최고 성능은 1M에서 DeepSeek V4-Pro-Max(0.59), 128K에서 Gemma 4 31B(66.4%)다.** 두 값은 집계 방식이 달라 서로 비교할 수 없다.

## 5. Anthropic은 Opus 5에서 MRCR을 걷어냈다

이번 보강에서 확인한 가장 큰 변화다. **2026년 7월 24일 공개된 Claude Opus 5 시스템 카드에는 MRCR이 한 번도 등장하지 않는다.** 193쪽 전체에서 `MRCR`·`needle` 문자열이 검색되지 않는다. ([Anthropic][12])

대신 `8.9 Long context` 절 전체를 **ProgramBench** 하나로 채웠다.

### ProgramBench

컴파일된 바이너리와 프로젝트 문서만 주고, 인터넷과 디컴파일러 없이 원래 프로그램의 동작을 재현하는 코드베이스를 다시 만들게 하는 200개 과제다. jq·ripgrep 같은 소형 유틸리티부터 FFmpeg·SQLite·PHP 인터프리터까지 포함한다. 채점은 에이전트 퍼징으로 생성한 247,000개 이상의 동작 테스트로 한다.

- 참조 바이너리 자체가 히든 테스트에서 0.9 미만인 34개 과제를 제외해 **166개**로 평가한다.
- 에피소드를 5회 돌린다. 각 에피소드는 이전 에피소드의 코드베이스를 이어받되 **컨텍스트 예산 1M 토큰으로 새로 시작**한다.

| 모델              | 1회차 |  5회차 |
| ----------------- | ----: | -----: |
| **Claude Opus 5** |    83 | **93** |
| Claude Mythos 5   |    84 | **93** |
| Claude Opus 4.8   |    80 |     90 |

Anthropic은 "Opus 5의 에피소드가 1M 토큰 창 전체에 걸친 컨텍스트 길이를 포괄하고, 과제가 실제 다운스트림 용례와 밀접하게 맞닿은 long context 능력을 시험하므로 ProgramBench가 long context 코딩 성능의 강한 척도라고 본다"고 적었다. ([Anthropic][12])

### 해석

- **MRCR의 대체가 아니라 평가 축의 이동이다.** ProgramBench는 검색 정확도가 아니라 긴 컨텍스트에서의 에이전트 코딩 결과를 측정한다. 두 점수는 비교 가능한 축이 아니다.
- 시스템 카드의 표준 설정은 adaptive thinking max effort, 기본 샘플링, 5회 평균, 컨텍스트 1M 이하다. 경쟁사 수치는 각 개발사의 시스템 카드나 리더보드에서 가져왔다고 명시한다.
- 다중 에이전트 절의 ProgramBench·BrowseComp 점수는 **사전 릴리스 구성에서, 미공개 effort 설정으로, 세이프가드 분류기 없이** 수집됐다고 밝히고 있다. 단일 에이전트 결과와 같은 조건이 아니다.
- 이 전환은 정적 long-context 벤치마크가 에이전트 성능을 잘 예측하지 못한다는 7.4절의 지적과 방향이 같다.

### MRCR 점수가 없는 최신 모델

다음 모델의 직접적인 MRCR v2 수치는 공식 자료에서 확인되지 않는다.

- Claude Opus 5 — 시스템 카드에서 MRCR을 다루지 않는다
- Claude Opus 4.8 — 공급자 공식 점수 없음. 제3자 집계에만 등장하며 구간 정의를 확인하지 못했다
- Claude Mythos 5 및 Mythos Preview, Claude Fable 5
- GPT-5.6 Sol·Terra의 128K 이하 결과
- Claude Sonnet 5의 1M 결과, Grok 4.5의 1M 결과

OpenAI의 GPT-5.6 비교표도 Claude Mythos 5·Opus 4.8의 MRCR 칸을 공란으로 두고 있으며, Google은 Sonnet 5와 Grok 4.5의 128K 누적 평균만 제시한다. ([OpenAI][3])

## 6. 사례: Claude Opus 4.7 장문 컨텍스트 회귀

MRCR 점수가 세대 교체에서 절반으로 떨어진 사례다. Opus 4.6 → 4.7에서 256K가 91.9% → 59.2%(-32.7%p), 1M이 78.3% → 32.2%(-46.1%p)로 내려갔다. Anthropic 시스템 카드는 장문 다중 needle 검색에서 Opus 4.6의 64K extended thinking 설정이 4.7을 앞선다고 직접 밝혔다. ([Hugging Face][5])

제3자 분석(2026년 4월 18일)은 세 가지 가설을 제시한다. 어느 것도 Anthropic이 확인해 준 설명은 아니다. ([WentuoAI][16])

1. 장시간 에이전트 워크플로 최적화에 자원을 쏟으면서 장거리 어텐션 정밀도를 희생했다
2. 128K를 넘어서면서 중간 구간을 놓치는 "lost in the middle" 징후가 나타난다
3. 토크나이저 리팩터링이 의미 경계와 토큰 위치를 바꿔 4.6의 검색 능력이 승계되지 않았다

버전이 올라가면 장문 성능도 함께 오른다는 가정은 성립하지 않는다. 장문 작업이 핵심이라면 실제 사용 길이에서 직접 측정해야 한다.

## 7. 해석할 때 주의할 점

### 7.1 같은 모델·같은 구간인데 점수가 셋

GPT-5.2의 256K 8-needle 점수는 인용처마다 다르다. ([yage.ai][15])

| 값        | 출처                    |
| --------- | ----------------------- |
| **77.0%** | OpenAI 공식, xhigh 추론 |
| **70.0%** | OpenAI 자체 집계값      |
| **63.9%** | Anthropic이 인용한 값   |

추론 강도 설정, 집계 방식(구간 단위 평균 대 샘플 가중 평균), 샘플링 파라미터가 다르면 같은 벤치마크에서도 10%p 넘게 벌어진다. OpenAI는 xhigh, Anthropic은 max thinking, Context Arena는 자체 표준 설정을 쓴다.

### 7.2 집계 사이트의 통합 순위표

2026년 8월 4일 기준 LLM Stats의 MRCR v2 (8-needle) 순위표는 21개 모델을 한 줄로 세우고 있으며, 전부 자체 보고값이다. 여기에는 다음이 뒤섞여 있다. ([LLM Stats][11])

- GPT-5.6 Sol `0.915` — 256–512K 구간 점수
- Claude Opus 4.6 `0.760` — 512K–1M 구간 점수
- Gemma 4 31B `0.664` — 128K 점수
- Gemini 3.1 Flash-Lite `0.601` — 128K 누적 평균
- Gemini 3.6 Flash `0.540` — 1M pointwise 점수

이 표에서 Gemini 3.1 Flash-Lite가 Gemini 3.6 Flash보다 위에 오는 것은 성능 차이가 아니라 집계 지점 차이다. **이런 통합 순위는 유효한 모델 비교가 아니다.**

다른 집계 사이트는 표본이 더 작다. BenchLM의 128K–256K 구간은 2개 모델, AI Release Tracker의 1M pointwise는 3개 모델만 싣고 있다. ([BenchLM][18], [AI Release Tracker][19])

### 7.3 needle 수와 버전 혼동

"Gemini 128K 91.5%"처럼 자주 인용되는 값은 4-needle이거나 MRCR v1일 가능성이 높다. Google 자체 기술 보고서의 Gemini 2.5 Pro 8-needle 128K 이하 점수는 54.3~58.0%에 그친다. needle 수가 바뀌면 난이도가 크게 달라지므로, 인용 전에 항상 어느 변형인지 확인해야 한다. ([yage.ai][15])

### 7.4 MRCR 자체의 한계

- **점수가 관대하다.** Mean Match Ratio는 부분 일치를 인정한다. Exact match로 채점하면 최상위 모델도 약 6%p 떨어진다.
- **검색이지 추론이 아니다.** "테이퍼에 관한 두 번째 시를 반복하라"는 과제는 "이 재무 보고서에서 오류를 찾아라"와 요구 능력이 다르다.
- **다운스트림 예측력이 낮다.** RULER·BABILong·MRCR 같은 합성 진단은 실패 모드를 해석하기 쉽지만 실제 성능을 예측하지 못한다는 것이 HELMET 등에서 지적됐다. 10개 모델을 대상으로 한 분석에서도 정적 long-context 벤치마크와 에이전트 성능의 상관은 일관되게 낮았다.
- **컨텍스트 창을 벤치마크가 못 따라간다.** 모델은 1M·10M을 광고하지만 MRCR v2·RULER·LongBench v2는 128K가 길다고 여겨지던 시기에 설계됐다.

이상은 벤치마크 비평 문헌의 정리이며, 실효 컨텍스트가 광고값의 60~70% 수준이라는 관측과도 맞물린다. ([nrehiew][17], [Awesome Agents][20])

## 8. 결론

현재 공개 결과를 동일 조건끼리 정리하면 다음과 같다.

| 평가 지점       | 최고 모델                    | 점수 |
| --------------- | ---------------------------- | ---: |
| 128K 누적 평균  | GPT-5.5                      | 94.8 |
| 128–256K 구간   | Claude Opus 4.6 max          | 93.0 |
| 256–512K 구간   | GPT-5.6 Sol                  | 91.5 |
| 512K–1M 구간    | Claude Opus 4.6 64K thinking | 78.3 |
| 1M pointwise    | Gemini 3.6 Flash             | 54.0 |
| 오픈웨이트 128K | Gemma 4 31B                  | 66.4 |
| 오픈웨이트 1M   | DeepSeek V4-Pro-Max          | 59.0 |

읽는 방법은 네 가지로 요약된다.

1. **행을 가로질러 비교하지 않는다.** 평가 지점과 집계 방식이 다르다.
2. **15% 근처 점수는 실패로 읽는다.** 8-needle의 무작위 기대값이 그 부근이다.
3. **버전이 올라간다고 장문 성능이 따라 오르지 않는다.** Opus 4.7이 반례다.
4. **최신 모델일수록 MRCR 점수가 없다.** Anthropic은 Opus 5에서 장문 평가를 ProgramBench 같은 에이전트 과제로 옮겼다. MRCR만으로 최신 세대를 줄 세우기는 이미 어렵다.

## 참고 자료

[1]: https://deepmind.google/models/evals-methodology/gemini-3-6-flash 'Gemini 3.6 Flash - Evaluations Approach, Methodology & Approach'
[2]: https://huggingface.co/datasets/openai/mrcr 'openai/mrcr · Datasets at Hugging Face'
[3]: https://openai.com/index/gpt-5-6/ 'GPT-5.6: Frontier intelligence that scales with your ambition | OpenAI'
[4]: https://www.anthropic.com/claude-sonnet-4-6-system-card 'Claude Sonnet 4.6 System Card'
[5]: https://huggingface.co/datasets/evaleval/EEE_datastore/discussions/119/files 'evaleval/EEE_datastore · [ACL Shared Task] Add OpenAI MRCR v2 (8-needle) leaderboard results'
[6]: https://huggingface.co/datasets/evaleval/EEE_datastore/discussions/119 'evaleval/EEE_datastore · [ACL Shared Task] Add OpenAI MRCR v2 (8-needle) leaderboard results'
[7]: https://deepmind.google/models/gemini/flash/ 'Gemini 3.6 Flash — Google DeepMind'
[8]: https://deepmind.google/models/model-cards/gemini-3-5-flash/ 'Gemini 3.5 Flash - Model Card — Google DeepMind'
[9]: https://deepmind.google/models/gemini/flash-lite/ 'Gemini 3.5 Flash-Lite — Google DeepMind'
[10]: https://arxiv.org/html/2607.02770v1 'Gemma 4 Technical Report'
[11]: https://llm-stats.com/benchmarks/mrcr-v2-%288-needle%29 'MRCR v2 (8-needle) Leaderboard - Benchmarks'
[12]: https://www.anthropic.com/document/claude-opus-5-system-card 'System Card: Claude Opus 5 (2026-07-24)'
[13]: https://github.com/google-deepmind/eval_hub/tree/master/eval_hub/mrcr_v2 'google-deepmind/eval_hub · mrcr_v2'
[14]: https://huggingface.co/blog/deepseekv4 'DeepSeek-V4: a million-token context that agents can actually use'
[15]: https://yage.ai/share/long-context-benchmark-en-20260315.html 'Long Context Benchmarks: All Three Hit 1M — Now What?'
[16]: https://blog.wentuo.ai/en/claude-opus-4-7-long-context-regression-en.html 'Claude Opus 4.7 long context capability regression test'
[17]: https://nrehiew.github.io/blog/long_context/ 'Evaluating Long Context (Reasoning) Ability'
[18]: https://benchlm.ai/benchmarks/mrcrv2_128_256 'MRCR v2 128K-256K Benchmark | BenchLM.ai'
[19]: https://aireleasetracker.com/benchmark/mrcr-v2-1m 'MRCR v2 (8-needle) (1M pointwise) Benchmark'
[20]: https://awesomeagents.ai/leaderboards/long-context-benchmarks-leaderboard/ 'Long-Context Benchmarks Leaderboard: MRCR, RULER, and LongBench v2'

### 1차 자료

1. [openai/mrcr 데이터셋 카드](https://huggingface.co/datasets/openai/mrcr) — 구간 경계, 채점 방식, v2 수정 내역
2. [google-deepmind/eval_hub · mrcr_v2](https://github.com/google-deepmind/eval_hub/tree/master/eval_hub/mrcr_v2) — GDM 공식 구현, 노이즈 하한
3. [System Card: Claude Opus 5 (2026-07-24)](https://www.anthropic.com/document/claude-opus-5-system-card) — MRCR 미수록, ProgramBench로 대체
4. [Claude Sonnet 4.6 System Card](https://www.anthropic.com/claude-sonnet-4-6-system-card)
5. [GPT-5.6 | OpenAI](https://openai.com/index/gpt-5-6/)
6. [Gemini 3.6 Flash — Google DeepMind](https://deepmind.google/models/gemini/flash/) · [평가 방법론](https://deepmind.google/models/evals-methodology/gemini-3-6-flash)
7. [Gemini 3.5 Flash 모델 카드](https://deepmind.google/models/model-cards/gemini-3-5-flash/) · [Gemini 3.5 Flash-Lite](https://deepmind.google/models/gemini/flash-lite/)
8. [Gemma 4 Technical Report](https://arxiv.org/html/2607.02770v1)
9. [DeepSeek-V4: a million-token context that agents can actually use](https://huggingface.co/blog/deepseekv4)

### 제3자 집계·분석

10. [MRCR v2 (8-needle) Leaderboard — LLM Stats](https://llm-stats.com/benchmarks/mrcr-v2-%288-needle%29)
11. [MRCR v2 128K–256K — BenchLM](https://benchlm.ai/benchmarks/mrcrv2_128_256) · [1M pointwise — AI Release Tracker](https://aireleasetracker.com/benchmark/mrcr-v2-1m)
12. [Long-Context Benchmarks Leaderboard — Awesome Agents](https://awesomeagents.ai/leaderboards/long-context-benchmarks-leaderboard/)
13. [Long Context Benchmarks: All Three Hit 1M — Now What?](https://yage.ai/share/long-context-benchmark-en-20260315.html)
14. [Claude Opus 4.7 long context capability regression test](https://blog.wentuo.ai/en/claude-opus-4-7-long-context-regression-en.html)
15. [Evaluating Long Context (Reasoning) Ability](https://nrehiew.github.io/blog/long_context/)
16. [evaleval/EEE_datastore · MRCR v2 8-needle 리더보드 결과](https://huggingface.co/datasets/evaleval/EEE_datastore/discussions/119)

## 부록: 조사 방법

이 문서에 데이터를 추가할 때 따르는 절차다. 2026년 8월 4일 보강 작업에서 실제로 쓴 방법을 정리했다.

### A. 자료원 우선순위

숫자를 넣기 전에 출처를 아래 등급으로 분류한다. 등급이 낮은 값은 등급이 높은 값과 같은 표에 섞지 않고, 표 안에 출처 열을 두거나 본문에서 등급을 밝힌다.

| 등급 | 자료원                                                    | 취급                                         |
| ---- | --------------------------------------------------------- | -------------------------------------------- |
| 1차  | 모델 개발사의 시스템 카드·모델 카드·기술 보고서           | 그대로 인용한다                              |
| 1차  | 벤치마크 원본 저장소(데이터셋 카드, 공식 구현체)          | 방법론·채점·하한 근거로 쓴다                 |
| 2차  | 개발사가 자사 자료에 실은 **경쟁사** 점수                 | 인용 경로를 함께 적는다                      |
| 3차  | Context Arena 등 독립 평가 사이트                         | 평가 설정이 다르므로 별도 열로 분리한다      |
| 4차  | LLM Stats·BenchLM 등 집계 사이트, 개인 블로그, SNS 게시물 | 구간 미상 값이 많다. 단독 근거로 쓰지 않는다 |

**4차 자료의 수치는 반드시 1차 자료로 되짚어 확인한다.** 확인되지 않으면 숫자를 싣지 말고 "제3자 집계에만 등장하며 구간 미확인"처럼 상태만 적는다. 이번 보강에서 Claude Opus 4.8의 Context Arena 구간별 점수를 이렇게 처리했다.

### B. 새 점수를 추가할 때 반드시 확인할 6가지

숫자 하나를 넣을 때마다 아래를 확인한다. 하나라도 모르면 그 사실을 본문에 적는다.

1. **집계 방식** — OpenAI 구간별인가, GDM 누적 평균/pointwise인가
2. **컨텍스트 구간** — `(128k, 256k]`처럼 경계까지. "128K"만으로는 누적인지 구간인지 알 수 없다
3. **needle 수와 버전** — 8-needle인가, v1인가 v2인가
4. **추론 설정** — xhigh / max thinking / 64K extended thinking / non-thinking
5. **시행 횟수와 샘플링** — 단일 실행인가 n회 평균인가
6. **평가 주체** — 자체 평가인가, 경쟁사 인용인가, 제3자 평가인가

### C. 확인해야 할 자료원 목록

새 모델이 나오면 아래 순서로 훑는다.

- **OpenAI** — 모델 발표 페이지의 long context 비교표
- **Anthropic** — 시스템 카드 PDF. 다만 6절·5절에서 보듯 MRCR 수록 여부 자체가 세대마다 다르다
- **Google DeepMind** — 모델 카드와 `evals-methodology` 페이지. 집계 정의가 여기 적혀 있다
- **오픈웨이트** — arXiv 기술 보고서, Hugging Face 모델·데이터셋 카드
- **벤치마크 원본** — [openai/mrcr](https://huggingface.co/datasets/openai/mrcr), [google-deepmind/eval_hub](https://github.com/google-deepmind/eval_hub/tree/master/eval_hub/mrcr_v2)

### D. 도구별 접근 제약

이번 조사에서 실제로 막힌 지점이다. 같은 시행착오를 반복하지 않도록 기록한다.

| 대상                             | 결과                                                                            |
| -------------------------------- | ------------------------------------------------------------------------------- |
| Context Arena (contextarena.ai)  | JS 렌더링이라 본문이 비어서 온다. 화면 값이 필요하면 브라우저 자동화가 필요하다 |
| Anthropic 시스템 카드 PDF        | 파일이 10MB를 넘어 일반 페치 도구로는 열리지 않는다. 내려받아 직접 파싱한다     |
| `www.anthropic.com/document/...` | `www-cdn.anthropic.com`으로 307 리다이렉트된다. 리다이렉트 URL로 다시 요청한다  |
| benchmarklist.com                | 403을 반환한다                                                                  |
| GitHub 저장소 README             | `raw.githubusercontent.com` 경로가 가장 안정적이다                              |

### E. 시스템 카드 PDF에서 수치 추출

Anthropic 시스템 카드는 200쪽 안팎이라 통독하지 않는다. 파일을 내려받아 텍스트를 추출한 뒤 키워드로 위치를 좁힌다.

- 내려받는 데 2분 이상 걸리므로 백그라운드로 실행한다.
- 추출한 텍스트는 단어 사이에 줄바꿈이 섞인다. **공백을 정규화한 뒤 검색해야** `MRCR` 같은 키워드가 잡힌다.
- 목차의 `Capabilities` 절을 먼저 읽으면 어떤 장문 평가를 실었는지 한눈에 확인된다.
- **키워드가 안 나오는 것 자체가 결과다.** Opus 5 카드에 `MRCR`이 없다는 사실이 5절의 근거다.

### F. 문서 갱신 시 지켜야 할 것

- **표를 가로질러 합치지 않는다.** 집계 방식이 다른 값은 다른 표에 둔다. 7.2절이 그렇게 합친 순위표가 왜 무의미한지 보여준다.
- **15% 부근 점수는 값과 함께 하한임을 적는다.** 순위로 읽히면 오해를 낳는다.
- **모순되는 값을 발견하면 지우지 말고 병기한다.** 7.1절의 GPT-5.2 사례처럼 차이 자체가 정보다.
- **문서 상단의 보강 날짜를 갱신한다.** 벤치마크 점수는 시점 정보 없이는 쓸 수 없다.
- MRCR 대신 다른 장문 평가를 싣는 개발사가 늘면, 그 평가를 5절처럼 별도 절로 다룬다. 같은 표에 넣지 않는다.
