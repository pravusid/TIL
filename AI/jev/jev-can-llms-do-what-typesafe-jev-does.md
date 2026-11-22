---
title: TypeSafe의 Jev에 제대로 놀라기 — 그거 LLM으로도 되지 않나요?
original_title: TypeSafeのJevを正しく驚く、それってLLMでできませんか？
source: 'https://zenn.dev/nwn/articles/824026c76116e0'
author: ヨ (nwn)
published: 2026-09-17
tags:
  - ai
  - llm
  - jev
  - logprobs
  - calibration
  - latency
---

# TypeSafe의 Jev에 제대로 놀라기 — 그거 LLM으로도 되지 않나요?

> [!abstract] TL;DR
>
> - **출처 URL:** [TypeSafeのJevを正しく驚く、それってLLMでできませんか？](https://zenn.dev/nwn/articles/824026c76116e0) (Zenn)
> - **원문 날짜·기준 버전:** 2026-09-17 공개, 2026-09-19 최종 본문 수정(추기 1·2 포함). Jev의 API·모델 버전은 명시되지 않았다. 비교 대상은 Gemma 3 270M, Llama 3.1 8B, Gemma 4 26B A4B, Qwen3 235B A22B Instruct 2507, Gemini 2.5 Flash-Lite다.
> - **주제:** TypeSafe AI의 Jev가 공식 데모에서 보여준 속도·실시간 제어 능력을 일반 LLM의 first-token logit 활용으로 재현할 수 있는지 검증한다.
> - **핵심 결론:** 후보가 정해진 판단은 LLM에서도 답 후보를 단일 token에 대응시키고 first-token logit만 보는 방식 + batch 추론 + KV Cache 재사용으로 크게 빨라진다(Gemma 3 270M에서 JSON 생성 대비 77배). 마리오 harness 비교에서도 Jev가 1위였지만 Llama·Gemma와의 차이는 작았다. 저자는 Jev의 가치를 "기존 LLM이 못 하던 일"보다 "확률을 돌려주는 interface를 API로 제공한 것"에 두며, 전용화의 우위가 계속될지는 불확실하다고 본다. 개발사가 강조하는 calibrated probability는 추기에서 다루며, 확률을 그대로 신뢰하는 데 신중해야 함을 보여 주는 외부 검증도 소개한다.
> - **적용 조건:** 출력 후보가 미리 정해진 분류·판단 작업, 그리고 API에서 logit/logprobs를 얻을 수 있는 (주로 비추론) 모델에 한정된 비교다. 최신 추론 모델과의 비교가 아니므로 "Jev가 최신 LLM보다 낫다/못하다"로 일반화하지 않는다.

> [!note] 확인 범위
> 원문 본문, Zenn 페이지에 표시된 댓글 5건, 본문에 embed된 X 게시물 4건의 text를 확인했다. 원문은 Jev의 상세 설명을 공식 사이트로 넘기며 링크를 싣지 않았고, 이 문서도 공식 사이트·API 문서는 확인하지 않았다. 추기 2에서 소개하는 note 검증 글은 댓글에 적힌 요약 범위로만 정리했다. Embed 게시물의 동영상 내용은 확인하지 않았다.

## Jev란?

TypeSafe AI의 "Jev"는 문장을 생성하는 대신, software가 그대로 사용할 수 있는 판단과 확률을 빠르게 돌려주는 모델이다. 자세한 설명은 공식 사이트에 맡긴다고 저자는 적는다.

저자는 이를 보고 솔직히 "그건 기존 LLM으로도 되는 것 아닌가?"라고 생각했다고 한다.

## JSON 출력

저자가 먼저 주목한 것은 다음 데모다. LLM으로 JSON을 출력하는 것에 비해 Jev로 병렬 추론하면 대폭 빨라진다는 내용이다.

- 데모: [CompleteSkeptic의 X 게시물](https://x.com/CompleteSkeptic/status/2099925684256899543) — "The gains aren't free: Jev can't generate text"라며 Jev와 LLM을 나란히 비교하고, 순차 계산을 병렬 계산으로 대체하는 것이 Transformer가 RNN을 앞지른 방식과 같다고 덧붙인다.

### LLM으로 재현하려면?

LLM에 JSON을 출력시키면 보통 `{`, key 이름, 값, 쉼표, `}`까지를 한 token씩 autoregressive하게 생성한다.

하지만 이번처럼 출력 후보가 미리 정해져 있다면 JSON 전체를 생성시킬 필요가 반드시 있는 것은 아니다.

예를 들어 다음처럼 답 후보를 단일 token에 대응시키고, 답 위치에서 `true`와 `false`의 logit만 보면 그 질문에 대한 모델의 판단을 1회의 forward pass로 꺼낼 수 있다.

```text
true
false
```

선택지가 여러 개여도 마찬가지다. 다음처럼 후보를 짧은 ID에 할당하고 첫 1 token의 logit을 비교하면 된다. 최종 JSON은 모델이 문자열로 생성하게 하지 않고, 얻은 결과를 code 쪽에서 조립한다.

```text
A: approve
B: reject
C: escalate
```

또 서로 독립된 질문이 여러 개라면 각각을 별도 입력으로 묶어 batch 추론할 수 있다. 공통 부분인 긴 prompt는 KV Cache를 재사용하면 매번 같은 prefix를 처음부터 계산할 필요도 없다.

즉 다음과 같은 구성이 가능하다.

```text
공통 컨텍스트
      ↓
   KV Cache
   ↙  ↓  ↘
 Q1   Q2   Q3
 ↓    ↓    ↓
logit logit logit
   ↘  ↓  ↙
 code 쪽에서 JSON화
```

이 방법이면 JSON을 끝까지 autoregressive 생성하는 경우에 비해, 출력 token 수에 비례하는 대기 시간을 크게 줄일 수 있다.

### 검증

저자는 이 방식을 이용해 Gemma 3 270M으로 병렬 추론 방식과 JSON 출력을 비교했다. Prompt는 앞의 데모와 출력이 같아지도록 저자가 적당히 추정해 만든 것을 사용했다.

- 결과: [저자의 X 게시물](https://x.com/nwnwnyo/status/2100232295093620984) — KV cache 재사용, 질문 batch 처리, first-token logit 기반 답 후보 확률 계산을 적용했다.

그 결과 JSON 출력 대비 77배 빨라졌다. 저자는 LLM과 비교하려면 이 방식과 비교해야 공정하다고 말한다.

## 게임 플레이

### DOOM

다음으로 저자가 주목한 것은 Jev가 실시간으로 DOOM을 플레이하는 데모다. 핵심은 100ms 전후의 짧은 시간에 판단을 돌려주므로 실시간 제어에 쓸 수 있다는 점이다.

- 데모: [CompleteSkeptic의 X 게시물](https://x.com/CompleteSkeptic/status/2099925687465570372) — 초당 약 10회 호출, 시간당 약 $7라고 적었다.

다만 Jev는 image 입력을 지원하지 않으므로, 게임 상태를 구조화된 데이터로 변환하는 harness를 거쳐 조작하는 것으로 저자는 추정한다.

### 마리오로 검증

마찬가지로, 저자가 제3자 검증으로 보는 Jev의 마리오 플레이 데모와 harness도 있었다. 이쪽은 harness가 공개되어 있어, 저자는 이를 사용해 Jev와 OpenRouter 경유의 여러 LLM 결과를 비교했다.

먼저 저자 환경에서 돌린 Jev는 공개 데모만큼 잘 플레이하지 못했다.

- 결과: [저자의 X 게시물](https://x.com/nwnwnyo/status/2100423842275708984) — 클리어하지 못했고, 일본에서 접속한 탓인지 latency가 늘어 이런 용도에서는 network가 bottleneck이 될 수 있다고 적었다.

공개 데모와 비교하면 저자 환경에서는 약 3배의 latency가 있었다. 따라서 이 latency 차이가 플레이 결과에 영향을 줬을 가능성이 있다.

반면 같은 환경에서 LLM과 비교하면 Jev가 가장 좋은 결과를 냈다. 다만 Llama, Gemma도 상당히 가까운 점수였다.

| 모델 | 평균 응답 | 도달 지점 |
| --- | --- | --- |
| TypeSafe Jev | 276ms | 1,226 |
| Llama 3.1 8B | 356ms | 1,138 |
| Gemma 4 26B A4B | 572ms | 1,127 |
| Qwen3 235B A22B Instruct 2507 | 593ms | 686 |
| Gemini 2.5 Flash-Lite | 719ms | 296 |

또 이번에 비교한 LLM에는 제약이 있다.

앞 장의 "첫 1 token의 logit을 보는" 방법은 API에서 logit이나 logprobs를 얻을 수 있는 모델이 필요하다. 현재 고성능 모델의 다수는 추론 모델인데, 이런 모델은 API에서 필요한 logit을 얻을 수 없는 경우가 많아 이번 비교에서는 주로 구세대 비추론 모델을 사용했다.

그러므로 이번 결과만으로 "Jev가 최신 LLM보다 뛰어나다"고 단정할 수는 없다.

## Jev의 강점은?

지금까지의 검증으로 볼 때, 저자는 Jev의 특징을 단순히 "기존 LLM으로는 할 수 없던 일을 실현했다"고 보는 것은 조금 다르다고 생각한다. 그래도 이렇게 확률을 출력하는 interface를 API로 제공했다는 점에는 실용적 가치가 있다고 본다.

Latency 면에서도 최신 고속 비추론 모델은 100ms 전후 영역에 들어서고 있다. 예를 들어 DeepSeek V4 Flash는 NVIDIA B300 1장에서 TTFT 약 90ms라는 측정 결과가 있다([codexis 블로그](https://blog.codexis.ai/en/deepseek-v4-flash-b300/)).

LLM 자체의 추론 비용과 latency도 빠르게 개선되고 있고, 아마 OpenAI나 Anthropic이 같은 interface로 LLM API를 단순히 제공하기만 해도 비슷한 일은 할 수 있을 것이다. 그래서 이 전용화에 따른 우위가 앞으로 얼마나 큰 가치를 가질지는 아직 모르겠다는 것이 현시점의 저자 소감이다.

## 추기 1

저자가 놓친 점을 댓글로 지적받아, 그 댓글을 인용하는 형태로 추가했다.

> 개발사에 따르면, 기존 LLM은 prompt 내 선택지의 순서 bias(Position Bias), tokenizer의 분할 방식, 모델의 과신(Overconfidence) 등의 영향을 강하게 받아 현실 세계의 확실성과 일치하는 "올바른 확률(Calibrated Probability)"이 되지 않는다고 한다.
> 이에 비해 Jev는 단순히 수치를 내는 것이 아니라, 그 수치가 확률론적·통계적으로 적절하게 교정(Calibration)된 신뢰할 수 있는 추정량이라는 점이 큰 장점이라고 개발사는 주장한다.

"올바른 확률"이 필요한 용도가 무엇인지, 애초에 LLM에 간단한 calibration을 추가했을 때와의 비교 등은 향후 과제로 남긴다.

## 추기 2

Jev의 "올바른 확률(Calibrated Probability)"을 검증한 글을 댓글로 공유받았다([note: 林寛太의 검증 글](https://note.com/kantahayashiai/n/n4c54eed30787)). 저자는 역시 이를 보는 한, Jev가 출력하는 확률을 현실 세계에 부합하는 확률이라는 전제로 제품에 넣는 것은 신중해야 한다고 생각한다.

## 댓글

Zenn 페이지에 표시된 댓글 5건(답글 포함)을 원래 순서대로 정리했다.

- **nagaet29** · 2026-09-18 09:15 — 흥미로운 기술 글에 감사하다면서, 개발사는 기존 LLM이 선택지 순서 bias(Position Bias), tokenizer 분할 방식, 과신(Overconfidence)의 영향을 강하게 받아 현실의 확실성과 일치하는 "올바른 확률(Calibrated Probability)"이 되지 않는 반면, Jev는 수치가 확률론적·통계적으로 적절히 교정된 신뢰 가능한 추정량이라는 점을 장점으로 주장한다고 지적했다. 이 주장도 다루면 더 좋은 글이 될 것이라고 제안했다(추기 1의 인용 원문).
  - **ヨ(저자)** · 2026-09-18 21:52 — 중요한 지적에 감사하며 댓글을 인용해 추기했고, 문제가 있으면 삭제하겠다고 답했다.
- **GitMeshi** · 2026-09-18 11:18 — logit 추출만으로는 순서 bias나 과신이 남으므로, calibration 주장은 ECE 같은 오차 지표로 검증하면 설득력이 커질 것이라고 했다.
- **林寛太 Kanta Hayashi** · 2026-09-19 15:35 — Jev의 calibration이 무너지는 사례를 공유했다. 결과를 가린 주사위 눈을 Choice로 물으면 400건 모두 "1"을 골랐고 보고 확률은 평균 83%였다(본래는 1/6). 반면 Noul로 "눈이 1인가"를 물으면 평균 19%로 1/6에 가까웠다. 상세 내용·code·data를 [note 글](https://note.com/kantahayashiai/n/n4c54eed30787)에 공개했고, 그 글에서 이 원문을 인용했다고 밝혔다.
  - **ヨ(저자)** · 2026-09-19 20:39 — 매우 흥미로운 검증이라며 추기에서 소개했다고 답했다.
