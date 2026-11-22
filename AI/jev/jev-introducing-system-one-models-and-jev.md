---
title: System One Models와 Jev 소개
original_title: 'Introducing System One Models & Jev'
source: 'https://typesafe.ai/blog/introducing-system-one-models-and-jev'
author: Diogo Almeida
published: 2026-09-15
tags:
  - ai
  - jev
  - typesafe-ai
  - structured-output
  - llm
---

# System One Models와 Jev 소개

> [!abstract] TL;DR
>
> - **출처 URL:** [Introducing System One Models & Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev)
> - **원문 날짜·기준 버전:** 원문 metadata 기준 **2026-09-15** 공개된 TypeSafe AI 공식 블로그 글이며, early access로 공개된 첫 public model **Jev**를 기준으로 한다. 비교 대상 LLM은 GPT-5.6 Terra, GPT-6 Astra, Fable 5.1, Opus 5, Sonnet 5, Haiku 4.5, DeepSeek v4, Gemini 3.x 등이다.
> - **주제:** TypeSafe AI가 발표한 새 모델 class인 System One Model과 첫 모델 Jev의 설계 방향, 학습 방법(RLCD), 성능·비용 주장과 그 근거.
> - **핵심 결론:** Jev는 문자열 생성을 포기하는 대신, 비정형 state를 받아 미리 정의한 schema의 type-safe 구조화 값과 calibrated probability를 병렬로 한 번에 반환하는 "frontier-intelligence function call"이다. TypeSafe는 자체 workflow eval에서 기존 LLM 대비 193.6배 빠르고 444.6배 저렴했다고 주장하며, 이 수치를 실제 환경 이득의 상단으로 예상한다. 출력이 schema를 벗어나는 type error는 구조적으로 발생하지 않는다고 주장한다.
> - **적용 조건:** 분류·routing·scoring·추출·분기처럼 코드 안에서 빠르고 일관된 판단이 필요한 "smart if-statement" 형태의 작업에 해당한다. Jev는 문자열을 생성하지 않으므로 자유 형식 텍스트·코드 생성은 기존 LLM에 맡겨야 한다. 원문 표는 chat과 human-in-the-loop를 기존 LLM의 사용 사례로 분류한다. 선택지 cardinality는 최대 255이며, 성능 수치는 TypeSafe 자체 평가다.

