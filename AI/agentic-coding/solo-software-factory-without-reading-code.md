---
title: 코드를 읽지 않고 혼자 25만 줄을 운영하는 소프트웨어 팩토리
original_title: HTMLを社内共有するサービスを、コードを読まずに作る - 1人で25万行を回す自動運用の記録
author: coji
source: https://zenn.dev/coji/articles/solo-software-factory-without-reading-code
related_sources:
  - https://github.com/artifactshare/artifactshare
  - https://github.com/artifactshare/artifactshare/blob/d50596d7d61ec4d54056f413a8e161af04618b3c/docs/development-workflow.md
published: 2026-09-07
tags:
  - ai
  - agentic-coding
  - software-factory
  - code-review
  - claude-code
  - codex
---

# 코드를 읽지 않고 혼자 25만 줄을 운영하는 소프트웨어 팩토리

> [!abstract] TL;DR
>
> - **출처 URL:** [Zenn 원문](https://zenn.dev/coji/articles/solo-software-factory-without-reading-code)
> - **원문 날짜·기준 버전:** **2026-09-07** 공개(같은 날 본문 수정). 2026년 5월부터 약 4개월간 혼자 개발한 TypeScript Web service "Artifact Share"(250,000줄 이상, merge한 PR 1,144개, Issue 777개)가 사례다. Review agent는 Codex와 Claude Code를 병렬로 사용한다.
> - **주제:** 사람이 코드와 diff를 읽지 않고, Issue 작성과 PR 제목·CI 확인 후 merge만 하는 1인 소프트웨어 팩토리의 운영 구조.
> - **핵심 결론:** 사람은 처음(Issue 합의)과 마지막(CI 확인 후 merge)에만 관여하고, 가운데는 **사양서 loop**와 **구현 loop**를 Codex·Claude Code 이중 review로 돌린다. Review가 끝나게 하려면 통과 조건을 "미해결 blocker 없음"으로 좁히고, 방어 대상을 "실수로 인한 사고"로 한정하고, 2회차부터는 diff만 review시킨다. 미룬 지적은 CLI로 강제 처분한다. 과도하게 불어난 검사 설비(규칙 644줄, 검사 코드 약 7,200줄)는 걷어내고 규칙을 37줄로 재구성했다.
> - **적용 조건:** 사용자 없이 0부터 시작한 1인 서비스의 초기 단계였기에 "no-guard" 운영이 가능했다고 저자가 한정한다. 팀 개발이나 기존 제품에서는 사람의 code review를 없애지 말고, 이중 review loop를 사람 review **앞에** 끼워 넣는 것부터 권한다. 문제 발생 시 즉시 되돌리고 data를 복원할 수 있는 체계가 전제다.

> [!note] 확인 범위
> Zenn 원문 본문과 공개 metadata, 원문 Markdown(GitHub `coji/zenn-content`)의 embed URL을 기준으로 정리했다. 성과 수치(4주간 PR 233개·revert 0건, 운영 장애 9건, workspace 133개 등)는 저자가 제시한 값이며 별도로 검증하지 않았다. 링크한 workflow 규칙 문서와 발표 slide, executive report의 내용은 확인하지 않았다. 본문 도식 3장은 원문 이미지를 그대로 저장했으며 이미지 안의 일본어 label은 설명 문구로 옮겼다. 마지막 meetup 안내 이미지는 본문과 같은 정보라 저장하지 않았다.

## 배경: 코드를 읽지 않는 1인 개발

- 저자는 사내에서만 HTML을 안전하게 공유하는 Web service **Artifact Share**를 혼자 개발한다.
- 4개월 만에 TypeScript 코드가 25만 줄을 넘었고, 코드 통독은 일찍 포기했다. 코드도 diff도 보지 않는다.
- 평소에 보는 것은 세 가지뿐이다.
  - AI와 벽치기(대화)로 만든 Issue
  - PR 제목
  - CI가 성공해 초록색인지 여부
- AI끼리의 review 결과나 PR 본문도 평소에는 읽지 않는다.
- 취미용 장난감이 아니다. 7월부터 유료 과금 중이며(고객사 1곳, 캘리포니아 기업 1곳, 개인 1명), 무료 포함 workspace가 133개, 지난 1주일 동안 50명이 HTML을 공유했다. 멈출 수 없는 production service다.
- 최근 4주 실적: merge한 PR 233개, revert 0건, 전체 서비스 중단 0건.
- 글의 요지는 "코드를 안 읽어도 괜찮다"가 아니라, 코드를 읽지 않기로 한 뒤 어디서 넘어졌고 어떤 장치를 더했으며 무엇을 과하게 만들었다가 버렸는지에 대한 시행착오에서 남은 **사양·구현 review loop**다.
- 관련 자료
  - [발표 slide (ToKyoto.js #03, 2026-09-03)](https://artifactshare.com/a/8op3kvcy3x)
  - 서비스: <https://artifactshare.com/ja>
  - 저장소: <https://github.com/artifactshare/artifactshare>

## 초기의 no-guard 운영: 사고가 난 뒤에 guardrail을 만든다

- 5월 개발 초기에 "가능한 모든 것을 AI에 맡기고 나는 코드를 전혀 읽지 않는다"는 극단적인 방침을 세웠다.
- 사전 guardrail은 만들지 않았다. 사람이 "이렇게 동작해야 한다", "이런 실수를 할 수 있다"를 예상해 세세한 규칙을 먼저 만드는 일을 그만뒀다.
- 방식은 고속 자율주행차를 guard 없는 도로에서 달리게 하는 것과 같다.
  1. 먼저 AI에게 차를 달리게 한다.
  2. 벽에 부딪히거나 코스를 벗어나면 그때마다 Issue를 세우고 "이런 사고가 났으니 대책을 생각해 달라"고 AI에게 상담한다.
  3. AI에게 대책 guardrail을 만들게 하고, loop가 돌도록 코드를 고치게 한 뒤 다시 달리게 한다.
- 이 방식은 5월에 "나만 쓰는 서비스"로 0부터 시작했기에 가능했다. 처음부터 사용자가 있거나 수십 명의 팀이 있는 현장에서 "no-guard로 달리자"고 하면 안 된다.
- 초기에 사고를 두려워하지 않고 달리며 사고마다 guardrail을 다시 만들었기 때문에, 유료 사용자가 있는 지금도 서비스 중단 없이 운영하고 있다.
- 그래도 이중 review를 빠져나가는 구멍은 남는다. 공개 후 4주 동안 production에서 결함 9건이 나왔다.
  - 조직 domain의 workspace가 중복 생성되어 사내 공유 파일이 보이지 않았다.
  - Windows 환경에서 CLI 로그인 시 파일 경로 처리 차이로 실패했다.
  - 일일 data 정리 batch가 사용자 avatar 이미지까지 매일 지웠다.
  - 심할 때는 같은 날 결함 3건이 겹쳤다.
- 결함을 0으로 만들 수는 없다. 그래도 치명상이 되지 않은 이유는 사고 시 **즉시 되돌릴 수 있는 체계**다.
  - 코드는 즉시 이전 version으로 rollback할 수 있다.
  - Avatar 이미지 삭제 때도 정기 backup과 storage에서 data를 복원할 수 있게 해 두었다.
  - 그 위에 같은 구멍을 다시 만들지 않도록 자동 검사를 그때마다 배치했다.

## 핵심으로 남은 구조: 사양과 구현의 이중 review loop

- 시행착오 중 agent를 묶어 두는 장치를 과하게 만들어 무너질 뻔한 시기도 있었다. 그런 여분의 설비를 덜어낸 끝에 남은 것이 현재 절차다.
- 사람이 관여하는 곳을 **처음**과 **마지막** 두 곳으로 좁히고, 가운데에 loop 두 개를 둔다.

![전체 흐름: 사람은 "무엇을 만들지 결정"과 "CI를 보고 merge"만 하고, 가운데 "AI가 자율적으로 돌리는 영역"에서 사양 확정(사양 작성 ↔ AI review)과 구현 확정(구현 ↔ AI review)을 blocker가 있으면 되돌아가며 반복한다](imgs/solo-software-factory-without-reading-code-overall-flow.webp)

- **처음:** 사람이 AI와 대화하며 Issue를 쓰게 한다. 무엇을 만드는지, 어디까지 하고 무엇은 하지 않는지, 어떻게 되면 완성인지(acceptance criteria)를 말로 확정한다.
- **마지막:** 완성된 PR의 제목과 CI 초록색을 확인하고 merge 버튼을 누른다.

### Loop A: 사양서 loop

- Agent가 사양서를 Markdown으로 쓰고 자사 서비스(Artifact Share)에 upload한다. Version마다 고유 URL이 발급되므로 review하는 AI에게 대상 version을 확실하게 고정해 넘길 수 있다.
- 사양서 맨 앞에는 반드시 **Scope lock** 절을 만들게 한다.
  - Issue에서 합의한 목적, 하지 않을 것, acceptance criteria 세 가지를 앞에 고정하는 틀이다.
  - AI는 논의가 길어질수록 처음 전제를 잊고 멋대로 기능을 덧붙이기 쉽다. Scope lock은 전제가 흔들리지 않게 닻을 내리는 역할이다.
- 사양서가 완성되면 Codex와 Claude Code를 병렬로 돌려 동시에 review시킨다.
- 어느 한쪽에서라도 치명적인 문제(blocker)가 지적되면 사양서를 고쳐 version을 갱신하고, 다시 양쪽에 review를 맡긴다.
- 양쪽 blocker가 0이 되면 구현 단계로 넘어간다.

### Loop B: 구현 loop

- 사양서가 확정되면 agent가 코드를 쓰고 commit을 만든다.
- CI와 같은 정적 분석(type check, lint, test)을 local에서 돌려 검증한다.
- 오류가 없어지면 그 고정된 commit에 대해 다시 Codex와 Claude Code를 병렬로 돌려 code review를 한다.
- 통과 조건은 사양서와 같다: "양쪽 agent 모두 미해결 blocker가 없을 것".
- Blocker가 0이 될 때까지 diff 수정과 재review를 반복하고, 통과하면 Draft PR을 만든다.

## AI review를 끝내기 위한 세 가지 장치

AI에 code review를 맡기면 내버려 두는 한 끝없이 사소한 지적을 계속 낸다. Review를 유한한 횟수 안에 깔끔하게 끝내기 위해 규칙 세 가지를 정했다.

### 1. 통과 조건을 "blocker 없음"으로 한다

- Review 합격선은 "미해결 blocker가 없을 것" 하나로 좁혔다. 모든 지적을 0으로 만드는 것까지는 요구하지 않는다.

![AI review 지적의 3분류: Blocker(지금 변경이 망가뜨림 → 지금 바로 수정 → 재review), Follow-up(고치면 좋아짐 → 이번에는 미룸 → 나중에 반드시 처분), Non-actionable(착각·취향·재론 → 대응하지 않음). 그 자리에서 고치는 것은 Blocker뿐이다](imgs/solo-software-factory-without-reading-code-review-classification.webp)

- 지적은 세 종류로 분류한다.
  - **Blocker:** 구체적인 입력이나 상태를 들어 "이렇게 돌리면 망가진다"고 실제 피해를 설명할 수 있는 지적. 그 자리에서 고친다. Commit이 바뀌므로 양쪽 AI 검사를 다시 한다.
  - **Follow-up(미룸):** 고치면 품질은 오르지만 이번 목적과 직결되지 않는 제안. 나중에 처리할 목록으로 넘긴다.
  - **Non-actionable(대응 불필요):** AI의 착각, 취향 문제, 이미 합의한 결정의 재론 같은 comment. 이유를 한마디 붙여 무시한다.
- 그 자리에서 고치는 것은 blocker뿐이다. 좋아지는 정도의 제안은 모두 미룸으로 돌려 review가 끝나지 않는 사태를 막는다.

### 2. 방어 대상을 "실수로 인한 사고"로 좁힌다

- 여기서 지키는 대상은 workflow와 repository 경계를 지키는 **개발 guardrail**이다. Web service 자체의 보안 대책과는 분리하고, 개발자나 agent의 절차 누락·조작 실수만으로 좁혔다.
- Commit 권한을 가진 사람이나 AI가 악의를 갖고 뒷길을 심거나 정규표현식을 우회하는 조작을 하는 경우는 처음부터 방어 대상이 아니다. 작업 절차를 깜빡 건너뛰거나 인자를 잘못 넣는 사고만 막으면 충분하다고 선을 그었다.
- 악의적인 우회 경로까지 정규표현식으로 막으려 하면 Codex가 "이 pattern이면 뚫린다"며 변형을 끝없이 떠올려 지적하고 review가 영원히 끝나지 않는다.
- 개발 guardrail의 방어 대상을 "사고"로 정의하자 과도한 지적을 blocker에서 뺄 수 있게 되었다.

### 3. 2회차부터는 diff만 읽힌다

- 1회차 review에서 blocker가 나와 수정한 뒤 2회차 review로 넘길 때는 직전 commit부터의 변경 diff만 넘긴다.
- Review에서 묻는 것은 "고친 탓에 다른 곳이 망가지지 않았는가" 하나뿐이다. 전체 완성도를 매번 채점시키면 안 된다.
- Commit 전체를 계속 보여 주면 AI는 다른 곳에서 새로운 지적거리를 찾아내 순식간에 무한 loop에 빠진다. 실제로 PR 하나에 5시간 사용량 한도를 다 써 버린 쓰라린 반성 끝에 diff만 재review하는 방식으로 바꿨다.
- 사양서 review에는 "최대 3회"라는 상한(`ROUND_CAP`)을 두었다.
  - 3회를 돌아도 blocker가 해소되지 않으면 사람을 불러 작업을 멈추지 않는다.
  - 미해결 지적을 모두 "미룸"으로 넘기고 그대로 구현 단계로 진행시킨다.
  - 사람을 기다리지 않고 진행할 수 있는 것은, 뒤에서 설명하듯 미룬 작업을 나중에 반드시 재고 정리시키는 장치가 있기 때문이다.

## 미룬 부채를 방치하지 않는 장치

![미룸은 방치가 아니다: Follow-up(지금은 고치지 않는 지적) → Ready에서 기록(목록을 PR에 남김) → Merge(CI를 통과하면 merge) → Merge 후 처분(1건씩 대응) → Issue화(별도 task로 관리) / 규칙화(재발 방지 장치로 만듦) / 그 자리에서 수정(작은 것은 대응) / 대응 불필요로 버림(이유를 기록하고 close)](imgs/solo-software-factory-without-reading-code-deferred-flow.webp)

- 좋아지기만 하는 제안을 미룸으로 넘길 수 있게 하면, 이번에는 기술 부채가 쌓이기 쉽다. 사람도 AI도 미룬 task는 방치하기 쉽다.
- 그래서 미룬 task를 반드시 재고 정리시키는 장치를 CLI 명령에 넣었다.
- PR을 Draft에서 review 완료(Ready)로 바꾸는 명령은 미룬 지적의 **전체 신고**를 필수로 한다. 신고가 비어 있으면 명령이 거부되어 Ready가 되지 않는다.

  ```sh
  pnpm pr:ready --deferred "型定義の共通化は別PRへ切り出し"
  ```

  - 예시 인자의 뜻: "type 정의 공통화는 별도 PR로 분리"
- Merge 후 실행하는 후처리 명령에서는 미룬 과제마다 처분 방법을 1건씩 고르게 한다.
  - 새 GitHub Issue를 발행하고 번호를 연결한다.
  - Repository의 공통 규칙이나 자동 검사 script로 격상한다.
  - 그 자리에서 바로 고친다.
  - 이번에는 대응 불필요로 판단하고 이유를 기록해 버린다.
- 모든 미룸에 대해 처분을 확정하지 않으면 merge 후처리 명령이 완료되지 않는다. "일단 메모했으니 안심"으로 끝내지 않고, 강제로 Issue로 만들지 버릴지 결정하게 하는 설계다.

## 과하게 불어난 검사 설비를 버리고 운영 규칙을 37줄로 재구성한 이야기

- 이 구조에 처음부터 도달한 것은 아니다. 4개월 동안 AI agent를 뜻대로 제어하려고 많은 장치를 만들고 버렸다.
- Agent에게 읽히는 workflow 규칙의 줄 수와 검사 설비는 다음처럼 크게 변했다.
  - **5월:** Workflow 규칙 181줄. 일본어 산문으로 지시를 쓰던 시기다. "정중한 어조로 써라", "여기서 작업을 멈춰라"라고 써도 문맥이 길어지면 AI는 아주 쉽게 건너뛴다.
  - **7월:** 지시를 지키게 하려고 검사 script를 추가한 결과, workflow 규칙이 644줄로 불어나고 검사 코드만 약 7,200줄에 달했다. GitHub Actions 실행 시간이 월 200시간을 넘어 과금이 발생했고, 무료 범위로 돌리기 위해 repository를 public으로 전환해 소스 코드를 공개하는 현실적인 선택까지 해야 했다.
  - **8월:** 어느 날 문득 정신이 들었다. "Review 준비와 gate 운영 자체가 구현보다 무거워지지 않았나?" 본말전도임을 깨닫고, 과하게 만든 검사 script와 log 수집 장치를 한 번에 버렸다. 그 결과 agent에게 읽히는 workflow 규칙은 8월 시점에 37줄로 정리되었다.
  - **현재:** 이후 UI 비평과 경계 guard 같은 실전 절차를 더했지만 146줄 정도에 머문다.
- 현재 운영 중인 개발 workflow 규칙 전문은 GitHub에 공개되어 있다: [docs/development-workflow.md](https://github.com/artifactshare/artifactshare/blob/d50596d7d61ec4d54056f413a8e161af04618b3c/docs/development-workflow.md)

## 팀에서 시작하는 소프트웨어 팩토리: code review 앞에 끼워 넣기

- 업계의 큰 흐름으로 "소프트웨어 팩토리"라는 개념이 주목받고 있다. AI가 주체가 되어 코드를 쓰고, 사람은 공장의 라인장처럼 행동하는 개발 체계다.
- 저자는 2주 전에 국내외 공개 사례와 분업 틀을 정리한 [executive report](https://artifactshare.com/a/3zbbta71gr)를 공개했다. "Issue를 넘기면 AI가 만들고 사람이 승인한다"는 분업의 실례가 2026년 들어 빠르게 나오고 있다.
- 다만 팀 개발이나 기존 제품에서 갑자기 사람이 코드 읽기를 그만두거나 전자동화하는 것은 현실적이지 않다. 사고가 났을 때 영향이 너무 크다.
- 팀에서 이 구조를 시도한다면 code review를 없애는 대신 **이중 review loop를 사람 review 앞에 끼워 넣는 것**부터 시작하는 것이 현실적이다.
- 개발 조직에서 가장 무거운 bottleneck은 "사람의 PR review 대기"와 "주의력 소모"다. PR을 내도 review가 따라오지 못해 merge가 밀리고 개발 속도가 떨어진다.
- 그래서 사람이 PR을 보기 전에 먼저 AI끼리 코드를 철저히 서로 검증하게 한다. Codex와 Claude Code라는 서로 다른 model에 병렬로 코드를 정밀 검사시켜 "돌리면 이렇게 망가진다"는 blocker를 사전에 0으로 만든다.
- 이것만으로도 사람의 PR review 부담은 크게 줄 수 있다. 사람은 세세한 코드 흠잡기가 아니라 "애초에 이 사양이 맞는가", "acceptance criteria를 충족하는가" 같은 본질적인 판단에 집중하기 쉬워진다.
- 먼저 이중 review loop라는 기반을 돌리고, 팀 상황에 맞춰 test harness와 필요한 guardrail을 조금씩 더한다. 그렇게 공장 라인을 조금씩 굵게 만드는 것이 작게 시험해 볼 수 있는 첫걸음이다.
- Bottleneck은 코드 생성 속도도 읽는 속도도 아니라 **사람의 주의력**이었다.
- 본업에 주의력을 남기려고 만든 공장이지만, 팀 개발의 미래에도 확실한 가능성을 느낀다. 혼자서도 궁리하기에 따라 훌륭한 공장이 된다.

## 맺으며: 실천자끼리 이야기하는 작은 meetup

- 10월 30일(금) 저녁, 도쿄 고지마치에서 10명 안팎의 비공개 모임 "Software Factory Meetup Tokyo #0"을 연다.
- 이미 현장에서 소프트웨어 팩토리나 AI 주체 개발에 몰두하는 사람이 저자 포함 5명 정도 모일 예정이다. 격식 있는 발표보다는 회의실에서 간단한 LT를 곁들여 토론 중심으로 생생한 지식을 나누려 한다.
- 개인 개발·seed startup과 수백 명 규모 조직은 전제와 과제가 전혀 다를 것이므로, 단계별 실제 이야기를 듣고 싶다고 한다.
- 행사 정보
  - **행사명:** Software Factory Meetup Tokyo #0
  - **일시:** 10월 30일(금) 19:00 - 21:00
  - **장소:** 도쿄 고지마치(상세는 개별 안내)
  - **규모:** 10명 정도(비공개)
  - **연락처:** [@techtalkjp](https://x.com/techtalkjp)
