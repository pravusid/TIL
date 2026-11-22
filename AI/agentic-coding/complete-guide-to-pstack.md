---
title: pstack 완전 가이드와 코딩은 죽었다 — lauren(@poteto)
original_title:
  - The Complete Guide to pstack Pt. 1
  - The Complete Guide to pstack Pt. 2
  - Coding is dead, long live Coding
source:
  - 'https://x.com/poteto/status/2094457600259842065'
  - 'https://x.com/poteto/status/2097732320606507506'
  - 'https://x.com/poteto/status/2103571281014861957'
author: lauren (@poteto)
published: 2026-08-31
tags:
  - ai
  - agentic-coding
  - pstack
  - verification
  - skills
  - planning
  - prototyping
  - architecture
  - essay
---

# pstack 완전 가이드와 코딩은 죽었다 — lauren(@poteto)

> [!abstract] TL;DR
>
> - **출처 URL:** lauren(@poteto)의 X Article 3편
>   - [The Complete Guide to pstack Pt. 1](https://x.com/poteto/status/2094457600259842065) (2026-08-31)
>   - [The Complete Guide to pstack Pt. 2](https://x.com/poteto/status/2097732320606507506) (2026-09-09)
>   - [Coding is dead, long live Coding](https://x.com/poteto/status/2103571281014861957) (2026-09-25)
> - **원문 날짜·기준 버전:** 2026-08-31 ~ 2026-09-25 게시. 1부는 pstack 버전을 명시하지 않았고, 2부는 pstack 0.15.0(playbook 23개) 기준이다. 에세이는 특정 도구·버전과 무관하다. Cursor와 Grok Bot에서 pstack을 사용하는 경험을 바탕으로 한다.
> - **주제:** 저자의 개인 skill 모음인 pstack 시리즈 1·2부(verification skill, research·planning·prototyping·architecture workflow)와, AI 시대 손코딩의 상실과 새 세대 builder를 다룬 에세이.
> - **핵심 결론:**
>   - **1부:** verification skill은 핵심 인프라처럼 다뤄야 한다. 앱을 조작·디버깅하는 agent 친화적 CLI와 Feature Map을 함께 제공하면 agent가 사람 개입 없이 루프를 닫고, 그 위에 병렬 cloud agent, swarm, 자동 재현 routine을 쌓을 수 있다.
>   - **2부:** agent의 실패는 대부분 의도 전달 부족과 context 부족에서 온다. 간접 prompt와 `/teach`·`/how`·`/why`·`/recall`로 문제 이해와 context를 끌어내고, 추상적 plan 문서 대신 README 우선 설계·병렬 prototype·`/architect`로 **코드로 계획**하며, 경험적 증거와 verification으로 설계를 검증한다.
>   - **에세이:** 손으로 코드를 쓰는 craft는 사라지지만 코딩은 모델의 weight와 framework, 언어 속에 계속 살아 있다. 애도하는 이들은 지금의 AI를 가능하게 한 이들이므로 비난할 대상이 아니며, 만드는 즐거움을 처음 경험할 더 많은 사람의 등장은 기뻐할 일이다.
> - **적용 조건:** pstack 내용은 앱을 프로그래밍 방식으로 조작·디버깅할 수 있는 runtime(CDP, iOS simulator, lldb sidecar 등)과 병렬 agent·여러 model family를 쓸 수 있는 환경을 전제하며, 원문 skill·playbook·도구는 pstack(Cursor plugin)과 Cursor·xAI 제품 생태계에 의존한다. 에세이는 저자의 개인적 관점으로 실증 데이터나 방법론을 제시하지 않는다.

> [!note] 확인 범위
> 원문 X Article 3편의 본문을 기준으로 각 원문 구조를 따라 한국어로 정리한 세 문서를 하나로 합쳤다. 원문 전문 번역이 아니며, 원문의 이미지·embed 트윗은 수록하지 않았다. 생산성 수치(월 2,000 PR, 8월 2,462 PR, 100~1000배)는 저자의 주장이다.

## pstack 완전 가이드 1부 — Verification이 전부다

### 도입

저자는 pstack을 "rigorous engineering work를 위한 개인 skill 모음"이라고 소개하며, 이를 통해 한 달에 2,000개의 PR을 높은 확신으로 production에 내보내고 있다고 말한다.

- 저자는 원래 코드 줄 수나 PR 수를 중시하지 않았다. agent 이전에는 생산량이 품질이나 사용자에게 보이는 결과와 일치하지 않았기 때문에 vanity metric에 가까웠다.
- 그러나 pstack을 만들면서, agent로 품질을 유지하거나 오히려 높일 수 있다면 **양(volume)도 중요하다**는 것을 알게 됐다.
- 예로 약 2개월 전부터 참여한 Grok Bot을 든다. 팀이 커져 하루 수백 개의 PR이 들어오는 상황에서도, 저자는 코드를 계속 모니터링하고 refactor하고 lint·check를 추가하면서 기능 작업까지 병행해 코드 품질을 유지했다.
- 프로토타입 이후 팀이 빠르게 커지던 시점은 서비스 중단 없이 코드베이스 전체를 견고한 기반으로 refactor할 결정적 기회였다. 엔지니어뿐 아니라 비엔지니어가 기여해도 확장되는 코드베이스를 만들려면, 기여 속도를 따라잡을 수 있을 만큼 빠르게 기반을 개선해야 했고 이것이 pstack 덕분에 가능했다고 한다.

### Verification is all you need

가장 중요한 skill은 고품질 verification skill이다. 저자는 이를 skill이라기보다 **핵심 인프라**로 생각하며, 잘 만들면 비엔지니어를 포함한 팀 전체의 산출물을 100~1000배로 늘린다고 주장한다.

- Verification이란 agent가 자기 작업을 스스로 검증하는 능력이다. 사람이 병목이 되지 않고 agent가 성공할 때까지 루프를 닫을 수 있다.
- 저자가 Cursor에서 첫 verification skill을 만든 이야기는 이전 글 *Loops You Can Trust*에 있다.

#### verification skill 함께 만들기

- pstack을 설치한 뒤 `/create-verification-skill`을 실행한다.
- 고품질 bot을 만들어 주는 저자의 bot인 Dr Eggbot(pstack에 포함)을 추가하는 것도 권한다. Dr Eggbot에게 engineer bot을 만들게 한 뒤, 그 bot에게 `/create-verification-skill`을 실행시키고 `/maintain-verification-skill`을 매일 실행하는 routine을 걸 수 있다.
- 이 skill은 Grok Bot과 Cursor를 만들 때 쓰는 verification skill들을 증류한 **meta-skill**로, agent가 각자의 앱에 맞는 verification skill을 만들도록 가르친다.

##### tech stack 선택이 중요하다

- Electron·웹 앱이라면 JS 생태계의 풍부한 디버깅 도구, 예를 들어 [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/)(CDP)을 그대로 쓸 수 있다. iOS 앱이라면 simulator를 활용한다.
- 목표는 사람이 직접 개발할 때 쓰는 것과 같은 수준으로 앱과 상호작용하고, 디버깅하고, perf trace를 뜰 수 있게 하는 것이다. 그런 runtime이 없다면 agent에게 도구를 만들게 한다(lldb 활용, dev 환경에서 sidecar로 돌아가는 custom package 등).
- 저자는 agentic verification이 너무 중요해서, 이를 위해 자체 디버깅 도구를 만들거나 **tech stack 자체를 바꾸는 것**도 진지하게 권한다. 디버깅·제어가 어려운 stack일수록 agent를 생산적으로 쓰기 어렵다.

##### 재현 가능하게 만들기

- pstack에는 [Build the Lever](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md) 원칙이 있다. skill을 만들 때 markdown만 주기보다 **agent에게 도구를 준다**는 뜻이다.
- verification skill에서는 앱 조작·디버깅을 script로 묶은 작은 agent 친화적 CLI를 만든다. agent는 일회성 script를 짜는 대신 CLI 명령 하나를 실행하므로 token을 덜 쓰고, skill은 재현·테스트 가능해진다.
- 원문은 Electron 앱용 가상 CLI 예시를 든다. 명령은 inspection(`info`, `snapshot`, `screenshot` …), navigation(`home`, `new-session` …), interaction(`click`, `type`, `press`, `eval`, `feature-flag` …), performance(`trace`, `profile`, `perf-metrics`, `wait-settle` …), streaming(`console`, `network-log` …), health·cleanup(`doctor`, `cleanup` …)으로 묶인다. 사용 예시는 `node .cursor/skills/verify-atlas/control-atlas.mjs doctor`처럼 skill 디렉터리 안의 script를 직접 호출하는 형태다.
- 함께 고려할 dev experience:
  - dev database seeding
  - 인증, 테스트 사용자, test/staging 환경 API 호출 처리
  - dev 환경을 일관된 방식으로 설치하고 띄우는 방법
- 이는 사람이 직접 개발할 때도 어차피 고민했던 것들이다. 이 CLI를 agent의 주 개발 도구로 보고 잘 유지·테스트한다.

##### agent 친화적 CLI 설계

고급 기능보다 먼저 이 CLI를 오류 없이 다듬는 데 시간을 쓰라고 권한다. 저자가 중시하는 속성은 다음과 같다.

- 조합하기 쉬운 API(John Ousterhout의 deep module 철학)
- 파괴적 부작용이 있을 수 있는 명령에는 `--dry-run`
- 기능을 한꺼번에 노출하지 않고 subcommand로 점진적으로 공개
- 매우 구체적이고, 대신 무엇을 해야 하는지 알려주는 error message
- 풍부한 `--help`
- 기계가 읽을 수 있는 출력(JSON 등)

#### worktree 대신 cloud agent로 병렬화

verification skill로 PR을 몇 개 성공적으로 머지하면, agent가 prompt를 받아 거의 머지 가능한 상태까지 끌고 갈 수 있으니 더 많은 agent를 병렬로 돌리고 싶어진다.

- 첫 직관은 git worktree 지원이지만, 저자는 **반대**한다. 저장 공간과 머신 자원을 많이 쓰고, repo 크기와 머신 성능에 따라 병렬 10개 정도가 한계다.
- 대신 [Cursor cloud agent](https://cursor.com/docs/cloud-agent)를 권한다. Cursor 인프라의 실제 컴퓨터에서 실행되므로 의존성 설치, 앱 실행, 영상·screenshot 촬영, 사용자처럼 앱 조작이 가능하다.
- 앞 단계에서 dev experience에 충분히 투자했다면 설정 부담이 크지 않다. 처음 설정할 때 agent가 환경 구성을 돕고, 첫 build 뒤 snapshot을 떠서 이후 실행은 빠르게 시작된다.
- 저자는 이후 글에서 cloud에서 수백 개의 subagent를 병렬로 돌리는 방법을 다루겠다고 예고한다.

#### Feature Map으로 agent를 똑똑하게 유지하기

앱이 복잡해질수록 agent가 기능을 찾고 조작하는 데 더 많은 안내가 필요하다. 저자는 이를 위해 **Feature Map**을 고안했다.

- 앱의 모든 기능이 무엇을 하고, 사용자 관점에서 어떻게 도달하는지 정리한 검색하기 쉬운 지도다. 실체는 verification skill의 `SKILL.md`에서 언급하는 몇 개의 markdown 파일이다.
- `/create-verification-skill`은 `references/features` 디렉터리와 `README.md`를 자동으로 만든다. README가 지도 자체로, 주요 기능의 개요와 세부 문서 링크를 담는다.
- 원문의 가상 앱 Atlas 예시에서 기능 문서 하나(Preferences)는 `Sub-features`, `How to get to it (user POV)`, `Driving it with control-atlas`(CLI 명령 순서와 a11y tree에서 찾을 대상), `Gotchas` section으로 구성된다. 전체 예시는 [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example/blob/main/.cursor/skills/verify-atlas/references/features/README.md)에 있다.
- 직접 작성할 필요는 없다. `/create-verification-skill` 실행 시 agent가 앱을 돌아다니며 목록을 만들고 reference를 생성한다.
- CLI와 Feature Map의 조합이 pstack verification skill이 잘 작동하는 주된 이유다. agent가 모든 기능과 도달 경로를 알게 되어 context window의 token을 아끼고, 각 기능의 용도까지 이해한다.

##### "materialized memory"로서의 Feature Map

- 흔히 agent memory는 단순 markdown(Obsidian vault 등)이나 vector database로 저장한다.
- 저자는 **코드베이스가 궁극의 memory**라고 본다. 코드는 팀이 내린 의사결정의 투영이며, 실제로 무슨 일이 있었고 어떻게 동작하는지에 대한 source of truth다. Feature Map은 그것을 token 절약용으로 압축한 형태다.
- skill 안의 markdown이므로 코드베이스에 기여하는 모든 사람이 이 공유 memory의 혜택을 받는다.
- 그래서 유지보수가 중요하다. `/maintain-verification-skill`을 최소 하루 한 번 실행하길 권한다. agent가 작업 중 스스로 갱신하기도 하며, 놓친 부분은 이 명령이 잡아낸다.

### verification skill 사용법

예시 저장소는 [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example)이다. `/create-verification-skill`로 만든 skill에는 기본 CLI와 Feature Map이 포함된다.

- prompt는 `/poteto-mode`로 시작한다. Cursor에서는 `/poteto-mode` 자동완성 시 Enter 대신 Opt + Enter를 누르면 [Custom Mode](https://cursor.com/changelog/08-19-26#custom-modes)로 고정되어 매 turn마다 agent에게 skill 사용을 상기시킨다. Grok Bot에서는 plugin 설치 후 `/poteto-mode`를 입력한다.

#### 예시: 새 기능 만들기

`/create-verification-skill`의 결과물을 `/control-app`이라 할 때, 원문 prompt는 다음과 같다.

> /poteto-mode build \<description of feature, any useful context\>. use /control-app to verify your changes and show me a video and screenshots as proof

- Grok Bot에서는 같은 요청 앞에 "spawn a cloud agent to use /poteto-mode …"를 붙여, bot이 직접 작업하지 않고 cloud agent를 띄우게 한다.
- 이렇게 하면 bot은 다른 일을 할 수 있고 context window도 깨끗하게 유지된다. 저자는 bot을 cloud agent를 관리·감독하는 **coordinator**로 본다. cloud agent는 각자 별도 머신과 Cursor의 다양한 모델을 쓸 수 있어 bot의 컴퓨터도 비워 둔다.

#### 예시: 성능 작업

cloud agent에게 `/poteto-mode`로 초기 로딩 시간을 개선하게 하되, 먼저 `/control-app`으로 현재 상태의 trace를 떠서 개선 기회를 찾고, 표적 수정 후 `/control-app`과 `/swarm`으로 개선을 확인하게 한다.

- [`/swarm`](https://github.com/cursor/plugins/blob/main/pstack/skills/swarm/SKILL.md)은 verification skill과 가장 잘 어울리는 skill 중 하나다. 원하는 수만큼 cloud agent를 fan-out해 verification skill을 실행시키므로, 충분한 표본으로 성능 개선을 확인하거나 앱을 fuzzing해 회귀가 없는지 확인할 수 있다.

#### 예시: 사용자 보고 자동 재현

- verification skill이 만족스러우면 Grok Bot routine이나 [Cursor Automations](https://cursor.com/docs/cloud-agent/automations)에 넣는다. 둘 다 일정에 따라, 또는 이벤트 발생 시 작업을 실행한다.
- 사용자 피드백을 Slack이나 내부 피드백 채널로 받는다면, bot이 모든 보고를 듣고 cloud agent로 자동 재현을 시도하게 할 수 있다. verification skill과 Feature Map이 충분히 좋다면 자동 수정까지 맡길 수도 있다.
- verification은 새 skill과 routine을 쌓는 기반이 되며, 무엇보다 팀 전체가 혜택을 본다.

### verification skill에 투자하라

- 만든 뒤에는 `/maintain-verification-skill`로 날카롭게 유지하고, CLI를 계속 개선하며 핵심 인프라처럼 투자한다. 저자는 oncall rotation을 둘 만큼 중요하다고까지 말한다.
- 이 skill은 이후 pstack 가이드에서 다룰 여러 skill의 기반이며 그것들과 잘 조합된다.
- 링크: [pstack (GitHub)](https://github.com/cursor/plugins/tree/main/pstack), [`create-verification-skill` SKILL.md](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)

## pstack 완전 가이드 2부 — 나보다 똑똑한 존재를 감독하는 기술

### 도입

- 1부의 핵심은 agent가 자기 작업을 검증하지 못하면 나머지는 의미가 없다는 것이었다. 사람이 병목으로 남아 하루 종일 agent를 돌보게 된다.
- verification이 갖춰지면 다음 질문은 "무엇을 만들지 어떻게 정하는가"다. 2부는 pstack으로 research, planning, prototyping, architecture를 하는 방식을 다룬다. 저자는 이 workflow로 한 달에 수천 개의 PR을 production에 내보내면서 코드 품질을 높게 유지한다고 말한다(원문 이미지 캡션: 8월 한 달 2,462 PR).

### 나보다 똑똑한 존재를 감독하는 기술

- 2024년까지는 시스템을 바꾸려면 먼저 mental model을 세울 만큼 코드를 읽어야 했다. 작은 변경은 국소적 이해로 충분했지만, core refactor에는 전체 동작에 대한 mental model이 필요했다.
- agent는 이 장벽을 없앴다. 코드를 얼마나 아는지와 무관하게 prompt만으로 변경할 수 있다. 하지만 코드 품질과 사용자 경험을 높게 유지하는 일은 여전히 어렵고, 무엇을 보고 물어야 할지 아는 도메인 전문가가 아니라면 더 어렵다.
- frontier model도 반복적으로 보이는 실패 모드가 두 가지 있다.
  1. 명세가 부족하거나 부실해서 의도를 완전히 이해하지 못한다.
  2. 작업을 올바르게 하는 방법에 대한 context가 부족하다.
- 두 문제는 연결되어 있다. agent를 잘 쓰는 것은 결국 context window를 고품질 context로 얼마나 잘 채우느냐에 달려 있다.

#### 그 agent 자신의 말로

- 예전 model에는 거의 micromanage하듯 구체적으로 지시했지만, 최신 model은 우리보다 코드를 잘 쓴다. 그래서 달성할 목표는 전달하되, 생각하지 못한 방식으로 풀 자유를 주는 균형이 필요하다.
- 이것이 직접 쓰지 않았고 사람이 전체 mental model을 머리에 담을 수 없는 코드베이스에서, 나보다 똑똑한 존재를 감독하는 기술이다.
- 저자가 즐겨 쓰는 기법은 **간접 prompt**다. 원하는 것을 직접 말하지 않고 agent가 자기 말로 끌어내게 한다. 예를 들어 Slack에서 이슈가 보고되면 먼저 thread를 읽고 근본 문제를 쉬운 말로 재진술하게 한다.

  > /poteto-mode read this slack thread. restate in your own words and in plain english what you think the underlying issue is

- 효과는 세 가지다.
  1. 시끄러운 대화를 구조화된 문제 정의로 압축하게 한다.
  2. 오해를 즉시 잡을 수 있다. agent가 thread의 red herring에 매달리면 코드를 쓰기 전에 바로잡는다.
  3. 틀렸을 수도 있는 내 가정과 가설로 agent를 잘못된 길에 들이거나 가능성을 제한하지 않는다.

#### mental model 쌓기

- agent가 내가 이해할 수 있게 재진술하도록 하는 것은 나보다 똑똑한 존재와 일하는 핵심이다. 여기서 나온 것이 agent가 직관적으로 설명하게 하는 [`/teach`](https://github.com/cursor/plugins/blob/main/pstack/skills/teach/SKILL.md) skill이다. 내부적으로 `/how`와 `/why`를 호출한다.
- [`/how`](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md)는 runtime 동작을 추적한다. subsystem의 복잡도를 평가해 여러 디렉터리·서비스에 걸치면 Grok 같은 빠르고 효율적인 model로 explorer agent를 병렬로 띄운다(예: `/how is virtualization implemented?`).
- [`/why`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md)는 동기와 의도를 조사한다. 코드는 무엇이 일어나는지는 말해도 왜 그렇게 썼는지는 거의 말하지 않는다. `/why`는 Git history와 PR review comment, Linear ticket, Notion design doc, Slack 대화, Datadog monitor, Sentry error, code lineage, analytics warehouse event를 병렬로 조회한다(예: 오래된 Node.js 버전에 묶여 있는 이유 묻기).
- 저자는 agent의 작업을 이해하고 신뢰하고 싶을 때 `/teach`로 구현 방식의 이유와 tradeoff를 설명하게 한다.
- `/teach`가 하는 조사는 사람뿐 아니라 agent에게도 유용하다. 최신 frontier model도(harness 품질에 따라 다르지만) 데이터나 실제 코드 확인 없이 확신에 차서 말하는 경우가 많다. 무엇을 왜 할지 가르치는 행위가 agent 자신에게도 도움이 된다.

#### 이력에서 배우기

- 여러 대화에 걸친 프로젝트가 많다. 저자는 Cursor의 virtualization 버그·성능 문제를 고칠 때, 새 chat을 열 때마다 이전 agent가 갖고 있던 풍부한 context를 처음부터 다시 쌓아야 했다.
- 과거 transcript는 풍부한 context의 금광이다. pstack의 [`/recall`](https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md)은 chat history에서 최근 context를 가져와 새 agent도 좋은 상태로 빠르게 복귀하게 한다(예: 어제 한 virtualization 작업을 recall한 뒤 Slack 버그 보고 읽기).
- `/teach`, `/recall`, `/how`, `/why`로 저자는 코드베이스에 대한 자신의 mental model을 이해·기억하기 쉬운 압축된 형태로 최신 상태로 유지하며, 이는 agent에게도 도움이 된다.

### 거꾸로 일하기(Working backwards)

- 문제를 이해했다면 해법은 어떻게 명세할까. 저자는 plan mode가 있는 harness 대부분이 구현 세부는 과하게, 나머지는 부족하게 명세한다고 본다. 그래서 pstack README에 장난스럽게 ["I don't believe in planning"](https://github.com/cursor/plugins/blob/main/pstack/README.md#why-are-there-no-planning-skills)이라고 썼지만, 실제로는 **코드로 계획**한다.
- 공용 코드나 package처럼 다른 사람이 쓸 것을 만들 때는 README driven development를 신봉한다. README부터 써서 가상의 사용자에게 API를 설명하고, 거기서 구현과 architecture로 거꾸로 내려가는 방식이다.
- 사내 desktop 앱용 client framework인 Dune을 만들 때 저자는 먼저 tutorial을 쓰려 했지만, agent가 읽을 만한 결과를 내지 못해 먼저 [`/technical-writing`](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md) skill을 만들어야 했다.
- 이 skill 없이 쓴 첫 README는 tutorial, how-to, architecture 설명, API reference를 한 문서에 섞고 전형적인 AI slop 문체로 쓰여 읽기 괴로웠다.
- `/technical-writing`은 [Diátaxis](https://diataxis.fr/) framework로 문서를 네 가지 모드로 나눈다.
  1. **Tutorial:** 해보면서 배우기. 입문자가 단계를 따라 눈에 보이는 것을 만들게 하는 수업.
  2. **How-to guide:** 숙련 사용자가 구체적인 실제 문제를 푸는 절차.
  3. **Reference:** 동작 방식, API, 설정 flag에 대한 건조하고 완전하며 권위 있는 기술 설명.
  4. **Explanation:** 배경, 설계 선택, tradeoff를 밝히는 상위 수준 논의.
- 또한 [`/unslop`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md)을 사용해 읽기 좋은 문서를 만든다.
- 이렇게 쓴 계획은 agent가 자기 작업을 대조할 구체적 목표가 되고, 사람도 무엇이 만들어질지 훨씬 쉽게 이해한다.

#### 설계 단계에서 skill 조합하기

원문은 세 단계로 된 prompt 예시를 든다.

1. 지난 7일간의 virtualization 버그·성능 작업을 `/recall`하고, `/how`·`/why`로 현재 구현을 이해하게 한다.
2. `/poteto-mode` planning과 `/technical-writing`으로 flickering·jittering을 범주적으로 없애는 새 virtualization engine을 설계하되, 이 package로 React 앱을 virtualize하는 tutorial부터 쓰게 한다.
3. 계획을 쓴 뒤 `/teach`로 새 방식이 현재 engine보다 나은 이유를 증명하게 한다.

핵심은 agent가 문제를 작은 조각이 아니라 사람과 같은 방식으로 볼 수 있도록 풍부한 context를 끌어내는 것이다. 첫 단계는 관련 과거·현재 context를 불러오고, 둘째 단계는 이전에 고친 버그 같은 context로 문제 자체를 없애는 설계를 이끌며, 마지막 단계는 우월성을 증명하게 한다. 증명 단계에서 verification skill 같은 고품질 도구가 중요해진다.

### 백 번 재고 한 번 자르기

계획할 때 가장 흔한 실수 두 가지는 다음과 같다.

1. agent의 첫 설계를 그대로 받아들인다.
2. 경험적 증거 없이 계획을 과하게 다듬는다(overcook).

- 사람이 코드를 쓰던 시절에는 architecture, 고려한 대안, tradeoff를 담은 design doc을 여러 번 고쳐 가며 합의했다. agent와는 그 의식을 생략할 수 있지만, 첫 결과를 그대로 받아들이는 실수가 잦다. pstack은 병렬 agent로 "measure twice, cut once"를 극한까지 밀어붙인다.
- 이를 위해 [prototyping playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md)을 쓴다.

#### playbook

- pstack의 playbook은 skill이 아니라 `/poteto-mode` 안의 reference 파일이다. token 효율을 위해 작업 유형에 따라 조건부로 load된다. 0.15.0 기준 23개가 있으며 각각 저자가 실제로 쓰는 workflow를 담는다.
- skill과 달리 `/poteto-mode`의 일부로 agent가 자동으로 사용한다(예: dropdown menu prototype 몇 개 만들기, 버그 고치기, skill 변경 eval하기).

#### prototyping

- prototyping은 저자가 가장 좋아하는 playbook 중 하나로, 목표에 여러 번 시도하게 하고 agent가 최선의 선택지를 추론하게 한다. 시각적 prototype뿐 아니라 기능·버그 수정의 여러 해법에도 쓴다.
- 예: 기능 요청에 대해 prototype 몇 개를 만들고 `/control-app`(1부의 verification skill)으로 영상·screenshot을 찍어 사람이 검토하고 고르게 한다.
- 시각적 변경이면 agent가 앱 안이나 scratch 디렉터리에 버릴 sketch를 만든다. UI interaction을 시험할 때는 두세 가지 변형을 간단한 switcher 뒤에 두고, `/control-app`으로 조작하며 각 변형의 screenshot을 찍고 실제 timing·layout을 측정한다.
- prototyping은 **코드로 하는 planning**이다. agent가 문제 공간을 탐색하고 사람이 생각하지 못한 것으로 놀라게 할 기회를 주며, 사람의 입력을 기다리지 않고 경험적 증거로 스스로 질문에 답하게 한다.

#### 큰 변경의 architecture 설계

- agentic 시대의 엔지니어는 architecture, 올바른 data structure 선택, 시스템 간 협력 방식에 시간을 써야 하고, 구현 세부는 agent가 채운다.
- pstack의 [`/architect`](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md)는 설계를 다음 단계로 나눈다.
  1. **문제 grounding:** 영향받는 시스템에 `/how`·`/why`를 돌려 기존 ownership과 제약에 대한 정확한 mental model을 만든다.
  2. **Sketch:** architecture arena에서 독립 후보 runner를 병렬로, 흔히 서로 다른 model family로 띄운다. 각 runner는 grounding brief를 받아 호출자 사용 sketch, 핵심 type 정의, public function signature, 간결한 근거로 된 설계 package를 만든다. 보통 원하는 call site 모양에서 도출한 type signature만 sketch한다. 각 runner는 interface depth를 평가하고, 약한 model에서의 실패 모드를 검토하고, 설계 red flag 목록과 대조해야 한다.
  3. **교차 심사와 종합:** main agent와 다른 model을 쓰는 cross-judge agent가 엄격한 rubric으로 후보를 평가한다.
  4. **sketch에 맞춰 구현:** sketch의 placeholder body를 실제 logic으로 바꾼다. 구현 중 함수에 예상치 못한 parameter나 추가 state가 필요하면 그 불일치를 드러낸다.
  5. **설계가 틀리면 폐기:** 구현 중 sketch가 틀렸다고 판명되면 모두 버리고 다시 시작한다.
- 목적은 여러 model family의 경쟁 설계를 하나의 최적 접근으로 종합하는 자기 완결적 mini-loop를 주고, 경험적 증거로 틀렸다고 밝혀지면 설계를 버리는 것을 두려워하지 않게 하는 것이다. 관련 없는 call site들에 같은 workaround가 나타나거나 type에 `any`나 강제 cast 같은 escape hatch가 필요하면, 그것이 architecture가 틀렸다는 경험적 증거다.
- 교훈: `/poteto-mode` prototyping과 `/architect`로 **코드로 계획하는 편이 훨씬 효과적**이다.
- 그래서 저자는 추상적인 계획을 adversarial하게 리뷰하지 않는다. agent가 이론적 위험을 환각하고 결코 일어나지 않을 복잡한 edge case를 만들어 내기 때문이다. 추상 단계에서 계획을 과하게 다듬지 말고, prototype과 자기 검증으로 열린 질문에 스스로 답하게 하라.

### 그래도 planning 문서가 필요하다면

- pstack에는 planning skill은 없지만 [multi-phase planning playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md)이 있다. 저자는 만족스러운 설계가 나온 뒤 전술적 실행 계획을 만들 때 쓴다(예: `/poteto-mode turn this design into a plan`).
- 계획의 모든 task는 증명과 검증을 중심으로 구성된다. playbook은 테스트만으로는 충분한 검증이 아니며, 실제로 코드를 실행해 동작을 확인해야 검증된 것이라고 agent에게 지시한다.
- 모든 계획은 구조·형식을 검증하는 자동 script로 확인한다. 승인되면 항목별로 실행되며, 각 PR은 작고 자기 완결적이고 리뷰하기 쉽다.
- 일주일쯤 걸리는 큰 프로젝트에서는 다른 agent가 진행 중인 작업을 알도록 계획을 임시로 코드베이스에 commit하기도 한다. 하지만 끝나면 혼란을 남기지 않도록 삭제하며, 계획을 영구 보관하는 데서 가치를 느끼지 못한다.

### 실제 workflow 예시

1. **모호한 버그 조사:** production에서 근본 원인이 불명확할 때, background worker가 주기적으로 timeout으로 실패하는 이유를 조사하고 알려진 사실, 사용한 데이터, 최선의 가설을 정리하게 한다. agent는 코드, metric, 과거 commit을 병렬로 확인해 추정을 제시한다.
2. **새 service 경계 설계:** 다른 module이 의존할 subsystem을 도입할 때, 외부 webhook rate limiting을 먼저 `/architect`하고 열린 질문은 prototype으로 답한 뒤 진행 전 리뷰를 받게 한다. agent는 기존 webhook architecture를 grounding하고, 여러 model로 경쟁 설계를 돌리고, 버릴 prototype으로 benchmark해 검증된 interface를 만든다.
3. **여러 PR에 걸친 migration:** UI library 전체를 StyleX로 옮기는 계획을 작고 검증 가능한 PR로 나누고, 각 PR에 visual regression test와 실제 검증 단계를 두며, 결과가 버그까지 포함해 원본과 100% 동일하도록 요구한다. agent는 독립 단계로 나누고 감사 가능한 checklist를 써서 각 단위를 안전하게 build·검증·land한다.
4. **Slack 보고 수정:** thread에 context가 충분하면 `/poteto-mode do it`, 아니면 `/control-app`으로 재현하고 main에서 재현되면 고친 뒤 영상으로 증명하게 한다. 여기서 다룬 skill 상당수는 `/poteto-mode`가 자동으로 쓰므로 대부분은 `/poteto-mode`만으로 충분하다.

### planning의 기술

- Plan Mode는 agent가 옳은 일을 할 것이라고 스스로를 설득하는 수단으로 자주 쓰이지만, 추상적 계획은 **진척의 착각**만 준다. 길고 장황한 계획은 생산적이었던 것처럼 보이게 하지만 실체가 부족하기 쉽다.
- pstack은 철저한 조사, 경험적 증거, 엄격한 검증을 결합하는 도구를 준다. 이렇게 계획하면 agent와의 엔지니어링이 도박처럼 느껴지지 않고 예측 가능하고 반복 가능해진다.

## 코딩은 죽었다, 코딩이여 영원하라

### 애도하는 이들에게

- 저자는 가장 사랑하던 활동을 잃고 애도하는 친구들의 아픔에 공감한다고 말한다.
- 저자도 취미로 프로그래밍을 시작했다. 고등학교 때 `<marquee>` 태그를 발견한 것이 첫 경험이었고, 그 뒤로 만들고 만지작거리며 다음 문제를 푸는 짜릿함을 기대하는 일을 멈출 수 없었다. 모든 줄을 들여다보며 프로그램을 더 우아하고 빠르고 아름답게 만들 방법을 고민했다.
- 저자는 Thorsten Ball(@thorstenball)의 말이 이를 가장 잘 표현한다고 인용한다.

  > "The craft of writing code will disappear. Yes, there are still Italian shoe makers around. But look at your feet."

### 거인의 어깨

- AI의 수혜자인 우리는 지금 우리가 살고 그 위에 무언가를 짓는 지식과 문명을 발견하고 설계하고 만든 앞선 사람들에게 모든 것을 빚지고 있다.
- 주변의 평범한 물건들도 문제 해결에 열정을 가진 누군가가 만들어 낸 것이다. 그런 사람들이 지금, 자기 손과 거인의 어깨 위에 쌓인 지식만으로 문제를 푸는 촉감을 잃은 것을 애도하고 있다.
- 코딩은 죽었지만, 우리가 쓰는 모델의 weight, framework, 프로그래밍 언어 속에 여전히 살아 있다. 그러니 애도하는 이들을 부끄럽게 만들어서는 안 된다. 우리는 그들에게 모든 것을 빚졌다.

### 새로운 시작

- 다른 이들이 애도하는 동안 기뻐할 수도 있다. 독학한 프로그래머인 저자는 더 많은 사람이 만드는 즐거움을 발견할 것이라는 생각에 설렌다.
- 코딩의 자동화를 끝으로 여기고 싶을 수 있지만, 저자는 이를 새로운 시작으로 본다. 자연어로 의도와 목표를 표현하는 새 세대의 프로그래머가 사람이 손으로 만들던 것보다 더 빠르고 높은 품질로 만들게 될 것이라고 믿는다.
- 지금은 불가능해 보여도, AI를 쓰는 builder들이 이전에는 할 수 없던 것을 만들어 낼 것이고 그 풍요는 멋질 것이라고 말한다.
- 저자는 오히려 프로그래밍을 그 어느 때보다 더 사랑하게 됐다. 예전에는 자기 능력에 묶여 있던 것을, 이제는 올바른 주문(prompt와 context)을 찾아 agent를 머릿속에 선명한 비전으로 이끌 수만 있다면 현실로 만들 수 있다.

### 맺음

- 누군가는 "무엇을 만들지 기대된다"는 말을 공허하게 할지 모르지만, 저자는 만드는 즐거움을 경험해 본 적 없는 사람들이 해낼 일에 많은 이들이 진심으로 설레고 있다고 믿고 싶다고 말한다.
- 글은 "I can't wait to see what you build!"로 끝난다.

## 관련 문서

- [[AI/agentic-coding/closing-the-verification-loop|Verification loop 닫기]]
- [[AI/agentic-coding/building-verification-loops-in-claude-code-with-skills|Claude Code skill로 verification loop 만들기]]
- [[AI/agentic-coding/claude-code-plan-mode|Claude Code의 plan 모드를 더 이상 사용하지 않는 방법]]
- [[AI/agentic-coding/design-centered-ai-coding-development-process|설계를 중심으로 한 최근 AI 코딩 개발 프로세스]]
