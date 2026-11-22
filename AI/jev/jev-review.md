---
title: Jev Review — TypeSafe Jev로 만든 단계형 코드 리뷰 workflow
original_title: Jev Review
source: 'https://github.com/devagrawal09/jev-review'
author: Dev Agrawal
published: 2026-09-17
tags:
  - ai
  - jev
  - code-review
  - llm-workflow
  - typescript
---

# Jev Review — TypeSafe Jev로 만든 단계형 코드 리뷰 workflow

> [!abstract] TL;DR
>
> - **출처 URL:** [devagrawal09/jev-review](https://github.com/devagrawal09/jev-review)
> - **원문 날짜·기준 버전:** 저장소 생성 2026-09-16(UTC, 한국 시간으로는 2026-09-17), 마지막 커밋 `31f8960`(2026-09-17, "Bound codebase screening requests") 기준. `package.json` version `0.1.0`, 의존성 `@typesafe-ai/sdk ^0.6.0`, MIT License.
> - **주제:** [TypeSafe Jev](https://typesafe.ai)의 typed judgment(`noul`·`choice`·`score`)를 조합해 Git diff 또는 codebase 전체를 리뷰하고, 결과를 local dashboard로 보여주는 실험용 code review workflow.
> - **핵심 결론:** orchestration(threshold, 정렬, 동시성, routing 정책)은 코드에 두고, 모델에는 "이 patch가 보안 경계를 약화하는가?" 같은 좁고 구조화된 판단만 맡긴다. `noul` 확률 matrix로 파일×관점을 screening한 뒤 threshold를 넘은 signal만 evidence 선택 → mechanism 분류 → severity 점수 → 조건부 reviewer routing으로 추적한다.
> - **적용 조건:** Node.js 24+, Git, [TypeSafe API key](https://console.typesafe.ai/settings/keys)(`TYPESAFE_API_KEY`)가 필요하다. 리뷰 대상은 JavaScript/TypeScript 소스(`.js`·`.jsx`·`.ts`·`.tsx`·`.mjs`·`.cts` 등)로 한정된다. 저자는 finding을 결함의 증명이 아닌 review prompt로 보라고 명시한다.

> [!note] 확인 범위
> README, `package.json`, `src/domain/*`, `src/review/*`, `src/adapters/*`, `src/cli/*`, `src/dashboard/server.ts`, `scripts/check-dependencies.ts`를 마지막 커밋 기준으로 직접 확인했다. `src/dashboard/public/`의 client 코드는 표시 항목 위주로만 확인했다. 직접 실행하지 않았으며, Jev 자체의 모델·API 동작은 이 저장소의 사용 방식에서 드러난 범위만 기술한다.

## 개요

Jev Review는 [TypeSafe Jev](https://typesafe.ai)로 만든 작은 code review workflow다. Git diff를 리뷰하거나 codebase 전체를 scan할 수 있고, 가장 강한 구조화 signal을 따라 초점을 좁힌 model 호출을 이어간 뒤, 결과를 조용한 local dashboard에 표시한다.

![Jev Review dashboard — 요약 수치, workflow funnel, file profile, noul matrix](imgs/jev-review-dashboard.webp)

이미지는 README에 실린 초기 dashboard 화면이다. 아래 표시 항목 설명은 마지막 커밋의 client code를 기준으로 한다.

README가 밝히는 특징은 다음과 같다.

- change review와 complete-codebase review 진입점을 분리한다.
- test gap을 판단할 때 변경되었거나 관련된 test를 context로 사용한다.
- correctness, security, reliability, compatibility, test coverage를 screening한다.
- 영향을 점수화하기 전에 구체적인 diff hunk나 source region을 선택한다.
- 구조화된 hint, counterexample, 명시적 decision boundary를 사용한다.
- threshold와 workflow 정책은 코드에서 적용한다.
- 큰 report는 dashboard에서 접을 수 있는 section으로 보여준다.
- dashboard는 `127.0.0.1`에만 bind하고 environment file을 절대 제공하지 않는다.

## Jev를 사용하는 방식

저장소는 Jev를 "bounded judgment"를 위한 도구로 사용한다. 코드에서는 `@typesafe-ai/sdk`의 `TypeSafeClient`를 만들고 `client.systemOne({ state, questions })`를 호출한다. `state`에는 판단 근거(patch, 파일 내용, 후보 hunk 등)를 넣고, `questions`에는 다음 세 종류의 typed question을 이름별로 넣는다.

| Primitive | 저장소에서의 용도 | 응답에서 읽는 값 |
| --- | --- | --- |
| `noul` | 참/거짓 판단의 확률. `question`, `inspect`/`compare`, `focus`, `ignore`, 필요한 경우 `caution`, 그리고 `true`/`false` 각각의 `what`·`examples`·`not_for`로 decision boundary를 지정한다. | `answers.<name>.noul` (0~1 확률) |
| `choice` | 정의된 선택지 중 하나를 고른다. `fallback`으로 해당 없음 선택지를 안내할 수 있다. | `answers.<name>.choice`, `.confidence` |
| `score` | 문자열 rubric 배열(0~3단계)을 기준으로 점수를 매긴다. | `answers.<name>.score`, `.confidence` |

예를 들어 change review의 security screening은 다음과 같이 정의되어 있다(`src/review/judgments.ts`).

```ts
security: noul(
  {
    question: "Does file.patch directly support that this change introduces or weakens a security boundary?",
    inspect: "file.patch",
    focus: "Authorization, injection, secret exposure, trust boundaries, and unsafe defaults",
  },
  {
    true: {
      what: "The patch creates a concrete path around a security control or into an unsafe sink",
      examples: ["An authorization check is removed", "Untrusted input reaches command execution"],
    },
    false: {
      what: "No security boundary is weakened by the patch",
      not_for: "Code that merely uses security-related names",
    },
  },
),
```

하나의 `systemOne` 호출에 5개 관점의 `noul` 질문을 함께 넣는다. Change review는 파일마다 한 번, codebase scan은 파일의 160줄 region마다 호출해 screening 확률을 얻는다. Profile 단계에서는 `choice`(category)와 `score`(review 우선순위)를 한 호출에 함께 묻는다. Locate·mechanism·severity·routing은 각 단계에서 질문 하나를 별도 호출로 묻는다.

## 동작 방식

README는 파이프라인을 다음과 같이 요약한다.

```text
Noul risk matrix
  -> Choice + Score file profiles
  -> Choice evidence selection
  -> Choice mechanism classification
  -> Score severity
  -> conditional Choice reviewer routing
```

공통 orchestration은 `src/review/workflow.ts`의 `runReview`가 맡고, 각 mode는 discover·screen·profile·locate 전략만 제공한다.

1. **Discover:** 대상 파일을 찾고 test 파일(`test/`·`tests/`·`__tests__/` 경로 또는 `.spec`·`.test` 확장자)을 context로 분리한다. 소스가 하나도 없으면 오류로 종료한다.
2. **Screen (Noul risk matrix):** 파일마다 `correctness`·`security`·`reliability`·`compatibility`·`testGap` 5개 관점의 `noul` 확률을 구한다. 파일×관점 cell이 matrix가 된다.
3. **Signal 선별:** 확률이 `SCREEN_THRESHOLD`(0.7) 이상인 cell만 signal로 남기고 확률 내림차순으로 정렬한다.
4. **Profile:** 최대 확률이 높은 상위 `MAX_PROFILES`(5)개 파일에 대해 `choice`로 category(change mode는 behavior·interface·infrastructure·observability·refactor·routine, codebase mode는 entrypoint·boundary·domain·persistence·infrastructure·utility)를, `score`로 사람 리뷰 우선순위(0~3)를 판정한다.
5. **Locate (evidence 선택):** 상위 `MAX_FOLLOW_UPS`(8)개 signal마다 후보 hunk/region 중 가장 강한 직접 evidence를 `choice`로 고른다. `noMatch`이거나 confidence가 `MIN_LOCATION_CONFIDENCE`(0.55) 미만이면 버린다.
6. **Mechanism 분류:** 관점별 mechanism 목록(예: security는 authorization·injection·exposure·unsafeDefault·other·noIssue)에서 `choice`로 고른다. `noIssue`면 버린다.
7. **Severity:** 선택된 evidence가 해당 우려를 보인다고 가정하고 production 영향을 0~3 rubric으로 `score`한다.
8. **조건부 routing:** severity가 `ROUTE_SEVERITY`(1.5) 이상이면 `choice`로 owner(security·api·runtime·testing·maintainer)를 고른다. severity가 `BLOCKING_SEVERITY`(2) 이상이면 action이 `request_changes`, 아니면 `comment`다.
9. **Report 조립:** finding을 severity 내림차순으로 정렬하고 matrix, profile, workflow funnel 수치(screenedCells, thresholdSignals, profiledFiles, followedSignals, locatedFindings, routedFindings)를 포함한 JSON report를 만든다.

동시성은 `CONCURRENCY`(3)로 제한한 자체 `mapLimit`로 처리한다. Review 정책의 threshold·후속 조사 한도·동시성·파일 패턴·관점 어휘는 `src/domain/config.ts`에 있다. Region 분할·관련 test 압축·untracked diff의 줄 수 제한은 각각 `src/review/codebase-judgments.ts`와 `src/domain/patch.ts`의 상수로 둔다.

### 두 review mode의 차이

| 항목 | Change review (`changes`) | Codebase scan (`codebase`) |
| --- | --- | --- |
| 대상 수집 | `git diff HEAD --diff-filter=ACMRTUXB`의 tracked 변경 + `git ls-files --others --exclude-standard`의 untracked 파일 | `git ls-files --cached --others --exclude-standard`로 scope 아래 non-ignored 소스 전체 |
| 판단 근거 | 파일별 unified diff(`--unified=3`). untracked 파일은 80줄 단위 all-additions diff로 변환 | 파일 내용 자체. screening은 160줄 region 단위, evidence 선택은 80줄 region 단위 |
| Test context | 변경된 test 파일 | test 경로에 소스 파일명 stem이 포함되면 2점, 같은 디렉터리 prefix면 1점을 주어 관련 test 최대 4개를 고른다. `describe`/`test`/`it`·stem 주변 ±2줄만 추려 1,800자로 압축 |
| Screening 집계 | 파일당 1회 호출 | region마다 호출한 뒤 관점별 최댓값 사용 |

마지막 커밋("Bound codebase screening requests")은 codebase mode의 screening을 region 단위로 나누고 관련 test를 압축해 요청 크기를 제한했다. 관련 test 상한도 6개에서 4개로 줄였고, screening 실패 시 파일 경로를 오류 맥락에 덧붙였다.

## 설치와 사용법

```bash
npm install
cp .env.example .env
# .env에 TYPESAFE_API_KEY 추가

# 현재 Git diff 리뷰
npm run review:changes:save -- /path/to/git/repository

# 또는 scope 아래 모든 non-ignored 소스 파일 scan
npm run review:codebase:save -- /path/to/git/repository-or-package
npm run dashboard
```

이후 [http://127.0.0.1:4317](http://127.0.0.1:4317)을 연다. Review script는 `node --env-file=.env`로 TypeScript 파일을 직접 실행한다(별도 build 단계 없음). Dashboard script는 `--env-file` 없이 실행한다.

| Command | 용도 |
| --- | --- |
| `npm run review:changes -- <path>` | 현재 diff 리뷰를 JSON으로 출력 |
| `npm run review:changes:save -- <path>` | 현재 diff 리뷰를 dashboard용으로 저장 |
| `npm run review:codebase -- <path>` | codebase 전체 scan을 JSON으로 출력 |
| `npm run review:codebase:save -- <path>` | codebase 전체 scan을 dashboard용으로 저장 |
| `npm run dashboard` | local dashboard 시작 |
| `npm run check` | typecheck, 의존 방향 검증, dashboard client 문법 검사 |

- path 인자를 생략하면 현재 디렉터리를 scope로 사용한다. 진행 log는 stderr, JSON은 stdout으로 나간다.
- report는 기본적으로 **jev-review 저장소의** `reviews/latest.json`에 저장되며 `REVIEW_FILE` 환경 변수로 경로를 바꿀 수 있다. 임시 파일에 쓴 뒤 rename하는 atomic save라서, review가 실패하면 기존 report는 바뀌지 않는다.
- dashboard port는 `PORT` 환경 변수로 바꿀 수 있다(기본 4317).

## Dashboard

`src/dashboard/server.ts`는 Node 표준 `http` 서버로, `127.0.0.1`에만 bind한다. GET/HEAD만 허용하고, `/`·`/style.css`·`/app.js` 세 static asset과 `/api/review`(저장된 report JSON)만 제공한다. 응답에는 `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`, `Content-Security-Policy: default-src 'self'; img-src 'self' data:`를 붙인다.

Client는 요약 수치(files·changed tests 또는 test files·investigated·findings·request changes), review funnel, 정밀 리뷰 대상으로 선택된 file profile, 파일별 risk screening matrix(각 cell 확률 표시 옵션), finding 목록(Location·Concern·Severity·Owner·Action)을 표시한다. 초기 README 이미지의 `followed`·`NOUL MATRIX` label은 현재 client의 label과 다르다. 저장된 report 검증은 구버전 report도 볼 수 있도록 의도적으로 느슨하게 한다.

## 아키텍처

모든 코드는 `src/` 아래 아래쪽으로만 의존하는 layer로 배치된다.

```text
src/
  domain/      config.ts, types.ts, patch.ts   공유 정책, report 형태, diff parsing
  adapters/    git.ts, repository-files.ts     변경 파일·전체 소스 탐색
               report-store.ts                 atomic report 저장/로드
  review/      changes.ts, codebase.ts          mode별 workflow
               *-judgments.ts, workflow.ts     Jev 호출과 공유 단계형 orchestration
  cli/         review-*.ts, save-*.ts           mode별 명시적 진입점
  dashboard/   server.ts, public/              local 전용 HTTP 서버와 plain client
```

```text
{ cli, dashboard } -> review -> adapters -> domain
```

`scripts/check-dependencies.ts`는 상위 layer import, `cli`와 `dashboard` 사이 import, import cycle을 발견하면 `npm run check`를 실패시킨다. 런타임 의존성은 `@typesafe-ai/sdk` 하나뿐이다.

## 현재 범위

README는 이 저장소를 빠른 typed judgment를 review workflow로 조합하는 실험이라고 소개한다. 아직 compiler diagnostic, static analyzer, repository indexing, 생성형 설명을 통합하지 않았다. finding은 결함의 증명이 아니라 review prompt다.
