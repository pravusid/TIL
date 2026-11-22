---
title: 루프 엔지니어링의 미학
original_title: The Art of Loop Engineering
source: https://www.langchain.com/blog/the-art-of-loop-engineering
related_sources:
  - https://news.hada.io/topic?id=31106
published: 2026-06-16
created: 2026-08-30
tags:
  - ai
  - agentic-coding
  - loop-engineering
  - harness-engineering
  - langchain
---

# 루프 엔지니어링의 미학

> [!abstract] TL;DR
>
> - **출처 URL:** [LangChain 원문](https://www.langchain.com/blog/the-art-of-loop-engineering), [GeekNews 요약·댓글](https://news.hada.io/topic?id=31106)
> - **원문 날짜·기준 버전:** **2026-06-16** 공개 글이다. 당시 LangChain의 `create_agent`, `RubricMiddleware`, LangSmith Deployment·Engine, Fleet를 기준으로 설명한다.
> - **주제:** agent를 실제 작업에 안정적으로 투입하기 위해 agent loop 바깥에 verification, event-driven, hill-climbing loop를 쌓는 방법.
> - **핵심 결론:** agent의 잠재력은 model 하나보다 model을 둘러싼 loop stack에서 나온다. 작업 수행, 품질 검증, 실제 system trigger, harness 자체 개선을 계층화하면 실행 경험이 조직의 learning loop로 누적된다.
> - **적용 조건:** 반복 실행할 가치가 있고 trace·rubric·trigger를 수집할 수 있는 agent workflow에 적용한다. 자동 grader가 포착하지 못하는 framing·risk·taste가 있거나 민감한 행동을 수행할 때는 사람의 승인 지점을 유지해야 한다.

> [!note] 확인 범위
> LangChain 원문과 GeekNews 본문·댓글을 확인했다. 제품명과 primitive는 원문 공개 시점의 예시이며, 현재 API의 동일성을 별도로 검증하지 않았다.

## 좋은 model만으로는 안정적인 agent가 되지 않는다

Agent의 기본 algorithm은 단순하다. LLM에 context와 tool을 주고 작업이 끝날 때까지 호출하게 한다. 그러나 첫 시도의 품질, 실제 system과의 연결, 실행 경험의 재사용은 이 기본 loop만으로 해결되지 않는다.

원문은 agent 주위에 네 계층의 loop를 쌓는다.

| 계층 | 역할 | 대표 primitive |
| --- | --- | --- |
| Agent loop | 작업 완료까지 model이 tool을 호출한다 | `create_agent` |
| Verification loop | 결과를 rubric으로 평가하고 실패 feedback을 돌려보낸다 | `RubricMiddleware`, `after_agent` |
| Event-driven loop | schedule·webhook·channel event가 실행을 시작한다 | LangSmith Deployment, Fleet |
| Hill-climbing loop | production trace를 분석해 prompt·tool·grader를 개선한다 | LangSmith Engine |

각 계층은 안쪽 loop를 감싼다. 바깥 loop가 안쪽 loop의 입력, 재시도, 실행 조건, 구성을 바꾼다.

## Loop 1: Agent loop는 행동을 자동화한다

Agent는 model이 작업 완료까지 tool을 반복 호출하는 구조다. 내부 문서 작성 agent라면 다음 행동을 수행할 수 있다.

1. 문서 개선 요청을 받는다.
2. 변경을 계획하고 초안을 작성한다.
3. repository를 clone하고 file을 읽고 수정한다.
4. pull request를 연다.

이 loop는 일을 수행하지만 첫 결과의 정확성과 일관성을 보장하지는 않는다. Tool 접근은 행동 능력을 주지만 quality gate를 자동으로 만들지는 않는다.

## Loop 2: Verification loop는 결과를 feedback으로 바꾼다

Verification loop는 agent output을 rubric에 대조하는 grader를 둔다. 실패하면 판정과 feedback을 agent에게 돌려보내 다시 작업하게 한다.

Grader는 두 형태를 가질 수 있다.

- **Deterministic grader:** test, schema, link checker, lint, CI처럼 결과를 명시적으로 판정한다.
- **Agentic grader:** `LLM as a judge`처럼 rubric에 따라 의미 품질을 평가한다.

문서 agent 사례에서는 모든 link가 작동하는지, CI가 통과하는지, diff가 요청 범위 안에 있는지를 확인한다. Verification은 latency와 token 비용을 늘리지만 일관성이 중요한 production workflow에서는 재작업과 수동 review를 줄일 수 있다.

좋은 verification은 “다시 해라”가 아니라 실패 원인과 다음 시도의 방향을 전달한다. Rubric은 agent가 최적화할 실제 signal이어야 한다.

## Loop 3: Event-driven loop는 agent를 system 구성 요소로 만든다

Event-driven loop에서는 사람이 매번 prompt를 입력하지 않는다. 다음과 같은 event가 agent 실행을 시작한다.

- 새 문서나 issue가 도착한다.
- cron schedule이 발동한다.
- webhook이 들어온다.
- 특정 Slack channel에 요청이 올라온다.

원문의 문서 agent는 Fleet의 channel과 schedule을 사용한다. `#docs-plz`에 메시지가 올라오면 agent가 실행된다. Agent는 필요할 때 호출하는 도구에서 ecosystem 안에서 지속해서 반응하는 구성 요소로 바뀐다.

이 계층에서는 integration이 핵심이다. Trigger가 너무 잦거나 모호하면 불필요한 실행과 중복 작업이 늘어난다. Event가 실제 작업 단위로 변환되는 규칙과 idempotency가 필요하다.

## Loop 4: Hill-climbing loop는 harness 개선을 자동화한다

각 agent 실행은 model 행동, tool call, grader feedback이 담긴 trace를 남긴다. Hill-climbing loop는 여러 trace를 분석해 반복되는 failure mode를 찾고 harness 구성을 개선한다.

개선 대상에는 다음이 포함된다.

- system prompt와 task prompt
- tool 설명과 interface
- rubric과 grader
- memory와 retrieved skill
- open-weight model의 fine-tuning signal

문서 agent 사례에서는 여러 trace에서 같은 문제가 나타나면 문제 prompt나 tool 변경을 요청하는 issue를 만든다. 이 계층의 반환 화살표는 단순히 작업을 재시도하는 데 그치지 않고 **agent loop 자체의 구성을 갱신**한다.

다만 production trace의 빈도가 곧 중요도를 뜻하지는 않는다. 잘못된 rubric을 자동 최적화하면 proxy metric에 과적합할 수 있으므로 harness 변경에도 review와 배포 통제가 필요하다.

## 사람의 감독은 loop마다 다른 위치에 들어간다

자동화는 사람을 모든 loop에서 제거한다는 뜻이 아니다. 원문은 각 계층에 사람이 개입할 수 있는 지점을 제시한다.

- **Agent loop:** 민감한 tool call 직전에 승인한다.
- **Verification loop:** 고위험 workflow에서 사람이 grader가 된다.
- **Application·event loop:** 실제 사용자나 외부 system에 결과를 보내기 전에 승인한다.
- **Hill-climbing loop:** 개선된 harness를 배포하기 전에 review한다.

자동 checker는 link와 CI를 확인할 수 있지만 문서가 독자에게 잘못 framing됐는지는 놓칠 수 있다. 금융 거래나 database 변경처럼 되돌리기 어렵고 영향이 큰 행동은 실시간 사람 review가 필요하다. 사람은 모든 output을 수동 처리하기보다 machine이 판정하기 어려운 taste, context, risk에 집중해야 한다.

## 조직의 학습 loop로 연결해야 가치가 복리로 쌓인다

Agent loop와 verification loop는 한 작업의 성공률을 높인다. Event-driven loop와 hill-climbing loop는 agent를 실제 ecosystem에 넣고 실행 경험으로 harness를 개선한다.

원문의 전략적 주장은 다음과 같다.

1. Agent 실행을 일회성 chat으로 끝내지 않는다.
2. Trace와 grader feedback을 남긴다.
3. 반복되는 signal로 prompt·tool·rubric을 개선한다.
4. 사람의 판단과 token 투자가 함께 축적되는 learning loop를 만든다.

경쟁 우위는 같은 model API를 호출하는 데서보다 조직 고유의 작업, 기준, feedback이 loop에 축적되는 데서 생긴다는 관점이다.

## 적용할 때 확인할 질문

- 작업 완료를 판정할 observable signal이 있는가.
- Deterministic check와 agentic judgment를 구분했는가.
- Trigger가 실제 업무 event와 일치하고 중복 실행을 통제하는가.
- Trace에 민감 정보가 남지 않도록 관리하는가.
- Grader failure가 다음 시도에 유용한 feedback을 주는가.
- Harness 변경이 proxy metric을 악용하지 않는지 사람이 review하는가.
- Latency와 token 비용 증가가 품질 향상보다 작은가.

GeekNews 댓글은 원문의 제품 소개 성격을 지적했다. 이 글의 loop stack은 일반적인 설계 패턴으로 읽을 수 있지만, primitive 선택은 LangChain·LangSmith 제품을 중심으로 제시됐다는 점을 분리해서 봐야 한다.
