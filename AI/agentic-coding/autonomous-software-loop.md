---
title: 사람은 첫 삽만 뜬다: 테스트까지 스스로 하는 소프트웨어 루프
original_title: 사람은 첫 삽만 뜹니다:테스트까지 스스로 하는 소프트웨어 루프
author: sungkimup
source: https://sungkimup.tistory.com/1
published: 2026-07-19
tags:
  - ai
  - agentic-coding
  - software-factory
  - loop-engineering
  - automated-qa
---

# 사람은 첫 삽만 뜬다: 테스트까지 스스로 하는 소프트웨어 루프

> [!abstract] TL;DR
>
> - **출처 URL:** [sungkimup 블로그 원문](https://sungkimup.tistory.com/1)
> - **원문 날짜·기준 버전:** **2026-07-19** 공개 글이다. 글에서 소개한 사례는 AI 검색 beta service의 **2026년 7월 QA cycle**이며, repository와 service 이름은 가명이다. Stack은 Rust(Rig)·Axum·React, agent model은 GPT-5.6·Fable 5(Claude)·Solar-Open2로 설명한다.
> - **주제:** 운영 신호 수집부터 issue, PR, review·merge, release·deploy, 배포 후 QA까지 이어지는 무인 software loop의 구성법.
> - **핵심 결론:** software factory를 닫힌 loop로 만들려면 자동 구현만으로는 부족하다. 실제 production을 사용자처럼 검증하는 black-box QA, 다음 agent가 읽을 완결된 issue, repository 내부의 deterministic test, 역할·권한 분리, 사람에게 이관하는 escalation 조건이 함께 필요하다.
> - **적용 조건:** 핵심 flow와 acceptance criteria를 기계적으로 검증할 수 있고, 배포·관측·권한 제어가 갖춰진 service에 단계적으로 적용한다. 보안 의심, 데이터 손상 가능성, 반복 실패처럼 위험이 큰 상황에는 사람이 개입해야 한다.

> [!note] 확인 범위
> 원문 본문과 공개 metadata를 기준으로 정리했다. 글은 실제 운영 사례라고 설명하지만 service·repository와 issue 식별 정보는 가명이며, 제시한 성과 수치와 agent 동작을 외부 자료로 별도 검증하지 않았다.

## 닫힌 software loop

원문이 제시한 loop는 다음 순서로 돈다.

1. 운영 중인 service에서 사람 feedback, error log, 자동 QA로 신호를 모은다.
2. 재현 절차, 원본 증거, 원인 가설, 수정 제안, acceptance criteria를 담은 issue를 등록한다.
3. PR agent가 issue를 읽고 code를 수정하며 acceptance criteria별 검증 결과를 남긴다.
4. 다른 agent가 diff, acceptance criteria, CI 결과를 대조해 review하고 merge한다.
5. release agent가 누적 변경을 검토해 tag를 만들고 CD pipeline이 배포한다.
6. 다음 QA cycle이 새 release를 production에서 다시 검사한다.

사람은 초기 architecture·규칙·guardrail을 만들고 예외를 처리한다. 배포가 다음 QA를 깨우기 때문에 배포는 loop의 끝이 아니라 다음 검증의 시작이다.

## 자동 QA가 필요한 이유

사람 feedback과 error log만 입력으로 사용하면 신고되지 않거나 exception을 내지 않는 결함을 놓친다. 원문의 사례에서는 scraper가 GitHub repository의 전체 star 수와 `N stars today`를 이어 붙여 `3171,478`처럼 표시했다. API는 성공했으므로 log만으로는 찾기 어렵지만, browser에서 숫자의 상식적 범위를 검사하는 QA agent는 이상을 감지할 수 있다.

QA agent는 Playwright로 production을 탐색하며 다음 항목을 확인한다.

- console error, network response code, JSON parsing
- 질문 전송부터 streaming 완료와 Markdown rendering까지의 핵심 E2E flow
- 화면에 표시한 숫자·날짜·문구의 상식적 타당성
- 새로고침, 이탈·복귀, 삭제 같은 상태 전이
- XSS escaping과 보안 header에 대한 smoke test
- 이전 issue의 수정 여부와 regression

매일 실행하기 전에 최근 24시간 안에 새 release가 있는지 확인한다. 새 release가 없으면 QA를 건너뛰어 비용과 중복 신호를 줄인다.

## Issue는 agent 사이의 계약이다

PR agent가 cold start 상태에서 issue 하나만 읽을 수 있으므로 issue 자체가 완결된 작업 지시서여야 한다. 원문은 다음 구조를 제안한다.

| 항목 | 내용 |
| --- | --- |
| 요약 | 무엇이 어디에서 왜 문제인지 한 문단으로 설명한다. |
| 재현 절차 | 번호를 매긴 단계와 가능한 경우 한 command 재현법을 적는다. |
| 증거 원문 | screenshot 요약 대신 API JSON, DOM snippet, response header처럼 기계가 읽을 원본을 붙인다. |
| 원인 분석 | 확신 수준을 표시한 가설과 근거를 제시한다. |
| 수정 제안 | 정답을 강제하지 않고 탐색 범위를 줄이는 방향을 제시한다. |
| Acceptance criteria | PR agent의 목표이자 review agent의 채점표가 될 검증 가능한 조건을 적는다. |

자동 QA는 open·closed issue를 먼저 검색해 중복을 막고, 재시도로 확인한 결함만 issue로 등록한다. 불확실한 관찰은 report에만 남긴다.

## 검증은 두 층으로 구성한다

Repository 내부에는 formatter, linter, unit test, frontend test, deterministic E2E처럼 한 command로 실행할 수 있는 검증이 필요하다. 이것은 PR의 gate이며, “수정한 대로 동작하는가”를 확인한다.

배포 후 black-box QA는 살아 있는 production을 사용자 관점에서 검사한다. 이것은 배포의 gate이며, “동작 결과가 실제로 말이 되는가”를 확인한다. 두 층을 함께 사용해야 code-level regression과 상식·통합 수준의 결함을 모두 다룰 수 있다.

## 역할과 권한을 분리한다

원문은 산출물을 만든 model이 그 산출물을 검증하지 않는다는 규칙을 둔다. 예를 들어 GPT-5.6이 PR을 작성하면 Fable 5가 review하고 Solar-Open2가 release를 판단한다. 이 교차 배치는 같은 model이 공유하는 blind spot을 줄이고, 단계별 비용과 성능을 맞추며, 여러 model을 실제 업무에서 검증하려는 목적을 가진다.

역할별 권한도 제한한다.

- QA agent는 issue·comment·QA asset branch에만 쓸 수 있고 code branch에는 접근하지 않는다.
- PR agent만 code branch를 만들고 review agent만 merge한다.
- QA agent는 수정 확인 comment를 남길 수 있지만 issue를 닫지 않는다.
- 호출 횟수와 동시 요청 수에 budget·rate limit을 둔다.
- 보안 의심, 데이터 손상 가능성, 3회 연속 실패는 사람에게 escalation한다.

## 단계적으로 도입한다

전체 loop를 한 번에 자동화하지 않고 산출물의 신뢰를 확인하며 권한을 넓힌다.

1. **QA report만 생성한다.** 1~2주 동안 사람이 읽으며 오탐률을 확인한다.
2. **Issue 등록을 허용한다.** 중복 검색과 issue convention을 다듬는다.
3. **Draft PR을 작성하게 한다.** 사람이 merge하면서 issue의 acceptance criteria가 충분한지 확인한다.
4. **다른 model의 review agent를 붙인다.** 처음에는 merge 추천만 받고 판정 이력이 쌓인 뒤 merge 권한을 넘긴다.
5. **Release agent와 배포 후 QA를 연결한다.** 새 release가 다음 QA를 trigger하도록 loop를 닫는다.

다음 단계로 넘어가는 기준은 현재 단계의 산출물을 사람이 매번 고쳐주지 않아도 되는지다. 자동화가 진행될수록 사람의 일은 개별 bug 수정에서 issue convention, 품질 기준, 금지 목록과 escalation 조건을 개선하는 일로 이동한다.
