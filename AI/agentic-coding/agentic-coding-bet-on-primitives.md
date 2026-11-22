---
title: 에이전틱 코딩 시대에는 primitive에 베팅하라
original_title: 'Agentic Coding: Bet on the Primitives'
source: 'https://www.robinwieruch.de/agentic-coding-bet-on-primitives/'
author: Robin Wieruch
published: 2026-07-31
tags:
  - ai
  - agentic-coding
  - software-design
  - abstraction
---

# 에이전틱 코딩 시대에는 primitive에 베팅하라

> [!abstract] TL;DR
>
> - **출처 URL:** [Agentic Coding: Bet on the Primitives](https://www.robinwieruch.de/agentic-coding-bet-on-primitives/)
> - **원문 날짜·기준 버전:** 원문 metadata 기준 **2026-07-31** 공개된 웹 문서이며, 별도 제품·라이브러리 버전은 명시되지 않았다. React, D3와 Recharts를 사용한 저자의 프로젝트 경험을 사례로 든다.
> - **주제:** agentic coding이 구현 비용을 낮출 때 high-level library와 primitive 사이의 선택 기준이 어떻게 달라지는가.
> - **핵심 결론:** high-level library의 핵심 가치는 비싼 사람의 구현 노동을 미리 제공하는 데 있었다. Agent가 그 노동 비용을 크게 낮추면, 제품 고유의 rendering·interaction·behavior는 unopinionated primitive 위에 팀이 소유하는 얇은 계층으로 만드는 편이 유리해진다. 다만 검증 역량, 유지보수 책임, accessibility처럼 축적된 edge case가 있는 영역까지 직접 구현하라는 주장은 아니다.
> - **적용 조건:** 요구사항이 library의 happy path에서 벗어나고, 팀이 agent 산출물을 판단·검토·유지할 전문성과 workflow를 갖춘 경우에 적용한다. 범용 UI, commodity 기능, 접근성 요구가 깊은 component, 안정적으로 해결된 복잡한 문제에는 성숙한 library가 계속 유리하다.

> [!note] 확인 범위
> 원문 본문과 metadata를 기준으로 정리했다. 저자의 단일 chart 구현 경험에서 출발한 논지이므로, 구현 비용 감소 폭이나 유지보수 총비용을 일반화하는 실증 연구로 해석하지 않는다.

## D3 primitive와 Recharts를 비교한 실험

저자는 고객의 design system에 정확히 맞는 stacked bar chart, line chart, donut chart가 필요한 프로젝트에서 두 접근을 한 시간 안에 각각 spike했다.

- D3의 scale·shape 같은 계산 primitive를 사용하고 React가 SVG를 rendering하는 구현
- 이미 프로젝트에 설치된 Recharts를 사용하는 구현

두 구현은 같은 component API와 design token을 사용했다. Recharts는 초기 80%를 더 빨리 만들었지만, 나머지 20%의 custom shape, tooltip, label에는 결국 별도 SVG 코드가 필요했다. 프로젝트의 React stack에서는 entrance animation이 멈춰 animation을 끄는 우회책도 필요했다.

반면 primitive 구현은 library가 rendering과 interaction 방식을 결정하지 않으므로 design, animation, crosshair tooltip, legend filtering을 요구사항에 맞게 구현할 수 있었다. 저자는 이 경험을 통해 “library가 해결한 것을 직접 만들지 않는다”는 기존 원칙의 경제적 전제가 달라졌다고 본다.

## High-level abstraction은 선불로 제공된 구현 노동이다

High-level abstraction에는 axis tick 계산, cursor를 따르는 tooltip, series를 전환하는 legend처럼 누군가 이미 수행한 구현 노동이 들어 있다. 사용자는 package를 즉시 설치하는 대신 library가 정한 rendering, styling, behavior를 받아들인다.

요구사항이 library의 happy path에 있을 때 이 거래는 매우 유리하다. 그러나 요구사항이 벗어나면 팀은 다음 비용을 다시 지불한다.

- wrapper component
- style patch
- escape hatch용 prop
- custom rendering code
- 지원되지 않는 동작을 위한 workaround

High-level library가 오랫동안 기본 선택이었던 이유는 추상화 자체가 언제나 우월해서가 아니라 **사람의 구현 시간이 가장 희소한 자원**이었기 때문이다. 수주의 직접 구현과 몇 시간의 문서 학습을 비교하면 library의 제약을 받아들이는 것이 합리적이었다.

## Agent가 abstraction의 손익분기점을 옮긴다

Agentic coding은 구현 계층을 작성하고 유지하는 비용을 낮춘다. 따라서 합리적인 선택은 모든 것을 직접 작성하는 방향이 아니라 다음 구조로 이동한다.

1. DOM, SVG, SQL, HTTP 또는 `d3-scale`, `date-fns`, `zod` 같은 primitive를 사용한다.
2. 제품 요구사항을 담은 수백 줄 정도의 얇은 custom layer를 만든다.
3. 팀이 그 계층의 코드와 변경 책임을 소유한다.

저자의 chart 사례에서는 D3의 scale·shape module이 계산을 맡고 React가 SVG를 rendering하며 프로젝트의 design token을 처음부터 적용했다. Framework의 release와 지원을 기다리거나 내부 동작을 우회하는 대신, design이 바뀌면 팀이 직접 계층을 바꾼다.

이 방식은 upgrade treadmill과 framework의 opinion을 줄이고 코드를 기존 codebase의 관례에 맞출 수 있다. 그러나 문서화된 pattern과 review가 없으면 custom layer도 다른 미관리 코드처럼 빠르게 부채가 된다. Agentic workflow는 계층을 처음 작성할 때뿐 아니라 일관되게 유지할 때도 필요하다.

## Primitive는 dependency가 없다는 뜻이 아니다

핵심 구분은 **library 대 무의존성**이 아니라 **unopinionated primitive 대 opinionated framework**다.

- Primitive는 값을 계산하지만 결과를 어떻게 표현할지는 정하지 않는다. 예를 들어 scale은 숫자를 pixel로 바꾸지만 rendering, animation, interaction은 소유하지 않는다.
- Framework는 rendering, animation lifecycle, tooltip behavior를 소유하고 사용자가 configuration prop으로 협상하게 한다.

따라서 이미 잘 해결된 복잡한 문제까지 다시 생성해서는 안 된다. 날짜 연산, 색상 보간, schema validation, floating element positioning에는 까다로운 edge case가 축적되어 있다. 이런 문제를 푸는 안정적인 primitive는 유지할 가치가 높은 dependency다.

팀이 소유할 후보는 제품 정체성을 직접 담는 부분이다.

- rendering
- interaction
- behavior

## High-level library가 계속 유리한 경우

### Agentic workflow와 판단 역량이 없는 팀

Primitive에 베팅하려면 agent가 만든 결과를 검토하고 유지할 능력이 필요하다. Agent는 작성 비용을 낮출 뿐 이해 비용을 없애지 않는다. 저자가 실험 결과를 판단할 수 있었던 것도 D3의 scale과 shape generator, 올바른 결과의 기준을 이미 알았기 때문이다.

### 요구사항이 library의 happy path에 있는 경우

기본 style의 내부 dashboard처럼 commodity UI에는 Recharts 같은 library가 빠르고 충분하다. Agent를 사용할 수 있다는 이유만으로 이미 제공되는 기능을 다시 만드는 것은 불필요한 소유 비용을 만든다.

### 축적된 edge case와 접근성이 중요한 경우

Combobox, date picker, modal의 focus management처럼 screen reader와 keyboard 검증이 깊게 축적된 component는 성숙한 library의 이점이 크다. 인기 library는 수많은 프로젝트가 edge case를 발견하고 community가 수정하지만 custom layer는 한 팀만 검증한다.

### 유지보수 책임을 감당할 수 없는 경우

직접 소유하는 모든 줄은 향후 변경과 장애 대응 대상이다. 초기 생성 속도만 보고 총비용을 판단해서는 안 된다.

## Library 선택을 위한 판단 기준

Library 선택의 기존 원칙은 그대로다. 요구사항이 library의 happy path에 가까울수록 high-level library가 유리하고, custom 요구가 많을수록 primitive가 유리하다. Agentic coding은 이 원칙을 없애지 않고 **두 접근의 손익분기점을 primitive 쪽으로 크게 옮긴다.**

의사결정할 때는 다음 질문을 사용할 수 있다.

1. 요구사항이 library의 기본 rendering·interaction·behavior에서 얼마나 벗어나는가?
2. Library를 선택하면 custom code와 workaround가 결국 얼마나 필요한가?
3. 제품 고유의 동작과 범용적으로 해결된 어려운 문제를 구분했는가?
4. 팀이 agent 산출물의 정확성과 품질을 판단할 domain knowledge를 갖고 있는가?
5. Custom layer의 pattern, review, test와 장기 유지보수 책임을 감당할 수 있는가?

과거에는 가장 높은 수준의 합리적인 abstraction을 선택하는 것이 안전한 기본값이었다. 구현 노동이 저렴해지는 환경에서는 high-level library가 실제로 무엇을 절약하는지 다시 계산해야 한다. 저자는 앞으로 중요한 계층이 설치한 framework가 아니라 **primitive 위에 팀이 직접 소유한 얇은 계층**이 될 가능성을 제시한다.
