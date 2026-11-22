# Agent harness란 무엇인가

> [!abstract] TL;DR
>
> - **출처 URL:** [What is a Harness?](https://earendil.com/posts/what-is-a-harness/)
> - **원문 날짜·기준 버전:** **2026-08-20**에 게시된 영문 원문을 기준으로 했다. 별도 문서 버전은 명시되지 않았다.
> - **주제:** AI model을 agent로 작동하게 만드는 agent harness의 역할과 사용자가 harness를 소유할 때 얻는 통제권.
> - **핵심 결론:** agent harness는 model에 system prompt, tool, agentic loop, model 간 translation layer를 제공하는 실행 환경이다. 사용자는 model 자체를 소유하기 어렵지만 open source harness는 직접 소유하고 수정할 수 있으므로, model·interface·workflow를 선택하고 session data를 로컬에 보관할 수 있다.
> - **적용 조건:** agent harness를 처음 접하는 독자가 개념과 구성 요소를 이해할 때 유용하다. 이 글은 입문용 개념 설명이며 durability, security, 권한 격리, tool 실행 semantics 같은 구현 세부를 다루는 기술 명세가 아니다.
> - **확인 범위:** 원문이 설명한 climbing harness 비유, 네 가지 구성 요소, email agent 예시, Pi와 중립적 open source harness에 관한 주장을 정리했다.

## Climbing harness와 agent harness

Climbing harness는 사람을 rope와 carabiner에 연결해 추락을 막고 이동 경로와 속도를 제어한다. 사용자는 terrain과 작업에 맞게 harness의 gear를 바꿀 수 있고, 다른 등반에도 같은 harness를 가져갈 수 있다.

원문은 agent harness도 같은 두 역할을 한다고 설명한다.

- **지지와 통제:** AI model이 요청을 처리할 수 있는 규칙, 도구, 실행 구조를 제공한다.
- **적응과 소유:** 사용자가 interface, tool, instruction, model 조합을 자신의 환경에 맞게 바꿀 수 있다.

따라서 agent harness는 AI model 자체가 아니다. 원문이 단순화해 소개한 관계는 다음과 같다.

```text
Agent = Model + Harness
```

## Agent harness의 네 가지 구성 요소

Agent harness는 AI model이 작동할 software environment를 제공한다. Terminal, chat app, iMessage, email처럼 사용자 interface는 달라질 수 있지만, 원문은 일반적인 harness가 다음 네 요소를 제공한다고 설명한다.

| 구성 요소 | 역할 |
|---|---|
| System prompt | harness의 목적과 맥락에 맞게 model이 행동하도록 instruction을 conversation에 함께 넣는다. |
| Tools | web search, code 실행, email 작성처럼 model이 호출할 수 있는 capability와 그 구현을 제공한다. Harness는 보통 사용 시점을 고정하지 않고 model이 요청과 결과에 따라 선택하게 한다. |
| Agentic loop | model이 요청을 해석하고 tool을 호출한 뒤 결과를 다시 평가하며, 필요하면 검색·계산·수정을 반복하고 완료 여부를 판단하게 한다. |
| Translation layer | 서로 다른 provider와 model의 API 차이를 흡수해 같은 harness와 agentic loop에서 여러 model을 선택할 수 있게 한다. |

### System prompt

Model은 training 과정에서 형성된 기본 규칙을 갖지만, harness의 system prompt는 특정 작업 환경에서 따라야 할 추가 instruction을 제공한다. 원문은 이를 새 직원이 첫날 받는 업무 지침에 비유한다. Harness는 이 instruction을 user prompt와 함께 model에 전달한다.

### Tools

Tool은 model이 호출할 수 있는 code 기반 capability다. Harness는 tool의 description과 implementation을 제공한다. Model은 현재 요청과 중간 결과를 보고 어떤 tool을 언제 호출할지 결정한다.

명확한 tool description은 model의 선택을 돕는다. 그러나 원문은 tool 권한, sandbox, 승인 정책, 실패 복구 방식까지 설명하지 않는다. 실제 harness는 이 실행 경계를 별도로 설계해야 한다.

### Agentic loop

원문은 지역 초등학교를 비교해 추천하는 email agent를 예로 든다.

1. Model이 user request와 “local area”, “ranking” 같은 표현을 해석한다.
2. Model이 web search query를 만들고 최신 자료를 찾는다.
3. 결과가 부족하면 model이 스스로 search tool을 다시 호출한다.
4. 필요한 자료가 모이면 code tool로 계산하고 spreadsheet를 만든다.
5. 결과가 요청을 충족하는지 다시 확인하고, 부족하면 앞 단계로 돌아간다.
6. 충분하다고 판단하면 email을 작성하고 spreadsheet를 첨부한다.
7. Model이 작업 완료를 판단하면서 loop가 끝난다.

핵심은 한 번의 model response가 아니라 **tool 결과를 다음 판단의 context로 되돌리고 model이 다음 action이나 종료를 선택하는 반복 구조**다.

### Translation layer

Translation layer는 provider별 API와 message 형식의 차이를 harness 쪽에서 흡수한다. 사용자는 같은 workflow를 OpenAI, Anthropic, open-weight model 등으로 실행하고 결과와 비용을 비교할 수 있다. Harness는 한 agentic loop 안에서 task 특성에 맞춰 model을 달리 선택할 수도 있다.

## 사용자가 harness를 소유한다는 의미

원문은 model과 harness의 소유 구조를 구분한다. 대형 AI model 자체는 사용자가 소유하거나 수정하기 어렵지만, open source harness는 local computer에서 실행하고 직접 바꿀 수 있다.

사용자가 harness를 소유하면 다음 선택권을 유지할 수 있다.

- provider와 model을 교체한다.
- system prompt와 tool 구성을 수정한다.
- Terminal, chat, email 등 interface를 선택한다.
- workflow에 맞는 extension을 추가한다.
- session과 machine correspondence의 local copy를 보관한다.
- 여러 model의 결과와 task당 비용을 한 환경에서 비교한다.

이 관점에서 translation layer는 단순한 compatibility 기능이 아니다. 원문은 translation layer가 특정 AI lab의 application에 사용자를 묶지 않고 model 선택권을 사용자에게 돌려주는 장치라고 주장한다.

## Pi와 중립적 open source harness

원문은 Pi를 짧은 system prompt와 최소 tool set을 가진 minimal agent harness로 소개한다. Pi 사용자는 기본 동작을 유지한 채 system prompt나 extension을 자신의 workflow에 맞게 바꾸고 다른 사용자와 공유할 수 있다.

글은 Claude Code가 coding을 위해 등장한 초기의 대중적 harness였지만 특정 provider의 model을 중심으로 설계되었다고 설명한다. 이후 OpenClaw, OpenCode, Hermes, Pi 같은 free·open source harness가 늘었고, Earendil은 Pi를 provider-neutral harness로 만들고 있다고 밝힌다.

## 글의 관점과 한계

이 글의 목적은 agent harness를 처음 접하는 독자에게 개념을 소개하는 것이다. 글은 harness를 인간의 agency를 강화하는 도구로 평가하며, Earendil과 Pi의 방향을 지지하는 관점에서 작성되었다.

따라서 다음 문제는 별도 기술 자료로 확인해야 한다.

- accepted work와 session state를 crash 뒤에 어떻게 복구하는가
- tool side effect를 어떻게 격리하고 replay하는가
- 여러 lane이나 process의 동시성을 어떻게 제어하는가
- provider stream, retry, compaction, 비용을 어떻게 기록하는가
- hook과 extension의 권한 및 실패를 어떻게 제한하는가

이 글은 “왜 harness가 필요한가”와 “사용자가 무엇을 통제할 수 있는가”를 설명하지만, production harness의 정확한 correctness contract를 정의하지는 않는다.