> [!note] 확인 범위
> 원문 본문, 표, 이미지 3개와 접힌 FAQ 답변(브라우저에서 펼쳐 확인)을 기준으로 정리했다. 본문의 side-by-side, Doom, Wikiracing 데모는 Vimeo 동영상이라 내용을 확인하지 못했고, 원문의 설명 문장만 옮겼다. 연결된 [docs](https://docs.typesafe.ai/), [workflow evals site](https://evals.typesafe.ai/), [bitterest lesson](https://typesafe.ai/blog/bitterest-lesson), [antibenchmaxxing](https://typesafe.ai/blog/antibenchmaxxing) 글은 이 문서에서 확인하지 않았다. 성능·비용·hallucination 수치는 모두 TypeSafe가 제시한 값이며 독립 검증 결과가 아니다.

## 도입: chat은 초인적인데 자동화는 어디 있는가

저자 Diogo Almeida(TypeSafe 창업자)는 "모델은 몇 년째 chat에서 초인적인데, 자동화는 다 어디에 있는가?"라는 질문을 지난 4년간 붙들어 왔다고 말한다. 그는 OpenAI에서 language model이 지시를 따르고 사람과 대화하도록 만드는 방법의 개발에 참여했고, 그 작업이 ChatGPT의 기반 연구가 되었다. 당시에는 chat model이 AGI로 이어질 수도 있다고 생각했지만, hype과 달리 매우 큰 무언가가 빠져 있다는 점이 분명해졌다고 한다.

2년간의 stealth 기간, 수많은 기술적 난관과 연구 돌파구를 거쳐 TypeSafe AI는 첫 **System One Model**을 공개한다. System One Model은 software가 바로 사용할 수 있는 빠르고 구조화된 결정을 내리도록 만든 새로운 class의 frontier model이다.

TypeSafe는 자동화에만 초점을 맞춘 새 stack을 만들었다.

- 새로운 model architecture
- 효율을 극대화하는 parallel sampler
- **Reinforcement Learning for Calibrated Decisions (RLCD)**라고 부르는 학습 방법

첫 public model은 **Jev**이며 오늘부터 early access로 제공된다. Jev는 System One 작업에서 기존 LLM과 비슷한 수준의 지능을 보이면서 두 자릿수 배(two orders of magnitude) 빠르고 효율적이라고 한다. Jev는 문자열 생성을 포기하는 대신 structured output에 최적화되어 있고, hallucination을 *일으킬 수 없다*고 주장한다.

> Jev를 frontier-intelligence function call로 생각하라: 비정형 state가 들어가고, typed probabilistic decision이 나온다.

저자는 "비범한 주장에는 비범한 증거가 필요하다"며 아래에 근거를 제시한다.

## 기존 frontier와 새로운 frontier

| | **기존 LLM** | **System One + Jev** |
| --- | --- | --- |
| 최적화 방법 | Reinforcement Learning with Human Feedback (RLHF) / Reinforcement Learning with Verifiable Rewards (RLVR) | Reinforcement Learning for Calibrated Decisions (RLCD) |
| 최적화 대상 | Human preference: 사람 평가자가 선호하는 글과 chat 응답. Verifiable reward: programmatic하게 검증할 수 있는 출력. | Calibrated decision: System One 작업에서 인식론적으로 정직한(epistemically honest) 확률을 가진 답. |
| 입력 | 비정형 데이터(예: text), **순차적 message** 중심. | 비정형 데이터(예: text), **구조화된 program state** 중심. |
| 출력 | **문자열·생성된 text.** 문자열은 유연해서 chat 응답, code, hallucination, 거절, 심지어 type-safe 구조화 값까지 무엇이든 될 수 있다. Software가 쓰려면 응답을 parse하고 validate해야 한다. AI가 궤도를 이탈할 위험도 항상 있다. | **Type-safe 구조화 값.** 가능한 출력과 구조를 [미리 정의](https://docs.typesafe.ai/)한다. Model은 type error를 내지 않는다. 모든 답에 calibrated probability와 confidence score가 함께 붙는다. |
| Sampling | **순차적.** Token을 하나씩 생성하고, 각 token은 직전 token에 조건화된다. | **병렬.** 모든 출력을 한 번의 query로 생성한다. 매우 효율적이고 hardware-aware하다. |
| 비용 | Input token: $0.20~$10 / MTok. Output token: input의 약 5배. | Input token: $0.042 / MTok(10억 token당 $42). Output token: 무료(계량할 가치가 없을 만큼 저렴). |
| 속도 | Frontier model의 end-to-end 응답 시간은 [3~329초](https://llm-benchmarks.diegoromero.es/)다. 사람과 상호작용하기에는 충분하지만 code에 통합하면 큰 병목이다. | TypeSafe의 end-to-end 응답 시간은 70ms~500ms다. System One 형태의 query에서 같은 수준의 frontier 지능 대비 40~200배 빠를 수 있다. |
| Confidence | Confidence 추정을 요청해도 과신하고 일관성이 없는 경향이 있다. 작업을 95% 해내더라도 나머지 5%에 해당할 때를 알려주지 못하면 그 작업을 자동화할 수 없다. | 모든 출력에 confidence와 uncertainty를 항상 전달한다. Calibrated: confidence가 높을수록 정확도도 높다. 더 일관적: 비슷한 입력에 비슷한 답을 돌려준다. |
| 사용 사례 | **Human-in-the-loop 작업(chatbot, copilot, coding agent).** 범용적이고 강력하지만 자유도가 높아 궤도를 이탈할 수 있으므로 사람의 감독이 필요하다. **검증 가능한 문제(수학 증명, kernel 최적화).** 정답 여부를 싸고 자동으로 확인할 수 있으면 LLM이 생성·테스트·반복해 동작하는 해를 찾는다. **Demo.** 문자열의 유연성 덕분에 가끔만 동작하는 prototype을 빠르게 만드는 데 탁월하다. | **AI 기반 workflow / smart if-statement.** 구조화 출력이 일반 software에 fuzzy decision rule로 끼워진다: 손으로 쓴 logic이 너무 깨지기 쉬운 곳에서 classify, route, score, extract, branch를 한다. 주변 code가 자유도를 제약하므로 신뢰할 수 있는 system으로 조합하기 쉽다. **Big data map-reduce.** Petabyte 단위 데이터를 feature와 insight로 바꾼다. **실시간 application.** 100ms 속도로 UX가 중요한 곳에도 AI를 쓸 수 있다. **모든 것을 검증.** LLM prompt, reasoning trace, 출력을 score·judge·verify·guardrail하고 jailbreak를 탐지한다. |

## 근거와 기술적 결과

TypeSafe는 회의론자를 환영하며 스스로도 회의론자라고 말한다. 쉽게 검증할 수 있는 주장은 다음과 같다.

- **Call당 속도:** 실제로 그만큼 빠르다. 다만 공개한 eval은 대체로 서비스가 위치한 미국 West Coast의 노트북에서 실행했다.
- **Call당 비용:** 가격을 투명하게 공개한다. 보조금이 들어가지 않았다는 것을 증명할 수는 없고, 가격의 지속 가능성은 장기적으로 증명해야 한다(가격은 오르기보다 내려갈 것으로 예상한다).
- **Type error 없음:** 반례 하나로 쉽게 반증할 수 있는 주장이지만, 수학적으로 불가능하다.

더 대담한 주장에 대해서는 가능한 한 많은 nuance를 제공하려 한다.

### Side-by-side 시연

Side-by-side demo(동영상)는 TypeSafe model과 LLM의 핵심 차이를 보여준다. Jev는 token 단위로 autoregressive하게 생성하지 않고 모든 확률을 병렬로 출력한다. 문자열은 매우 강력하고 범용적이지만 비싸다. 문자열을 "포기"하면 오히려 많은 초능력을 얻는다고 말한다.

**Nuance**

- Early access 사용자는 [실제 query](https://console.typesafe.ai/playground?share=shr_13a74b495fb786c4bd7964f11597301e7c9)를 볼 수 있다.
  - Query는 크게 단순화했고, 화면 출력을 이해하기 쉽도록 `questions`에 설명적이고 사람이 읽기 쉬운 key를 골랐다.
    - `state`도 sampling 방식의 차이를 부각하려고 짧고 밀도 높은 상세 문단으로 만들었다. 상대적으로 짧은 입력은 TypeSafe model에 유리하게 보인다.
- 녹화된 실행에서 GPT-5.6 Terra와 유일하게 의견이 갈린 항목은 "Churn likelihood level"이었다. TypeSafe가 보기에 실제 정답이 진짜로 모호하다.
- 평균적으로 Jev와 지능이 가장 비슷하다고 판단한 GPT-5.6 Terra를 default reasoning으로 사용했다.
- 비슷한 demo가 TypeSafe가 System One Model 방향에 모든 것을 걸게 된 계기였다.

### Workflow eval

TypeSafe는 AI가 code 안에서 얼마나 잘 동작하는지 측정하는 새로운 유형의 평가를 만들었다. Ground truth 분류에 최적화하거나 harness와 model을 바꿀 수 있게 허용하지 않는다(harness engineering으로 overfitting할 여지가 생기기 때문이다). 대신 올바른 compute graph(code로 표현한 "workflow")가 있다고 가정하고, 가장 크고 똑똑하고 비싼 외부 model의 예측을 reference probability로 사용한다.

다시 말해 모든 model이 같은 workflow를 받고, 가장 똑똑한 model들(이 경우 Astra와 Fable)의 평균과 얼마나 가까운지를 비교한다.

![4개 workflow 평균 정확도와 workflow당 비용(log scale). Jev가 약 $0.0004에서 약 68%로 frontier의 가장 왼쪽을 차지하고, workflow 방식(마름모)이 prompt 방식(원)보다 대체로 정확하다](imgs/jev-introducing-system-one-models-and-jev-workflow-evals-pareto.webp)

TypeSafe는 Jev가 거의 두 자릿수 배 구간에 걸쳐 Pareto frontier를 차지한다고 말한다. 모든 logic을 chain-of-thought 안에서 처리하도록 생성한 prompt를 쓴 model과도 비교했는데, 이 방식은 workflow 자체를 쓰는 것보다 상당히 나쁜 결과를 보였다.

여기서의 call은 앞의 side-by-side 시연보다 훨씬 복잡하다. 실제 업무 자동화에 필요한 production workload를 더 잘 대표하기 때문이다. 아래는 공개한 4개 workflow 중 가장 단순한 것이다.

![보안 alert 처리 workflow 예시: Triage(alert의 무단 여부·기록 설명 여부·증거 강도 판독) → Disposition(close·queue·act 결정) → Containment(incident 상태 11개 판독) → Playbook(적용되는 첫 group의 가장 강한 조치 선택, 없으면 긴급 escalate)](imgs/jev-introducing-system-one-models-and-jev-workflow-example.webp)

가장 신뢰할 수 있는 실제 workflow는 서로 독립적으로 분해된 질문이 많고, 이산적 결정보다 확률에 의존하는 세밀한 동작을 갖는 경향이 있다. 최종 결과는 이산적 분기지만, 최종 답에 이르는 과정에는 매우 일관되게 수행해야 하는 domain 특화 engineering이 많이 들어간다.

예시, 불일치 사례, 전체 query, 각 workflow는 [workflow evals site](https://evals.typesafe.ai/)에서 볼 수 있다.

**Nuance**

- TypeSafe 홈페이지의 "193.6배 빠르고 444.6배 저렴"이라는 주장은 이 평가에서 나왔으며, 실제 환경의 이득 중 상단에 해당할 것으로 예상한다.
- Workflow 내용은 TypeSafe model을 좋아 보이게 하려고 의도적으로 고르거나 만들지 않았고 학습 분포에도 없다. 다만 model capabilities 팀 구성원이 만들었으므로 어느 정도 bias가 있을 수 있다.
- Reference 답으로 GPT-6 Astra와 Fable 5.1의 평균을 사용하므로 OpenAI와 Anthropic model 쪽으로 편향된다. TypeSafe model과 DeepSeek model의 상대 성능은 과소평가되었을 가능성이 높다.
- LLM은 TypeSafe API와 호환되는 구조화 결정을 출력하도록 제약하는 [System One LLM](https://github.com/typesafe-ai/system-one-adapter-python) wrapper를 사용했다. LLM에서 결정을 얻는 가장 정확한 방법이라고 판단했지만, 확률 없이 결정만 받는 것보다 느리고 비싸다.

### Hallucination과 type-safety

![Structured output error rate와 tool call error rate 비교. Jev는 두 지표 모두 0%, LLM은 structured output에서 0.58%(luna·terra)~45.5%(haiku 4.5), tool call에서 0.67%(opus 5)~17.0%(sol)](imgs/jev-introducing-system-one-models-and-jev-hallucination-type-errors.webp)

Hallucination과 type-safety는 본질적으로 연결되어 있고, TypeSafe는 type-safety를 자동화의 기본 요건(table stakes)으로 본다. Agent에서 hallucination된 tool call은 불편한 정도지만, latency 보장이 있는 system의 일부이거나 dependency chain 여러 단계 아래에 묻혀 있다면 절대 용납할 수 없다. 기존 model은 *아무리 똑똑해도* 여전히 hallucination과 type error를 낸다.

**Nuance**

- LLM 수치는 OpenRouter에서 가져왔다. 더 복잡한 query가 더 좋은 model로 routing될 수 있으므로 bias가 거의 확실히 있다.
- TypeSafe의 수치는 경험적 측정값이 아니다. Schema 일치가 보장되므로 plot에 0%를 자신 있게 넣었다.

### 재미있는 demo

TypeSafe는 새로운 use case를 가능하게 하는 것이 가장 흥미로운 부분이라고 말하며, 팀이 좋아하는 demo 두 가지를 소개한다(둘 다 동영상).

#### Doom

실시간 지능과 code + AI로 할 수 있는 일을 보여주는 demo다. 이 demo를 만든 engineer는 초당 10 query(시간당 약 $7)가 비용 문제일까 걱정했지만, 나머지 팀원은 예상보다 낮다고 봤다. TypeSafe는 상세한 walkthrough를 공개하고 이 demo를 hack하는 event도 열 계획이다.

**Nuance**

- Demo는 image가 아니라 text를 담은 data structure 형태의 구조화 state를 입력으로 쓴다(아직은).
- AI가 아닌 Doom bot이 더 잘 플레이할 수 있다. 하지만 TypeSafe는 game state의 다양한 표현에 반응하는 bot을 만들고자 했고, 특히 지시를 따르는 모습을 흥미롭게 봤다.

#### Wikiracing

한 Wikipedia 페이지에서 출발해 페이지 안의 link만 따라가 특정 다른 페이지에 도달하는 게임이다. 각 단계에서 수백~수천 개 link 중 하나를 골라야 한다. 초당 지능뿐 아니라, cardinality가 높은 선택에서 hallucination이 없다는 점이 누적되어 주는 이득을 보여주기 좋은 playground다.

**Nuance**

- TypeSafe가 아는 한, 두 번째와 세 번째 challenge가 모두 "Rubber Duck"에서 시작한 것은 우연이었고, 작성자는 팀이 지적하고 나서야 알았다.
- 여기서의 속도 향상은 앞선 demo보다 훨씬 작다. 비교 대상이 model의 non-reasoning mode였기 때문이다(Astra만 가장 낮은 reasoning 설정). Jev가 더 적은 단계로 끝낸 경향(더 높은 지능의 신호)도 이 때문이다. Demo를 보기 덜 지루하게 하려는 선택이었고, reasoning을 켜지 않은 LLM은 이 작업에서 훨씬 나빠 보인다.
- Jev는 최대 255의 cardinality를 지원한다. 더 많은 선택지는 먼저 각각 독립적으로 scoring한 뒤 명시적으로 선택하는 2단계 system으로 처리하므로 가끔 느려진다.

## 다음 단계

Jev는 아직 초기 단계이며 TypeSafe는 더 많은 것을 준비하고 있다. 오늘부터 [early access](https://typesafe.ai/)를 열고 waitlist의 개발자를 최대한 빨리 받는다. 어떤 결정을 자동화해야 하는지, Jev가 어디서 잘 동작하고 어디서 부족한지 듣고 싶어 한다.

TypeSafe는 AI에 software가 의존할 수 있는 interface가 필요하다고 믿어서 시작했다. 새로운 use case가 community와 경제 전반으로 *지속적으로 확산(continuously diffuse)*되기를 기대한다.

## FAQ

### "System One Models"와 "Jev"라는 이름은 어디서 왔나?

Daniel Kahneman의 [Thinking, Fast and Slow](https://www.penguinrandomhouse.com/books/89308/thinking-fast-and-slow-by-daniel-kahneman/)에서 영감을 받았다. Model class 이름은 빠르고 직관적인 System 1 사고와 느리고 숙고하는 System 2 추론의 구분에서 따왔다.

"System 1 사고"는 오류가 잦다는 의미도 함축해 왔다. TypeSafe는 앞으로 설명할 이유로 System One Model이 대안보다 더 신뢰할 수 있게 만들어질 수 있다고 믿는다.

Jev는 William Stanley Jevons에서 이름을 따왔다. 증기기관 효율 향상이 석탄 수요 증가로 이어졌듯, machine intelligence도 비슷한 경로를 따를 것으로 예상한다. 지능 비용이 한 자릿수 배 떨어질 때마다 use case는 몇 자릿수 배 늘어난다.

### 왜 새로운 학습 algorithm이 필요했나?

모든 lab은 RLHF에서 같은 작업, 즉 사람 평가자가 선호하는 text를 생성하는 작업에 최적화한다. Chat 제품에는 맞는 작업이었지만 자동화에는 틀린 작업이다. TypeSafe는 이를 [the bitterest lesson](https://typesafe.ai/blog/bitterest-lesson)이라고 부른다: 올바른 작업에 최적화하는 것이 data, compute, algorithm보다 중요하다.

RLVR은 간단한 programmatic 검증이 가능한 작업에는 훌륭하지만, 대부분의 실제 판단 작업은 그런 형태에 맞지 않는다. 그 결과 spiky하고 robust하지 않은 지능이 나타나는 경향이 있다.

### Jev는 어떤 use case에 적합한가?

여러 산업에서 다양한 use case를 찾았으며, 일부는 [docs](https://docs.typesafe.ai/concepts/use-case-map)에 정리했다. 개발자가 무엇을 더 만들지 기대한다고 한다.

### Jev는 그냥 작은 LLM인가?

Jev는 작지도 않고 LLM도 아니다. 그래서 지능 Pareto curve를 벗어나 있다.

### Public benchmark에서는 어떤 성능을 보이나?

의도적으로 public benchmark 성능을 공개하지 않기로 했다. 실제로 product update 때 일회성 eval만 공개할 계획이다. 새로운 frontier를 여는 만큼 더 유용한 best practice를 제안한다.

- Public benchmark에 비중을 두지 않는다.
- 사용자가 자신의 use case에 맞는 eval을 직접 만들도록 권장한다(System One 작업은 평가하기 훨씬 쉽다).
- Eval의 nuance를 공개한다.
- 앞서 있을 때도 benchmark를 강조하지 않는다.

Benchmark 최적화에 대한 철학은 [이 블로그 글](https://typesafe.ai/blog/antibenchmaxxing)에서 설명한다.

### 학습 data는 어디서 오나?

TypeSafe는 기본적으로 data research lab이며, AI의 가장 큰 성과는 그렇게 만들어진다고 본다. 모든 data를 직접 만든다. 사용자가 요청하더라도 사용자 data로 학습하지 않는다. 꽤 정교한 작업을 하지만, 더 알고 싶다면 채용되어야 한다고 농담한다.

### 결과가 말이 안 될 정도인데 어떻게 가능한가?

[AI's bitterest lesson](https://typesafe.ai/blog/bitterest-lesson) 글을 참고하라고 한다. 짧게 말하면 최적화한 대로 얻는다. LLM은 뛰어난 chatbot과 copilot이 되도록 최적화되어 human-in-the-loop 작업에서 초인적이 되었다. TypeSafe는 System One interface에 최적화한다.
