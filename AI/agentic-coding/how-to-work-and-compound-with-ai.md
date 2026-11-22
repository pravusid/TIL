# AI와 일하고 성과를 축적하는 방법

> [!abstract] TL;DR
>
> - **출처 URL:** [How to Work and Compound with AI](https://eugeneyan.com/writing/working-with-ai/)
> - **원문 날짜·기준 버전:** **2026-05-03** 공개된 영문 원문. 별도 문서 버전은 명시되지 않았다.
> - **주제:** AI와 효과적으로 협업하고, 매번 만든 산출물과 교정을 다음 작업의 자산으로 축적하는 개인·팀 workflow.
> - **핵심 결론:** AI 활용의 복리 효과는 좋은 context, 취향을 담은 configuration, 저렴한 verification, 큰 단위의 delegation, feedback loop에서 나온다. 완료한 산출물은 다음 session의 context가 되고, 반복되는 교정은 `CLAUDE.md`나 skill을 개선해야 한다.
> - **적용 조건:** 파일 기반 지식 관리와 agentic coding tool을 꾸준히 사용하는 개인·팀에 유용하다. 구체적인 예시는 Claude Code 중심이지만 원칙은 다른 agent와 사람의 onboarding·협업에도 적용할 수 있다.
> - **확인 범위:** 저자의 개인 workflow와 권장 원칙을 정리했다. 통제 실험이나 조직별 성과 수치가 아니라 반복 사용에서 얻은 경험적 조언이다.

저자는 AI 협업 시스템이 다음 다섯 원칙을 중심으로 발전해야 한다고 본다.

1. 좋은 context를 제공한다.
2. 자신의 취향과 판단 기준을 configuration으로 기록한다.
3. 검증을 쉽고 저렴하게 만든다.
4. 검증할 수 있는 범위에서 더 큰 task를 위임한다.
5. 결과와 교정을 다시 context와 configuration에 반영한다.

## Context를 infrastructure로 관리한다

### 탐색 가능한 구조를 만든다

Code, project document, analysis, note를 일관된 디렉터리 구조에 두면 model이 `grep`과 `glob`으로 필요한 context를 찾기 쉽다. 조직의 Slack, Drive, Mail 같은 정보는 MCP로 연결할 수 있지만, 연결만으로는 충분하지 않다.

저자는 project마다 `INDEX.md`를 두고 관련 문서와 channel을 다음 정보와 함께 기록한다.

- URL
- owner
- 문서에 담긴 내용
- 문서를 읽어야 하는 상황

설명 없는 URL 목록은 model이 관련성을 판단하려고 모든 링크를 열게 만든다. Annotated index는 이 판단을 한 번 수행해 재사용하는 장치다.

### 새 session을 신규 입사자처럼 onboarding한다

새 session은 이전 작업을 모르는 상태에서 시작한다. Project의 `CLAUDE.md`에는 acronym, project code name, 동명이인 구분처럼 초기에 필요한 배경과 추천 reading order를 둔다. 예를 들어 `INDEX.md`, `TODOS.md`, 주제별 note 순으로 읽도록 안내할 수 있다.

지속해야 할 정보는 session 안에만 남기지 않고 disk에 기록한다. 저자는 이를 두 층으로 나눈다.

- `~/vault`: project 상태, 산출물, domain knowledge 같은 **사실과 context**
- `~/.claude`: `CLAUDE.md`, skills, guides 같은 **선호·workflow·취향 configuration**

## 취향을 configuration으로 만든다

### 지침의 scope를 나눈다

`~/.claude/CLAUDE.md`는 모든 session에 적용되는 행동 계약으로 사용한다. 직접적으로 말할지, 언제 반대 의견을 낼지, 불확실성을 어떻게 표현할지, 실패 원인을 어떻게 조사할지 같은 전역 선호를 기록한다.

지침은 적용 범위에 따라 계층화한다.

- global: 행동 방식, 장기 목표, 설명 방식
- repository: lint, naming, pull request 같은 저장소 관례
- project directory: 디렉터리 구조와 domain knowledge

긴 `CLAUDE.md`는 모든 session에 context tax를 부과한다. 항상 필요한 핵심만 남기고, 특정 업무에만 필요한 지식은 guide로 분리해 관련 task에서만 읽게 한다. `@import`는 내용을 항상 inline하므로 lazy loading을 원할 때는 사용하지 않는다.

### 반복 task를 skill로 만든다

저자는 매주 한 번 이상 수행하는 task를 skill 후보로 본다. Skill은 trigger, procedure, 필요한 판단을 기록한 on-demand workflow다. 본문에서는 다음 예시를 든다.

- `/polish`: bug 확인, 단순화, output 검증, 반복 개선, PR 초안 작성
- `/write`: outline interview, research subagent 실행, 초안 작성, adversarial critique와 수정
- `/daily`: calendar, Slack, PR, 전날 log를 읽고 당일 우선순위 작성

`SKILL.md`에는 routing과 workflow만 작게 유지하고 template·script·상세 지식은 필요할 때 읽는 별도 파일로 둔다.

Skill을 처음부터 추상적으로 설계하기보다 task를 한 번 수행한 뒤 해당 session을 skill로 변환한다. 같은 종류의 task에 실행하고, 잘못된 결과는 같은 session에서 교정한 다음, model이 전후 차이와 이유를 skill에 반영하게 한다. Transcript는 실제 실패와 원하는 결과를 함께 담기 때문에 skill 파일을 직접 고치는 것보다 풍부한 개선 자료가 된다.

Brainstorming이나 rough draft처럼 무거운 harness가 필요 없는 task에는 단순한 model interaction이 더 적합할 수 있다. 모든 작업에 동일한 도구와 workflow를 강제하지 않는다.

## Verification으로 자율성을 확보한다

### 검증을 가장 저렴한 단계로 이동한다

Verification은 비용이 낮고 결정적인 검사부터 비용이 높고 판단이 필요한 검사까지 이어지는 사다리다.

1. post-edit hook의 formatter와 autofix
2. static check와 test
3. metric 기반 eval
4. browser에서 rendering 확인
5. LLM review나 사람의 판단

가능한 오류는 낮은 단계에서 잡는다. 예를 들어 `ruff format`과 `ruff check --fix`는 파일을 쓴 직후 hook으로 실행하면 token을 쓰지 않고 일관되게 처리할 수 있다.

Model이 결과를 스스로 관찰할 feedback loop도 제공한다. Docker image를 만들면 build error를 읽고 수정하게 하고, dashboard를 만들면 browser에서 tooltip·label·수치 설명을 확인하게 한다. Harness를 조정하면 eval과 transcript를 실행·분석할 수 있게 한다.

### 긴 작업은 다른 model이 감시한다

긴 session은 작은 오류가 누적되며 drift할 수 있다. 저자는 primary session과 fresh context를 가진 pair-programmer session을 분리한다. Pair programmer는 원래 spec과 primary session의 최근 transcript를 비교해 두 종류의 drift를 찾는다.

- **execution drift:** 오류 무시, 잘못된 metric 보고, spec의 세부 조건 이탈 같은 전술적 문제
- **direction drift:** 원래 의도를 잘못 이해해 다른 문제를 푸는 전략적 문제

Execution drift는 자주 확인하고 direction drift는 더 긴 간격으로 확인한다.

## 더 큰 단위로 위임한다

짧은 task와 빠른 feedback에는 pair programming이 적합하지만 model이 강해질수록 intent, constraint, success criteria를 먼저 설명하고 end-to-end task를 맡길 수 있다. 단, **검증할 수 없는 일은 위임할 수 없다.** 큰 task를 맡기기 전에 성공 조건과 metric을 정의해야 한다.

여러 session을 병렬 실행하면 병목은 구현에서 명세 작성과 review로 이동한다. 같은 repository를 공유하는 session은 서로의 변경을 덮어쓰지 않도록 git worktree로 분리한다. 완료 알림, tmux title, status line처럼 각 session의 상태와 개입 필요 여부를 한눈에 확인하는 관찰 장치도 필요하다.

## Feedback loop를 닫는다

### 산출물을 다음 작업의 context로 남긴다

공유 document, repository, channel에서 작업하면 현재 산출물이 다음 작업과 다른 구성원의 context가 된다. 저자는 “새 팀원이 공유된 정보만으로 지난주 작업을 재현할 수 있는가?”를 점검 기준으로 제시한다. 재현할 수 없다면 중요한 context가 개인의 머릿속이나 session에 갇혀 있다.

### 반복 교정을 configuration에 반영한다

과거 transcript에서 다음 표현을 찾으면 빠진 기본 행동이나 검증 단계를 발견할 수 있다.

- “이것도 해줄 수 있나?”
- “확인했나?”
- “아직 잘못됐다.”

반복되는 교정은 `CLAUDE.md` 규칙, skill procedure, verification step 중 하나가 부족하다는 신호다. 교정 횟수는 문제의 빈도를 보여주고 transcript는 무엇이 왜 실패했는지 보여준다.

Configuration이 커지면 규칙이 중복되거나 충돌할 수 있으므로 정기적으로 정리한다. 각 선호와 규칙은 원칙적으로 한 곳에만 두고, 정말 중요한 지침만 main `CLAUDE.md`에서 반복한다.

## 핵심 관점

이 workflow의 목적은 AI에게 매번 더 긴 prompt를 주는 것이 아니다. 완료한 code·document·analysis·decision을 재사용 가능한 context로 만들고, 교정을 configuration과 verification으로 전환해 같은 실수를 줄이는 것이다.

> AI collaborator의 성능은 한 session의 prompt가 아니라, 작업 결과와 feedback이 다음 session을 개선하도록 연결된 시스템에서 복리로 증가한다.
