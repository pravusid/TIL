---
title: Subagent를 main agent loop로 통합해야 할 때
tags:
  - ai
  - agentic-coding
  - sub-agent
  - multi-agent
  - skills
aliases:
  - "Building agents: When to fold subagents into your main agent loop"
---

# Subagent를 main agent loop로 통합해야 할 때

> [!tldr] TLDR
> - 출처: [Building agents: When to fold subagents into your main agent loop](https://claude.com/ko/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) (Diane Sarkis · Anthropic)
> - 원문 날짜·기준 버전: 2026-10-22 게시. Opus 4.5 이후 모델, Opus 5.5·Fable 5.1(thinking을 끌 수 없음) 기준으로 서술한다.
> - 주제: Claude Platform으로 만든 기업용 agent에서 router·planner·domain subagent를 하나의 main agent loop로 흡수하는 시점과 방법
> - 핵심 결론: Anthropic Applied AI 팀이 비교한 여러 기업 배포에서 skill을 갖춘 단일 agent가 "하나의 거대한 prompt" 설계와 subagent 설계보다 품질이 자주 높았고, 작업당 비용과 latency도 대체로 낮았다. skill과 tool search로 context를 progressive disclosure하면 subagent로 나누던 주된 이유(context bloat)가 사라진다. 작은 end-to-end eval을 먼저 만들고, subagent를 하나씩 흡수한 뒤 흡수한 버전의 점수가 더 나쁠 때만 subagent로 유지한다.
> - 적용 조건: 단일 loop에서 측정 가능한 context 성능 저하가 있거나, 버릴 수 있는 새 context window로 병렬 처리할 작업이 있거나, 단일 agent가 tool 선택에 실패하거나 system prompt 지시가 충돌하면 subagent를 유지한다. 단일 loop는 system prompt·skill·tool description·context 관리에 규율이 필요하다.

Claude Platform에서 여러 subagent를 가진 agent를 만들었다면 [migration kit](https://github.com/anthropics/single-agent-loop-kit)으로 어떤 subagent를 main agent loop로 흡수할지 판단할 수 있다. 이 kit은 패턴 식별, 대안 평가, 최적 방식 검증을 안내형 workflow로 실행하며, 실제 agent에 적용하기 전에 mock 시스템에서 시험할 demo를 포함한다.

## Subagent가 여전히 유효한 경우와 과잉 설계

Subagent는 자체 context window·tool·지시를 가지고 [coordinator가 조율](https://claude.com/resources/articles/multi-agent-coordination-patterns)하는 agent로, agent 설계의 핵심 구성 요소다. 검증, 병렬 작업, 모듈 단위 권한 부여에 효과적이며 Anthropic도 [multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) 등에서 사용한다.

그러나 Applied AI 팀은 최근 router, planner, domain subagent를 main agent loop로 흡수해 이득을 본 기업 배포 패턴을 발견했다. [여러 기업 배포 비교](https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents)에서 [skill을 갖춘 단일 agent](https://claude.com/resources/articles/building-agents-with-skills-equipping-agents-for-specialized-work)는 모든 것을 하나의 prompt에 담은 설계와 subagent 설계보다 품질이 자주 높았고, 작업당 비용과 latency도 대체로 낮았다.

- 한 회사는 고객 대응 agent 안의 십여 개 전문 subagent 때문에 일관된 브랜드 경험을 유지하기 어려웠고, 추가된 latency가 사용자 경험을 해쳤다.
- 제안되는 agent 설계는 흔히 intent classifier → 고정된 다단계 reasoning pipeline → 사용자 segment bucket → 별도 추천 branch → 최상위 multi-agent orchestrator 순으로 쌓인다.
- 이런 경우 피드백은 대개 "구조 대부분이 모델에게 더 이상 필요 없는 일을 대신하고 있었다"는 것이다. 명확한 system prompt 하나, 얇은 data tool 4~5개, 확고한 output guardrail로 대부분의 use case를 다룰 수 있었다.

![흔한 5계층 설계(multi-agent orchestrator, intent classifier, 고정 5단계 reasoning pipeline, 사용자 segment bucket, 추천 branch)와 권장 설계인 1개 loop(명확한 system prompt 하나, 모델, tool call과 결과를 주고받는 얇은 data tool 4~5개, 확고한 output guardrail) 비교](imgs/building-agents-fold-subagents-design-comparison.webp)

Subagent는 연구 최전선을 포함해 여전히 쓸모가 있다. 다음 경우에 사용한다.

- 단일 agent loop가 context bloat로 측정 가능한 성능 저하를 겪을 때
- 여러 작업을 병렬로 처리해야 하고, 작업이 끝나면 버릴 수 있는 새 context window가 필요할 때
- 단일 agent가 적절한 tool을 고르지 못하거나 system prompt에 지시가 충돌할 때

하지만 기업들이 팀이나 문제 유형마다 subagent를 하나씩 배정해 agent 아키텍처가 조직도의 복사본이 되는 경우가 너무 많다(Conway's law).

## 대규모 조직의 agent 구축 실패 유형

기업은 여러 제품과 기능을 하나의 고객 interface로 묶는 agent를 원한다. 기능마다 담당 팀이 달라서 각 팀이 자기 agent를 만들고, 중앙 platform 팀이 그 위에 orchestrator를 얹는 방식으로 시작한다. 형태는 orchestrator-subagent일 수도 있고, 특정 agent를 MCP tool로 노출한 단일 agent일 수도 있다.

가장 단순해 보이지만 곧바로 다음 복잡성이 생긴다.

- **Context 관리:** agent 사이에 어떤 context를 주고받을지 정해야 하고, 오가는 과정에서 세부 정보를 잃기 쉽다.
- **Subagent 난립:** 팀마다 subagent를 내놓아 표준도 담당자도 없는 수백 개의 중복 subagent가 생긴다.
- **Frankenprompt:** 팀마다 system prompt에 한 문장씩 추가해 규칙이 충돌하고 일관된 어조가 사라진다.
- **검증되지 않은 국소 eval:** 각자 자기 하위 작업에 과최적화된 eval을 추가한다. 전체 set을 소유·유지하는 사람이 없고, 경영진은 희석된 국소 점수로 의사결정을 한다.
- **Latency:** multi-agent 아키텍처의 복잡성이 latency를 늘린다. multi-agent harness와 단일 agent loop를 비교한 한 고객은 단일 agent loop에서 실행 시간이 약 2배 빨랐다.

## Progressive disclosure를 쓰는 agent loop

여러 팀이 만든 전문 agent를 조율하는 데 orchestrator-subagent 설계도 합리적이지만, **skill로 context를 progressive disclosure**하고 **tool search로 tool을 progressive disclosure**하는 편이 더 효과적인 경우가 많다. Agent는 skill과 tool의 짧은 설명만 보고, 필요할 때만 전체를 불러온다.

이 방식이 타당한 이유는 세 가지다.

- **공유 context가 더 나은 답을 만든다:** 오래 실행되는 agent는 여러 작업의 context가 main context window에 함께 있어야 한다. 앞 단계 결과를 모두 본 agent는 이를 연결할 수 있어서, subagent가 돌려준 요약 묶음보다 풍부한 결과와 통찰을 낸다. [context window와 손실 있는 handoff도 줄어든다](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them).
- **Progressive disclosure가 context bloat를 막는다:** 모든 context를 하나의 긴 system prompt에 즉시 싣지 않고도 다양한 작업을 처리하는 단일 agent를 만들 수 있다. 이는 팀들이 작업을 subagent로 나누던 주된 이유를 없앤다. Anthropic은 고급 모델용 [Claude Code system prompt를 80% 넘게 줄였고](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/), 그 안에는 skill과 tool의 progressive disclosure 관련 삭감이 포함된다. (관련 정리: [[AI/agentic-coding/the-new-rules-of-context-engineering-for-claude-5-generation-models|the-new-rules-of-context-engineering-for-claude-5-generation-models]])
- **모델 역량이 높아졌다:** Opus 4.5부터 모델은 대부분의 팀이 예상한 것보다 훨씬 많은 일을 단일 loop에서 관리할 수 있게 됐다. Opus 5.5와 Fable 5.1은 thinking을 끌 수 없고, 최근 모델은 진행 상황을 서술하고 작업을 스스로 점검하는 경향이 강해져 일부 harness 요소가 불필요해졌다. 새 모델이 나올 때마다 harness의 의사결정을 모델로 더 옮길 수 있다. 단순한 loop는 다음 모델로 옮기기도 쉽다. Anthropic이 지원한 migration에서는 경직된 multi-agent 구조가 새 모델이 더 많은 일을 맡지 못하게 막는 경우가 많았다.

단일 agent loop 설계에는 규율이 필요하다. 신중하게 관리하는 system prompt, 적절한 시점에 trigger되는 skill·tool description, context window·memory·note-taking의 의도적 처리가 필요하다.

End-to-end 품질과 system prompt는 하나의 중앙 팀이 소유하고, 새 tool과 eval은 출시 전에 이 팀이 검증해야 한다. 중앙 팀을 작게 유지하면 반복 속도가 빨라지고 대규모 조직의 조율 비용이 낮아진다.

### Multi-agent를 택한다면 context 기준으로 나눈다

Multi-agent를 택한다면 작동할 수 있는 가장 단순한 패턴(generator-verifier, orchestrator-subagent 등)부터 시작한다. 경계는 **context 기준으로 나눈다. 각 subagent에는 시스템의 나머지 부분이 거의 필요 없는 작업을 맡기고 압축된 결과를 돌려받는다.** 독립적인 research 경로, 깔끔한 interface를 가진 별도 component, black-box 검증이 좋은 후보다. 문제 유형별로 나누면 agent들이 "전화 게임"을 하게 되어 handoff마다 정보 정확도가 떨어진다.

![문제 유형별 분할(Agent 1 기능 작성 → handoff → Agent 2 테스트 작성 → handoff → Agent 3 코드 리뷰, handoff마다 context를 잃어 테스트 작성 agent는 구현 결정의 이유를 모름)과 context별 분할(하나의 agent가 이미 context를 가지고 있으므로 기능과 테스트를 함께 작성 → 테스트만 실행하는 verifier, verifier는 구현 context가 필요 없음) 비교](imgs/building-agents-fold-subagents-split-by-context.webp)

## Subagent를 main agent loop로 흡수하는 방법

이미 orchestrator와 전문 agent를 운영 중인 팀이 지향할 단일 loop 설계는 다음과 같다.

- 하나의 모델과 하나의 context window가 열린 tool loop를 실행하고, 제한(turn·비용 budget, write gate)은 harness에서 설정한다.
- 매 turn 모델이 tool call 묶음을 내보내면 harness가 병렬 실행하고 원시 결과를 같은 모델에 돌려준다. 모델은 다음 단계(다른 묶음, 사용자 질문, 답변)를 정한다.
- 모델이 답하거나 [budget](https://platform.claude.com/docs/en/build-with-claude/task-budgets)에 도달하면 loop가 멈춘다. 답변 후 goal이나 verifier check를 선택적으로 실행할 수 있다.
- 모델은 첫 turn에 계획을 context에 쓰고 결과가 들어올 때마다 고친다. 이것이 orchestrator·전문 agent 구성과의 주된 차이다. 계획을 쓴 모델이 실행도 하므로 turn 중간에 계획을 바꿀 수 있다.
- Context는 여전히 불러오지만 agent 스스로 관리한다.
  - 규칙 catalog로 계획을 다시 쓰는 code 단계는 더 이상 필요 없다. 모델이 각 단계를 정한다.
    - 순서와 domain 절차는 **skill**로 옮긴다.
    - 엄격한 제한(validation, approval gate)과 대화 중간에 필요한 것(예: memory 조회)은 **tool**로 옮긴다.
    - 저렴하고 거의 항상 필요한 것(예: entity resolution 단계)을 불러오거나, loop가 호출하는 tool 안의 기계적 부분(payload 구성, stream parsing, clarification 재개)을 처리하는 데는 여전히 code를 쓸 수 있다.

이 설계는 많은 팀이 지향하는 최종 상태, 즉 사용자의 상위 목표를 이해하고 대신 행동하는 agent에도 도움이 된다. Agent가 학습한 모든 것이 하나의 context에 남기 때문이다.

아래는 multi-agent 시스템에서 단일 agent loop로 단계적으로 옮기는 방법과, 그 과정에서 여러 팀이 계속 기여하는 방법이다.

### Task-completion eval

첫 단계는 subagent를 main agent loop로 흡수할지 판단할 eval set을 만드는 것이다. 효과가 있었던 구조는 중앙 팀이 소유하는 공유 end-to-end set 하나와, 각 skill 담당 팀이 skill과 함께 내놓는 작은 eval set이다. Golden example 10개로도 시작할 수 있다.

- 최종 메시지를 rubric으로 채점하는 것이 답변 품질 추적의 좋은 출발점이다.
- Orchestrator가 남아 있는 동안에는 routing 정확도(올바른 subagent를 골랐는가)도 추적한다. Subagent를 흡수한 뒤에는 agent가 올바른 skill을 불러오거나 올바른 tool을 호출했는지 확인한다.
- 아키텍처를 비교할 때 가장 중요한 것은 task-completion이므로 점차 task-completion eval로 옮겨 가는 것이 좋다.

내부 시스템을 replay하기 어렵고 사용자 참여를 simulation하기 어려운 환경에서는 복잡할 수 있다. Anthropic 내부에서 효과가 있었던 방법은 중요한 event에 timestamp를 기록해 두고, 나중에 replay해 targeted eval로 실행하는 것이다.

### Subagent를 점진적으로 줄이기

단일 agent loop로 옮겨 가는 것은 subagent를 tool과 skill로 흡수하는 과정이다. Domain subagent를 병합하거나, tool로 호출하거나, skill과 tool로 대체하는 세 가지 방법이 있다.

![Subagent 흡수 방법 세 가지: Subagent 병합(context를 공유하는 subagent A~D를 합쳐 수를 줄임), tool로 호출(main agent가 각 subagent를 tool로 호출해 결과를 받고 대화는 계속 유지), skill과 tool로 흡수(subagent의 prompt는 skill, API 호출은 tool이 됨)](imgs/building-agents-fold-subagents-folding-patterns.webp)

### Domain agent 병합

첫 병합 전에 작은 end-to-end eval을 만든다. 그다음 **공유 context를 기준으로, 사용량이 가장 많은 subagent부터 흡수한다.**

서로의 출력을 이어받거나, 같은 data를 다루거나, 자주 함께 호출되는 [전문 agent를 병합](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)한다. 예를 들어 production traffic의 상당 부분이 한 전문 agent 다음에 다른 전문 agent로 이어진다면, 강하게 결합된 쌍이므로 하나의 domain agent로 병합할 후보다.

### Subagent를 tool로 호출

위의 세 조건 중 하나에 해당해 subagent를 유지한다면, main agent가 subagent를 tool로 호출해 사용자와의 대화를 계속 붙잡고 있게 하는 것이 효과적이다.

Subagent가 대화를 넘겨받는 완전한 handoff는 subagent가 사용자와 직접 대화해야 할 때만 권장한다. 그 밖의 경우는 main loop 안의 skill과 tool로 처리할 수 있다.

이 방식의 이점은 다음과 같다.

- Subagent에 공유 response schema를 정의할 수 있다.
- Main agent가 실제 data로 결론을 검증할 수 있다.
- 최종 종합 단계의 입력을 줄일 수 있다.
- Subagent를 **다시 작성**할 필요가 없어 좋은 첫 단계다.
- Subagent를 흡수하기 전에 task-completion eval의 **baseline**을 얻는다.

그러나 다음 실패 유형은 남는다.

- 전문 agent마다 자체 prompt, context, 담당 팀, eval이 있다.
- 호출할 때마다 손실 있는 요약이 돌아온다.
- 호출마다 중첩된 model loop가 돌아 latency가 늘어난다.

### Skill과 tool로 main agent에 흡수

Subagent를 하나씩 흡수한다. 각 subagent의 prompt는 skill로, API 호출은 MCP tool로 바꾼다. Subagent가 있을 때와 없을 때의 eval 성능을 비교하고 무엇을 남길지 정한다.

비교할 때는 최종 점수만 보지 말고 어떤 task의 결과가 뒤집혔는지 살핀다. Sample support agent로 시험했을 때, subagent 하나를 다른 subagent에 흡수하자 latency는 줄었지만 통과하던 프로세스 하나가 깨졌다. Main agent가 주문 조회 tool을 가지고 스스로 답하면서 배송 전문 agent에게 배송일을 묻지 않았다.

변경 전마다 production에서 함께 실행되는 모든 agent chain과 agent가 절대 어기면 안 되는 모든 규칙에 대해 eval task가 있는지 확인한다. 위 사례의 결함은 두 번 중 한 번만 나타났으므로 각 task를 여러 번 실행한다.

## 여러 팀이 하나의 agent에 기여하는 방법

Domain reasoning은 knowledge base, skill, MCP tool에서 가져올 수 있다. 각 팀은 agent 대신 skill과 tool을 소유하도록 바꾸고, 작은 중앙 팀 하나가 system prompt와 end-to-end 품질을 소유한다. 중앙 팀은 새 skill·tool·eval을 출시 전에 검증한다.

### MCP tool

Tool은 agent가 행동하거나, 시스템의 live data를 읽거나, 고정된 형태의 결과를 돌려줘야 할 때 적합하다. Migration 중에 subagent를 계속 호출하는 수단으로도 쓸 수 있다.

- System prompt의 tool 정의가 30~50개를 넘으면 tool 선택 품질이 떨어지는 경향이 있으므로, API마다 tool 하나가 아니라 사용자 의도별로 묶은 tool을 권장한다.
- Deferred loading을 쓰는 [tool search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)를 사용한다.
- 엄격한 선행 조건은 최소화하고, 필요한 것은 tool 안으로 옮긴다. 예를 들어 Y가 X의 출력을 필요로 하면 Y의 tool이 이를 확인하고, 모델이 따를 수 있는 지시를 돌려준다.
- 사용자별 권한도 같은 방식으로 처리한다. 각 tool이 호출한 사용자가 보거나 할 수 있는 범위를 확인하고, 모델이 읽을 수 있는 평이한 거절을 돌려준다. 그러면 권한 수준마다 별도 agent를 두지 않고 하나의 loop로 접근 권한이 다른 사용자를 처리할 수 있다.

### Skill

Skill은 agent가 팀의 일하는 방식, 즉 전문 subagent의 prompt가 담던 단계·규칙·판단 기준을 알아야 할 때 적합하다.

Skill library를 키울 때 Anthropic은 유지보수 작업을 skill 작성자에게 돌려준다. Claude는 다른 skill을 만들고, 테스트하고, 정리하는 skill로 무거운 작업을 맡을 수 있다.

Skill 난립을 막으려면 팀별 DRI가 자기 skill을 소유하고, skill이 잘 만들어지고 서로 구별되며 적절한 eval과 함께 출시되도록 관리한다.

- **/skill-creator:** 처음부터 형식이 잘 갖춰진 새 skill을 작성하고, 기존 skill을 감사해 다듬고 중복을 없애고 재구성한다.
- **/skill-doctor:** library의 각 skill이 드는 비용과 실제 사용 빈도를 보여 주어 쓸모없는 skill을 삭제하게 한다.

### Knowledge base

Knowledge base는 agent가 가끔만 필요한 참고 자료에 적합하다. 사실과 참고 자료(정책, 지표 정의, 제품 명세)는 모델이 호출하는 search·lookup tool 뒤에 두거나 skill 안의 reference file로 제공한다. [Code가 이런 context를 검색해 prompt에 붙여 넣는 방식](https://claude.com/resources/articles/seeing-like-an-agent)은 피한다.

## 작업을 가속하는 도구

Anthropic은 최근 위 작업 대부분을 돕는 Claude API skill 묶음을 [공개](https://code.claude.com/docs/en/commands)했다. [Migration kit](https://github.com/anthropics/single-agent-loop-kit)은 이 skill들을 하나의 안내형 workflow로 연결해 multi-agent 시스템을 평가하고 단일 agent loop로 옮기도록 돕고, 실제 시스템에 적용하기 전에 시험할 demo를 포함한다.

- **/claude-api build-eval:** 중앙 팀이 소유하는 첫 end-to-end set이나, 각 팀이 skill과 함께 내놓는 작은 eval을 만드는 데 도움을 준다.
- **/claude-api prompt-audit:** prompt·skill·tool description에서 이전 모델용으로 쓴 지시를 찾아 수정안을 diff로 제안한다. System prompt에 실행하면 이전 모델 때문에 추가됐지만 지금은 agent를 느리거나 경직되게 만드는 규칙을 찾을 수 있다. 각 팀의 DRI가 자기 skill과 tool description에 실행할 수도 있다.
- **/claude-api hillclimb:** 기존 eval을 기준으로 app을 반복 개선한다. "흡수 vs 유지" 비교에 쓸 수 있다. Subagent 하나를 skill과 tool로 흡수한 뒤 skill과 tool description을 반복 개선하게 해서, 흡수한 버전이 subagent와 같거나 더 나은지 확인한다. System prompt 개선에도 쓸 수 있다.
- **/claude-api cost-optimize:** 호출이 어디에 쓰이는지 profiling하고 prompt caching, 불필요한 input·output token 삭감, effort, 모델 선택 같은 절감안을 한 번에 하나씩 제안한다. 주어진 설계의 비용과 latency를 낮추는 데 도움이 된다.

## 원칙: 측정하고, 하나씩 바꾸고, 버티는 것만 남긴다

모델이 발전하면 모델을 가장 잘 쓰는 방법에 대한 이해와 best practice도 함께 바뀐다. 그래서 특정 아키텍처보다 그 뒤의 원칙이 더 중요하다. 측정하고, 한 번에 하나만 바꾸고, 버티는 것만 남긴다.

모델 역량이 높아지고 agent가 더 오래 실행될수록 더 많은 subagent를 skill과 tool로 바꿀 수 있다. 다만 한 번에 옮길 필요는 없다. 작은 end-to-end eval을 만들고, subagent 하나를 흡수하고, 흡수한 버전의 점수가 더 나쁠 때만 subagent로 유지하는 과정을 반복한다.
