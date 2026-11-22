---
title: 전환점에 선 소프트웨어 엔지니어링
original_title: Software engineering at the tipping point
source: https://www.youtube.com/watch?v=2n41YjR5QfU
author:
  - "[[Google for Developers]]"
speaker: Adam Bender
published: 2026-05-22
created: 2026-08-30
tags:
  - ai
  - agentic-coding
  - software-engineering
  - systems-thinking
---

# 전환점에 선 소프트웨어 엔지니어링

> [!abstract] TL;DR
>
> - **출처 URL:** [Google for Developers 발표 영상](https://www.youtube.com/watch?v=2n41YjR5QfU)
> - **원문 날짜·기준 버전:** 제공된 metadata 기준 **2026-05-22** 공개된 **Google I/O 2026** 발표이며, 제공된 **39분 28초 분량 transcript**를 기준으로 정리했다.
> - **주제:** systems thinking과 software ecology를 통해 AI 기반 개발이 developer ecosystem 전체에 미치는 영향을 분석한다.
> - **핵심 결론:** AI는 코드 작성만 빠르게 하는 도구가 아니라 기존 조직·기술 시스템을 증폭하는 요인이다. 코드 생산량이 10배가 되면 build, test, version control, code review, release, rollback, 비용, 사람의 attention 같은 연결된 요소가 함께 압박받는다. 조직은 개별 도구가 아니라 ecosystem 전체의 capacity, validation, isolation, abstraction과 사회적 계약을 다시 설계해야 한다.
> - **적용 조건:** production software를 지속해서 개발·운영하는 조직에 적용한다. 발표의 `10x`·`100x` 수치는 확정된 생산성 예측이 아니라 시스템의 한계와 2차 효과를 찾기 위한 사고 실험이다. Google의 사례도 그대로 복제할 모범 답안이 아니라 조직마다 다른 trade-off를 살피기 위한 사례다.

> [!note] 확인 범위
> 사용자가 제공한 영상 metadata와 transcript만을 기준으로 정리했다. 영상 화면, 외부 DORA 보고서, 발표에서 언급한 수치의 원자료는 별도로 확인하지 않았다.

## Software ecology와 systems thinking

발표자는 **software ecology**를 “소프트웨어를 생산하는 socio-technical ecosystem을 총체적으로 연구하는 것”으로 정의한다. 이 관점은 도구와 코드뿐 아니라 사람, 조직 구조, 문화, incentive, business constraint까지 하나의 시스템으로 본다.

핵심 개념은 다음과 같다.

- **System:** 서로 연결된 요소가 규칙에 따라 작동해 하나의 전체를 이룬다.
- **Ecosystem:** 상호 의존하는 행위자와 환경이 함께 진화하며, 분산된 agency와 emergent behavior를 보이는 dynamic network다.
- **Complex Adaptive System(CAS):** 시간이 지나면서 학습하고 성장하며 변한다.
- **Emergent property:** 개별 요소만 봐서는 알 수 없고 요소가 연결된 전체에서만 나타나는 성질이다.
- **Socio-technical system:** 사람과 기술이 함께 구성하는 시스템이다.

소프트웨어 개발 조직은 대표적인 socio-technical ecosystem이다. Conway's law가 보여주듯 조직의 communication structure는 만들어지는 기술 구조에 반영된다. 조직의 가치와 문화도 같은 역할을 한다. 실제 결과물은 조직이 말로 내세우는 가치보다 **보상하고 장려하는 행동**을 반영한다.

## Google 사례: 문화와 기술이 함께 만든 shared fate

발표자는 Google의 developer ecosystem을 보편적인 모범 답안이 아니라 software ecology를 설명하는 사례로 사용한다. Google의 선택은 규모, 보안, 성능 등 Google이 처한 조건과 trade-off에서 나왔으므로 다른 조직이 그대로 복제해서는 안 된다.

Google의 문화적 지향에는 다음 요소가 있다.

- engineering-led decision making
- 문서와 코드의 transparency
- 동료를 돕는 문화
- 평가보다 mentorship로 보는 code review
- standardization과 continuous improvement
- blameless postmortem
- heroics보다 sustainability, toil보다 automation

기술적 환경에는 다음 요소가 있다.

- monolithic repository와 trunk-based development
- source 기반 build와 universal build toolchain
- 전사 test automation platform과 공통 build 상태 신호
- uniform compute environment
- opinionated framework와 소수의 core language

이 문화와 기술은 **shared fate**를 만든다. shared fate는 ecosystem과 구성 요소가 얼마나 단단히 연결되어 있는지를 뜻한다. Google의 monorepo에서는 한 곳의 security patch가 많은 application에 빠르게 반영될 수 있다. 반대로 production에서는 한 service나 cluster의 장애가 전체로 번지는 shared fate를 피해야 한다. 따라서 shared fate 자체는 선악이 아니라 의도적으로 배치해야 하는 trade-off다.

### Large-scale change는 ecosystem 전체의 emergent property다

Google에서는 한 개발자가 보지 못한 수백만 줄의 코드까지 자동으로 바꾸는 large-scale change를 오래전부터 수행해 왔다. 이 능력은 특정 도구 하나에서 나오지 않는다. 다음 조건이 함께 연결되어야 가능하다.

- 광범위한 testing culture
- 하나의 test platform
- 공통 build tool
- 표준 library
- 표준화된 code review
- monorepo의 transparency
- automation over toil이라는 문화

발표자는 모든 조직에 이와 같은 고유한 emergent property가 있다고 말한다. 조직은 자신이 내린 선택의 constellation과 실제 trade-off를 살펴야 자신의 ecosystem이 무엇에 최적화되어 있는지 알 수 있다.

## AI-first ecosystem은 기존 시스템 위에서 전환해야 한다

대부분의 조직은 AI-first developer ecosystem을 greenfield로 만들 수 없다. 현재 software를 계속 제공하면서 기존 ecosystem의 거의 모든 요소를 바꿔야 한다. 발표자는 먼저 현재 상태를 다음 질문으로 파악하라고 제안한다.

- 기술 요소와 사회적 요소를 모두 map으로 그릴 수 있는가?
- 조직 구성원도 ecosystem을 같은 방식으로 이해하는가?
- 강점, 약점, bottleneck, constraint, optionality는 무엇인가?
- 어떤 emergent property가 나타나는가?
- 활동량이 18개월 안에 10~15배가 되면 무엇이 가장 먼저 깨지는가?

`10x`는 코드 생성 속도와 engineering 속도가 같다는 뜻이 아니다. 발표자는 “engineering은 시간에 걸쳐 적분된 programming”이라는 Google의 표현을 인용한다. 코드 생성이 빨라져도 고객에게 지속 가능한 가치를 전달하려면 주변 engineering system이 그 속도를 감당해야 한다.

## 10배의 활동량이 만드는 systemic pressure

### Source code와 build

코드 작성이 빨라지면 code volume도 늘어날 수 있다. “Software is a liability”라는 관점에서 코드 10배는 유지할 liability도 10배가 될 수 있음을 뜻한다. 조직은 token을 배포하는 데 그치지 말고 engineering practice를 문서화하고 구성원을 재교육해야 한다.

더 많은 코드는 compile time과 compute cost를 늘린다. Agent가 반복해서 build하면 binary 크기뿐 아니라 build 횟수도 증가한다. Monolith에서는 compile 가능한 binary의 크기가 한계가 되고, microservice 환경에서는 service 수와 network traffic이 한계가 될 수 있다. 구조가 달라도 scale의 영향에서는 벗어날 수 없다.

Agent는 장기 유지보수보다 당장 쓰기 쉬운 코드를 만들 가능성이 있다. 조직은 decoupling, component reuse, framework standardization을 agent가 따를 수 있는 skill과 abstraction으로 제공해야 한다.

### Code review와 intellectual control

코드가 10배가 되면 change가 10배 커지거나 change 수가 10배가 된다. 사람 reviewer는 그 속도를 지속할 수 없고, 병목이 되지 않으려고 review를 약화할 수 있다. AI review가 일부를 보완해도 문제가 남는다.

사람이 코드를 직접 작성하지 않고 review에도 충분히 attention을 쓰지 않으면 codebase의 변화를 이해하는 사람이 사라진다. 따라서 code review의 핵심 문제는 throughput만이 아니라 **누가 codebase에 대한 intellectual control을 유지하는가**다.

### Token economics

Token은 scale에서 실제 비용이다. 조직은 누가 어디에 token을 쓰는지 관찰하고, 예산이 부족할 때 어떤 workload를 우선할지 결정할 수 있어야 한다. 특히 rollback 같은 안전 절차를 agent capacity나 남은 token budget에 의존시키면 안 된다.

### Test와 version control

Agent는 feedback을 얻기 위해 test를 자주 실행한다. Commit과 codebase가 각각 10배로 늘면 test workload는 단순히 10배에 그치지 않을 수 있다. 발표자는 Google에서 dependency graph가 codebase 크기에 대해 선형이 아니라 제곱으로 커지는 경향을 보았다고 말하며, test 실행량이 100배 이상이 될 가능성을 제시한다.

Version control은 속도보다 consistency, ordering, complete history에 최적화되어 있다. Commit rate가 급증하면 평소에는 보이지 않던 throughput 한계가 드러난다. Repository를 잘게 나누는 전략도 repository 수가 수백·수천 개가 되면 coordination이라는 다른 문제를 만든다.

## Capacity를 넘어선 2차 효과

### Validation 전략의 변화

Code와 service가 늘수록 integration test의 중요성이 커진다. 그러나 test가 수백만 개가 되고 test infrastructure 자체의 reliability가 완전하지 않다면 “모든 Boolean이 green이어야 배포한다”는 조건을 계속 유지하기 어렵다. 조직은 전체를 무조건 실행하는 대신 위험에 따라 실행할 test를 고르는 statistical validation 전략을 검토해야 한다.

### 초대형 change와 edit war

Agent는 language나 framework를 가로지르는 초대형 refactoring을 쉽게 시도할 수 있다. 조직에는 수만~수백만 줄 규모 change 사이의 merge conflict를 처리하는 workflow와 social contract가 필요하다. 여러 agent가 서로의 수정을 되돌리는 edit war도 token과 시간을 낭비한다.

### Release와 rollback

더 많은 코드는 더 자주 release하거나 더 큰 change로 묶어야 한다. 큰 change는 위험하지만 release 빈도를 끝없이 높여도 가치가 계속 증가하지는 않는다. 조직은 적절한 빈도를 찾아야 한다.

Rollback은 보통 문제를 감지하는 속도보다 release가 느리기 때문에 작동한다. Release가 detection보다 빨라지면 문제가 발견될 때까지 여러 change가 겹치므로 단순 rollback이 어려워진다. Delivery 속도만 최적화하지 말고 detection과 rollback을 같은 시스템으로 봐야 한다.

### Internal API와 data

Agent는 접근 가능한 API와 data를 발견하면 사용한다. 따라서 모든 internal API가 사실상 public API가 된 것처럼 인증, 권한, schema, stability를 강화해야 한다. Agent가 접근해서는 안 되는 data는 애초에 접근할 수 없게 만들어야 한다.

### Jevons paradox와 도구 파편화

자원이 싸고 효율적으로 변하면 소비는 오히려 늘어난다는 Jevons paradox가 token 사용에도 나타난다. 이전에는 보이지 않던 productivity work가 token 비용으로 드러나며 조직의 행동을 바꾼다.

“모두가 builder”가 되면 각 구성원이 기존 internal tool을 자기 방식으로 대체할 수 있다. 공통 data substrate와 유지보수 책임이 없으면 도구 파편화가 조직의 social fabric을 약화한다.

### 경험과 human attention

경험이 적은 개발자가 수십 개 agent를 지휘하면 생산 능력의 blast radius는 커지지만 판단력과 intuition은 같은 속도로 자라지 않는다. 조직은 10년의 경험을 단기간에 대체할 수 있다고 가정하지 말고 mentorship와 guardrail을 설계해야 한다.

Human attention은 가장 희소한 자원이다. 과거에는 사람이 살필 수 있는 양보다 더 많은 문제를 만들기 어려웠지만 agent는 그 한계를 없앤다. Agent 수를 늘리는 것보다 어떤 신호에 사람이 집중해야 하는지를 정하는 attention management가 중요하다.

## AI는 방향이 아니라 크기를 증폭한다

발표자는 DORA의 관찰을 인용해 **AI가 amplifier로 작동한다**고 설명한다. AI는 test, documentation, code뿐 아니라 confusion도 늘린다. Amplification은 방향이 아니라 magnitude이므로, AI가 좋은 결과를 자동으로 선택하지 않는다.

좋은 fundamentals를 가진 팀은 증폭을 유용한 방향으로 보낼 수 있다. 반대로 약한 practice도 함께 증폭된다. 조직은 다음 기반을 먼저 점검해야 한다.

- decision-making culture
- technical strategy와 developer productivity
- collaboration
- security posture
- code health
- release hygiene
- reliability

## 준비해야 할 네 가지 기반

발표자는 AI 전환기에 우선 준비할 기반을 네 가지로 정리한다.

1. **Capacity:** AI, build, test, storage, network에 쓸 수 있는 resource와 비용을 관찰한다.
2. **Validation:** 무엇을 어떤 confidence로 검증해야 안전하게 ship할 수 있는지 전략을 세운다.
3. **Isolation:** prototype과 실험용 code가 production과 수익 시스템에 영향을 주지 않도록 경계를 둔다.
4. **Abstraction:** library와 framework처럼 agent가 나쁜 선택을 하기 어렵게 만드는 좋은 선택지를 제공한다.

Engineering practice는 신성불가침이 아니다. 지켜야 할 것은 practice의 겉모양이 아니라 그 practice가 구현하던 **principle**이다. 조직은 “왜 이 방식으로 test하고 release하는가?”를 알아야 환경이 변할 때 다른 practice로 같은 principle을 구현할 수 있다.

## 두 질문으로 ecosystem을 분석한다

Systems analysis는 scale, 시간에 따른 효과, causality, 연결성, emergence, incentive, capacity, feedback loop, bottleneck을 살핀다. 발표자는 이를 두 질문으로 압축한다.

- **Why:** 현재 시스템이 왜 이렇게 구성되었는지 파고든다.
- **What if:** 기존 전제를 바꾸었을 때 전체 시스템이 어떻게 반응하는지 상상한다.

`Why`는 현재 ecosystem의 원리를 찾고, `What if`는 익숙한 practice가 더는 유효하지 않을 가능성을 시험한다.

## AI를 intellectual control 회복에 사용하기

발표자가 가장 우려하는 문제는 codebase가 커질 때 사람이 **intellectual control**, 즉 시스템을 추론할 능력을 유지할 수 있느냐다. 대규모 시스템은 이미 한 사람이 이해할 수 있는 크기를 넘었다. 팀원 모두에게 architecture diagram을 그리게 하면 서로 다른 그림이 나오는 현상이 이를 드러낸다.

AI는 코드 생성량을 늘리는 데만 쓸 수 있는 것이 아니다. Code, architecture, runtime data를 계속 반영하는 interactive architecture model을 만들고 다음과 같은 질문을 탐색하는 데 사용할 수 있다.

- 특정 지역으로 capacity를 옮기면 무엇이 달라지는가?
- User growth가 40% 증가하면 어디가 먼저 한계에 닿는가?
- 한 change가 system 전체에 어떤 영향을 미치는가?

이 용도는 “code machine을 더 빠르게 돌리는 방법”보다 “이미 만든 system을 더 깊이 이해하는 방법”에 초점을 둔다.

## 엔지니어의 역할

빠른 변화 속에서는 구성원이 서로 다른 속도로 적응한다. Workflow를 먼저 익힌 사람은 방법을 공유하고, senior engineer는 뒤처진 사람을 mentor해야 한다. Technical lead는 조직의 software engineering 방식이 어떻게 바뀌는지 직접 관여해야 한다. Software quality와 design을 중요하게 여기는 엔지니어는 이를 명시적으로 옹호해야 한다.

발표의 마지막 비유에서 기존 개발은 개별 나무를 돌보는 일에 가까웠지만, 앞으로의 개발은 숲 전체를 관리하는 일에 가까워진다. 숲은 나무 하나씩만 봐서는 관리할 수 없다. Systemic change는 모든 곳에서 동시에 일어나지만, 모든 요소가 연결되어 있기 때문에 작은 행동도 큰 leverage가 될 수 있다. Front-line engineer도 도구, workflow, practice, culture를 바꾸며 조직의 미래를 결정할 agency가 있다.
