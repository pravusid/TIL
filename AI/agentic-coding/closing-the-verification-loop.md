---
title: Verification loop 닫기
tags:
  - ai
  - evaluation
  - agentic-coding
  - verification
aliases:
  - Closing the Verification Loop
---

# Verification loop 닫기

> [!tldr] TLDR
> - 출처: [Closing the Verification Loop](https://thinkroom.kieranklaassen.com/d/njrS5TJhis)
> - 원문 날짜·기준 버전: 게시일은 명시되지 않았다. 원문은 2026년 7월의 Compound Engineering 저장소와 `ce-dogfood`, `ce-code-review`, `ce-work`, `lfg` 설계를 기준으로 한다.
> - 주제: coding agent가 실제 사용자 흐름을 검증하고, 결함을 수정하고, 증거를 남기는 verification loop
> - 핵심 결론: branch의 준비 상태는 agent의 확신이 아니라 **실제 browser 관찰, 회귀 테스트, 전체 test suite, 독립 검토, 추적 가능한 보고서**로 입증해야 한다. agent가 닫지 못한 판단은 숨기지 말고 사람이 이어받을 durable residual로 남긴다.
> - 적용 조건: UI가 있는 branch를 diff 범위로 dogfood하고, 실제 browser·test suite·commit·보고서에 접근할 수 있는 agent workflow에 적용한다. 원문은 운영 결과에 대한 post-mortem이 아니라 설계 contract이다.

## Verification loop

원문은 claim과 proof 사이의 거리를 verification loop로 정의한다.

1. 변경이 들어온다.
2. 사용자의 실제 흐름으로 변경을 실행한다.
3. browser에서 결과를 관찰한다.
4. 결함을 수정한다.
5. 회귀 테스트로 수정 내용을 입증한다.
6. 같은 scenario와 인접 journey를 다시 검증한다.
7. matrix와 전체 test suite가 모두 통과하면 ready로 판정한다.

`ce-dogfood`는 이 절차를 branch의 diff에만 적용한다. trunk 자체에서는 실행하지 않으며, browser 자동화는 `agent-browser` CLI 하나로 통일한다. 실행 단계는 scope, analyze, flow·matrix 작성, server 준비, scenario 실행, fix loop, report 순서다.

## Page가 아니라 journey를 검증한다

자동 QA가 page rendering만 확인하면 page 사이의 연결에서 생기는 결함을 놓친다. 따라서 checklist를 먼저 만들지 않고 다음 요소를 포함한 user flow를 먼저 그린다.

- entry point와 모든 사용자 action
- validation error, empty state, permission denied 같은 branch
- 저장, 알림, email 같은 side effect
- 사용자가 실제로 도달해야 하는 최종 상태

예를 들어 “email이 발송됐다”는 통과 조건이 아니다. 올바른 수신자에게 전달되고, email link가 올바른 thread와 message로 이동하며, 내용도 자연스러운지 확인해야 한다. Test matrix는 이 flow의 각 node와 branch에서 도출한다.

## 두 종류의 판정

각 scenario는 서로 다른 두 축으로 평가한다.

- **Functional truth**: 실제 browser가 기능 동작, data round-trip, link, permission boundary, error를 관찰한다.
- **Experiential truth**: product persona가 같은 실행 결과를 다시 보고 혼란스러운 label, 불필요한 click, 예상 밖의 이동, 어색한 copy 같은 paper cut을 찾는다.

기능이 통과해도 심각한 paper cut은 fix loop로 보낸다. 다만 persona 평가는 같은 agent가 관점을 바꿔 수행하는 simulated judgment이므로 독립된 두 번째 판정자로 간주하지 않는다. 원문은 browser의 관찰에는 물리적 독립성이 있지만 persona 판단에는 같은 수준의 독립성이 없다고 구분한다.

## Fix loop의 경계

Agent는 수정하기 전에 변경 규모와 위험을 판단한다. 원문은 원인이 명확하고, 정답이 분명하며, 소수 파일에 한정되고, schema·architecture·product trade-off가 없는 수정만 auto-fix 대상으로 둔다.

Auto-fix에는 다음 증거가 따라야 한다.

- 수정 전 실패하고 수정 후 통과하는 regression test
- 의미 있는 test를 만들 수 없는 copy·spacing 수정이라면 그 이유와 browser replay 기록
- logical fix 하나당 commit 하나
- 원래 scenario와 인접 journey의 재실행
- 마지막 전체 automated test suite 실행

큰 설계 결정이나 외부 환경이 필요한 검증은 억지로 통과시키지 않는다. 보고서의 `Decisions for a human`에 문제, 선택지와 trade-off, 권고를 기록하고 `Blocked (human decision)` 또는 `Blocked (needs human verify)`로 남긴다.

## Durable evidence와 독립성

Scenario matrix와 보고서는 실행 중 계속 갱신하므로 중단된 session도 이어서 수행할 수 있다. Ready 판정에는 green matrix, green test suite, 각 수정의 commit과 test, 명시적으로 처리된 human decision이 필요하다.

원문은 더 높은 수준에서도 같은 “claim + independent proof” 문법을 적용한다.

- 작업 단위: 수정 전 red와 수정 후 green 증거
- code review: finding을 입증하는 `file:line`과 fresh-context validator
- prose skill: 현재 skill text를 fresh subagent가 실행하는 behavioral eval
- UI: 실제 browser가 user flow를 수행하는 dogfood
- PR: CI를 감시하고 제한된 횟수만 자동 복구
- 미해결 사항: PR body, issue, report에 durable residual로 보존

핵심은 agent가 자신감을 표현하는 것이 아니라, 사람이 언제든 증거 trail을 확인하고 필요한 지점에서 이어받을 수 있게 만드는 것이다.
