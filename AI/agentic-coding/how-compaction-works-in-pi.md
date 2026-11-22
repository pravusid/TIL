---
title: Pi의 Compaction 작동 방식
date: 2026-08-13
tags:
  - ai
  - agentic-coding
  - pi
  - context-engineering
aliases:
  - How Compaction Works in Pi
---

# Pi의 Compaction 작동 방식

> [!tldr] TLDR
> - 출처: [How Compaction Works in Pi](https://earendil.com/posts/compaction-in-pi/) (Earendil Engineering)
> - 원문 날짜·기준 버전: 2026-08-13. Pi의 `latest` 문서와 원문이 연결한 소스 commit `4761021`을 기준으로 하며, 원문 시점의 recent message token budget 기본값은 20,000 tokens이다.
> - 주제: Coding agent가 context window 한계에 대응하는 compaction의 원리와 Pi 구현
> - 핵심 결론: Pi는 오래된 대화를 별도 LLM 요청으로 구조화해 요약하고 최근 메시지는 원문 그대로 보존한다. 세션을 계속할 공간과 결정 맥락을 확보하지만, prompt prefix가 바뀌므로 compaction 직후 기존 prompt cache는 재사용할 수 없다.
> - 적용 조건: 긴 Pi 세션을 유지하거나 `/compact`, 자동 compaction, custom compaction extension을 설계할 때 적용한다. Token budget과 동작은 Pi 설정 및 버전에 따라 달라질 수 있다.

## Compaction이 필요한 이유

Coding agent의 각 LLM 요청에는 시스템 프롬프트, 도구 정의, `AGENTS.md` 같은 로드된 파일, 사용자·assistant 메시지, tool call과 tool result를 포함한 전체 대화가 들어간다. 턴이 진행될수록 대화가 커지고, context window를 넘으면 LLM은 요청을 거부한다.

Context overflow에는 두 가지 대응 방법이 있다.

1. 새 대화를 시작해 기존 context를 모두 버린다. 이전 결정과 미완료 작업도 사라지지만 context rot을 피할 수 있다.
2. 기존 대화를 더 작은 표현으로 압축한다. Compaction은 일반적으로 LLM이 오래된 대화를 요약해 이 표현을 만든다.

```text
기존: [system][tools][older turns][recent turns]
압축: [system][tools][summary][recent turns][new user message]
```

## Pi의 Compaction 시점

Pi는 context limit에 가까워지면 오래된 내용을 요약하고 최근 작업을 그대로 유지한다.

- Pi는 턴이 끝난 뒤 자동 compaction 조건을 확인한다. 그전까지는 기존 prompt에 내용을 덧붙여 cached prefix를 재사용한다.
- 턴 도중 context overflow error가 발생하면 mid-turn compaction을 수행할 수 있다.
- 사용자는 `/compact`로 직접 실행할 수 있다.
- Pi는 configurable token budget에 맞춰 최근 메시지를 원문 그대로 남긴다. 원문 시점의 기본값 20,000 tokens는 대략 5~20턴에 해당한다.
- 보존 범위보다 오래된 모든 메시지를 추출하고 직렬화한 뒤 요약한다.

## Compaction 전용 요청

Pi는 일반 coding agent 요청과 분리된 standalone LLM 요청으로 compaction을 수행한다.

1. 일반 시스템 프롬프트 대신 모델을 **context summarization assistant**로 지정한다.
2. 대화 branch를 나중에 이어갈 수 있도록 goal, progress, key decisions 등을 갖춘 구조화된 요약을 요청한다.
3. 기존 대화 기록을 compaction 요청의 대화 history로 사용하지 않는다. 따라서 일반 세션과 다른 모델로 요약해도 기존 대화의 model cache 전환 비용이 생기지 않는다.

좋은 compaction summary는 교대 근무자에게 전달하는 handoff briefing과 같다. 이미 끝났거나 무관해진 내용은 제거하고, 다음 요청에 필요한 목표·진행 상황·결정·미해결 작업을 남긴다.

Pi는 결과를 session의 compaction entry에 plain text로 저장한다. 이 형식은 사람이 읽을 수 있고 특정 모델에 종속되지 않으므로, 모델을 바꿔도 summary를 사용해 작업을 계속할 수 있다.

## Prompt caching과의 관계

Prompt caching은 이전 요청과 정확히 같은 prefix만 재사용한다. Compaction은 오래된 history를 summary로 교체하므로 첫 변경 지점 이후의 cache가 무효화된다.

```text
compaction 전: [system][tools][older history][recent turns]
compaction 후: [system][tools][summary][recent turns][new user message]
                              ^ prefix가 달라지는 지점
```

최근 턴 자체가 같더라도 앞에 놓인 prefix가 달라졌으므로 기존 cached state를 재사용할 수 없다. Compaction 이후 첫 요청은 다시 계산하지만, 그다음 요청부터는 새 prefix를 기준으로 prompt caching이 다시 작동한다.

따라서 compaction은 무조건적인 비용 절감 기능이 아니다. 기존 cache를 포기하는 대신 context 공간을 확보하고, 이후 턴에서 불필요한 오래된 history를 반복 처리하지 않게 하는 trade-off다.

## 확장 가능성

Pi는 extension으로 기본 compaction을 교체할 수 있다. Custom compaction을 실험할 때는 다음 요소를 조정할 수 있다.

- Compaction system prompt와 summary format
- Goal, progress, decisions, unresolved work의 보존 우선순위
- 최근 메시지를 그대로 유지할 token budget
- Compaction에 사용할 별도 모델
