# ai-agent-cost-effectiveness-comparison

## 구독 요금제의 API 대비 사용량 배수와 Bug Hunt Bench 비용

> [!note] 비교 기준
> - 출처: [Paweł Huryn — 구독 요금제 사용량 측정](https://x.com/PawelHuryn/status/2123650574373605874) (2026-11-20 게시, Bug Hunt Bench 2026-11-19 업데이트 기준)
> - 사용량 배수는 한 달 동안 요금제 한도로 사용할 수 있는 양을 공개 API 가격으로 환산한 뒤 요금제 가격으로 나눈 값이다. 46.4x는 월 $100으로 API $4,640어치를 사용한다는 뜻이다.
> - 2026-11-19~20에 각 요금제의 사용량 meter로 측정했다. ChatGPT Pro와 Muse Code는 10월 1일 측정값이다.
> - 주 단위 한도를 모두 사용할 수 있다고 가정하고, Claude Max에 포함된 월 $100 API credit은 계산에서 제외했다.

### 결론

- **구독 배수는 Claude Max가 가장 높다.** Opus 5.5 기준 46.4x로 ChatGPT Pro의 약 4.5배다.
- **배수가 높아도 실행당 비용 효율이 가장 높지는 않다.** 구독 가격으로 환산해도 GPT-6.2 Sol max는 Opus 5.5 max보다 더 많은 버그를 약 절반 비용으로 고쳤다.
- **Review subagent 후보로 GPT-6.2 Sol이 유리하다.** 저자는 이 결과를 Sol을 review subagent로 사용할 강한 근거로 제시했다.
- **Gemini 4 Neon은 성능·비용이 모두 좋지만 사용 경로가 제한된다.** 구독 계정으로 다른 하네스에서 사용하는 것은 Google 약관 위반이며, 현재는 API key로만 허용된다.

### 요금제별 사용량 배수

| 요금제              |     가격 | 측정 모델·도구              |   배수 | 측정 범위    | 월 API 환산액 | 비고                                                        |
| ------------------- | -------: | --------------------------- | -----: | ------------ | ------------: | ----------------------------------------------------------- |
| Claude Max          |  $100/월 | Opus 5.5 · Claude Code      |  46.4x | 45.2–47.6x   |       ≈$4,640 |                                                             |
| Claude Max          |  $100/월 | Fable 5.2 · Claude Code     |  27.3x | 25.6–29.0x   |       ≈$1,360 | Fable을 주의 절반만 쓸 수 있다면 Fable 단독 13.6x           |
| Google AI Ultra     | $99.99/월 | Gemini 4 Neon · Antigravity CLI | 25.8x | 25.3–26.3x |       ≈$2,580 | CLI token 집계가 10–38% 낮게 나와 실제는 28–41x로 추정      |
| X Premium           |   $30/월 | Grok 4.7 · Grok Build       |  20.3x | 20.1–20.5x   |         ≈$610 | low effort 기준이며 xhigh agent 작업은 약 20–26x            |
| ChatGPT Pro         |  $100/월 | GPT-6.1 Sol · Codex CLI     | 10.25x | 9.95–10.55x  |       ≈$1,025 | 10월 1일 측정값                                             |
| Muse Code High Usage |  $15/월 | Muse Spark 1.3 · Muse Code  |   9.3x | 8.9–9.7x     |         ≈$140 | 10월 1일 측정값                                             |

### Bug Hunt Bench의 구독 가격 기준 비용

Bug Hunt Bench는 6개 모델의 모든 effort를 28회 실행으로 비교한다. 점수는 심어 둔 버그 105개 중 고친 개수이며, 숨겨 둔 정답 key로 blind 검증한다. 심지 않은 실제 결함은 별도로 세고 점수에 더하지 않는다. 실행당 비용은 API list price 기준 비용을 요금제별 배수로 나눈 값으로, 한 번 실행이 월 요금 중 얼마를 소모하는지 나타낸다.

| 모델·effort           | 점수 /105 | 소요 시간 | 구독 기준 실행 비용 |
| --------------------- | --------: | --------: | ------------------: |
| Gemini 4 Neon xhigh   |      63.0 |  75.9분   |               $1.80 |
| GPT-6.2 Astra max     |      62.7 | 121.8분   |               $2.77 |
| Fable 5.2 max         |      58.0 | 142.8분   |               $5.12 |
| Gemini 4 Neon high    |      57.0 |  45.4분   |               $1.13 |
| GPT-6.2 Sol max       |      54.7 |  68.2분   |               $0.68 |
| GPT-6.2 Sol xhigh     |      49.0 |  41.4분   |               $0.38 |
| Fable 5.2 xhigh       |      49.0 |  57.0분   |               $2.23 |
| Opus 5.5 max          |      41.7 |  66.9분   |               $1.26 |
| Opus 5.5 xhigh        |      36.0 |  42.5분   |               $0.75 |
| Grok 4.7 xhigh        |      29.0 |  44.7분   |               $1.13 |

- GPT-6.2 Sol xhigh와 Fable 5.2 xhigh는 49점으로 같지만 실행 비용은 Fable이 약 5.9배 높다.
- Claude Max의 46x를 적용해도 Opus 5.5 max는 Sol max보다 실행당 약 2배 비싸고 13점 낮다.
- OpenAI 모델 비용에는 GPT-6.1 Sol로 측정한 10월 배수 10.25x를 적용했다. GPT-6.2 계열의 실제 배수와 다를 수 있다.
- Grok 4.7 비용은 CLI가 billing이 아닌 context 점유량을 보고하므로 재구성한 하한값이다.

![Bug Hunt Bench 리더보드 — 모델·effort별 점수, 소요 시간, 구독 기준 실행 비용](imgs/ai-model-cost-effectiveness-bughunt-leaderboard.webp)

![Bug Hunt Bench 점수와 구독 기준 실행 비용의 관계](imgs/ai-model-cost-effectiveness-bughunt-score-vs-cost.webp)

### 저자의 운영 구성

- **Opus 5.5 (xhigh):** 신뢰가 필요한 판단, 전략, taste, 다른 agent 관리
- **GPT-6.2 Sol:** 코딩과 리뷰 (원문 effort 표기는 `thigh`)
- `/delegation`, `/codex-agents`, `/gemini-agents` 등의 skill을 [phuryn/product-engineering](https://github.com/phuryn/product-engineering)에 MIT license로 공개했다.

### 측정 방법 보충

저자가 댓글 질문에 답한 내용이다.

- **측정 방식:** 기본 설정으로 주간 사용량의 몇 %를 소모하면서 1% 단위 변화를 모두 관찰했다. Claude Code에서는 `/autocompact 300000` 같은 설정으로 비용을 낮출 수 있다고 덧붙였다.
- **Gemini 가격 기준:** 프로모션 가격이나 12월부터 적용되는 가격이 아니라, Google의 표준 유료 가격인 입력 $3 / 출력 $15 per MTok을 사용했다. 측정 시점(11월 18일)에는 프로모션이 없었다. 리더보드 이미지에는 측정일이 11월 19~20일로 적혀 있다.
- **API 가격이 바뀔 때:** 배수는 API 가격에 따라 달라지지만 구독 기준 실행 비용은 달라지지 않는다. 실행 비용은 월 요금 중 한 번 실행이 차지하는 비율이기 때문이다. 예를 들어 Neon xhigh 한 번은 $99.99의 1.8%인 약 $1.80이다.
- **요금제 선택:** Claude는 주 계정이 $200/월이지만 덜 쓰는 $100/월 계정으로 측정했다. X는 $100 요금제를 이 실험만을 위해 구매하지 않고 $30 Premium으로 측정했다. 저자는 배수가 다를 이유가 없다고 보지만 직접 검증하지는 않았다.

### 주의할 점

- 사용량 배수는 한 사람이 측정한 값이며 요금제 한도 정책이 바뀌면 달라진다.
- TimTeaFan은 이 배수가 얻을 수 있는 token 양을 보여줄 뿐, 그 token으로 처리할 수 있는 작업량은 보여주지 않는다고 지적했다. API 가격이 실제 원가보다 높게 책정됐다면 가치가 부풀려 보일 수 있다는 점도 함께 지적했다.
- Drako는 구독이 할인된 것이 아니라 API 가격이 46배 부풀려진 것일 수도 있다고 반문했고, 저자는 "API가 아마 과도하게 비싼 것"이라며 가능성을 인정했다.

## Claude Team Premium 시트와 Max 요금제의 Opus 사용량

> [!note] 비교 기준
> - 출처: [Adam Holter — Claude Team seat와 Max 요금제 비교](https://x.com/AdamHoltererer/status/2115760592049086738) (2026-10-29 게시)
> - 차트는 요금제별 한 달 Opus 5.5 사용량을 Opus 5.5 API list price로 환산한 값이다. 차트 주석은 "Real API Pricing"을 근거로 표기하고, reset 0회를 가정한다.
> - 차트 주석의 신뢰도는 Pro high, Max medium, Team Premium low다. 원문은 측정 방법과 데이터 출처를 설명하지 않았다.

### 결론

- **Team Premium 시트($125/월)는 Max 5x($100/월)보다 Opus 사용량이 적다.** 원문 주장이며 Team Premium의 신뢰도는 low로 표기됐다.
- **Max 20x는 Max 5x의 약 1.7배다.** 요금은 2배이므로 요금 1달러당 사용량은 Max 5x가 가장 높다.

### 요금제별 Opus 5.5 사용량

| 요금제       |    가격 | 월 API 환산 사용량 | 요금 1달러당 API 달러 | 신뢰도 |
| ------------ | ------: | -----------------: | --------------------: | ------ |
| Pro          |  $20/월 |              $1.3k |                    64 | high   |
| Max 5x       | $100/월 |              $7.7k |                    77 | medium |
| Team Premium | $125/월 |              $5.3k |                    42 | low    |
| Max 20x      | $200/월 |             $13.2k |                    66 | medium |

- 같은 Claude Max $100 요금제의 Opus 5.5 배수를 Adam Holter는 77x(10월 29일), Paweł Huryn은 46.4x(11월 19일)로 제시했다. 두 값은 측정 시점과 방법이 달라 직접 비교할 수 없다.

### 댓글 반응

- **출처 요구:** 여러 사용자가 데이터 출처를 물었지만 원문 스레드에서 답변은 확인되지 않았다. 저자는 반박 댓글에 "모순은 논증이 아니다"라고만 답했다.
- **Team Premium이 더 많다는 반론:** andrea_baccega는 Max 5x와 Team Premium을 모두 쓰는데 Team 쪽 inference가 더 많다고 했다. abhagsain은 사용량 소모 속도로 측정했을 때 Team이 Max 5x보다 25% 많았다고 했다. robinebers는 Team이 6x 요금제에 해당한다고 주장했다.
- **Weekly limit 차이:** ZainMerchant9와 aiden_overdorf는 자신의 Team 요금제에 weekly limit이 없고 5시간 limit만 있다고 했다. aiden_overdorf는 계정당 약 $28,000을 쓴다고 주장했다.
- **차트와 일치한다는 의견:** LarsHoeijmans는 Team 5x 요금제로 정확히 $5.3K가 나온다고 했다. charbs_io는 Team Premium 시트가 개인 Max 20x보다 훨씬 적다고 했다.
- **수치 반론:** savvyntsev는 Max 5x로 주당 약 $1.3k, 월 약 $5.5k를 사용한다며 한도는 같고 Team이 25% 더 비쌀 뿐이라고 했다. morriszdweck도 $100 요금제의 API 환산액은 7.7K가 아니라 약 5.6K라고 했다.
- **Max 20x 배수:** 여러 사용자가 20x가 5x의 2배도 안 된다는 점을 지적했다. berkay_ber34632는 다른 출처는 약 2배로 보고한다고 했다.
- **가격 차이의 이유:** Team 요금제의 가치는 관리 기능과 중앙 결제에 있다는 의견(ekremcetinkaya_)과, 학습 데이터 사용 제외와 데이터 보호 비용이 반영됐다는 의견(naturalSmartnes, vamshinenu)이 있었다.

## Opus 5.5와 저가 coding subagent 조합의 성능·비용

> [!note] 비교 기준
> - 출처: [Aksh — 저가 coding subagent로 Opus 5.5 비용 줄이기 실험](https://x.com/akshdeeps_001/status/2117948672134828341) (2026-11-04 게시)
> - 어려운 코딩 작업 12개에서 agent team 설계 7종을 41개 설정, 약 1,200회 실행으로 비교했다.
> - 차트 점수는 pass@1 작업 해결률이다. 작업마다 3회 실행했고 95% 신뢰구간을 표시했다. 비용은 작업당 달러다.
> - 저자 스스로 작업이 12개뿐이므로 결과를 걸러 들으라고 밝혔다.

### 결론

- **Opus 단독을 이긴 team 구성은 하나도 없다.** 대부분의 team은 Opus 단독보다 비용도 더 들었다.
- **실패 원인은 약한 worker model, 깨진 handoff, 비싼 cache 재구축이다.**
- **GPT-6.1 Terra·Sol 단독이 비용 효율이 가장 높다.** Opus 단독보다 3~6%p 낮지만 비용은 약 1/7이다.
- **Sol을 reviewer로 추가하는 구성은 효과가 있었다.** 저렴한 모델의 점수가 작업당 $0.07 추가 비용으로 8~11%p 올랐다. Paweł Huryn이 Sol을 review subagent로 권장한 결론과 같은 방향이다.

### 구성별 결과

| 구성                                | 형태                                 | 해결률 | 작업당 비용 |
| ----------------------------------- | ------------------------------------ | -----: | ----------: |
| Opus 5.5 medium                     | Claude Code 단독                     |    81% |       $1.20 |
| GPT-6.1 Terra medium                | pi 단독                              |    78% |       $0.17 |
| GPT-6.1 Sol medium                  | pi 단독                              |    75% |       $0.17 |
| Opus → Qwen3.8 27B (Qwen free)      | orchestrator · Claude Code + pi      |    69% |       $1.39 |
| Opus → DeepSeek V4.1 Flash 1017     | orchestrator · Claude Code + OpenCode |   67% |       $1.29 |
| Opus + DeepSeek 1017, prompt로 위임 | delegation: "tokens cost 20×"        |    67% |       $0.71 |
| Sol 작성, Opus 리뷰                 | pi + Claude Code                     |    64% |       $0.51 |
| Opus → Haiku 5.5                    | Claude Code subagent                 |    58% |       $1.75 |
| DeepSeek V4.1 Flash 1017            | OpenCode 단독                        |    53% |       $0.14 |
| GPT-6 Luna                          | pi 단독                              |    53% |       $0.05 |
| Opus spec, Luna 코딩                | PAUSE · Claude Code + pi             |    53% |       $0.58 |
| Luna 코딩, Opus에 질문              | advisor · Claude Code + pi           |    47% |       $2.14 |
| Opus 계획·리뷰, Luna 코딩           | pipeline · Claude Code + pi          |    44% |       $0.85 |

- Opus → Haiku 5.5처럼 같은 Claude Code 안의 subagent도 Opus 단독보다 23%p 낮고 비용은 46% 높았다.
- 약한 모델이 코딩하고 Opus가 advisor를 맡는 구성은 비용이 가장 높았다($2.14).
- Sol을 reviewer로 추가한 구성(8~11%p 향상)은 차트에 별도 행으로 나오지 않는다.

### 댓글 반응

- **결과에 동의하는 의견:** RodrigoLemela는 한 작업을 강한 모델과 약한 모델이 나누면 주로 handoff와 cache 재구축만 늘어난다고 했다. 두 번째 agent는 결과를 검증하거나 별도 작업을 맡을 때 효과가 있다고 덧붙였다. evvvvince도 handoff마다 Opus가 이미 비용을 내고 불러온 context가 버려진다고 지적했다. falconpies는 직접 측정하지는 않았지만 mixture of agents로 사용량이 줄어든 적이 없다고 했다.
- **반론:** h1kz0r는 harness나 orchestrator 문제일 가능성이 높고, 자신은 대규모로 실행해 정반대 결과를 봤다고 했다. DeepSeek를 쓰면 큰 비용 절감과 더 나은 code 품질을 얻어야 한다고 주장했다. oricyberwolf는 두 모델 사이의 흐름을 제대로 설계해야 한다고 했다.
- **대안 구성:** LmbtnE는 Claude Code 안에서 Opus 5.5가 Codex CLI를 직접 열고 Terra max를 worker로 쓰는 구성을 제안했다. 다만 본인도 Claude Code 한도에 가까울 때만 이렇게 쓴다고 했다.
- **Cache:** near_et는 Anthropic의 cache가 오래 유지되지 않으므로 Opus를 orchestrator로 쓰지 말아야 한다고 했다.
- **미답변 질문:** SamuraiPhonk는 reviewer가 diff를 검토했는지, worker 실행 후 test 실패를 잡았는지 물었지만 원문 스레드에서 답변은 확인되지 않았다.

## GPT-5.6 Luna와 DeepSeek V4 Flash 비교

> [!note] 비교 기준
> `GPT-5.6 Luna (max)`와 `DeepSeek V4 Flash 0731 (Reasoning, Max Effort)`를 비교한다.
> 점수와 비용은 Artificial Analysis Intelligence Index v4.1의 표시값을 사용한다.
> Artificial Analysis의 전체 평가 비용은 단일 API 요청 비용이 아니다.

### 결론

- **순수 비용 효율은 DeepSeek V4 Flash가 우위다.** Intelligence Index는 49.93점으로 Luna의 51.24점에 근접한다.
- **최고점과 한 번에 끝내는 경험은 GPT-5.6 Luna가 우위다.** 두 모델의 차이는 작지만, 동일한 실험에서 Luna가 재시도 없이 더 빨리 끝났다.
- **Flash는 토큰을 많이 사용한다.** 낮은 토큰 단가가 실제 작업 비용과 항상 일치하지 않는다.
- **권장 기본값은 작업에 따라 다르다.** 대량 텍스트·오픈 웨이트·낮은 평가 비용은 Flash를 선택한다. 이미지 입력·한 번의 성공·재시도 비용은 Luna를 선택한다.

### 핵심 지표

| 지표                                   | GPT-5.6 Luna (max) | DeepSeek V4 Flash 0731 (max) | 해석                              |
| -------------------------------------- | -----------------: | ---------------------------: | --------------------------------- |
| Artificial Analysis Intelligence Index |              51.24 |                        49.93 | Luna가 1.31점 높다                |
| Coding Index                           |              71.45 |                        69.06 | Luna가 2.39점 높다                |
| Agentic Index                          |              45.60 |                        45.67 | 사실상 동률이다                   |
| GDPval                                 |           1,581.94 |                     1,558.61 | Luna가 23.33 Elo 높다             |
| 컨텍스트 윈도                          |          1M tokens |                    1M tokens | 동일하다                          |
| 입력 모달리티                          |      텍스트·이미지 |                       텍스트 | 이미지 작업은 Luna가 유리하다     |
| 가중치                                 |        Proprietary |                 Open weights | Flash는 자체 호스팅 선택지가 있다 |

### 가격과 평가 비용

Artificial Analysis 모델 페이지의 토큰 가격은 다음과 같다.

| 가격                  | GPT-5.6 Luna | DeepSeek V4 Flash |
| --------------------- | -----------: | ----------------: |
| 입력 / 1M tokens      |        $0.20 |             $0.14 |
| 출력 / 1M tokens      |        $1.20 |             $0.28 |
| Cache hit / 1M tokens |        $0.02 |           $0.0028 |
| Cache discount        |          90% |               98% |

Artificial Analysis Intelligence Index 전체를 실행하는 비용은 다음과 같다.

| 모델                         | 전체 평가 비용 | Intelligence Index |
| ---------------------------- | -------------: | -----------------: |
| GPT-5.6 Luna (xhigh)         |        $106.08 |              49.07 |
| GPT-5.6 Luna (max)           |        $190.87 |              51.24 |
| DeepSeek V4 Flash 0731 (max) |         $72.02 |              49.93 |

- Flash의 전체 평가 비용은 Luna max보다 약 **62% 낮다**.
- Flash는 같은 평가에서 Luna max보다 약 **2.65배 저렴하다**.
- Flash의 지능 점수는 Luna xhigh와 Luna max 사이에 있다.
- `pigeon__s`는 이 구간의 단순 보간 비용을 $148.48로 보고 Flash가 약 **2.06배 높은 비용 효율**을 보인다고 계산했다.
- Artificial Analysis는 Flash가 평가 과정에서 **2억 1천만 토큰**을 생성했다고 설명한다.
- 같은 페이지의 중앙값은 1억 토큰이다.
- 따라서 Flash는 가격은 낮지만 토큰 효율은 높지 않다.
- `pigeon__s`는 같은 지능 수준에서 Flash가 비교 가능한 GPT-Luna보다 약 **2.2배 많은 토큰**을 사용한다고 평가했다.

### 실제 코딩 테스트

| 출처                                                                                    | 관찰                                                                                                                                                                                     |
| --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [J A Z I I의 동일 프롬프트 테스트](https://x.com/notjazii/status/2083185676548469082)   | 최고 reasoning 설정에서 Luna는 Devin에서 3분 이내에 모든 작업을 한 번에 끝냈다. Flash는 AIHubMix CLI에서 움직임을 고치기 위한 추가 프롬프트가 필요했고 5분 이상 걸렸다.                  |
| [J A Z I I의 비용 보고](https://x.com/notjazii/status/2083186636968616062)              | 세 테스트 비용은 Luna 약 $0.75, Flash 약 $1.30이었다. 두 모델 모두 좋은 Minecraft clone을 만들지는 못했다.                                                                               |
| [Naymur Rahman의 게임 생성 테스트](https://x.com/naymur_dev/status/2083245446491938982) | `/design` 명령으로 같은 게임을 만들었을 때 Flash 비용은 $0.0005였다. 생성 결과는 playable했지만 움직임이 너무 빨라 두 번 수정했다. 비교 대상인 V4 Pro는 $0.0008, GLM 5.2는 $0.048이었다. |

위 실험은 모델의 절대 성능보다 **모델·하네스·Provider·재시도 정책의 조합**을 보여준다. Devin과 AIHubMix CLI가 달랐으므로 $0.75와 $1.30을 일반적인 API 비용으로 해석하면 안 된다.

### 선택 기준

| 우선순위                         | 권장 모델                    | 이유                                      |
| -------------------------------- | ---------------------------- | ----------------------------------------- |
| 대량 텍스트 처리                 | **DeepSeek V4 Flash**        | 낮은 입력·출력·캐시 가격이다              |
| Open weights와 자체 호스팅       | **DeepSeek V4 Flash**        | 가중치를 사용할 수 있다                   |
| 이미지 입력                      | **GPT-5.6 Luna**             | Flash는 텍스트 입력만 지원한다            |
| 한 번의 성공과 낮은 재시도 비용  | **GPT-5.6 Luna**             | 실사용 코딩 테스트에서 더 빠르게 완료했다 |
| 낮은 벤치마크 평가 비용          | **DeepSeek V4 Flash**        | Luna max보다 62% 낮다                     |
| 토큰 수와 지연시간의 예측 가능성 | **GPT-5.6 Luna를 우선 검증** | Flash는 더 많은 토큰을 사용할 수 있다     |

### 주의할 점

- Artificial Analysis 점수는 9개 평가를 합산한 지수다.
- 전체 평가 비용은 실제 서비스의 입력 길이·캐시 적중률·출력 길이에 따라 달라진다.
- X의 코딩 테스트는 표본이 작고 Provider와 하네스가 서로 다르다.
- `pigeon__s`가 V4 Pro preview의 토큰 감소율을 이용해 GA 비용을 $176.51로 추정한 부분은 관측값이 아닌 선형 외삽이다.
- 따라서 이 비교의 가장 안전한 결론은 **Flash는 낮은 가격의 대규모 처리용 모델이고, Luna는 재시도와 모달리티를 포함한 완성도 중심 모델**이라는 것이다.

### 출처

- [Artificial Analysis — DeepSeek V4 Flash 0731](https://artificialanalysis.ai/models/deepseek-v4-flash)
- [Artificial Analysis — GPT-5.6 Luna와 DeepSeek V4 Flash 비교](https://artificialanalysis.ai/models/comparisons/gpt-5-6-luna-vs-deepseek-v4-flash)
- [J A Z I I — DeepSeek V4 Flash vs GPT-5.6 Luna](https://x.com/notjazii/status/2083185676548469082)
- [J A Z I I — 테스트 비용](https://x.com/notjazii/status/2083186636968616062)
- [ρ:ɡeon — 토큰 효율 비교](https://x.com/pigeon__s/status/2083274394248634627)
- [ρ:ɡeon — 평가 비용 비교](https://x.com/pigeon__s/status/2083275748887154880)
- [ρ:ɡeon — V4 Pro 비용 추정](https://x.com/pigeon__s/status/2083277313257648142)
- [ρ:ɡeon — V4 Pro preview 토큰 비교](https://x.com/pigeon__s/status/2083278441940746295)
- [Naymur Rahman — 게임 생성 비용 비교](https://x.com/naymur_dev/status/2083245446491938982)
