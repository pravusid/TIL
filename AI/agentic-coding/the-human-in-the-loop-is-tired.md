---
title: 루프 안의 인간은 지쳤다
original_title: The Human-in-the-Loop is Tired
source: https://pydantic.dev/articles/the-human-in-the-loop-is-tired
related_sources:
  - https://news.hada.io/topic?id=31546
published: 2026-02-18
created: 2026-08-30
tags:
  - ai
  - agentic-coding
  - human-in-the-loop
  - developer-experience
  - burnout
---

# 루프 안의 인간은 지쳤다

> [!abstract] TL;DR
>
> - **출처 URL:** [Pydantic 원문](https://pydantic.dev/articles/the-human-in-the-loop-is-tired), [GeekNews 요약·댓글](https://news.hada.io/topic?id=31546)
> - **원문 날짜·기준 버전:** 원문 metadata 기준 **2026-02-18** 공개 글이다. 특정 model·제품 버전보다 당시의 LLM-assisted programming 경험을 다룬다.
> - **주제:** AI coding이 생산량을 늘리는 동시에 사람에게 review·감독·방향 수정 부담을 집중시켜 만드는 피로와 개발자 경험의 변화.
> - **핵심 결론:** 시작할 수 있는 작업은 크게 늘어도 신중하게 끝낼 수 있는 작업량은 사람의 attention과 engineering judgment에 묶인다. 희소 자원은 code generation이 아니라 일관된 의도, taste, architecture 판단을 유지하는 인간의 능력이다.
> - **적용 조건:** 여러 coding-agent session이나 AI 생성 PR을 운영하면서 사람이 최종 quality gate가 되는 팀에 특히 적용된다. 깊이 이해한 domain, 작은 작업 수, 명확한 검증에서는 AI가 효과적이지만, 전문성이 얕거나 병렬 작업이 많으면 그럴듯한 오류와 supervision fatigue가 커진다.

> [!note] 확인 범위
> Pydantic 원문과 GeekNews 본문·댓글을 확인했다. 댓글은 상반된 사용 경험과 반복된 실무 조언을 중심으로 요약했다.

## 유용성과 불안정성은 동시에 존재한다

글은 LLM programming이 실제로 유용하다는 점을 부정하지 않는다. 문제는 model이 빠르게 만드는 그럴듯한 결과와 사람이 겪는 개발 경험 사이의 간극이다.

Model은 복잡한 변경 전체에서 하나의 의도를 안정적으로 유지하지 못할 수 있다. 계획을 자세히 써도 존재하지 않는 component를 만들거나 architecture 결정을 중간에 잊는다. 결과물은 대부분 맞아 보이기 때문에 사람은 대량의 output에서 미묘한 불일치를 계속 찾아야 한다.

Pydantic AI 유지보수자가 다른 사람의 AI가 밤새 만든 PR 약 30개를 아침마다 판단해야 했다는 사례는 이 구조를 압축해서 보여준다. Review까지 AI에 맡길 수 있지만, 그러면 사람이 system을 이해하고 책임지는 지점이 더 흐려진다.

## 시작은 병렬화되지만 완료는 병렬화되지 않는다

Coding agent는 여러 session에서 동시에 작업을 시작할 수 있다. 그러나 각 결과를 production 수준으로 끝내려면 사람이 다음을 수행해야 한다.

- 변경 의도와 실제 diff를 비교한다.
- 기존 architecture와의 일관성을 확인한다.
- 그럴듯하지만 틀린 가정을 찾는다.
- trade-off를 판단한다.
- 수정 방향을 다시 전달한다.

따라서 시작할 수 있는 작업 수는 급증하지만 **신중하게 완료할 수 있는 작업 수**는 사람의 brain과 attention에 묶인다. Session을 늘리면 throughput보다 context switching과 unfinished work가 더 빠르게 늘 수 있다.

AI가 시간을 절약해도 조직과 개인은 쉬기보다 “prompt 하나만 더”, “feature 하나만 더”를 선택하기 쉽다. 생산성 향상이 업무량 감소가 아니라 업무 강도 증가로 이어질 수 있다.

## 인간의 reward function이 고장 난다

수작업 coding에는 작은 보상이 있었다.

- 어려운 logic을 이해한다.
- 해결책을 머릿속에서 구성한다.
- compile과 test가 통과한다.
- code structure를 직접 통제한다.
- 동료와 문제를 풀고 배움을 공유한다.

LLM은 이런 만족스러운 작업 일부를 자동화하고 사람에게 review와 supervision을 남긴다. 만족을 주던 부분은 줄고 인지 부하는 커진다. 때로는 훌륭하고 때로는 형편없는 output이 나오는 가변적 보상은 session을 계속 확인하게 만들면서도 통제감을 약화한다.

이 문제는 개인이 AI 사용에 적응하지 못한 결함이 아니라 **developer experience와 feedback loop의 설계 문제**다. 생산성이 높아도 지속 가능성과 만족도가 떨어질 수 있다.

## 협업이 prompt로 대체되면 고립이 커진다

동료에게 질문하고 함께 문제를 말로 풀며 작은 성공을 공유하던 순간이 machine과의 대화로 대체될 수 있다. 기존 협업 문화가 약한 팀에서는 AI 도입이 communication을 더 위축시킨다.

사람이 쓴 code review에는 기술적 타당성뿐 아니라 학습, 관계, 팀의 공통 이해가 축적된다. AI output review는 감정적 조율이 적어 편할 수 있지만, 반대편에서 성장하는 사람이 없고 작성 과정의 mental model도 공유되지 않는다.

따라서 팀은 AI를 개인 생산성 도구로만 배포하지 말고 다음을 의도적으로 보존해야 한다.

- architecture와 trade-off를 사람이 함께 논의하는 시간
- 중요한 변경의 shared mental model
- review를 통한 mentorship
- 직접 coding할 수 있는 선택권
- session 수와 동시 작업량의 제한

## 전문성은 줄어들기보다 quality gate로 이동한다

누구나 compile되는 code와 그럴듯한 UI를 빠르게 만들 수 있을수록 차별점은 다음으로 이동한다.

- taste와 nuance
- 성숙한 architecture 판단
- domain에서 축적한 비주류 결정
- 결과가 실제로 맞는지 판별하는 능력
- system 전체의 일관된 vision

사람이 깊이 이해한 domain에서는 빠르게 model을 바로잡을 수 있다. 전문성이 얕은 domain에서는 결과의 정확성과 그럴듯함을 구분하기 어렵다. AI는 빈틈을 자신감 있게 채우므로 code generation 속도가 blast radius를 키울 수 있다.

원문은 과거 반응형 web design 전환을 비유로 든다. 정밀한 pixel 통제는 줄었지만 proportion, hierarchy, system design 능력은 더 중요해졌다. AI coding에서도 모든 code를 직접 작성하는 능력보다 system, adaptation, uncertainty를 다루는 역량이 중요해질 수 있다.

## 암묵적 판단을 실행 가능한 기준으로 증류한다

글은 적응 방법으로 전문성을 포기하지 않고 workflow에 encoding하는 방식을 제시한다.

- 복잡한 계획에는 별도 session으로 **pre-mortem**을 수행한다.
- 계획이 실패했다고 가정하고 놓친 specification과 architecture 위험을 찾는다.
- 과거 code review comment에서 반복된 engineering rule을 추출해 `AGENTS.md` 같은 지침으로 만든다.
- Team의 quality 기준을 test, lint, skill, checklist에 넣는다.
- 자동화할 원칙과 사람이 직접 판단할 taste를 구분한다.

이 작업은 사람의 판단을 없애는 것이 아니라 반복 가능한 부분을 증류해 attention을 어려운 판단에 남기는 일이다.

## 지속 가능한 사용 방식

원문과 댓글에서 공통으로 나타난 실천은 다음과 같다.

1. 한 번에 열어 두는 agent session 수를 제한한다.
2. 큰 변경 전에 사람이 architecture와 주요 결정을 구체화한다.
3. 한 agent에는 한 작업을 맡기고 단계별 결과를 확인한다.
4. 이해하기 어려운 부분은 바로 refactor하고 통제감을 회복한다.
5. 즐겁거나 명확한 작업은 사람이 직접 coding한다.
6. 결과를 검증할 수 없는 domain에서는 자율성을 낮춘다.
7. Review 부담을 throughput 계획에 명시적으로 포함한다.
8. AI가 생성한 작업량이 사람의 attention budget을 넘지 않게 한다.

Human-in-the-loop를 단순한 승인 button으로 두면 사람은 잘못됐을 때만 책임지는 **human on the hook**이 된다. 사람에게 실제 결정권, 이해할 시간, 작업량을 줄일 권한이 있어야 한다.

## 댓글에서 나타난 상반된 경험

GeekNews가 옮긴 Hacker News 논의에는 같은 도구를 두고 다른 경험이 나타난다.

- 일부 개발자는 제품을 만드는 데서 동기를 얻기 때문에 AI가 구현을 줄여도 만족도가 높아졌다고 말한다.
- 일부는 AI를 autonomous agent가 아니라 code generator로 제한하고, 계획과 단계별 review에 계속 참여하면 통제감을 유지할 수 있다고 말한다.
- 병렬 session은 두 개를 넘으면 context switching 비용이 급격히 커진다는 경험이 반복됐다.
- LLM output을 고치는 일보다 직접 coding이 빠른 숙련 개발자도 있으며, 특히 code typing은 원래 병목이 아니었다고 지적한다.
- DevOps처럼 원래 API와 환경을 탐색하며 시행착오가 많은 작업에서는 LLM이 특히 유용하다는 의견이 있다.
- AI가 self-test loop를 만들고 실제 system을 움직이는 과정 자체에서 새로운 만족을 얻는 사람도 있다.

이 차이는 보편적인 최적 workflow가 없다는 뜻이다. 작업 유형, domain expertise, 동기, 팀 문화, review capacity에 따라 자동화 수준을 조정해야 한다.

## 희소 자원은 인간의 attention이다

Software engineering이 사라지지 않더라도 직무와 팀 규모는 재편될 수 있다. Code 작성 비용이 낮아지면서 이전에는 가려졌던 실제 병목이 드러난다.

- 무엇을 만들지 결정하는 능력
- 올바른 결과를 판별하는 engineering judgment
- 여러 변경에서 일관된 architecture를 유지하는 능력
- 책임을 질 수 있을 만큼 system을 이해하는 능력
- 지속해서 집중할 수 있는 human attention

Agent 수와 생성량을 늘리는 것만으로 이 자원은 늘어나지 않는다. 지속 가능한 AI coding은 model throughput보다 사람의 attention budget을 먼저 설계해야 한다.
