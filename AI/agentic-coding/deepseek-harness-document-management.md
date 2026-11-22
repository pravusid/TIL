# DeepSeek Harness의 문서 관리 방식

> [!abstract] TL;DR
>
> - **출처 URL:** [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)
> - **원문 날짜·기준 버전:** 저장소 HEAD [`47f943859bef60e4160492346772ded9b24f765a`](https://github.com/deepseek-ai/deepseek-harness/tree/47f943859bef60e4160492346772ded9b24f765a)를 기준으로 했다. commit 시각은 **2026-08-13 19:38:46 +08:00**, 루트 package version은 `0.1.0-rc.5`다.
> - **주제:** DeepSeek Harness가 `.agents/notes/`와 `docs/`를 중심으로 현재 사실, 결정 근거, 사고 기록, 동결된 역사를 나누어 저장하고 검증하는 방식.
> - **핵심 결론:** 이 저장소는 문서를 한곳에 모으지 않는다. `docs/`는 현재 동작을 설명하고, active Agent Note는 결정의 이유와 포기한 대안을 보존한다. postmortem은 사고 이력을, archive는 현재 기준으로 쓰지 않는 동결 기록을 맡는다. `doc-sync`는 경로·형식·상대 링크·번역·generated 문서 freshness·website projection을 검증해 이 구분을 강제한다.
> - **적용 조건:** 장기간 유지하는 monorepo에서 사람과 agent가 같은 문서를 읽고 결정 근거와 현재 동작을 함께 추적할 때 유용하다. English·Simplified Chinese 문서 triplet, 넓은 범위의 CI gate, 모든 non-trivial change에 적용하는 Agent Note 의무는 번역 수요와 자동화 유지 여력이 있는 팀에 적합하다.
> - **확인 범위:** `.agents/notes/`, `docs/`, 관련 `AGENTS.md`·skill·검증 script·git history를 직접 확인했다. 저장소가 명시한 규칙과 tree에서 확인한 운영 방식을 아래에서 구분한다. `doc-sync` 자체는 실행하지 않았다.

## 먼저 알아야 할 저장소 맥락

DeepSeek Harness는 agent의 실행 lifecycle을 조립하는 plugin 기반 monorepo다. vendored Cordis 위에서 agent loop, LLM adapter, tool, shell·filesystem·sandbox, skill, subagent, workflow, persistence, API, Web UI를 plugin과 service로 구성한다. 한 저장소에서 TypeScript package, Python SDK, native module, example, website를 관리한다.

이 구조에서는 behavior 하나를 바꿔도 여러 산출물이 함께 달라진다. model-facing tool을 추가하면 implementation뿐 아니라 JSON Schema, package README, subsystem reference, generated catalog, snapshot도 바뀔 수 있다. durable event나 configuration을 바꾸면 type·schema·persistence reference도 따라 바뀐다. 그래서 저장소는 code와 문서를 같은 PR에서 갱신하고 source-derived 문서를 gate로 검사한다.

문서 관련 tree만 추리면 다음과 같다.

```text
AGENTS.md                   모든 작업에 적용하는 짧은 standing order
packages/.../README.md      package별 현재 contract
.agents/notes/
  proposed/                 아직 구현하지 않은 결정 제안
  implemented/              구현되어 현재 유효한 결정 근거
  rejected/                 채택하지 않은 제안과 거절 이유
  archived/                 동결된 구현 결정의 역사
docs/
  architecture.md           subsystem을 가로지르는 전체 동작 지도
  subsystems/               type·semantics·generated API reference
  cookbook/                 contributor용 절차
  user/                     public product guide의 canonical source
  postmortem/               사고 원인과 재발 방지 기록
scripts/                    문서 generator와 doc-sync verifier
website/docs.ts             docs source를 public route로 고르는 manifest
```

루트 `AGENTS.md`에는 agent가 모든 session에서 알아야 할 규칙만 짧게 싣는다. 자세한 contract와 rationale은 tree의 owning document로 연결한다. 이 구조는 `AGENTS.md`가 거대한 handbook으로 커지는 것을 막으면서 agent를 필요한 문서로 안내한다.

## `.agents/notes/`와 `docs/`를 분리한 이유와 목적

두 공간은 모두 Git으로 관리하는 Markdown이지만 답하는 질문은 다르다. `docs/`는 **현재 무엇이 어떻게 동작하는가**를 설명한다. `.agents/notes/`는 **왜 그 결정을 했고 무엇을 포기했는가**를 보존한다. 한 사실은 한 문서에만 두고 다른 공간에서는 링크한다.

| 비교 축 | `docs/` | `.agents/notes/` |
|---|---|---|
| 핵심 질문 | 현재 구조·API·절차·동작은 무엇인가? | 어떤 문제에서 왜 이 선택을 했는가? |
| 내용 | architecture, subsystem, guide, cookbook, package contract, generated reference | proposal·decision, alternatives, consequences |
| 상태 | 현재 동작을 설명하며 낡은 내용은 바로 고친다. | `proposed`·`implemented`·`rejected` 경로가 효력을 나타내고 archive는 역사를 보존한다. |
| 갱신 계기 | code·type·configuration·절차를 바꿀 때 | 결정을 내리거나 뒤집을 때, 또는 구현 경로·이름·default를 바꿀 때 |
| 사용 목적 | system을 사용·구현·운영하며 현재 contract를 확인 | 설계를 변경·검토하며 탈락한 대안의 재논의를 방지 |
| 수명 | 새 current state로 교체하거나 obsolete 문서를 제거 | proposal은 구현·거절하고, 미래 가치가 낮아진 구현 결정은 archive |

### 한 문서군으로 합치지 않는 이유

1. **사실과 rationale의 변화 속도가 다르다.** 현재 문서는 behavior 변경을 즉시 반영해야 하지만 결정 당시의 대안과 trade-off는 남아야 한다. 둘을 섞으면 guide에 변경 이력이 쌓이거나, 갱신 과정에서 rationale가 사라진다.
2. **제안과 shipped behavior를 구분해야 한다.** proposal과 current reference의 형식이 같으면 사람과 agent가 미구현 내용을 현재 기능으로 오인할 수 있다. lifecycle 경로가 문서의 효력을 드러낸다.
3. **유지 규칙이 다르다.** `docs/`에는 generated freshness·type equivalence·website build 검사를 적용한다. Agent Note에는 lifecycle format·alternatives·archive seal 검사를 적용한다.
4. **검색 context를 통제해야 한다.** 평소에는 `docs/`와 active Agent Note를 찾는다. stale할 수 있는 역사는 archive에서 명시적으로 검색한다.

분리한 뒤에는 `docs/`를 일상적인 진입점으로 사용한다. 선택 이유가 필요하면 linked Agent Note로 이동한다. 설계를 바꿀 때는 active Agent Note에서 기존 rationale를 확인하고, 새 decision과 `docs/`의 현재 설명을 같은 PR에서 갱신한다. Agent Note는 session log나 chain-of-thought가 아니라 미래 판단에 필요한 근거다.

## `.agents/notes/`: 결정 기록을 상태와 종류로 저장한다

### 언제 작성하는가

[Agent Note 규칙](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/.agents/notes/README.md)은 모든 non-trivial change가 같은 PR에서 Agent Note를 추가하거나 갱신하도록 요구한다. 대상은 behavior, architecture, 여러 파일·package가 공유하는 contract, process, testing strategy, on-disk·wire·configuration format의 변경이다. 순수한 mechanical·local edit만 예외다.

같은 결정을 소유한 Agent Note가 이미 있으면 기존 문서를 갱신한다. 기존 결정을 뒤집을 때는 그 문서를 반대 결론으로 고쳐 쓰지 않는다. 새 Agent Note를 만들고 두 문서를 cross-link한다.

### 경로 자체가 metadata다

Agent Note 경로는 다음 형식을 사용한다.

```text
.agents/notes/{lifecycle}/{class}/yyyy-mm-dd-topic-title.md
```

- `lifecycle`: `proposed`, `implemented`, `rejected`
- `class`: `feature`, `bug-fix`, `simplification`, `architecture`, `process`, `testing`
- 날짜: 해당 주제가 git history에서 처음 제안된 날

lifecycle과 class는 script에 정의된 폐쇄 집합이다. 임의의 folder를 추가하면 classification gate가 실패한다. 중앙 `INDEX.md`도 만들 수 없다. filesystem tree가 inventory 역할을 하며, lifecycle/class folder와 repository search로 문서를 찾는다. 중앙 index를 없애면 Agent Note를 옮길 때마다 같은 파일을 다시 생성하면서 생기던 merge hotspot을 피할 수 있다.

### lifecycle마다 문서 형식이 다르다

모든 active Agent Note는 `# Agent Note: <title>`과 folder에 맞는 `Status:`로 시작한다. 본문의 첫 section은 `## Problem`이다. 모든 Agent Note는 실제로 검토한 대안과 탈락 이유를 `## Alternatives considered`에 기록한다.

| lifecycle | 필수 내용 | 갱신 방식 |
|---|---|---|
| `proposed` | `Proposal`, `Acceptance criteria`, `Risks` | 미래형 계획과 open question을 허용한다. |
| `implemented` | 현재형 `Decision`, `Consequences` | proposal 단계의 plan·checklist를 제거하고 실제 shipped reality를 기록한다. |
| `rejected` | proposal 내용과 한 줄 rejection reason | 제안을 동결한다. guardrail 가치가 사라지면 English·Simplified Chinese·sidecar를 함께 삭제한다. |

`proposed → implemented`는 단순한 folder 이동이 아니다. `Proposal`을 현재형 `Decision`으로 바꾸고 acceptance criteria와 risk를 실제 consequence·verification으로 다시 써야 한다. `verify-agent-note-format`은 folder status와 section skeleton을 함께 검사한다.

### active record와 frozen history를 분리한다

`implemented` Agent Note는 현재 구현과 일치하도록 계속 갱신해야 하므로 유지 비용이 든다. rationale, negative guarantee, durable·wire semantics, security rule, ownership, 재도입 조건이 미래 변경을 안내한다면 active 상태로 남긴다. 구현이 끝나 미래 판단 가치가 낮아졌다면 age나 word count가 아니라 의미를 기준으로 archive한다.

archive 절차는 다음과 같다.

1. English·Simplified Chinese·sidecar로 이루어진 triplet 전체를 `archived/{class}/`로 이동한다.
2. 두 Markdown 파일의 `Status: implemented` 바로 아래에 같은 `Archived: YYYY-MM-DD`만 추가한다.
3. sidecar를 다시 기록하고 inbound link를 current authority 또는 archive 경로로 고친다.
4. append-only manifest에 path와 content hash를 seal한다.
5. 이후에는 파일을 수정·번역·이동·삭제하거나 outbound link를 보수하지 않는다.

`proposed` Agent Note는 archive하지 않는다. 더 이상 추진하지 않으면 `rejected`로 결론을 낸다. archive는 기본 repository search와 계속 바뀌는 documentation gate에서 제외하며, 과거를 조사할 때만 명시적으로 검색한다. 이 방식은 오래된 기록이 current context처럼 검색되는 위험을 줄인다.

## `docs/`: 현재 상태를 설명하는 계층형 문서

### 먼저 문서의 home과 형식을 결정한다

[`docs/AGENTS.md`](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/docs/AGENTS.md)는 사람이 읽는 문서를 먼저 tutorial 또는 reference로 분류하도록 요구한다.

- **tutorial:** 독자를 순서가 있는 작업으로 안내해 관찰 가능한 결과에 도달하게 한다. prerequisite와 난이도에 따라 개념을 소개한다.
- **reference:** 정해진 범위의 현재 behavior를 찾아볼 수 있게 설명한다. 교육을 위한 진행 순서는 만들지 않는다.

문서는 자기 subject를 필요한 깊이로 설명한다. 직접 하위 문서는 목적·책임·high-level behavior만 요약하고, 더 낮은 단계의 detail은 owning descendant로 옮긴 뒤 링크한다.

주요 tier의 책임은 다음과 같다.

- `docs/architecture.md`: subsystem을 가로지르는 composition, lifecycle, seam, extension point의 ordered map
- `docs/subsystems/`: subsystem별 type, semantics, wiring과 generated Cordis API reference
- `docs/cookbook/`: 번호가 있는 verification step을 포함한 단계별 how-to
- `docs/user/`: documentation website에 공개하는 product-facing guide
- package `README.md`: package config, semantics, limitation, extension point, Model Experience
- `docs/development.md`: contributor setup과 일상 workflow, CI의 요약
- `docs/postmortem/`: 사고의 root cause와 놓친 safety net, 추가한 guardrail
- generated catalog·graph: source와 generator에서 파생한 exhaustive reference

### 현재 상태만 쓰고 생성 source를 존중한다

일반 문서는 “previously”, “now”, PR·commit 나열 같은 change history 대신 현재 mechanism을 설명한다. 변경 이유와 버린 대안은 Agent Note에, 사고 이야기는 postmortem에 둔다. comment와 JSDoc도 reasoning transcript나 test walkthrough 대신 behavior, failure, timing, ownership, safe-use contract를 기록한다.

English generated reference는 손으로 고치지 않는다. source declaration·JSDoc·generator를 바꾼 뒤 Markdown을 재생성한다. gate는 catalog freshness, 문서에 붙여 넣은 TypeScript declaration, generated graph가 source와 일치하는지 각각 검사한다.

generated reference는 단순한 목차가 아니다. `tool-catalog`는 shipped tool plugin을 실제 context에 올려 model이 받는 name·description·JSON Schema를 수집한다. `config-catalog`는 package의 config type·JSDoc·runtime schema를 대조하고, `persistence-catalog`는 durable session event envelope과 payload를 열거한다. subsystem page의 Cordis service·event API와 module graph도 source에서 생성한다. Markdown을 직접 고치면 다음 generation에서 변경이 사라지거나 source와 모순된다. generator-first 갱신은 이 문제를 막는다.

### bilingual source와 public projection을 분리한다

범위에 포함된 active 문서는 같은 directory에 다음 sibling triplet을 둔다.

```text
foo.md
foo.zh.md
foo.i18n.yaml
```

English와 Simplified Chinese는 동등한 권위를 가진다. sidecar는 두 문서의 내용이 같다고 마지막으로 확인했을 때의 Git blob hash를 기록한다. PR에서 한쪽을 고치면 counterpart도 고치고 sidecar를 다시 기록해야 한다. gate는 triplet completeness, hash, language switcher, heading·list·table·code block·link 구조를 검사한다. 번역의 의미가 정확한지는 reviewer가 판단한다.

Documentation website도 별도의 Markdown copy를 두지 않는다. [`website/docs.ts`](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/website/docs.ts)는 `docs/`의 canonical source 가운데 공개할 page만 allowlist로 골라 route에 투영한다. `website/.generated/`는 disposable output이므로 직접 수정하거나 commit하지 않는다. 따라서 `docs/`의 모든 문서를 public site에 게시하지는 않는다. 내부 architecture·testing·postmortem·maintainer workflow는 repository에 남기고, 사용자에게 필요한 guide와 reference만 manifest로 공개할 수 있다.

## 한 변경이 문서 체계를 통과하는 방식

작성자는 문서 저장 위치를 나중에 정하지 않는다. change scope를 정할 때 함께 결정한다.

| 변경 상황 | 같은 PR에서 처리하는 문서 |
|---|---|
| 새 capability·cross-package behavior | Agent Note, owning subsystem·README·JSDoc, 관련 guide와 generated reference를 함께 갱신한다. |
| path·symbol·default만 변경 | `docs/`의 현재 설명과 기존 `implemented` Agent Note의 사실만 고친다. 새 Agent Note는 만들지 않는다. |
| 기존 decision을 뒤집음 | 새 Agent Note를 만들고 이전 Agent Note와 cross-link한다. 이전 결론을 반대로 덮어쓰지 않는다. |
| subtle·systemic·고비용 bug | decision은 bug-fix Agent Note에, escape mechanism과 guardrail은 postmortem에 둔다. |
| API·type·schema 변경 | source·JSDoc·generator를 고치고 catalog를 재생성한다. |
| proposal 구현 완료 | `implemented`로 옮기고 proposal 문체를 shipped decision 문체로 다시 쓴다. |
| 미래 판단 가치 소멸 | semantic review를 거쳐 triplet을 archive하고 content hash로 seal한다. |

새 model-facing tool이 대표 사례다. 작성자는 package와 schema, package README, owning subsystem, 필요한 guide를 함께 갱신한다. tool catalog는 실제 등록 schema에서 재생성한다. Agent Note는 선택 이유와 trade-off를 보존하며, English·Simplified Chinese counterpart와 sidecar도 같은 PR에서 갱신한다.

따라서 PR이 문서 동기화의 transaction boundary다. reviewer는 code와 함께 현재 사실의 owner, decision rationale, generated output의 일치 여부를 판단한다.

## 규칙을 `doc-sync`로 강제한다

`pnpm run doc-sync`는 문서 검증을 하나의 aggregate로 실행한다. 주요 검증 축은 다음과 같다.

- **구조와 링크:** 한 paragraph당 한 physical line, 상대 Markdown link와 fragment, source comment의 doc path, public repository link
- **코드와 문서 동기화:** TypeScript code fence compile, JSDoc, type-equivalent declaration, generated catalog·graph freshness
- **Agent Note:** lifecycle/classification, section format, archive triplet과 immutable manifest
- **다국어:** translation prompt와 English·Simplified Chinese·sidecar pairing
- **크기:** accretion이 잦은 standing document의 word budget
- **배포:** canonical source의 website projection, VitePress build, published fragment

Word budget은 모든 문서를 짧게 만들기 위한 quota가 아니다. `AGENTS.md`, architecture, testing policy처럼 계속 커지기 쉬운 standing document만 검사한다. 초과하면 먼저 적절한 tier로 **relocate**하고, 다음으로 **condense**한다. 꼭 필요한 내용일 때만 PR에서 근거를 밝히고 ceiling을 올린다. exhaustive catalog나 decision record에는 길이를 이유로 일괄 ceiling을 적용하지 않는다.

### gate가 보장하는 것과 보장하지 않는 것

`doc-sync`가 green이면 path·format·pairing record·generated freshness·build 같은 기계적 invariant가 맞는다는 뜻이다. 그러나 `doc-sync`는 설명이 실제 behavior를 정확히 나타내는지, 두 언어의 의미가 같은지, alternative를 정직하게 기록했는지는 판단하지 못한다. semantic accuracy와 문서 배치는 reviewer가 판단한다.

archive에는 일반 gate를 의도적으로 적용하지 않는다. sealed artifact가 바뀌지 않았다는 사실은 검증하지만, archived document의 outbound link와 기술 사실은 시간이 지나며 stale해질 수 있다. 따라서 active code와 docs를 current authority로 사용하고, archive는 historical evidence로만 사용한다.

## 실제 tree와 git history에서 확인한 운영 방식

아래 내용은 규정이 아니라 기준 commit의 tree와 git history에서 확인한 사실이다.

- active English Agent Note는 `proposed` 25개, `implemented` 505개, `rejected` 11개다. 각 Agent Note에는 `.zh.md`와 `.i18n.yaml` counterpart가 있다.
- archive에는 Agent Note triplet 142개, 즉 sealed artifact 426개가 있다.
- 중앙 Agent Note `INDEX.md`는 없다. `.rgignore`는 `archived/`를 기본 검색에서 제외한다.
- git history를 보면 이 문서 관리 체계는 운영 문제를 해결하는 과정에서 강화되었다.
  - 2026-07-04: standing document의 중복·팽창에 대응해 tier taxonomy와 word budget을 도입했다.
  - 2026-07-13: website copy drift를 막기 위해 `docs/` canonical source와 disposable projection을 분리했다.
  - 2026-07-19: merge hotspot이던 generated Agent Note index를 제거하고, non-trivial change의 Agent Note 의무를 추가했다.
  - 2026-07-26: 유지 가치가 낮은 구현 결정을 삭제하지 않으면서 current corpus에서 분리하기 위해 frozen archive를 도입했다.
  - 2026-08-13: repository link가 유효해도 VitePress heading fragment가 깨질 수 있어 published fragment 검증을 추가했다.

## 이 방식을 재사용할 때의 최소 원칙

1. **현재 사실, 결정 근거, 사고 기록, 동결 역사를 나누고 각 사실에 owner를 하나만 둔다.**
2. **결정 문서에는 대안과 trade-off를 남기고 lifecycle이 바뀌면 본문도 다시 쓴다.**
3. **generated 문서는 generator에서 갱신하고 링크·freshness·translation·publication은 CI로 검증한다.**
4. **archive 여부는 age가 아니라 미래 의사결정 가치로 판단한다. archive는 current authority와 검색 context에서 분리한다.**

## 주요 근거

- [Root `AGENTS.md`](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/AGENTS.md)
- [Agent Notes 규칙](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/.agents/notes/README.md)
- [Implemented Agent Notes 규칙](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/.agents/notes/implemented/AGENTS.md)
- [Archived Agent Notes 규칙](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/.agents/notes/archived/AGENTS.md)
- [`docs/AGENTS.md`](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/docs/AGENTS.md)
- [Bilingual documentation contract](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/docs/i18n/README.md)
- [`doc-sync` gate 구성](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/scripts/run-gates.ts#L571-L615)
- [Documentation website manifest](https://github.com/deepseek-ai/deepseek-harness/blob/47f943859bef60e4160492346772ded9b24f765a/website/docs.ts)
