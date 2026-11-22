---
title: 루프 시작하기
original_title: Getting started with loops
source: https://x.com/ClaudeDevs/status/2074208949205881033
related_sources:
  - https://news.hada.io/topic?id=31225
published: 2026-07-06
created: 2026-08-30
tags:
  - ai
  - agentic-coding
  - loop-engineering
  - claude-code
---

# 루프 시작하기

> [!abstract] TL;DR
>
> - **출처 URL:** [Claude Developers X thread](https://x.com/ClaudeDevs/status/2074208949205881033), [GeekNews 요약](https://news.hada.io/topic?id=31225)
> - **원문 날짜·기준 버전:** X post ID의 timestamp 기준 **2026-07-06 19:08:45 UTC**에 게시됐다. 당시 Claude Code의 skills, `/goal`, `/loop`, `/schedule`, auto mode, dynamic workflows와 사용량 확인 기능을 기준으로 한다. 일부 기능은 research preview로 설명된다.
> - **주제:** 매 prompt를 사람이 지시하는 방식에서 벗어나, trigger와 stopping condition에 따라 적절한 agent loop를 선택하는 방법.
> - **핵심 결론:** 복잡한 orchestration부터 시작하지 말고 turn-based, goal-based, time-based, proactive loop 가운데 가장 단순한 구조를 선택해야 한다. Loop의 품질은 명확한 검증, 종료 조건, 깨끗한 codebase, 적절한 model·primitive와 token budget에 좌우된다.
> - **적용 조건:** 완료 기준이나 반복 trigger를 설명할 수 있는 작업에 적용한다. 탐색적이고 사람이 아직 원하는 결과를 모르는 작업, 작은 deterministic 작업, 고위험 작업에는 각각 수동 turn, script, 사람 승인이 더 적합할 수 있다.

> [!note] 확인 범위
> GeekNews가 정리한 X thread 본문을 기준으로 작성했다. GeekNews 토픽에는 별도 사용자 댓글이 없었다. X 원문 기능의 현재 제공 여부와 명령 문법은 별도로 재검증하지 않았다.

## Loop는 stopping condition까지 작업 cycle을 반복한다

원문은 loop를 **정지 조건이 충족될 때까지 작업 cycle을 반복하는 agent**로 정의한다. Loop를 선택할 때는 네 가지를 본다.

1. 무엇이 실행을 trigger하는가.
2. 무엇이 실행을 멈추는가.
3. 어떤 Claude Code primitive를 사용하는가.
4. 어떤 작업 유형에 적합한가.

모든 작업에 복잡한 loop가 필요한 것은 아니다. 기본 원칙은 가장 단순한 해법으로 시작하고 반복이 실제 병목을 해결할 때만 다음 계층을 도입하는 것이다.

## 네 가지 loop 유형

| 유형 | Trigger | 정지 조건 | 적합한 작업 | 대표 primitive |
| --- | --- | --- | --- | --- |
| Turn-based | 사용자 prompt | agent의 완료 판단 또는 추가 context 필요 | 짧은 일회성 작업, 탐색·결정 | 일반 agentic loop, skills |
| Goal-based | 사용자의 목표 실행 | 목표 달성 또는 최대 turn | 검증 가능한 종료 기준이 있는 복잡한 작업 | `/goal` |
| Time-based | 지정한 시간 간격 | 사용자 취소, PR merge, queue 소진 | 외부 system을 주기적으로 확인하는 작업 | `/loop`, `/schedule` |
| Proactive | event 또는 schedule | 각 작업의 목표 달성; routine은 비활성화까지 지속 | 반복적이고 잘 정의된 운영 workflow | schedule, goal, dynamic workflows, auto mode |

## Turn-based loop: 검증을 위임한다

일반적인 coding-agent 대화도 loop다. 사용자가 prompt를 주면 agent가 context를 모으고 행동하고 결과를 확인한 뒤 필요하면 반복한다. Agent가 완료를 선언하면 사용자가 결과를 보고 다음 prompt를 준다.

Turn 수를 줄이는 핵심은 구체적인 prompt와 **검증 skill**이다. 예를 들어 frontend 변경 완료 조건을 `SKILL.md`에 다음처럼 넣을 수 있다.

- dev server를 시작한다.
- 변경한 page를 browser로 연다.
- button·input·toggle을 직접 조작한다.
- 상태 변화와 전후 screenshot을 확인한다.
- 새 console error와 warning이 없는지 확인한다.
- 실패하면 수정하고 처음부터 다시 검증한다.

Agent가 결과를 관찰할 도구가 없으면 self-verification은 선언에 그친다. 정량적이고 직접 관찰 가능한 검증일수록 위임하기 쉽다.

## Goal-based loop: stopping condition을 위임한다

단일 turn으로 부족하지만 완료 상태를 명확히 정의할 수 있을 때 goal-based loop를 쓴다. Agent가 멈추려 할 때 evaluator가 조건을 확인하고, 실패하면 다시 작업하게 한다.

예시는 다음과 같다.

```text
/goal get the homepage Lighthouse score to 90 or above, stop after 5 tries.
```

좋은 goal에는 두 요소가 필요하다.

- **검증 가능한 완료 기준:** 통과 test 수, score threshold, 특정 artifact 존재 여부
- **명시적 상한:** 최대 turn, 최대 시도, token·시간 budget

상한이 없으면 잘못된 metric을 좇거나 개선 폭이 작은 시도를 계속할 수 있다. 완료 조건이 모호하면 evaluator model도 조기 종료 또는 과도한 반복을 안정적으로 막기 어렵다.

## Time-based loop: trigger를 위임한다

Time-based loop는 일정 간격마다 같은 prompt를 실행한다. 정기 요약, PR review comment 확인, CI failure 대응처럼 입력만 바뀌는 반복 작업에 적합하다.

```text
/loop 5m check my PR, address review comments, and fix failing CI
```

`/loop`는 사용자 computer에서 실행되므로 process가 종료되면 멈춘다. `/schedule`은 routine을 cloud 실행으로 옮기는 용도로 설명된다.

Polling interval은 감시 대상의 실제 변경 빈도와 맞춰야 한다. 너무 짧으면 변화가 없는 상태에서 token을 낭비한다. 가능하면 시간 polling보다 webhook 같은 event trigger가 더 적합하다.

## Proactive loop: prompt까지 위임한다

Proactive loop는 event나 schedule이 routine을 시작하고, 사람의 실시간 개입 없이 각 작업을 완료한다. 잘 정의된 반복 workflow에 적합하다.

- bug report 수집과 triage
- issue 분류
- migration
- dependency upgrade
- 정기 feedback 처리

원문 예시는 schedule로 새 report를 찾고, goal로 완료를 정의하고, skills로 검증을 제공하며, dynamic workflows로 분류·수정·review agent를 조율한다. Auto mode는 routine이 권한 확인 없이 실행되게 한다.

자율성이 커질수록 blast radius도 커진다. 작은 범위의 pilot, sandbox, 권한 제한, 승인 지점, 명확한 rollback을 먼저 준비해야 한다.

## Loop 품질은 주변 system이 결정한다

Model만 교체해도 품질이 자동으로 유지되지는 않는다. 원문은 다음 기반을 강조한다.

- **깨끗한 codebase:** agent는 기존 pattern과 convention을 모방한다.
- **자체 검증 수단:** team의 좋은 상태를 skills와 test로 encoding한다.
- **최신 문서 접근:** framework·library의 현재 practice를 찾게 한다.
- **독립된 second agent review:** 구현 context와 분리된 reviewer가 편향을 줄인다.
- **system-level 개선:** 한 output의 결함만 고치지 말고 같은 결함을 막을 harness를 개선한다.

이 원칙은 loop를 재시도 장치가 아니라 quality system으로 만든다.

## Token과 실행량을 경계 안에 둔다

Loop에는 명시적인 비용 경계가 필요하다.

1. 작은 작업에는 multi-agent나 복잡한 loop를 쓰지 않는다.
2. routine 단계별로 필요한 수준의 model을 선택한다.
3. 성공·정지 기준과 시도 상한을 함께 둔다.
4. 큰 workflow 전에 작은 dataset과 짧은 시간으로 pilot을 실행한다.
5. 결정론적 작업은 model이 코드를 매번 생성하게 하지 말고 script로 만든다.
6. 감시 주기를 실제 event 빈도에 맞춘다.
7. skills, subagents, MCP, workflow별 사용량을 확인한다.

Token budget은 비용 통제만이 아니라 실패 격리 장치다. 종료 조건이 잘못됐을 때 loop가 무한히 확대되는 것을 막는다.

## 시작 순서

1. 현재 작업 중 사람이 병목인 한 지점을 고른다.
2. 그 지점의 검증 check를 작성할 수 있는지 확인한다.
3. 목표가 명확한지, 작업이 schedule·event로 도착하는지 구분한다.
4. 가장 단순한 loop 유형을 적용한다.
5. 정체, 조기 종료, 과도 실행, 품질 저하를 관찰한다.
6. 먼저 rubric·tool·trigger를 개선하고, 필요할 때만 더 복잡한 orchestration으로 이동한다.

Loop engineering의 시작점은 agent 수를 늘리는 일이 아니다. 무엇을 위임할지와 무엇이 완료인지 설명하는 일이다.
