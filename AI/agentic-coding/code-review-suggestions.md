---
title: 코드리뷰를 위한 제안들
source: 'https://x.com/mattpocockuk/status/2096666329495257563'
published: 2026-09-06
reviewed: 2026-09-13
tags:
  - ai
  - agentic-coding
  - code-review
---

# 코드리뷰를 위한 제안들

> [!abstract] TLDR
>
> - **출처 URL:** [Matt Pocock의 게시물](https://x.com/mattpocockuk/status/2096666329495257563)과 thread, 관련 게시물 및 공개 구현
> - **원문 날짜·기준 버전:** 원 게시물은 **2026-09-06**에 공개됐으며, 관련 자료는 **2026-09-13** 기준으로 확인했다.
> - **주제:** AI가 작성한 PR을 사람이 효율적이고 검증 가능하게 review하는 방법
> - **핵심 결론:** AI가 **변경을 이해시키는 자료 + 실행 가능한 검증 증거 + 독립 리뷰 결과**를 준비하고, 사람은 고위험 지점과 reviewer 간 disagreement를 판단한다.
> - **적용 조건:** 작은 PR, 명시된 acceptance criteria, 재실행 가능한 deterministic check가 전제다. AI review는 merge-blocking gate가 아니라 사람의 판단 순서를 돕는 advisory로 사용한다.

> [!note] 확인 범위
> X 원문에서 노출된 thread, 검색 가능한 thread mirror, 연결된 공개 저장소·skill·작성자의 workflow를 확인했다. 생성된 설명과 커뮤니티 경험담은 검증 증거와 구분했으며, 공개 실험 수치는 해당 저장소가 보고한 자체 측정값으로 한정한다.

## 변경을 설명하지 말고 검산하기 쉽게 보여주기

- PR에 목적과 observable effect, 핵심 decision, 변경 전후의 구조를 담은 **Reviewer Pack**을 붙인다.
- 변경 성격에 맞는 가장 작은 표현을 선택한다. [HumanLayer의 `show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md)는 pseudocode, call tree, component/file tree, before/after diff, Mermaid 중 필요한 것만 사용한다.
- [PR Lens](https://github.com/coldteadotai/pr-lens)는 architecture blast radius와 runtime/data flow를 PR 안의 단계별 walkthrough로 표현한다. reviewer가 여러 파일을 오가며 시스템에서 변경이 차지하는 위치를 재구성하는 비용을 줄이는 접근이다.
- 생성된 설명과 diagram은 **projection이지 proof가 아니다**. 누락되거나 잘못 요약될 수 있으므로 code, spec, 실행 결과를 정본으로 남긴다.

## 검증 기준과 증거를 PR의 일부로 만들기

- [Chen Cheng의 제안](https://instalker.org/SwimmingLiudev)처럼 재현 절차, 실제 실행한 test 명령과 log, screenshot/video, design decision, reviewer가 다시 실행할 절차, 사전 AI review 결과를 함께 제공한다.
- [Kaito의 제안](https://www.sotwe.com/cu30rry_?lang=en)처럼 먼저 **무엇을 통과하면 검증된 것으로 볼지** acceptance criteria를 정하고, 각 기준과 실행 결과를 대응시킨 verification ledger를 만든다.
- UI 변경처럼 observable behavior가 중요한 경우에는 [Damien Tanner의 `demo-video` skill](https://gist.github.com/dctanner/ee7fe7997bba0efbca49b8c0bdc1936a)처럼 browser screenshot과 narration으로 demo를 만들 수 있다. 모든 PR의 기본값이 아니라 상호작용을 code만으로 재구성하기 어려울 때 사용한다.
- Mermaid나 TDD라는 형식 자체를 통과 신호로 보지 않는다. diagram은 이해를 돕고 TDD evidence는 선택한 test의 실행을 보일 뿐, correctness나 빠진 경로까지 보장하지는 않는다.

## 작성자와 분리된 관점으로 리뷰하기

- [AiDevGuy의 thread 답변](https://zamantika.com/leegmoore/status/2096721280854597748)은 functional spec과 technical design을 기준으로 standards, performance, architecture 등 역할이 다른 reviewer를 병렬 실행하고, synthesis 과정에서 model 간 disagreement를 사람이 확인하는 방식을 제안한다.
- 여러 agent에게 같은 질문을 반복하기보다 변경에 필요한 축을 선택한다. 예: `Spec / Standards·Architecture / Correctness·Regression / Security / Tests`.
- [Matt Pocock의 `code-review`](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)는 Standards와 Spec을 서로 다른 context에서 검토하고 결과를 합산하지 않는다. 깨끗하게 작성했지만 잘못된 기능과, 요구사항은 만족하지만 저장소 규칙을 훼손한 변경이 서로 가려지지 않게 한다.
- 중요 변경은 `Author agent → fresh context 또는 다른 model family의 reviewer → Author 수정 → reviewer 재검증`으로 분리한다. [Marvin Aziz의 workflow](https://marvinaziz.de/blog/how-i-ship-without-reading-code)는 deterministic check를 먼저 실행한 뒤 다른 model/harness의 review를 gate로 사용한다.
- synthesis는 단순 투표가 아니라 `dedupe → 실제 file/line 확인 → false positive 제거 → severity 분류 → disagreement 표시` 순서로 수행한다. [review-council](https://github.com/yeameen/claude-code-review-council)은 intent를 받은 전문 reviewer들과 anchoring을 줄이기 위해 intent 없이 diff만 보는 reviewer를 함께 둔다.

## 변경 단위와 사람의 판단 범위 줄이기

- PR은 spec을 만족하는 **smallest safe diff**로 나눈다. 작은 단위는 spec과 diff의 대응을 명확하게 하고, 문제를 발견한 뒤 되돌리거나 질문하는 비용을 줄인다.
- [Matt의 관련 게시물](https://x.com/mattpocockuk/status/2094500508224409852)은 LOC와 cyclomatic complexity를 함께 줄이는 review pass를 제안한다. 다만 LOC 같은 단일 수치를 목표로 삼으면 code golf로 흐를 수 있으므로, 목표는 줄 수가 아니라 불필요한 abstraction과 변경 범위를 줄이는 것이다.

## 다중 AI review의 한계

- [Code-Review-Loop의 자체 실험](https://github.com/Loop-Suite/Code-Review-Loop/blob/main/README.md)에서는 한 production repository에서 multi-lens pipeline의 recall이 `0.816`으로 single-lens의 `0.395`보다 높았다. 그러나 다른 repository에서는 recall `0.444`, precision `0.222`로 떨어졌고, 같은 diff를 두 번 실행한 12건 중 6건이 catch/miss 사이에서 바뀌었다.
- model이 보고한 confidence와 실제 correctness의 상관관계도 약했다. 따라서 AI review는 merge-blocking gate가 아니라 사람이 먼저 볼 위치를 정하는 advisory로 사용한다.
- 강한 신호는 self-reported confidence가 아니라 **여러 독립 reviewer의 동일 지적 + 검증된 file/line + test 또는 reproduction으로 확인된 결과**다. deterministic CI와 최종 merge 판단은 사람이 소유한다.

## 권장 workflow

1. Spec과 acceptance criteria를 먼저 정하고 smallest safe diff로 구현한다.
2. 구현 agent가 Reviewer Pack과 Verification Pack을 생성한다.
3. lint, typecheck, test, contract/security check처럼 deterministic check를 먼저 실행한다.
4. 작성 context와 분리된 reviewer를 변경 위험에 맞는 축으로 실행한다.
5. synthesis에서 인용 위치와 재현 가능성을 확인하고 disagreement를 남긴다.
6. 사람은 blast radius, behavioral evidence, P0/P1 finding, disagreement부터 판단한다.
7. 수정 후 reviewer를 다시 실행하되 iteration cap을 두고, 최종 merge는 CI와 human judgment에 맡긴다.
