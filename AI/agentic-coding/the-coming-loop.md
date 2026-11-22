---
title: 다가오는 루프
original_title: The Coming Loop
source: https://lucumr.pocoo.org/2026/6/23/the-coming-loop/
related_sources:
  - https://news.hada.io/topic?id=30799
published: 2026-06-23
created: 2026-08-30
tags:
  - ai
  - agentic-coding
  - loop-engineering
  - harness-engineering
  - code-quality
---

# 다가오는 루프

> [!abstract] TL;DR
>
> - **출처 URL:** [원문](https://lucumr.pocoo.org/2026/6/23/the-coming-loop/), [GeekNews 요약·댓글](https://news.hada.io/topic?id=30799)
> - **원문 날짜·기준 버전:** **2026-06-23** 공개 글이다. 특정 모델·하네스 버전은 명시하지 않고 Pi, Claude Code, Fable과 당시의 coding-agent 생태계를 사례로 든다.
> - **주제:** coding agent 바깥의 harness-level loop가 개발 방식과 장기 유지보수에 미치는 영향.
> - **핵심 결론:** loop는 포팅·성능 탐색·보안 연구처럼 결과를 검증하거나 버리기 쉬운 작업에서 강력하다. 그러나 장기 유지할 코드에서는 모델의 국소적 방어와 fallback 추가 성향을 증폭해 이해 가능성과 설계 품질을 떨어뜨릴 수 있다. 앞으로의 과제는 loop 사용 여부가 아니라 loop 안에서 사람의 판단·책임·아키텍처 통제를 유지하는 방법이다.
> - **적용 조건:** objective signal이 있고 실패한 산출물을 폐기하기 쉬운 작업에는 적극 적용할 수 있다. 핵심 인프라·영속 데이터·장기 유지 코드에는 강한 invariant, 명확한 명세, 사람의 지속적 이해와 review가 필요하다.

> [!note] 확인 범위
> 원문 본문과 GeekNews 본문·댓글을 확인했다. 댓글은 반복해서 나타난 논점만 별도 절에 요약했다.

## Agent loop 바깥에 harness loop가 생겼다

Coding agent 안에는 이미 model이 도구 호출, 파일 읽기·수정, test 실행을 반복하는 **agent loop**가 있다. 새롭게 부각되는 패턴은 이 loop 바깥에서 작업 수명을 관리하는 **harness-level loop**다.

1. 작업을 queue에 넣는다.
2. machine이 작업을 가져가 시도한다.
3. agent가 멈추면 harness가 실제 완료 여부를 판단한다.
4. 미완료라면 같은 session에 메시지를 주입하거나, 수정한 context로 새 session을 시작하거나, 다른 machine에 넘긴다.

이 구조에서는 model의 `done` 선언이 최종 종료가 아니다. Harness가 session과 작업을 계속 살아 있게 만든다. Pi의 durable session, subagent, 작업 queue 같은 기능도 이 흐름에 속한다.

## 장기 유지 코드에서는 model의 습관이 증폭된다

저자가 깊이 신경 쓰는 코드에서 loop를 경계하는 이유는 **취향, 통제, 이해**다. 배포한 시스템을 machine에게 다시 설명시키지 않고도 사람이 설명할 수 있어야 한다는 입장이다.

감독 없이 생성한 코드는 다음 경향을 보인다.

- 전체 invariant보다 국소적 실패에 대응한다.
- 잘못된 상태를 불가능하게 만들기보다 fallback을 덧붙인다.
- 불필요하게 방어적이고 복잡해진다.
- 중복 코드와 불분명한 abstraction을 새 장치로 덮는다.
- 도달할 수 없는 오류까지 처리한다.

Loop는 이 경향을 반복한다. 각 iteration이 작은 방어를 하나씩 추가하면 시스템은 겉으로 견고해 보이지만 가능한 상태 공간과 추론 비용이 함께 커진다. 영속 data format이나 핵심 infrastructure처럼 invariant가 중요한 곳에서는 malformed case를 모두 처리하는 것보다 malformed state를 표현할 수 없게 만드는 설계가 낫다.

## Loop가 잘 맞는 작업은 검증과 폐기가 쉽다

저자는 loop 자체를 부정하지 않는다. 다음 작업에서는 이미 강하게 작동한다고 본다.

- 기존 구현을 다른 언어로 옮기는 기계적 porting
- benchmark를 실행하며 실패한 후보를 버리는 성능 탐색
- 보안 scan과 exploit 탐색
- 연구, proof of concept, 아이디어 발굴
- 오래 유지하지 않을 일회성 변환

공통점은 산출물이 오래 남을 필요가 없거나, 기존 결과와 비교할 수 있거나, 실패한 시도를 쉽게 버릴 수 있다는 점이다. Harness의 signal은 완전한 binary truth일 필요까지는 없지만 다음 iteration을 올바른 방향으로 밀 수 있어야 한다. Deterministic test뿐 아니라 다른 LLM judge도 이 역할을 할 수 있다.

## Software를 이해하는 기계에서 관리하는 유기체로 바꿀 수 있다

Loop가 production 운영까지 확장되면 사람이 시스템을 이해하는 방식이 달라진다.

- machine이 log를 읽고 root cause와 patch를 제안한다.
- 다른 machine이 review하고 main에 반영한다.
- 사람은 시스템을 직접 이해하기보다 관찰하고 안정화한다.
- issue와 대화의 context도 machine의 요약에 의존한다.

대규모 distributed system은 원래도 완전히 이해하기 어려웠다. LLM은 이 경향을 가속한다. 코드베이스가 loop로 생성·review·patch·유지된다면 강력한 model 접근이 비용, 공급 제한, 서비스 종료로 사라졌을 때 유지보수 자체가 어려워질 수 있다. 즉 loop는 일회성 생산 비용뿐 아니라 지속적인 **인지적·운영적 의존성**을 만든다.

## 공격자와 경쟁자가 loop를 돌리면 완전한 거부도 어렵다

자신이 loop로 software를 만들지 않아도 공격자, 보안 연구자, issue reporter, 경쟁자는 loop를 돌릴 수 있다. 자동 생성된 실제 취약점과 noise가 함께 밀려오면 유지보수자도 triage·재현·대응에 machine을 써야 한다.

따라서 선택지는 단순한 도입과 거부가 아니다. Loop가 만드는 속도 압력을 받으면서도 다음을 지킬 방법이 필요하다.

- 책임 있는 사람이 변경을 감독한다.
- 사람에게 중요한 판단 지점을 명시한다.
- 강한 invariant와 architecture rule을 유지한다.
- loop의 변경을 사람이 장기적으로 읽고 이해할 수 있게 한다.
- 완료 판단을 model의 자기 선언과 분리한다.

## 사람의 역할을 명시하지 않으면 책임만 남는다

Agent loop에서는 사람이 중간에 방향을 조정하고 결과를 review하며 과정에서 배운다. Harness loop에서는 `done`조차 다른 machine이 평가할 signal이 되므로 사람의 역할이 불명확해질 수 있다.

앞으로의 질문은 “loop를 돌릴 것인가”보다 다음에 가깝다.

1. Loop 안에서 판단을 포기하지 않는 방법은 무엇인가.
2. 좋은 engineering rule을 어떻게 실행 가능한 제약으로 유지할 것인가.
3. 책임 있는 사람이 어떤 단계에서 개입해야 하는가.
4. 사람이 이해할 수 있는 architecture를 어떻게 보존할 것인가.

## 댓글에서 보강된 논점

GeekNews가 옮긴 Hacker News 논의는 원문의 경계를 더 구체화한다.

- **명세가 병목이다.** 원하는 바를 주니어 동료에게 넘길 수 있을 만큼 명확히 설명할 수 있어야 loop도 작동한다. 이해와 명확성을 얻는 시행착오 자체는 자동화하기 어렵다.
- **Iteration 시간은 줄어도 정신적 노력은 줄지 않을 수 있다.** 더 짧은 시간에 더 많은 설계 판단과 mental model 갱신을 수행하므로 오히려 피로가 압축된다.
- **Code review만으로 이해를 회복하기 어렵다.** 작성 과정에서 생기던 mental model을 review가 대신하지 못하며, 큰 diff를 승인하는 절차가 도장 찍기로 변할 수 있다.
- **목표 지향 작업과 취향 지향 작업을 구분해야 한다.** exploit·연구처럼 결과 도달이 중요한 작업과 장기 maintainability가 목적인 기능 개발은 같은 loop로 다루기 어렵다.
- **불가능한 상태를 표현하지 못하게 하는 type과 invariant가 중요하다.** 불필요한 null check와 fallback은 가능한 상태 공간을 늘려 장기 추론을 어렵게 한다.
- **정확히 명세할 수 없는 판단은 위임하지 않는 편이 낫다.** 반복 가능한 변경은 harness loop에 맡기고, 깊이 신경 쓰는 설계 결정은 사람이 agent loop 안에서 협업해야 한다.
