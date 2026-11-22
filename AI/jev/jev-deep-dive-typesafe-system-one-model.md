---
title: TypeSafe의 System One 모델 Jev 심층 분석
original_title: "A deep dive into Jev, TypeSafe's System One model"
source: 'https://flaviocopes.com/jev/'
author: Flavio Copes
published: 2026-09-17
tags:
  - ai
  - jev
  - typesafe
  - llm-workflow
  - classification
---

# TypeSafe의 System One 모델 Jev 심층 분석

> [!abstract] TL;DR
>
> - **출처 URL:** [A deep dive into Jev, TypeSafe's System One model](https://flaviocopes.com/jev/)
> - **원문 날짜·기준 버전:** 원문 metadata 기준 2026-09-17 21:00 UTC 공개, 2026-09-24 수정. 기준 모델은 `jev-1.13.0`(`jev-latest`), JavaScript SDK `@typesafe-ai/sdk`(Node.js 20+), Python SDK `typesafe-sdk`(Python 3.10+), Vercel AI SDK 7(7.0.105+)의 `experimental_evaluate`.
> - **주제:** TypeSafe AI가 공개한 decision model Jev의 개념, API·SDK 사용법, 질문 작성법, 한계, 초기 사용 사례, 저자의 도입 계획과 비용 계산.
> - **핵심 결론:** Jev는 텍스트를 생성하지 않고, state와 typed question(Noul·Choice·Score)을 받아 사용자가 정의한 선택지 위의 보정된(calibrated) 확률 분포를 돌려주는 "smart `if` statement"다. 질문은 한 호출에 모두 병렬로 묻고(speculative fan-out), 결정·가중치·confidence threshold는 코드가 소유하며, 산술·날짜·텍스트 생성은 코드나 LLM에 맡긴다.
> - **적용 조건:** 입력의 의미를 판단해야 하지만 답의 형태를 미리 정의할 수 있는 분기(분류·routing·검증·ranking)에 적용한다. 글쓰기·요약·정밀 산술·이미지 입력, 그리고 결정적 코드가 이미 올바르게 판단하는 곳에는 쓰지 않는다. 비용·latency 수치는 TypeSafe 또는 빌더 자신의 보고이므로 자체 데이터로 shadow mode 측정 후 도입한다.

> [!note] 확인 범위
> 원문 본문과 metadata만 기준으로 정리했다. TypeSafe 공식 문서·SDK는 직접 확인하지 않았으므로 API 필드·한도·가격·벤치마크 수치는 원문이 인용한 내용이다. 원문의 응답 예시 숫자는 저자가 "illustrative"라고 밝힌 예시다. 원문 페이지에서 커뮤니티 댓글은 확인되지 않았다.

## 개요

Jev는 ChatGPT 같은 chatbot도, coding model도 아니다. 답변·설명·코드를 쓰지 않는다.

Jev에는 데이터와 typed question 목록을 보낸다. Jev는 질문마다 답 하나를 돌려준다. 예/아니오 확률, 사용자가 정의한 목록 중 하나의 option, 또는 사용자가 정의한 척도 위의 위치이며, 각각 확률을 함께 준다. TypeSafe는 대부분의 호출이 약 100ms 안에 끝난다고 말한다. Input token은 백만 개당 $0.042이고 output token은 무료다.

차이는 AI가 놓이는 위치다. ChatGPT나 coding agent에서는 AI가 interface이거나 작업자다. Jev는 일반 application 안의 작은 component로, 코드가 판단 하나를 필요로 하는 지점에 추가된다.

Jev는 샌프란시스코의 연구소 [TypeSafe AI](https://typesafe.ai/)가 만들었다. TypeSafe는 2026-09-15 $40M seed 투자와 함께 stealth에서 나왔고, Jev가 첫 공개 모델이다. TypeSafe는 Jev를 사람과 대화하기보다 software 안에서 빠르게 결정하도록 만든 **System One model**이라 부른다.

이 글은 Jev의 정의와 호출 방법부터 질문 작성법, 실패하는 경우, 저자가 자신의 프로젝트에 적용하려는 자리까지 다룬다.

## 한 문장으로 말하는 Jev

Jev를 가장 간단히 설명하면 smart `if` statement다.

일반 코드는 `if (order.total > 100)`처럼 계산할 수 있는 값으로 분기한다. 조건이 판단이 되면 무너진다. 이 support message는 화가 나 있는가? 이 email은 billing에 관한 것인가? 12개 버튼 중 어느 것이 checkout을 계속하는가?

Classifier는 training data와 고정된 label이 있을 때 좁은 판단을 처리한다. LLM app은 범용 모델에 structured output을 요청한다. Jev는 세 번째 선택지다. 가능한 답을 미리 정의하고, 각 답의 확률을 받고, 결과로 분기한다.

다음은 가상의 sponsor form 제출로 만든 request다. `state`는 form field이고, `questions`는 그에 대해 알고 싶은 것이다.

```json
{
  "model": "jev-latest",
  "state": {
    "opportunity": "link",
    "name": "Managed Postgres",
    "description": "We make a managed PostgreSQL hosting product and would like to sponsor the newsletter in October."
  },
  "questions": {
    "is_sponsor_inquiry": {
      "type": "noul",
      "instructions": "Does `description` ask to sponsor the site or newsletter?"
    },
    "product_category": {
      "type": "choice",
      "instructions": "What kind of product is described by `name` and `description`?",
      "criteria": {
        "dev_tool": "Developer tools, hosting, APIs, SaaS for developers",
        "course": "Courses, books, or training",
        "unrelated": "Anything not aimed at developers"
      }
    },
    "message_quality": {
      "type": "score",
      "instructions": "How specific is the request?",
      "criteria": [
        "Generic template, no reference to this site",
        "Mentions the site but no concrete ask",
        "Concrete ask with a timeframe or product named"
      ]
    }
  }
}
```

응답의 형태는 다음과 같다.

```json
{
  "model": "jev-1.13.0",
  "answers": {
    "is_sponsor_inquiry": { "type": "noul", "noul": 0.99 },
    "product_category": {
      "type": "choice",
      "choice": "dev_tool",
      "probabilities": { "dev_tool": 0.97, "course": 0.01, "unrelated": 0.02 },
      "confidence": 0.95
    },
    "message_quality": {
      "type": "score",
      "score": 1.9,
      "legend": {
        "0": "Generic template, no reference to this site",
        "1": "Mentions the site but no concrete ask",
        "2": "Concrete ask with a timeframe or product named"
      },
      "probabilities": { "0": 0.0, "1": 0.1, "2": 0.9 },
      "confidence": 0.86
    }
  },
  "usage": { "input_tokens": 210, "output_tokens": 31 }
}
```

숫자는 예시이고 형태는 정확하다. 주목할 점은 다음과 같다.

- 해석해야 할 생성 prose가 없다.
- 모든 답은 사용자가 제공한 option으로 제한된다. `product_category`는 `dev_tool`, `course`, `unrelated` 중 하나만 될 수 있다.
- 세 질문이 한 호출에서 답해졌다. 네 번째 질문을 추가해도 응답 시간은 거의 변하지 않는다.

그다음 코드가 지루한 부분을 처리한다.

```js
const { answers } = response

if (answers.is_sponsor_inquiry.noul > 0.9 && answers.product_category.choice === 'dev_tool') {
  sendRateCard(email)
} else {
  queueForManualReply(email)
}
```

모델은 판단을 제공하고, 다음에 무엇을 할지는 코드가 결정한다.

## ChatGPT·Cursor·Codex·Claude Code와의 차이

대부분의 AI 도구는 생성 모델을 중심에 둔다. 넓은 요청을 주면 새로운 것을 만들어 낸다.

- ChatGPT의 interface는 대화다. 요청하면 생성된 텍스트·코드·이미지나 tool call 결과를 받는다. 응답 내용은 모델이 결정한다.
- Cursor는 모델이 아니라 여러 모델을 쓰는 editor·agent 제품이다. Coding task와 repository를 주면 agent가 파일을 살펴보고 코드를 쓰고 command와 test를 실행해 결과를 낸다.
- [OpenAI Codex](https://flaviocopes.com/codex/)와 Claude Code도 coding agent다. Codex는 app, CLI, cloud workflow로 제공되고 Claude Code는 terminal 등 개발 환경에서 동작한다. 둘 다 "add authentication" 같은 목표를 받아 project를 살피고 파일을 편집하고 command를 실행하며 반복한다.
- 다른 agentic CLI 도구도 같은 패턴이다. Agent가 요청 읽기 → tool 호출 → 결과 확인 → 계속의 loop를 소유한다.

Jev는 이 중 아무것도 하지 않는다. Open-ended 목표를 받지 않고, tool을 호출하지 않고, 파일을 편집하지 않고, loop를 돌지 않는다. 코드가 state 하나와 질문 묶음을 주면 typed answer와 확률을 돌려주고 멈춘다.

| 도구 | 입력 | 출력 | 역할 |
| --- | --- | --- | --- |
| ChatGPT | prompt 또는 대화 | 생성된 응답 | 범용 assistant |
| Cursor | coding task, repository, tool | 파일 편집, command, test 결과 | editor·coding agent |
| OpenAI Codex | coding 목표, project, tool | 코드 변경과 완료된 작업 | coding agent |
| Claude Code 등 CLI agent | 지시와 local tool | tool call, 편집, terminal 결과 | terminal coding agent |
| Jev | state와 답의 형태가 정의된 질문 | choice, score, 확률 | software 안의 decision primitive |

Jev는 이런 도구를 대체하기보다 그 안에 들어갈 수 있다. Coding agent는 shell command를 실행하기 전에 그것이 read-only·reversible·destructive 중 무엇인지 Jev에 물을 수 있다. Router는 어느 모델에 작업을 줄지 고르는 데, SaaS app은 support message에 database 조회·생성 모델·사람 중 무엇이 필요한지 결정하는 데 쓸 수 있다. Coding agent는 여전히 코드를 쓰고 ChatGPT는 여전히 답을 쓴다. Jev는 어느 경로를 탈지 정하는 작은 결정을 맡는다.

이는 제품에 AI를 추가하는 방식을 바꾼다. 제품이 chatbot이나 agent가 될 필요 없이, 기존 application을 유지하고 일반 `if`가 입력을 이해하지 못하는 지점에 model call 하나를 추가하면 된다.

AI 호출이 일어나는 위치도 바뀔 수 있다. Chatbot과 coding agent는 모델이 곧 제품이라 눈에 띈다. Decision model은 support queue, event pipeline, spam filter, permission check 안으로 사라지고 AI interface는 보이지 않는다. Decision model이 생성 LLM보다 큰 시장이 될지는 아직 이르지만 호출 수는 더 많을 수 있다. 사람은 ChatGPT를 하루 몇 번 열지만 software는 background에서 수천 번의 작은 결정을 내릴 수 있다. 이것이 통하면 주요 provider도 자체 decision model을 낼 이유가 생긴다.

AI를 software에 조합하는 것 자체는 새롭지 않다. 개발자는 작은 LLM, embedding, classifier, structured output으로 이미 그렇게 한다. Jev가 더하는 것은 그 역할만을 위해 설계된 모델과 API다. 낮은 latency, 낮은 비용, typed answer, 기본 출력으로서의 확률이다.

## Classifier·structured LLM output과의 차이

Jev 이전에는 이런 결정을 내리는 일반적인 방법이 세 가지였다.

- `if`, 정규식, decision tree를 작성한다.
- 특정 label 집합에 대한 classifier를 학습한다.
- 범용 LLM에 structured output을 요청한다.

Rule은 빠르고 싸고 예측 가능하지만 의미가 중요할 때 깨지기 쉽다. Classifier도 빠르지만 label된 예제, 학습 단계, task마다 별도 모델이 필요하다. 범용 LLM은 task별 학습 없이 비정형 텍스트를 이해하지만, 답을 JSON으로 제한해도 여전히 생성 모델이다.

Jev는 그 중간을 노린다. LLM처럼 비정형 텍스트와 runtime에 정의한 질문을 받고, classifier처럼 open-ended 답 대신 제한된 확률 분포를 돌려준다.

Structured output은 이미 존재하고 잘 작동한다. 대부분의 provider가 직접 또는 tool calling으로 제공하고, [Vercel AI SDK](https://flaviocopes.com/vercel-ai-sdk/)는 `generateText()`와 `Output.object()`로 이를 표준화해 schema에 대해 검증한다. 차이는 답이 만들어지는 방식과 비용이다.

- LLM은 답을 token 단위로 생성한다. `{"category": "billing", "urgent": true}`를 반환하려면 모든 token을 순서대로 생성한다. Schema가 결과를 제한하지만 생성은 여전히 실패하거나 일찍 멈출 수 있고, AI SDK는 이를 structured-output error로 보고한다. LLM에 확률을 요청해도 그 숫자가 보정되어 있다는 보장은 없다.
- Jev는 문자열을 생성하지 않는다. TypeSafe에 따르면 모든 답을 병렬로 sampling한다. 각 질문은 같은 state에 대해 독립적으로 평가되고, 출력은 사용자가 정의한 option 위의 확률 분포다. 여전히 JSON을 받지만 생성된 prose에서 결정을 복원할 필요가 없다.

이것이 빠르고 싼 이유다. TypeSafe는 같은 종류의 질문에 대해 frontier LLM이 3~329초 걸리는 데 비해 end-to-end 70~500ms라고 제시한다. 백만 input token당 $0.042는 $0.20~$10인 LLM input 가격보다 5~240배 낮고, 출력은 계량할 것이 거의 없어 무료다. "193.6x faster, 444.6x cheaper"라는 headline은 TypeSafe 자체 workflow 평가에서 나왔고, TypeSafe도 실제 결과의 상단이라고 말하므로 상한으로 봐야 한다.

학습 방식도 다르다. Chat model은 RLHF 등 사람이 선호하는 답에 보상하는 방법을 쓴다. TypeSafe는 Jev를 **Reinforcement Learning for Calibrated Decisions(RLCD)** 로 학습했다. RLCD는 확률이 실제 결과와 맞도록 최적화한다. 많은 예측에서 90% 확률로 준 답은 약 90% 맞아야 한다. 단일 답은 여전히 틀릴 수 있다. 또 응답이 schema 밖의 값을 가질 수 없으므로 schema error와 잘못된 결정이 별개의 문제가 된다.

Jev는 의도적으로 포기한 것도 있다. 답변을 쓰거나 코드를 만들거나 문서를 요약하거나 추론을 설명할 수 없다. 텍스트가 필요하면 LLM이 필요하다. 흥미로운 architecture는 둘을 함께 써서 Jev가 결정하고 LLM이 쓰는 구조다.

## 이름의 유래

- **System One**은 Daniel Kahneman의 *Thinking, Fast and Slow*에서 왔다. System 1은 빠르고 직관적인 판단, System 2는 느리고 신중한 추론이다. TypeSafe의 틀에서 Jev는 전자를, reasoning model은 후자를 맡는다.
- **Jev**는 Jevons paradox로 알려진 경제학자 William Stanley Jevons에서 따왔다. 증기기관이 효율적이 되자 값싼 동력이 새 용도를 찾으면서 석탄 소비가 오히려 늘었다. TypeSafe는 지능에도 같은 일이 일어난다고 본다. 결정 하나의 비용을 1센트보다 훨씬 낮추면 LLM을 결코 호출하지 않았을 곳에도 결정을 넣게 된다.

## 내부 동작

TypeSafe는 architecture를 자세히 공개하지 않았다. 사용자에게 중요한 부분은 다음과 같다.

- Request의 모든 **question**은 같은 **state**를 사용한다. TypeSafe는 질문을 독립적·병렬로 평가하므로 한 답이 다른 답의 context가 되지 않는다. TypeSafe 테스트에서 일반적인 sampling noise를 넘는 batching 효과는 발견되지 않았다.
- 출력이 사용자의 option 위의 분포이므로 성공한 답에는 잘못된 형식의 값이 들어갈 수 없다. TypeSafe는 이를 type-error rate 0%로 표시하고 경험적이 아니라 구조적이라고 말한다. 이는 답의 형태에 대한 것이지 정답 여부에 대한 것이 아니다.
- State와 모든 질문은 약 64,000 token을 공유하고, state와 가장 긴 단일 질문은 약 32,000 token(영어 약 150,000자) 안에 들어가야 한다. Choice는 최대 255개 option, Score는 2~10단계를 가질 수 있다.
- Jev는 텍스트만 읽는다. 문자열, JSON object, 텍스트의 JSON array다. 이미지·오디오·비디오는 아직 지원하지 않는다.
- 현재 모델은 `jev-1.13.0`이다. `jev-latest`(SDK 기본값)는 stable release를, `jev-preview`는 preview build가 있을 때 그것을 가리킨다. 응답은 실제로 답한 versioned ID를 알려 주므로 이를 log에 남기고, threshold를 그 버전에 맞춰 조정했다면 ID를 고정(pin)한다.

## 세 가지 question type

Jev에 묻는 모든 질문은 Noul, Choice, Score 중 하나이며 각각 다른 형태의 답을 돌려준다.

| Type | 질문 | 반환값 |
| --- | --- | --- |
| Noul | 이것이 참인가? | `noul`, 0~1 확률 |
| Choice | 이 중 어느 option인가? | `choice`, `probabilities`, `confidence` |
| Score | 이 척도의 어디인가? | `score`, `legend`, `probabilities`, `confidence` |

모든 질문에는 사용자가 정한 ID, `type`, `instructions`가 있다. Choice와 Score는 `criteria`가 필수이고 Noul은 `criteria`를 선택적 설명으로 받는다. ID는 코드용이며 모델에 전달되지 않으므로 질문 전체를 `instructions`에 써야 한다. `refund_requested`라는 key는 모델에 아무것도 알려 주지 않는다.

### Noul: 예/아니오 질문

답이 예 또는 아니오일 때 쓴다. 이 메시지가 환불을 요청하는가, 이 이력서가 Kubernetes를 언급하는가, 이 댓글에 email 주소가 있는가 등이다.

```json
{
  "refund_requested": {
    "type": "noul",
    "instructions": "Does the customer ask for money back?"
  }
}
```

답은 숫자 하나다.

```json
{ "refund_requested": { "type": "noul", "noul": 0.93 } }
```

`noul`은 답이 "예"일 확률이다. 1에 가까우면 강한 예, 0에 가까우면 강한 아니오, 0.5 근처면 모델이 둘에 비슷한 확률을 준 것이다.

높은 값이 "예"를 뜻하도록 질문을 표현한다. "고객이 차분한가?"와 "고객이 화가 났는가?"는 둘 다 괜찮지만, `true`가 "아니오"를 뜻하는 Noul은 모델과 6개월 뒤 코드를 읽는 사람 모두를 혼란스럽게 한다.

예와 아니오의 경계가 미묘하면 각 쪽의 의미를 criteria로 설명한다.

```json
{
  "is_urgent": {
    "type": "noul",
    "instructions": "Does the message convey urgency?",
    "criteria": {
      "true": "The sender asks for action today or mentions losing money or customers",
      "false": "No deadline and no consequence is mentioned"
    }
  }
}
```

Noul 0.5는 "중간"이 아니다. "이 후보가 Python에 강한가?"에 0.5가 나오면 후보가 평균이라는 뜻이 아니라 모델이 판단하지 못한다는 뜻이다. 정도를 측정하려면 Score를 쓴다. 예/아니오라면 "이력서에 후보가 업무에서 Python을 썼다고 적혀 있는가?"처럼 확인 가능한 조건으로 만든다.

Noul 답에는 확률 자체가 불확실성 신호이므로 별도 `confidence` field가 없다.

### Choice: option 하나 고르기

답이 순서 없는 고정 option 집합 중 하나일 때 쓴다. 이 ticket을 어느 팀이 처리하는가, 이 파일은 어떤 언어로 쓰였는가, 40개 link 중 어느 것이 pricing page로 가는가 등이다.

```json
{
  "department": {
    "type": "choice",
    "instructions": "Which team should handle this message?",
    "criteria": {
      "billing": "Charges, invoices, refunds, subscriptions",
      "technical": "Bugs, outages, integration problems",
      "sales": "Pricing questions, upgrades, new accounts",
      "other": "None of the above"
    }
  }
}
```

답은 선택된 option과 전체 분포를 담는다.

```json
{
  "department": {
    "type": "choice",
    "choice": "billing",
    "probabilities": { "billing": 0.84, "technical": 0.15, "sales": 0.0, "other": 0.01 },
    "confidence": 0.6
  }
}
```

`choice`는 확률이 가장 높은 option, `probabilities`는 전체 분포, `confidence`는 분포의 모양을 숫자 하나로 요약한 값이다. 한 option이 지배하면 높고 확률이 퍼져 있으면 낮다. 이 예에서는 billing이 이기지만 technical에도 확률이 남아 있다.

목록이 모든 입력을 포괄하지 못할 수 있으면 `other`나 `none_of_the_above` option을 추가한다. 모델은 무언가를 골라야 하기 때문이다. 각 option에 속하는 것을 설명하고, 경계가 미묘하면 이웃 option과의 차이도 설명한다. 그런 다음 label된 예제로 테스트한다.

### Score: 사용자가 설명한 척도 위의 위치

답이 스펙트럼 위에 있고 각 지점을 설명할 수 있을 때 쓴다. Bug 심각도, 고객 불만 정도, 특정 기술에 대한 후보의 경험 등이다.

```json
{
  "bug_severity": {
    "type": "score",
    "instructions": "How severe is the reported issue?",
    "criteria": [
      "Cosmetic; no impact on functionality",
      "Broken or degraded feature, but a workaround exists",
      "Blocking issue; no workaround exists"
    ]
  }
}
```

`criteria` 배열은 낮은 것에서 높은 것 순이고, 0부터 시작하는 index가 level 번호다. 답은 다음과 같다.

```json
{
  "bug_severity": {
    "type": "score",
    "score": 1.43,
    "confidence": 0.35,
    "legend": {
      "0": "Cosmetic; no impact on functionality",
      "1": "Broken or degraded feature, but a workaround exists",
      "2": "Blocking issue; no workaround exists"
    },
    "probabilities": { "0": 0.0, "1": 0.57, "2": 0.43 }
  }
}
```

`score`는 level 번호의 확률 가중 평균이다(`0 × 0.0 + 1 × 0.57 + 2 × 0.43 = 1.43`). Level 사이에 떨어질 수 있다. 여기서 1.43은 "workaround가 있는 고장 기능과 blocking issue 사이에 나뉘어 있고 workaround 쪽으로 기운다"는 뜻이다. Safari에서만 발생하는 export bug라면 합당한 판단이다. Chrome이 workaround지만 Safari만 쓰는 고객에게는 그렇지 않다.

Score는 `probabilities`와 함께 읽는다. 1.0은 모든 가중치가 level 1에 있을 수도, 0과 2에 반씩 있을 수도 있다. `confidence`가 둘을 구분한다.

Score의 가장 중요한 규칙은 **정도가 아니라 상황을 설명하는 것**이다. "Broken feature, workaround exists"는 모델이 대조할 대상을 준다. "Moderately severe"는 그렇지 못하고, 숫자만 쓰면 아무것도 주지 않아 모델이 확률을 여러 level에 퍼뜨린다.

각 level은 독립적으로 판단된다. 모델은 level 번호나 이웃 level을 보지 않으므로 "이전 level보다 나쁨" 같은 표현은 의미가 없다.

Score 하나에는 한 차원만 둔다. Level이 "시간을 잘 지키고 똑똑하고 경험 많음"이라면 한 항목은 높고 다른 항목은 낮은 입력을 배치할 수 없고 confidence가 무너진다. 세 개의 Score로 나누고 뒤에서 보듯 코드에서 결합한다.

## State: Jev가 볼 내용

**State**는 질문의 대상이 되는 내용이다. 일반 문자열일 수 있다.

```json
"My card was charged twice for order A-104."
```

이름 있는 field를 가진 object일 수도 있다.

```json
{
  "message": "My card was charged twice for order A-104.",
  "order": { "id": "A-104", "charges": [49, 49] },
  "refund_policy": "Duplicate charges are refunded in full."
}
```

대화나 record 목록이라면 array일 수도 있다.

대부분의 request에는 object를 쓴다. Backtick으로 감싼 경로로 질문이 state의 특정 부분을 가리킬 수 있기 때문이다.

```json
{
  "policy_supports_refund": {
    "type": "noul",
    "instructions": "Does `refund_policy` cover the situation described in `message`, given `order.charges`?"
  }
}
```

문서는 field 이름에 backtick과 dot·index 표기를 권장한다. 그래야 질문이 state의 어느 부분을 가리키는지 모호하지 않다.

다른 규칙은 질문에 필요한 것만 보내는 것이다. State가 무관한 내용으로 차면 정확도가 떨어지므로 먼저 코드로 걸러 낸다. Ticket 하나를 채점하려고 고객의 전체 이력을, 문단 하나를 분류하려고 문서 전체를 보내지 않는다. TypeSafe는 이 모델도 다른 모델처럼 context rot을 겪고, 해결은 사용자 쪽에 있다고 말한다.

## Confidence: 언제 실행하고 언제 물을지

Confidence는 Jev의 가장 유용한 출력 중 하나다. LLM이 쓴 확률은 같은 방식으로 보정되어 있지 않다.

모든 Choice·Score 답에는 `probabilities`의 모양에서 계산한 0~1의 `confidence`가 있다. 한 option에 집중되면 높고 퍼지면 낮다. 전체 분포가 응답에 있으므로 domain에 필요하면 자체 통계를 계산할 수 있다.

문서가 제안하고 저자도 출발점으로 삼는 패턴은 confidence를 세 구간으로 나눈다.

- **High:** 자동으로 실행한다.
- **Medium:** 사용자 확인을 받거나, review 대상으로 표시하거나, 데이터를 더 모은다.
- **Low:** 사람에게 넘기거나, 명확화를 요청하거나, 느린 system으로 fallback한다.

경계는 잘못된 답의 비용에 따라 달라진다. 문서는 review 하한으로 0.5, destructive action 전에는 0.9를 예로 쓰지만 기본값이 아니라 예시다. JavaScript SDK로 쓴 패턴은 다음과 같다.

```js
const { answers } = await client.systemOne({
  state: userMessage,
  questions: {
    action: choice('What is the user trying to do?', {
      check_balance: 'View the account balance',
      approve_transfer: 'Approve the pending withdrawal',
      support: 'Get help with a problem',
    }),
  },
})

const action = answers.action

if (action.confidence < 0.5) {
  routeToHuman(userMessage)
} else if (action.choice === 'check_balance') {
  showBalance(accountId)
} else if (action.choice === 'approve_transfer') {
  if (action.confidence > 0.9) {
    confirmThenExecute(accountId)
  } else {
    askUserToConfirm(accountId)
  }
}
```

0.5 하한은 모델이 스스로 불확실하다고 보고한 답을 거른다. 그 위에서는 확인 없이 실행하는 기준이 위험도에 따라 올라간다. 위험 허용도는 코드 안에, 읽고 바꿀 수 있는 숫자로 존재한다. 보수적으로 시작하고, 자체 데이터로 실행해 confidence 대비 정확도를 그려 보고, 거기서 threshold를 옮긴다.

## 접근 권한 얻기

Jev는 waitlist로 출시되었고 사용자들은 하루 이틀 안에 승인되었다고 보고했다. TypeSafe는 2026-09-20 [모두에게 공개](https://x.com/typesafeai/status/2101786156572823624)했다가 2026-09-22 수요 때문에 [신규 가입을 중단](https://x.com/typesafeai/status/2102281508950307159)했다. 기존 계정은 계속 동작한다. 현재 상태는 [typesafe.ai](https://typesafe.ai/)에서 확인하거나 아래의 Vercel AI Gateway 경로를 쓴다.

[console.typesafe.ai](https://console.typesafe.ai/)의 console은 Jev가 무엇인지, 그리고 칭찬할 만하게도 무엇에 약한지(System 2 task, 전문 domain, 생성 작업)를 설명하는 짧은 page로 시작한다.

![TypeSafe console의 Meet Jev 환영 page. Properties·Limitations·Benefits 목록](imgs/jev-deep-dive-typesafe-system-one-model-meet-jev.webp)

Console home은 cookbook, demo, 그리고 coding agent에 붙여 넣어 TypeSafe skill을 설치하는 한 문단짜리 prompt로 연결된다.

저자라면 처음 한 시간을 Playground에서 보내겠다고 한다. 왼쪽에 state를 붙여 넣고 질문을 추가해 `jev-latest`로 실행한다. 오른쪽에는 primitive별 walkthrough lesson과 세 가지 현실적 use case(이력서 screening, support agent 대화 audit, helpdesk ticket routing)가 있다.

![state editor, question type 선택기, walkthrough lesson이 있는 TypeSafe Playground](imgs/jev-deep-dive-typesafe-system-one-model-playground.webp)

API key도 console의 API Keys에 있고, Usage에서 token 사용량을 볼 수 있다. 가입과 key 발급 전체 과정은 [How to get access to Jev and an API key](https://flaviocopes.com/jev-api-key/)에 있다.

TypeSafe 계정이 없으면 [Vercel AI Gateway](https://flaviocopes.com/vercel-ai-gateway/)에서 `typesafe-ai/jev`로 같은 가격(백만 input token당 $0.042)에 쓸 수 있다. 이 경로는 TypeSafe SDK 대신 AI SDK를 쓴다.

## curl로 첫 호출

평가는 endpoint 하나를 거친다.

```http
POST https://api.typesafe.ai/v1/systemone
Authorization: Bearer <API_KEY>
Content-Type: application/json
```

Key를 환경 변수로 설정하고 앞의 sponsor form 예제를 보낸다.

```bash
export TYPESAFE_API_KEY=your_key_here

curl -s https://api.typesafe.ai/v1/systemone \
  -H "Authorization: Bearer $TYPESAFE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jev-latest",
    "state": {
      "opportunity": "link",
      "name": "Managed Postgres",
      "description": "We make a managed PostgreSQL hosting product and would like to sponsor the newsletter in October."
    },
    "questions": {
      "is_sponsor_inquiry": {
        "type": "noul",
        "instructions": "Does `description` ask to sponsor the site or newsletter?"
      }
    }
  }'
```

응답에는 `answers` object, 답한 versioned `model`, input·output token 수가 담긴 `usage`가 있다.

- API는 key가 없거나 틀리면 `401`, body 검증 실패 시 `422`(어느 field인지 응답에 표시), rate limit이면 `429`, service 과부하면 `529`를 반환한다. 뒤의 둘은 exponential backoff로 재시도하며 SDK가 이를 대신한다.
- 작성 시점의 rate limit은 초당 250,000 token, 분당 1,200 request이며 TypeSafe가 사용자를 늘리고 GPU 용량을 추가하면서 동적으로 조정된다.
- `GET /v1/models`는 계정이 `model` field에 보낼 수 있는 alias를 나열한다. `jev-1.13.0` 같은 versioned ID는 목록에 없어도 동작한다.

## Node.js에서 Jev 사용하기

JavaScript SDK는 `@typesafe-ai/sdk`다. Node.js 20 이상이 필요하고 ESM, CommonJS, TypeScript type을 제공한다.

```bash
npm install @typesafe-ai/sdk
```

Client는 환경 변수 `TYPESAFE_API_KEY`를 읽는다. Helper 함수 `noul`, `choice`, `score`가 질문을 만들고, 답의 type은 여기서 추론된다.

```js
import { choice, noul, score, TypeSafeClient } from '@typesafe-ai/sdk'

const client = new TypeSafeClient()

const ticket = 'The export button crashes the settings page in Safari. Works in Chrome, but some of our customers only use Safari.'

const { answers, model, usage } = await client.systemOne({
  state: { ticket },
  questions: {
    category: choice('What kind of ticket is `ticket`?', {
      bug_report: 'Something is broken or behaving wrong',
      feature_request: 'Asks for something that does not exist yet',
      billing: 'Charges, invoices, refunds',
      other: null,
    }),
    severity: score('How severe is the issue in `ticket`?', [
      'Cosmetic; no impact on functionality',
      'Broken or degraded feature, but a workaround exists',
      'Blocking issue; no workaround exists',
    ]),
    has_repro_steps: noul('Does `ticket` say how to reproduce the problem?'),
  },
})

console.log(answers.category.choice)
console.log(answers.severity.score)
console.log(answers.has_repro_steps.noul)
console.log(model)
console.log(usage.input_tokens)
```

- Choice option의 `null` 설명은 "추가 설명 없음"을 뜻하며 `other` bucket에 적합하다.
- TypeScript에서 `answers.category.choice`는 `'bug_report' | 'feature_request' | 'billing' | 'other'`로 typed된다. 자동 완성이 되고, 알 수 없는 label은 type check에서 실패하며, `never` assertion으로 exhaustive `switch`를 만들 수 있다.
- Request에 `model: 'jev-1.13.0'`을 넘겨 버전을 고정할 수 있고, `systemOne()`의 두 번째 인자로 호출별 `timeout`, `retry`, `signal` option을 줄 수 있다.

## Python

Python SDK는 `typesafe-sdk`이고 Python 3.10 이상이 필요하다.

```bash
pip install typesafe-sdk
```

같은 형태이며 `Choice`, `Noul`, `Score` class를 쓴다.

```python
from typesafe_sdk import Choice, Noul, Score, TypeSafeClient

client = TypeSafeClient()

response = client.system_one(
    state="I was charged twice for order A-104. Please refund the duplicate.",
    questions={
        "department": Choice(
            instructions="Which team should handle this?",
            criteria={
                "billing": "Charges, invoices, refunds",
                "technical": "Bugs and integration problems",
                "other": None,
            },
        ),
        "refund_requested": Noul(
            instructions="Does the customer ask for money back?",
        ),
    },
)

print(response.answers["department"].choice)
print(response.answers["refund_requested"].noul)
```

`AsyncTypeSafeClient`와 설정 가능한 retry policy도 있다.

## Vercel AI SDK로 Jev 사용하기

App이 이미 [Vercel AI SDK](https://flaviocopes.com/vercel-ai-sdk/)를 쓴다면 두 번째 client가 필요 없다. AI SDK 7(7.0.105부터)에는 이런 모델을 위한 `experimental_evaluate` 함수가 있고 TypeSafe가 native provider다.

두 package 모두 Node.js 22 이상이 필요하다. 설치하고 `TYPESAFE_AI_API_KEY`를 설정한다.

```bash
npm install ai @ai-sdk/typesafe-ai
export TYPESAFE_AI_API_KEY=your_key_here
```

용어가 약간 다르다. 예/아니오 type은 `boolean`이고 답 field는 `probability`다. Choice와 Score는 이름이 같다.

```js
import { experimental_evaluate as evaluate } from 'ai'
import { typeSafeAi } from '@ai-sdk/typesafe-ai'

const result = await evaluate({
  model: typeSafeAi.evaluationModel('jev-latest'),
  state: { message: 'I was charged twice. Please refund the extra charge.' },
  questions: {
    department: {
      type: 'choice',
      instructions: 'Which team should handle `message`?',
      criteria: {
        billing: 'Payments and refunds',
        support: 'Everything else',
      },
    },
    requests_refund: {
      type: 'boolean',
      instructions: 'Is the customer asking for money back?',
    },
  },
})

console.log(result.answers.department.choice)
console.log(result.answers.requests_refund.probability)
```

[AI Gateway](https://flaviocopes.com/vercel-ai-gateway/)를 거치면 provider package 없이 문자열 model ID를 넘기며, `AI_GATEWAY_API_KEY`가 설정되어 있으면 Gateway를 통해 해석된다.

```js
const result = await evaluate({
  model: 'typesafe-ai/jev',
  state: 'The support agent issued a full refund to the customer.',
  questions: {
    refunded: {
      type: 'boolean',
      instructions: 'Was a refund issued?',
    },
  },
  providerOptions: {
    gateway: { zeroDataRetention: true },
  },
})
```

- `zeroDataRetention`은 Vercel Pro·Enterprise plan의 Gateway option이다. 처리 후 Vercel과 provider가 prompt·output을 보관하지 않게 하고 이를 학습에 쓰지 못하게 한다. Request 자체는 여전히 양쪽으로 전송된다. TypeSafe 직접 service는 enterprise 고객에게만 ZDR을 제공한다고 밝히므로 자체 SDK에 같은 option이 있다고 가정하지 않는다.
- TypeSafe의 `confidence`는 `result.answers`에 없고, 질문 ID를 key로 `result.providerMetadata.typesafe.confidence`에 있다.
- `experimental_evaluate`는 OpenAI, Anthropic, Google 모델에서도 structured output을 요청하는 adapter로 동작하므로, 자체 label 데이터로 Jev와 LLM을 비교할 때 유용하다. 이 adapter는 확률 분포를 반환하지 않고 boolean 확률의 보정도 보장하지 않으므로 confidence가 아니라 정확도·비용·latency로 비교한다.
- 둘 다 server에서 실행한다. Client-side JavaScript의 API key는 노출되므로 TypeSafe SDK는 기본적으로 browser 사용을 차단한다.

## 한 번에 모두 묻기

이것이 Jev로 설계하는 방식을 바꾸는 습관이자, coding agent가 가장 자주 틀리는 부분이다.

LLM 호출은 느리고 비싸서 workflow는 질문 하나를 묻고 다음에 무엇을 물을지 결정한다. Jev에서는 모든 질문이 같은 state에 대해 병렬로 실행되고, 추가 질문은 자기 token 비용만 든다. 필요할 수 있는 **모든 독립 질문**을 일부 입력에만 의미가 있더라도 한 호출에 묻고, 어떤 답을 쓸지는 코드가 정한다.

TypeSafe는 이를 **speculative fan-out**이라 부른다. 한 cookbook에서 13개 질문을 한 호출로 묻는 것이 13번 순차 호출보다 12.2배 싸고 10배 빨랐다. 테스트는 `jev-1.12`와 53,777자 문서를 썼으므로 절감의 대부분은 state를 한 번만 보낸 데서 왔다. 별도 호출을 동시에 보내면 latency 차이는 줄지만 비용 차이는 줄지 않는다. Batching은 sampling noise 이상으로 답에 영향을 주지 않았다.

다음은 한 request로 하는 support triage다. Bug 심각도는 bug에만, 환불 질문은 billing에만 의미가 있지만 모두 묻는다.

```js
import { choice, noul, score, TypeSafeClient } from '@typesafe-ai/sdk'

const client = new TypeSafeClient()

const TRIAGE = {
  category: choice('What kind of ticket is `ticket`?', {
    bug_report: 'Something is broken or behaving wrong',
    billing: 'Charges, invoices, refunds, subscriptions',
    feature_request: 'Asks for something that does not exist yet',
    other: null,
  }),
  bug_severity: score('If `ticket` reports a bug, how severe is it?', [
    'Cosmetic; no impact on functionality',
    'Broken or degraded feature, but a workaround exists',
    'Blocking issue; no workaround exists',
  ]),
  has_repro_steps: noul('Does `ticket` include steps to reproduce a problem?'),
  refund_requested: noul('Does `ticket` ask for money back?'),
  frustration: score('How frustrated is the author of `ticket`?', [
    'Calm, just stating facts',
    'Frustrated but civil',
    'Very angry, strong language, or threatening to leave',
  ]),
}

export async function triage(ticket) {
  const { answers } = await client.systemOne({
    state: { ticket },
    questions: TRIAGE,
  })

  const { category, bug_severity, has_repro_steps, refund_requested, frustration } = answers

  if (category.confidence < 0.6) {
    return { route: 'human', reason: 'unclear category' }
  }

  if (category.choice === 'bug_report') {
    if (bug_severity.score > 1.5 && has_repro_steps.noul > 0.6) {
      return { route: 'engineering', priority: 'high' }
    }
    return { route: 'bug_backlog' }
  }

  if (category.choice === 'billing') {
    return { route: 'billing', refundLikely: refund_requested.noul > 0.7 }
  }

  if (category.choice === 'feature_request') {
    return { route: 'product' }
  }

  return { route: 'human', flag: frustration.score > 1.5 }
}
```

호출 하나가 decision tree 전체를 먹인다. Feature request면 `bug_severity`는 무시된다. 그 질문의 token 비용은 들었지만 공유 state는 한 번만 보냈다.

질문이 상수 하나에 모여 있고 threshold도 같은 파일에 있다는 점에 주목한다. Reviewer가 읽어야 하는 부분이 바로 그것이다.

두 번째 request는 첫 답이 있어야만 만들 수 있을 때만 필요하다. 추가 데이터를 가져와야 하거나 첫 답이 다음 질문의 option을 결정하는 경우다. TypeSafe의 skill-suggestion cookbook이 그렇다. 첫 request가 182개 skill의 순위를 매기고, 두 번째 request가 상위 3개의 전체 텍스트를 보고 모두 거부할 수도 있다. 두 번째 request가 원래 state로도 실행될 수 있었다면 첫 request에 합친다.

## 코드에서 결정을 조합하기

두 번째 습관은 여러 요소에 의존하는 판단을 위한 것이다. 요소마다 질문 하나를 묻고, 사용자가 소유한 가중치로 답을 결합한다.

Ticket 우선순위는 bug가 얼마나 나쁜지, 고객이 얼마나 화났는지, report가 engineer에게 얼마나 작업 거리를 주는지에 달려 있다. Score 세 개, request 하나다.

```js
const PRIORITY_QUESTIONS = {
  severity: score('How severe is the issue in `ticket`?', [
    'Cosmetic; no impact on functionality',
    'Broken or degraded feature, but a workaround exists',
    'Blocking issue; no workaround exists',
  ]),
  frustration: score('How frustrated is the author of `ticket`?', [
    'Calm, just stating facts',
    'Frustrated but civil',
    'Very angry or threatening to leave',
  ]),
  report_quality: score('How much does `ticket` give an engineer to work with?', [
    'No detail; just says something is broken',
    'Names the feature but no steps or environment',
    'Steps to reproduce or environment, but not both',
    'Steps to reproduce and environment',
  ]),
}

function normalized(answers, id) {
  const topLevel = PRIORITY_QUESTIONS[id].criteria.length - 1
  return answers[id].score / topLevel
}

export async function priority(ticket) {
  const { answers } = await client.systemOne({
    state: { ticket },
    questions: PRIORITY_QUESTIONS,
  })

  return (
    0.6 * normalized(answers, 'severity') +
    0.3 * normalized(answers, 'frustration') +
    0.1 * normalized(answers, 'report_quality')
  )
}
```

척도 길이가 다르므로(3단계는 0~2, 4단계는 0~3) 가중치를 주기 전에 각 score를 최고 level로 나눈다. 그러면 severity의 0.6은 frustration보다 두 배 중요하다는 뜻이 된다. 순위가 팀의 판단과 맞지 않으면 계수를 바꾸고 다시 실행한다. 고쳐 쓸 prompt가 없다. TypeSafe는 이를 **composite scoring**이라 부른다.

세 번째 패턴은 초기 실험 대부분이 도착하는 **intent routing**이다. 어떤 request는 database 조회가, 어떤 것은 적절한 context를 가진 LLM이, 일부는 사람이 필요하다. Jev가 앞에서 어느 쪽인지 결정한다.

```js
const { answers } = await client.systemOne({
  state: { message },
  questions: {
    intent: choice('What does the author of `message` want?', {
      order_status: 'Where is my order, has it shipped, tracking',
      product_question: 'How a product works, compatibility, specs',
      return_exchange: 'Return, exchange, or replace an item',
      complaint: 'Unhappy with service or product, wants a resolution',
    }),
    needs_reasoning: score('How much thought does a good answer to `message` need?', [
      'A lookup or a one-line fact',
      'A short explanation using product knowledge',
      'A judgment call with trade-offs or an unhappy customer',
    ]),
  },
})

if (answers.intent.confidence < 0.5) {
  return routeToHuman(message)
}

switch (answers.intent.choice) {
  case 'order_status':
    return lookupOrder(message) // no LLM involved
  case 'product_question':
    return answerWithLLM(message, PRODUCT_CONTEXT)
  case 'return_exchange':
    return answerWithLLM(message, RETURNS_CONTEXT)
  case 'complaint':
    return answers.needs_reasoning.score > 1 ? routeToHuman(message) : answerWithLLM(message, COMPLAINT_CONTEXT)
}
```

주문 조회는 LLM을 전혀 거치지 않고, 두 intent는 서로 다른 context의 LLM을 쓰며, complaint는 두 번째 score로 LLM과 사람 중 하나를 고른다. 비싼 자원은 메시지가 필요로 할 때만 실행된다.

같은 형태는 agent 안의 **model router**로도 쓸 수 있다. 메시지에 필요한 추론량과 어느 profile에 맞는지 묻고 싼 모델과 비싼 모델 중 하나를 고른다. 한 제안된 migration은 routing prompt를 이 두 질문으로 줄였다.

## Jev가 잘 답하는 질문 쓰기

기술의 대부분은 질문에 있다. 아래 내용은 문서, console lesson, 첫 며칠 동안 사람들이 보고한 실수에서 나왔다.

- **질문 하나에 판단 하나.** "이 메시지가 긴급함을 전달하는가?"는 좋다. "이 메시지를 분석하고 최선의 조치를 결정하라"는 여러 판단을 답 하나 뒤에 숨긴다. 질문이 여러 요소를 저울질하면 나눈다.
- **정확한 조건을 쓴다.** Jev는 의도한 질문이 아니라 쓴 질문에 답한다. 범위를 정하는 단어, 부정, 암시된 조건이 문자 그대로 읽힌다. 틀린 답을 보고 "사실 이런 뜻이었다"고 설명하게 된다면 그 설명이 instruction에서 빠진 절반이다.
- **Criteria에는 정도가 아니라 상황을 설명한다.** Choice option에는 무엇이 속하고 이웃 option에는 무엇이 속하는지, Score level에는 구체적인 세계의 상태를 쓴다. 명확하다고 여기는 입력에서 모델이 계속 두 level 사이에 떨어지면, 각 level을 설명과 몇 가지 예제를 가진 object로 만든다. 모든 level에서 field 이름을 같게 한다.

  ```json
  {
    "what": "Broken or degraded feature, but a workaround exists",
    "examples": ["export fails in one browser but works in another"]
  }
  ```

  문서는 이를 Safari export bug로 측정했다. 문자열 level은 score 1.43, confidence 0.35였고, 같은 level에 관련 예제 하나를 붙이자 1.03, 0.96이 되었다. 무관한 예제는 1.43, 0.35 그대로였다. 예제는 실제 입력과 닮았을 때 도움이 된다.
- **모델에 출구를 준다.** 모든 입력을 포괄하지 못할 수 있는 Choice에는 `other` option을, 없을 수도 있는 것을 추출할 때는 "not stated"를 둔다.
- **Instruction과 criteria가 같은 말을 평이하게 하게 한다.** 둘이 어긋나면 답이 나빠진다.
- **숫자·날짜·세기는 코드에 둔다.** 이유는 다음 section에서 설명한다.
- **주변 코드에서는 모든 질문과 threshold를 한 파일에 둔다.** 사람이 review해야 하는 부분이다. 그리고 threshold를 믿기 전에 label된 예제로 테스트한다. 답을 아는 입력을 실행하고 confidence와 정확도가 어디서 어긋나는지 본다. 한 초기 테스트는 rubric을 먼저 적은 뒤 invoice 11건을 모두 맞혔다. Rubric을 먼저 쓰는 이 순서는 문서의 권장과 같다.

## Jev가 깨지는 지점

TypeSafe는 모델 버전마다 "jaggedness" page를 공개해 `jev-1.13`이 못하는 것을 나열한다. 각 항목과 해결책은 다음과 같다.

- **문자 그대로 읽기.** 앞서 다뤘다. 모델은 의도가 아니라 단어를 읽는다. 명시적으로 쓰거나, 해석을 문자 그대로의 질문 두 개로 나눈다.
- **수학.** Jev는 계산기가 아니고 문자, 출현 횟수, 목록의 항목 수를 안정적으로 세지 못한다. 두 hex color가 가까운지도 판단하지 못한다. 이름 있는 색은 되지만 `#FF4B0A`는 안 된다. 산술은 코드에서 하고 결과나 이름 있는 bucket을 넘긴다. 의미 조건에 맞는 항목 수를 세야 하면 항목마다 Noul 하나를 묻고 코드에서 더한다.

  ```js
  const items = ['typesafe', 'apple', 'california', 'banana', 'orange']

  const questions = Object.fromEntries(
    items.map((_, i) => [`item_${i}`, noul(`Is \`items[${i}]\` the name of a fruit?`)])
  )

  const { answers } = await client.systemOne({ state: { items }, questions })

  const fruits = items.filter((_, i) => answers[`item_${i}`].noul > 0.5)
  console.log(fruits.length) // 3
  ```

- **Score는 측정값이 아니다.** 1.4는 "frustrated에서 angry까지 40% 지점"을 뜻하지 않는다. Level들이 서로에 대해 약하게만 보정되어 있기 때문이다. Threshold 통과나 순위 매기기에 쓰고, 크기를 보간하는 데 쓰지 않는다.
- **날짜.** Jev는 날짜를 텍스트로 읽으므로 선후, 간격, 기간 포함 여부가 모두 불안정하고 형식이 섞이거나 상대적 표현이면 더 나쁘다. 월·일·년을 "not stated" option이 있는 Choice로 추출하고, 코드에서 실제 날짜를 만들어 비교한다.
- **간접 참조.** 이중 부정, 속성의 속성 등 여러 hop이 필요한 것은 정확도를 떨어뜨린다. State의 관련 부분을 직접 가리킨다.
- **무관한 세부로 가득한 큰 state.** 먼저 거른다. 결정적으로 거를 수 없으면 chunk마다 "이것이 질문과 관련 있는가?"라는 Noul을 묻고 나머지를 버린다.
- **Typed output이 올바른 routing을 보장하지는 않는다.** Choice는 항상 허용된 목적지를 돌려주지만 틀린 목적지일 수 있다. 모델, 질문, criteria, threshold를 함께 버전 관리하고, 그중 하나라도 바뀌면 알려진 입력 집합을 다시 돌린다.
- **Adversarial content.** State는 데이터로 취급되지만 모델을 조종하려고 쓴 텍스트가 여전히 답을 움직일 수 있다. TypeSafe는 이 부분의 개선을 예상한다고 말한다. 지금은 정밀한 criteria를 쓰고 공개 전에 적대적 입력으로 테스트한다.
- **Instruction과 criteria의 모순.** `true`가 "아니오"를 뜻하는 Noul처럼 모순되면 답이 나빠진다.
- **글을 쓰지 못한다.** 문자 단위 Choice를 연결해 텍스트를 억지로 뽑을 수 있지만, 문서는 이것이 나쁘고 느리게 동작한다고 단언한다. 값을 추출하려면 정규식이나 LLM으로 후보를 찾고 Jev가 고르게 한다.

유용한 규칙은 Jev에게 카드 이름을 대게 하지 말고 **덱에서 카드를 고르게 하라**는 것이다. "X를 추출하라"는 본능이 들면 "X의 후보가 이것들인데 어느 것인가?"로 바꿔 말한다.

## 사람들이 만들고 있는 것

원문 작성 시점에 Jev는 공개된 지 약 일주일이라 대부분 production 사례 연구가 아니라 초기 실험이다.

가장 쉽게 따라가는 방법은 TypeSafe와 무관한 독립 catalog인 [shipwithjev.com](https://www.shipwithjev.com/)이다. 2026-09-23 기준 551개 build를 category별로 나열했고, 상당수에 작성자가 보고한 비용과 latency가 있다. 이는 작성자의 숫자이지 독립 측정이 아니다.

첫 production 보고는 recruiting platform Metaview에서 나왔다. Metaview는 주말 동안 platform의 모든 agent에 Jev를 넣었고, sourcing 제품의 후보 검색이 분 단위에서 초 단위로 약 10배 빨라졌으며 정확도는 같고 검색당 비용은 낮아졌다고 말한다.

### 데이터 labeling

Labeling이 가장 명백한 용도다.

- 한 demo는 요약된 AI 연구 논문 1,018개를 24개 주제로 $0.08에 분류했고 논문당 median latency는 256ms였다(LLM 요약에 별도로 $3.99).
- 다른 demo는 listing 분류 98,000건을 10분에 처리했다.
- 세 번째는 input token 50만 개에 약 2센트가 들었다고 보고해 공개 가격과 일치했다.

"모든 row에 label 붙이기" 형태의 작업이면 맞는다.

- 이력서 screening은 rubric이 있는 같은 형태다. 이 job posting에 대한 적합도를 Score로 매긴다. 한 채용 사이트는 작은 LLM 대비 약 10분의 1 비용을 보고했다. Console에도 기본 예제로 들어 있다.
- Inbox triage도 이력서 screening과 같은 형태다. 우선순위, spam 여부, 답장 필요 여부를 email당 한 호출로 판단하며, mailbox를 처리하는 모습을 지켜볼 수 있을 만큼 빠르다.
- 이력서 screening은 반대로도 된다. 한 개발자는 자기 이력서를 Y Combinator 회사 6,245곳 전체에 대해 25초, $0.37에 돌려 연락할 만한 founder 156명의 목록을 얻었다.
- Marketing 데이터도 맞는다. 37개 brand의 live 광고 724개 분석이 약 40초, 9센트에 끝났다. 광고마다 hook, format, offer, call to action, awareness stage를 고르고 landing page와의 불일치를 표시했다. Jev로 다시 만든 survey research 제품(sample 200개, survey당 질문 12개)은 Gemini 3.5 Flash-Lite보다 두 배 빠르고 비용은 85% 낮다고 보고했다.

### Routing과 검증

- Intent routing과 model routing은 가장 많이 제안된 용도에 속한다. Support flow나 agent 앞에서 한 호출로 어느 handler나 모델이 메시지를 받을지 결정한다.
- Routing은 business process에도 통한다. 한 deal-review demo는 영업 deal을 읽고 다음 단계(승인, 추가 서류, 영업·재무·법무 review)를 말한다. Deal 하나가 여러 팀을 동시에 필요로 할 수 있고, Jev가 그 지도를 그리면 결정은 여전히 사람이 한다.
- 검증은 반대편이다. 한 제안된 workflow는 LLM으로 episode 요약을 만드는 podcast 사이트에서 각 주장을 transcript와 Noul로 대조해 확률이 낮은 답을 표시한다. LLM이 요약을 쓰고, Jev가 확인하고, 코드가 review할 주장을 정한다.
- 다른 개발자는 coding agent loop에 "작업이 끝났는가?"에 답하는 한 가지 역할로 Jev를 넣었다. 작은 질문이지만 coding agent는 작업마다 이를 여러 번 묻는다.
- [MinusPodJev](https://github.com/ttlequals0/MinusPodJev)는 podcast에서 광고를 제거하는 self-hosted server MinusPod에 Jev를 연결한다. Transcript segment마다 Noul 하나를 묻고, 표시된 segment를 광고 구간으로 합쳐 MinusPod가 OpenAI 호환 모델에 기대하는 형식으로 돌려준다. Chapter 제목은 Jev가 쓸 수 없으므로 여전히 chat model이 필요하다.
- Code review도 같은 틀이다. PR의 수정 파일마다 보안 위험, 복잡도, 나쁜 관행, commit message 품질을 Score와 Noul로 묻고 코드에서 risk matrix로 결합한다.
- TypeSafe cookbook은 retrieval로 나아간다. Query-passage 쌍마다 Noul로 BM25 shortlist를 re-rank하고, 답변 모델에 도달하기 전에 passage의 관련성과 숨은 prompt injection을 채점하고, 인용이 주장을 뒷받침하는지 확인한다.

### 검색

여러 open source build가 Jev를 검색에 쓰며 같은 패턴을 따른다. 값싼 keyword pass가 후보를 찾고 Jev가 사람이 의미한 바에 따라 순위를 매긴다.

- [jevsearch](https://github.com/kylemclaren/jevsearch)는 React·shadcn/ui용 drop-in site search다. 첫 keystroke에 keyword 결과가 나오고 Jev가 상위 후보를 의도에 따라 re-rank하며, embedding도 vector database도 없다. TypeSafe가 느리거나 다운되면 keyword 순서가 유지된다. 작성자는 median 278ms, uncached 검색 1,000건당 $0.26을 보고한다. 원문 사이트의 Pagefind 검색을 포함해 대부분의 site search는 keyword pass에서 멈춘다.
- [JevQL](https://github.com/kylemclaren/jevql)은 같은 아이디어를 일반 PostgreSQL에 가져온다. `jev()` filter를 넣은 일반 SQL을 쓴다.

  ```sql
  SELECT title, organizer
  FROM meetings
  WHERE jev(meetings, 'could have been an email')
    AND starts_at > now();
  ```

  JevQL CLI가 `jev()` 호출을 평가하고 일반 SQL을 database에 보내므로 설치할 extension도 superuser도 필요 없다. SDK와 MCP server도 있다. `jev()` filter에 도달하는 모든 row가 비용을 내는 판단이므로 일반 조건을 옆에 두고, API 호출 전에 `--explain`으로 비용 추정을 본다.
- [Oko](https://github.com/bartlomein/oko)는 코드에 대해 같은 일을 한다. Local에서 실행해 후보 snippet을 찾고 Jev가 순위를 매긴 뒤, 최선의 것을 MCP로 Codex, Claude Code, OpenCode에 제공해 agent가 무관한 코드를 덜 읽게 한다. 6개 언어의 code-retrieval task 345개로 된 공개 benchmark에서 다른 공개 방법보다 올바른 파일을 첫 번째로 더 자주 놓았고(MRR 0.39 대 0.24), 작성자 자체 benchmark에서는 agent가 작업을 12~38% 빨리 끝냈다.
- 더 작은 조회에도 같은 형태가 통한다. Settings finder는 바꾸고 싶은 것을 설명하면 맞는 control을 돌려준다. 한 CLI wrapper는 의미 기반 "Did you mean?" 제안을 준다. `git record`를 입력하면 `git commit`을 제안하는데, typo 거리 algorithm으로는 찾을 수 없다.

### 기존 app 안에서

일부 build는 사람들이 이미 쓰는 software에 기존 workflow 안의 결정 하나로 Jev를 추가한다.

- Open source 비용 분담 앱 [Spliit Cloud](https://github.com/antonio-ivanovski/spliit-cloud)는 새 지출마다 Jev Choice로 category를 제안한다. 먼저 local 사전과 group 이력을 확인하고, Jev가 확신하지 못하는 제안은 사용자가 review한다. 뒤에 나오는 Shared Expense Tracker 연습과 같은 경계다.
- 한 Magento 2 module은 주문, 고객, 상품, review, 이탈 장바구니에 대해 고정된 Noul·Choice 묶음을 묻는다. Entity가 저장될 때 그 entity의 모든 질문을 API 호출 하나로 보내고, 답·confidence·전체 확률 분포를 entity에 저장해 admin에 표시한다.
- Word 문서용 house-style formatter는 작업을 두 모델로 나눈다. LLM이 house style을 한 번 읽고 각 style을 설명한다. 그다음 계약서의 모든 문단에 대해 Jev가 어느 style이 적용되는지 고른다.

### 실시간 interface

호출당 수백 ms라면 keystroke 사이 멈춤마다 Jev를 돌릴 수 있다.

- 한 editor demo는 사용자가 입력하는 동안 어조, 확신, 긴급성, "AI가 쓴 것처럼 읽힘"을 채점했다. 고정된 detector가 아니라 개발자가 정의한 criteria다.
- 한 browser extension은 social feed의 post마다 rage bait, crypto 홍보, 정치 논쟁인지 묻고 점수가 높은 것을 숨긴다. Category는 platform이 아니라 사용자가 정한다.
- 게임도 일찍 등장했다. Tetris demo는 회전·이동·낙하 중에서 골랐다. Driving simulator는 구조화된 관측을 넘기고 가속·제동·회전 여부를 물었다. TypeSafe launch demo에는 구조화된 게임 state로 초당 약 10 query를 처리하는 Doom bot(시간당 약 $7)과, 단계마다 수백 개 link 중에서 고르면서 존재하지 않는 link는 한 번도 고르지 않는 Wikiracing bot이 있다.
- Pac-Man demo는 loop를 보여 준다. 매 tile마다 app이 주변 게임 state를 보내면 Jev가 방향, 전략, 위험 score, trapped·committed 같은 flag를 돌려주고, 코드가 캐릭터를 움직이고 다음 state를 보낸다.
- Robotics는 더 작은 영역이지만 같은 분리다. 한 양팔 robot project는 세 control layer 중 가운데를 Jev에 맡긴다. Jev가 결정하고 inverse kinematics와 물리는 코드에 남으며, 시도당 약 500ms, 0.5엔이다. 시뮬레이션 신호등은 거의 실시간 교통 feed로 총 1센트 미만에 동작했고, 작성자가 가장 좋아한 순간은 신호등이 아무것도 하지 않기로 결정하는 것을 본 때였다.
- 그 밖의 demo로 Rubik's Cube, 실험적 programming language, 자연어 database 검색, browser·OS 제어, speech-to-text 정리, 사기 탐지, scraping 콘텐츠 분류가 있다. 이는 얼마나 많은 종류의 문제가 맞는지를 보여 줄 뿐, production-ready라는 뜻은 아니다.

### Agent와 tool

- 한 chatbot demo는 생성 LLM을 쓰지 않았다. "어느 tool이 사용자의 마지막 메시지에 답하는가?"를 Choice로 묻고, 인자도 같은 호출에서 물었다. 어느 도시, 어느 기간, 어느 단위를 각각 대화에서 찾은 후보 위의 Choice로 묻고, 코드가 tool을 호출했다. 평범한 문장으로 smart-home 조명을 end-to-end 약 300ms에 껐고, "Mount Rainier는 얼마나 높은가?"에는 Wikipedia를 가져와 Jev가 답이 있는 문장을 가리키게 해 답했다.
- Browser automation도 같은 분리다. Planner LLM이 목표를 정하고, Jev가 interactive element 위의 Choice로 다음에 클릭할 element를 고른다. 한 demo는 항공편 예약을 약 7초에 끝냈다. 클릭 사이마다 10초씩 생각하는 Playwright agent를 본 사람이라면 이것이 왜 중요한지 안다.
- Open source browser agent Hunch는 전적으로 이 분리로 만들어졌다. Jev가 page의 accessibility snapshot을 다음 동작으로 매핑하고, 코드가 결과를 확인하며, 불확실하거나 되돌릴 수 없는 단계는 LLM으로 보낸다. 작성자는 결정당 median 153ms, 24건 중 24건 정답, 4단계 form 작성 3.4초를 보고한다.
- Jive는 이를 terminal coding agent에 적용한다. Frontier LLM이 계획하고 예외를 처리하며, 그 사이의 반복적인 결정은 Jev가 한다.
- 대규모 codebase용 **semantic linter**: 변경된 코드를 chunk로 나누고 각각 주의가 필요한지, 어떤 종류의 문제인지, 얼마나 위험한지 묻는다. 순위를 매긴 뒤 상위 chunk만 설명·수정할 수 있는 coding model에 보낸다. Chunk에 context가 부족하면 `open_file`, `previous_chunk`, `next_chunk` 같은 option을 주고, Jev가 하나를 고르면 코드가 context를 가져와 두 번째 평가를 이어 간다. Jev는 어디를 볼지 찾고 coding model이 편집한다.
- Log는 더 작은 첫 project다. LLM이 모든 줄을 설명하는 대신, Jev에게 각 entry가 예상된 noise인지, 잊힌 scheduled job인지, 사용자에게 보이는 실패인지, 주의가 필요한 것인지 묻는다. 코드가 묶고 순위를 매긴 다음에야 사람이나 다른 모델을 부른다.
- 자연어 PostgreSQL 검색도 같은 분리가 필요하다. Jev에게 SQL을 생성하게 하지 않는다. 코드가 허용된 query template, table, column, filter를 제공하고, Jev가 의도와 option을 고르고, 코드가 parameterized query를 만든다. 모델은 의미를 다루지만 database 작업을 발명할 권한은 없다.
- 저자가 가장 먼저 시험해 보고 싶은 용도는 coding agent guardrail이다. Shell command를 실행 전에 read-only, reversible, irreversible로 분류한다. 한 초기 shadow test에서 모호한 `rm -rf`는 "irreversible" 0.56, confidence 0.33으로 나왔다. 이 0.33이 코드에게 label을 믿지 말고 사람에게 물으라고 알려 준다.
- 재미로 하는 것 하나: startup 아이디어 심사기. 질문 10개가 문제, 수요, 수익화, 유통, 차별화를 약 0.5초에 평가하고, 코드가 이를 kill·fix·ship으로 결합한다. 결과는 rubric만큼만 좋다.

### Feature engineering

자유 텍스트를 고전적 모델용 수치 feature로 바꾼다. TypeSafe의 feature-discovery cookbook은 질문 18개로 시작해 5 round 후 38개로 끝난다. 그 답이 CatBoost regressor용 수치 column 67개가 된다.

### 회의적인 메모

- 유용한 지표는 token당 비용이 아니라 해결된 작업당 비용이다. 값싼 경로가 retry나 사람 review를 늘리면 절감이 줄어든다.
- 이런 use case 목록의 대부분은 실제 traffic이 있는 integration 두세 개로 수렴할 것이다.
- 결정적 코드가 이미 올바르게 결정하는 곳에서는 코드가 남는다.

Demo는 많은 문제가 typed decision으로 매핑된다는 것을 증명한다. 어느 것이 돈을 벌고, 실제 traffic을 견디고, 모델이 바뀐 뒤에도 정확한지는 보여 주지 않는다. 그러려면 production 측정이 필요하다. 이 section의 모든 비용과 latency는 Metaview를 포함해 빌더가 자기 작업에 대해 보고한 것이다.

## Jev와 coding agent

TypeSafe는 agent skill을 공개했다. LLM API로 학습된 agent는 호출당 질문 하나를 묻고 request field를 지어내므로, agent에게 Jev 통합을 맡기기 전에 skill을 설치한다.

Claude Code:

```bash
claude plugin marketplace add typesafe-ai/skills
claude plugin install typesafe@typesafe-ai
```

Cursor, Codex 등 나머지:

```bash
npx skills add typesafe-ai/skills --skill typesafe-ai
```

Skill은 agent를 live 문서로 안내하고(Mintlify는 URL 끝에 `.md`를 붙이면 어느 page든 Markdown으로 제공한다), primitive를 나열하고, fan-out과 confidence gating을 설명한다.

TypeSafe가 첫 단계로 제안하고 저자도 쓰겠다는 prompt는 다음과 같다.

```text
Using the TypeSafe skill, explore the project and find opportunities for using
intelligent judgement to stand in for complex parsing or other fragile code.
```

무엇이든 쓰기 전에 agent의 제안을 review하고, 모든 질문과 threshold를 한 파일에 두게 한다. Agent는 질문을 잘 쓰지 못하므로 함께 편집하게 된다.

## 저자의 workflow 도입 계획

저자는 console 접근 권한이 있지만 아직 production에 넣지 않았다. 매일 이미 내리는 결정부터 시작해 현재 workflow 옆에서 Jev를 shadow mode로 돌리고, 무엇이든 제어하게 하기 전에 답을 비교할 계획이다.

### Coding agent 시작 전 작업 routing

저자는 작은 수정, 긴 조사, browser 작업, 여러 repository에 걸친 작업에 coding agent를 쓰는데, 모두 같은 모델이나 환경이 필요하지는 않다. Jev에 작업, repository 이름, 사용 가능한 agent 설명을 준다. Choice가 route(`deterministic_script`, `fast_agent`, `reasoning_agent`, `browser_agent`, `human`)를 고르고, Score가 요청의 모호함을, Noul이 컴퓨터의 로그인된 application이 필요한지를 측정한다. Jev가 agent를 시작하지는 않는다. 코드가 답을 읽고 confidence threshold를 적용해 이미 쓰는 workflow로 작업을 보낸다.

### Shell command 앞의 안전 검사

Coding agent가 command를 실행하기 전에 command, 현재 directory, 약간의 repository state를 Jev에 보낸다. Choice가 `read_only`, `reversible`, `irreversible`로 분류하고, Noul들이 파일 삭제, Git history 변경, production 배포, repository 밖 접근 여부를 확인한다. 처음에는 답을 log에만 남긴다. 실제 예제가 충분히 쌓이면 confidence 높은 read-only command는 실행하고, 불확실하거나 destructive한 것은 여전히 저자에게 묻는다.

### Blog 유지보수 작업 사전 필터링

저자의 blog에는 2,000개가 넘는 글이 있고, 다수에 software 버전, 가격, service 한도, 오래되는 link가 있다. "이 버전 번호가 오래되었는가?"라고 묻고 싶어지지만 `18.17.1`과 `24.15.0`의 비교는 코드의 일이다. 저자는 한 단계 앞, 각 문단에 Jev를 쓴다.

- 이 문단에 버전 주장이 있는가?
- 가격이나 사용 한도를 말하는가?
- 바뀌었을 수 있는 제품 interface를 설명하는가?
- 이 주장을 확인하려면 현재 외부 문서가 필요한가?

코드가 threshold를 넘은 문단을 모으고, coding agent나 script가 그 문단만 현재 출처와 대조한다. Jev는 작업을 거르고 글을 고쳐 쓰지는 않는다.

### Sponsor 문의와 newsletter 답장 분류

저자의 [sponsor form](https://flaviocopes.com/sponsor/)은 이미 Cloudflare Pages Function으로 구조화된 제출을 보낸다. 실제 sponsorship 문의인지 Noul, 제품 category는 Choice, 요청의 구체성은 Score로 추가할 수 있다. 처음에는 이미 받는 email에 답을 덧붙이기만 하고 결정은 저자가 계속한다. Label이 맞으면 코드가 적절한 답장이나 rate card를 준비하되 자동으로 보내지는 않는다.

Newsletter 답장에는 더 작은 버전을 쓴다. 감사, 깨진 link, 질문, sponsorship lead, `other` 중 Choice로 분류해 답이 필요한 것부터 연다.

### Events Logger에 의미 기반 우선순위 추가

[Events Logger](https://flaviocopes.com/software/events-logger/)는 저자의 application event를 한 dashboard로 모은다. 각 event에는 project, category, title과 선택적 description, tag가 있다. 심각도 Score와, 사용자에게 보이는 실패인지·돈을 잃었는지·조치가 필요한지 Noul을 추가할 수 있다. Feed는 시간순을 유지하고, 의미 기반 우선순위로 정렬한 두 번째 view를 둔다. 틀린 답이 dashboard 순서만 바꾸고 데이터나 infrastructure는 건드리지 않으므로 좋은 첫 production 테스트다.

### Bootcamp project에서 시도하기

[Bootcamp](https://flaviocopes.com/courses/bootcamp/) project는 decision model이 어디에 속하는지 가르치기 좋다. Jev는 핵심 project가 동작한 뒤의 선택적 확장이지 첫날부터의 의존성이 아니다. 각 project에는 일반 코드가 사실을 처리하고 Jev가 모호한 판단을 처리할 수 있는 곳이 적어도 하나 있다.

| Bootcamp project | Jev에 물을 것 | 코드에 남는 것 |
| --- | --- | --- |
| Personal Dashboard | 새 link에 가장 맞는 기존 category는? | URL 검증, 저장, 편집, 정렬 |
| Events Dashboard | 이 event는 예상된 noise, 사용자에게 보이는 실패, 긴급 중 무엇인가? | API 인증, event 수집, 검색, chart |
| Shared Expense Tracker | 이 설명에 맞는 지출 category는? | 금액, 잔액, 분할, 누가 누구에게 빚졌는지 |
| Live Chat Room | 이 메시지는 spam, 욕설, moderation 필요 대상인가? | 인증, room, 메시지 전달, mention |
| Recipe Finder | 생성된 recipe가 요청한 식단과 재료를 지키는가? | recipe 생성, caching, bookmark, image loading |
| Port Pilot | 이 process는 중지해도 안전한가, 불확실한가, system service일 가능성이 높은가? | port·process 읽기, 정확한 값 parsing, signal 전송 |
| Recipe Finder Pro | recipe 요청의 복잡도에 따라 어느 모델이 처리할까? | 결제, 구독, entitlement, 접근 제어 |
| Your Own Product | 이 제품 안의 어떤 모호한 결정이 typed probability로 이득을 볼까? | 제품의 주 workflow와 모든 결정적 규칙 |

- Shared Expense Tracker가 경계를 보여 준다. Jev는 "pizza with Luca and Sara"를 읽고 `food`를 제안할 수 있지만, 산술은 정확해야 하므로 누가 얼마를 빚졌는지는 계산하지 않는다.
- Port Pilot은 더 엄격하다. Jev는 process 옆에 위험 label을 붙일 수 있지만 아무것도 kill하지 않는다. OS query, PID 확인, 확인 절차는 코드에 남는다.
- Recipe Finder에서는 언어 모델이 여전히 recipe를 만든다. Jev는 결과가 식단에 맞는지, 제공된 재료를 쓰는지, 재시도가 필요한지 확인해 생성 모델과 decision model이 함께 동작하는 방식을 학생에게 보여 준다.

저자는 모든 project에 같은 작은 연습을 적용하려 한다.

1. 결정적 버전을 먼저 완성한다.
2. 의미 이해가 필요한 결정 하나를 찾는다.
3. Jev를 호출하기 전에 가능한 답을 쓴다.
4. 기대 답이 있는 현실적 입력을 최소 20개 모은다.
5. Application 동작을 바꾸지 않고 Jev를 실행한다.
6. 실수를 review하고 질문을 조정한다.
7. 위험이 낮은 결과만 자동화한다.

각 Bootcamp 주차는 주제(database, API, 인증, 실시간 데이터, AI 생성, CLI 도구, 제품 개발)를 유지한다. Jev는 project에 판단이 필요할 때 추가하는 도구 하나다.

### 도입 절차

저자는 모든 workflow에 같은 절차를 쓰려 한다.

1. 기존 동작을 유지한다.
2. Jev를 옆에서 돌리고 전체 답을 log에 남긴다.
3. 결정이 맞았는지 틀렸는지 label을 붙인다.
4. 그 데이터로 질문과 threshold를 조정한다.
5. 위험이 낮은 경로부터 자동화한다.
6. 불확실한 경우에는 사람이나 더 강한 모델을 유지한다.

저자는 글쓰기, 요약, 정밀 산술, 이미지 입력에는 Jev를 쓰지 않는다. 결정적 코드가 이미 올바르게 결정하면 그대로 둔다. 비용이 0인 `if`가 틀릴 수 있는 model call보다 낫다.

## 비용과 속도

백만 input token당 $0.042이고 출력은 무료다. TypeSafe homepage는 같은 숫자를 10억 token당 $42로 표현한다.

TypeSafe 예제에서 support ticket 하나와 질문은 약 300 token이다. 호출당 약 $0.0000126, 같은 크기 ticket 100,000건에 $1.26이다. 자체 workload로 LLM과 비교하려면 저자 사이트의 [token cost calculator](https://flaviocopes.com/tools/token-cost/)와 [inference cost tool](https://flaviocopes.com/tools/inference-cost/)에 같은 백만 token당 가격을 넣으면 된다. Vercel AI Gateway도 같은 요율을 다른 Gateway 모델처럼 청구한다.

속도는 TypeSafe가 end-to-end 70~500ms, 대부분 약 100ms라고 제시하며 service가 있는 미국 서부에서 측정했다. 이탈리아에 있는 저자는 network latency가 더해질 것으로 보므로, UI에 약속하기 전에 측정해야 한다. 주장된 40~200배 속도 향상이 성립하는지는 어느 LLM, 어느 작업이냐에 달려 있고, 회사 스스로 headline 배수를 상단이라고 부른다.

작성 시점 rate limit은 초당 250,000 token, 분당 1,200 request이며 early access 동안 동적으로 조정된다.

### Jev가 AI 비용을 50~60% 줄일 수 있을까?

가능하지만 workload에 달려 있다. Jev는 대체할 수 있는 결정에 쓰인 비용만 줄인다. 대략적인 계산은 다음과 같다.

```text
total savings = classification share × savings on those calls
```

- 한 회사가 AI에 월 $10,000를 쓰고 그중 $6,000가 분류·routing·scoring·검증에 쓰이며 새 경로가 기존 비용의 5%라면, 절감액은 $5,700, 즉 전체의 57%다.
- 분류가 workload의 10%뿐이면 그 호출을 무료로 만들어도 최대 10%만 절감된다.

큰 절감은 규모에서 나온다. 수억 개 record마다 작은 판단 하나를 위해 범용 모델을 돌리는 회사라면 그 부분을 Jev로 보내고 frontier 모델은 추론과 생성 출력에 남길 수 있다.

전처리, retry, 실패한 request, 사람 review, Jev 앞뒤의 생성 단계를 포함한 전체 pipeline을 측정한다. 앞의 연구 논문 예제는 Jev 분류가 $0.08, 요약이 $3.99였다. Jev는 텍스트만 받으므로 이미지·오디오·비디오를 분류하려면 텍스트 metadata나 asset을 텍스트로 바꾸는 다른 모델이 먼저 필요하고, 그 단계도 비용 계산에 들어간다.

## 시작하는 곳

계정이 있으면 typesafe.ai에 로그인하고, TypeSafe 가입이 중단된 동안에는 Vercel 계정으로 Gateway 경로를 쓴다. [How to get access to Jev and an API key](https://flaviocopes.com/jev-api-key/)가 두 경로를 모두 안내한다.

처음 한 시간은 예제가 아니라 자기 데이터로 Playground에서 보낸다. 실제 support message, 실제 log 줄, 실제 form 제출이다.

그다음 코드가 하드코딩하거나 계속 깨지는 정규식으로 처리하는 지루한 결정 하나(route, approve, skip)를 고른다. 이를 Noul 하나나 Choice 하나로 바꾸고, 현재 동작 옆에서 일주일간 confidence를 log에 남긴 뒤에야 실행하게 한다.

## 관련 문서

- [How much does Jev cost?](https://flaviocopes.com/jev-pricing/)
- [How to get access to Jev and an API key](https://flaviocopes.com/jev-api-key/)
