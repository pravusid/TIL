# 하네스 엔지니어링: 에이전트 우선 개발 환경 설계

> [!abstract] TL;DR
>
> - **출처 URL:** [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)
> - **관련 영상:** [Extreme Harness Engineering](https://www.youtube.com/watch?v=CeOXx-XTYek)(2026-04-08)
> - **원문 날짜·기준 버전:** **2026-02-11** 공개된 영문 원문을 2026-08-18에 확인했다. 별도 문서 버전은 없으며, OpenAI sitemap의 마지막 수정 시각은 2026-06-10이다.
> - **주제:** 사람이 코드를 직접 작성하는 대신 agent가 안정적으로 일할 수 있는 환경, 지식 기반, 아키텍처 제약, 검증·피드백 루프를 설계하는 방법.
> - **핵심 결론:** agent의 생산성은 model 성능만으로 결정되지 않는다. repository 안에서 필요한 사실과 시스템 상태를 읽을 수 있게 하고, 중요한 규칙을 문서가 아니라 lint·구조 테스트·도구로 강제하며, 결과를 스스로 검증할 수 있는 feedback loop를 제공해야 한다.
> - **적용 조건:** agent의 높은 처리량을 활용하면서도 코드베이스의 일관성을 유지하려는 팀에 유용하다. 다만 이 사례는 agent-first greenfield repository와 높은 자동화 투자를 전제로 하므로, 최소 merge gate나 agent 자율성을 일반적인 저장소에 그대로 적용해서는 안 된다.
> - **확인 범위:** 원문의 실험 결과, repository 지식 기반, architecture enforcement, autonomy, entropy 관리와 한계를 정리했다. 아래의 장기기억·단기기억 분류는 원문을 바탕으로 한 적용 해석이며 원문이 직접 제시한 용어가 아니다. `관련 영상` 섹션은 사용자가 제공한 영상의 자동 생성 transcript를 기준으로 정리했다.

## 실험의 전제와 결과

OpenAI의 소규모 팀은 5개월 동안 사람이 코드를 직접 작성하지 않고 Codex가 만든 코드만으로 내부 beta 제품을 구축했다. application logic, test, CI, 문서, observability, 내부 도구까지 Codex가 작성했다.

- 2025년 8월 말 빈 repository에서 시작했다.
- 약 100만 줄 규모의 application·infrastructure·tooling·문서가 만들어졌다.
- 초기 3명의 engineer가 약 1,500개 pull request를 열고 merge했다.
- 팀은 수작업 개발보다 약 10배 빠르게 구축했다고 추정했다.
- 제품은 내부 사용자와 외부 alpha tester가 실제로 사용했다.

이 실험의 핵심은 “agent가 코드를 쓸 수 있는가”가 아니다. 사람의 역할을 **코드 작성자에서 환경 설계자, 의도 명세자, feedback loop 설계자**로 바꾸었을 때 무엇이 필요한지를 확인하는 데 있다.

## Engineer의 역할은 agent가 일할 수 있는 조건을 만드는 것이다

초기 진행이 느렸던 원인은 Codex의 코딩 능력보다 환경의 명세 부족이었다. agent에게 high-level 목표를 수행하는 데 필요한 도구, 추상화, 구조가 없었다.

팀은 실패할 때 prompt를 더 강하게 반복하지 않았다. 대신 다음 질문을 했다.

> 어떤 capability가 빠졌으며, 그것을 agent가 읽을 수 있고 기계적으로 지킬 수 있게 하려면 무엇을 만들어야 하는가?

사람은 큰 목표를 설계·구현·review·test 같은 작은 building block으로 나누고, Codex가 각 building block과 다음 단계에 필요한 도구를 만들게 했다. agent는 `gh`, repository script, repository에 포함된 skill을 직접 사용하고, 자체 review와 추가 agent review를 반복하며 pull request를 완료했다.

## 시스템 상태를 agent가 읽을 수 있게 만든다

Agent 관점에서는 실행 중 접근할 수 없는 정보가 사실상 존재하지 않는다. 따라서 repository 문서뿐 아니라 application UI와 운영 상태도 agent가 관찰할 수 있어야 한다.

- git worktree마다 application instance를 독립적으로 실행한다.
- Chrome DevTools Protocol, DOM snapshot, screenshot, navigation skill로 UI를 직접 조작하고 검증한다.
- worktree마다 격리된 observability stack을 제공한다.
- agent가 LogQL과 PromQL로 log·metric·trace를 조회한다.
- task가 끝나면 해당 application instance와 observability data를 제거한다.

이 구성이 있으면 agent가 bug를 재현하고 수정 전후를 비교하거나, startup time과 critical journey latency 같은 정량 조건을 직접 검증할 수 있다. 원문에서는 한 번의 Codex 실행이 사람이 자는 동안 6시간 이상 한 task를 수행하는 사례도 보고한다.

## Repository 지식 기반을 기록 시스템으로 만든다

원문의 원칙은 **“1,000쪽짜리 설명서가 아니라 map을 제공하라”**이다. 거대한 instruction file은 task·code·관련 문서가 사용할 context를 밀어내고, 모든 항목을 중요하게 만들어 실제 우선순위를 흐린다. 오래된 규칙이 쌓여도 freshness·ownership·cross-link를 기계적으로 검사하기 어렵다.

그래서 `AGENTS.md`를 백과사전이 아니라 목차로 사용한다. 약 100줄의 짧은 `AGENTS.md`만 기본 context에 넣고, 깊은 사실은 구조화된 `docs/`의 owning document로 연결한다.

```text
AGENTS.md
ARCHITECTURE.md
docs/
├── design-docs/
│   ├── index.md
│   ├── core-beliefs.md
│   └── ...
├── exec-plans/
│   ├── active/
│   ├── completed/
│   └── tech-debt-tracker.md
├── generated/
│   └── db-schema.md
├── product-specs/
│   ├── index.md
│   ├── new-user-onboarding.md
│   └── ...
├── references/
│   ├── design-system-reference-llms.txt
│   ├── nixpacks-llms.txt
│   ├── uv-llms.txt
│   └── ...
├── DESIGN.md
├── FRONTEND.md
├── PLANS.md
├── PRODUCT_SENSE.md
├── QUALITY_SCORE.md
├── RELIABILITY.md
└── SECURITY.md
```

이 구조는 다음 역할을 나눈다.

- `AGENTS.md`: agent가 출발할 작은 지도와 deeper source of truth의 pointer
- `ARCHITECTURE.md`: domain과 package layering의 상위 지도
- `design-docs/`: 설계 문서, 검증 상태, agent-first core belief
- `product-specs/`: 제품 동작과 요구사항
- `exec-plans/`: 복잡한 작업의 진행 상태와 decision log
- `generated/`: schema처럼 source에서 생성한 reference
- `references/`: 외부 도구와 system을 agent가 읽을 수 있게 만든 reference
- `QUALITY_SCORE.md`: product domain과 architecture layer별 gap 추적
- `RELIABILITY.md`·`SECURITY.md` 등: cross-cutting policy와 품질 기준

Agent는 작은 진입점에서 시작하고 필요할 때 더 깊은 문서만 읽는다. 이 **progressive disclosure**가 context 사용량을 제한하면서도 큰 repository를 탐색할 수 있게 한다.

문서 구조도 자동화 대상으로 취급한다. 전용 lint와 CI가 freshness, cross-link, structure를 검사하고, 반복 실행되는 `doc-gardening` agent가 실제 code behavior와 어긋난 오래된 문서를 찾아 수정 pull request를 연다.

### 장기기억과 단기기억으로 해석하기

> [!note] 적용 해석
> 원문은 장기기억·단기기억이라는 분류를 직접 사용하지 않는다. 아래 구분은 repository 지식 기반과 execution plan 운영을 memory lifecycle로 옮긴 해석이다.

| 구분 | 역할 | 후보 | 처리 원칙 |
|---|---|---|---|
| 장기기억 | 여러 session에서 재사용할 현재 사실·결정·제약 | architecture, design decision, product spec, reliability·security policy, generated schema, validated reference | repository 안에서 versioning하고 index·link·freshness를 검증한다. `AGENTS.md`는 내용을 복제하지 않고 위치만 안내한다. |
| 단기기억 | 한 session이나 task의 진행 과정을 복원할 시계열 기록 | journal, prompt·tool activity, raw research, lightweight plan, 미확정 가설 | 별도의 시간순 기록으로 보관하고 기본 context에는 넣지 않는다. task 종료 시 재사용할 사실과 결정만 장기기억으로 승격하고 나머지는 만료·보관한다. |

`exec-plans/active/`는 두 층의 중간에 있다. task가 진행되는 동안에는 durable working memory로 사용하고, 완료 후에는 결과를 `completed/`에 보존하되 현재 architecture·product contract는 owning long-term document에 반영한다. session journal 전체를 장기기억으로 취급하면 오래된 진행 상황과 현재 사실이 섞이므로, journal은 승격 후보를 제공하는 시계열 원천으로만 다루는 편이 안전하다.

```text
session journal / raw plan
          │
          ▼ 검토·요약·검증
재사용할 사실·결정·제약 ──► 장기 문서의 owning section
          │
          └───────────────► 나머지는 만료 또는 history로 보관
```

## 고정된 architecture와 기계적 제약이 속도를 지킨다

문서만으로는 agent가 생성하는 대량의 code를 일관되게 유지할 수 없다. 원문은 구현 방법을 세세하게 지시하는 대신 **invariant와 허용 경계**를 강제한다.

각 business domain은 다음과 같은 고정 layer를 갖는다. 의존성은 정해진 방향으로만 이동한다.

```text
Types → Config → Repo → Service → Runtime → UI
```

Authentication, connector, telemetry, feature flag 같은 cross-cutting concern은 `Providers`라는 단일 명시적 interface를 통해 domain으로 들어온다. 허용하지 않은 edge는 custom lint와 structural test가 차단한다.

```text
Auth · Connectors · Telemetry · Feature flags
                     │
                     ▼
                  Providers
                     │
                     ▼
       각 business domain의 고정 layer와 허용 edge
```

보통 조직이 커진 뒤 도입하는 엄격한 architecture를 agent-first repository에서는 초기 전제 조건으로 둔다. agent의 처리량이 높을수록 일관되지 않은 pattern도 빠르게 복제되므로, 제약이 속도를 방해하는 것이 아니라 architecture drift 없이 속도를 내게 한다.

기계적으로 강제한 규칙의 예는 다음과 같다.

- 외부 data shape는 boundary에서 parse한다.
- structured logging을 사용한다.
- schema와 type naming convention을 지킨다.
- file size와 platform별 reliability requirement를 제한한다.
- custom lint error에 remediation instruction을 포함해 agent가 바로 수정할 수 있게 한다.

중앙에서는 boundary, correctness, reproducibility를 강제하고, 그 안에서는 agent가 구현 방식을 선택하게 한다. 결과가 사람의 style preference와 완전히 일치하지 않더라도 정확하고 유지 가능하며 다음 agent run이 읽을 수 있으면 허용한다. 반복되는 review comment나 bug는 문서에 남기거나 더 강하게 tooling과 lint rule로 승격한다.

## Feedback loop가 자율성을 만든다

Repository가 test, validation, review, feedback 처리, recovery를 직접 제공하면서 Codex는 하나의 prompt에서 다음 loop를 수행할 수 있게 되었다.

1. 현재 codebase 상태를 검증한다.
2. 보고된 bug를 재현하고 실패 영상을 기록한다.
3. 수정사항을 구현한다.
4. application을 직접 조작해 수정 결과를 검증하고 해결 영상을 기록한다.
5. pull request를 열고 agent·사람의 feedback에 응답한다.
6. build failure를 감지하고 수정한다.
7. 사람의 판단이 필요할 때만 escalate한다.
8. 변경을 merge한다.

이 자율성은 model의 일반 능력이 아니라 해당 repository가 제공하는 구조와 tooling에 크게 의존한다. 같은 투자가 없는 codebase에서 같은 결과를 가정하면 안 된다.

## 높은 처리량에는 지속적인 garbage collection이 필요하다

Codex는 좋은 pattern뿐 아니라 불균일하고 나쁜 pattern도 복제한다. 초기에는 사람이 매주 하루를 “AI slop” 정리에 썼지만 이 방식은 확장되지 않았다.

팀은 반복되는 human taste를 “golden principles”라는 기계적 규칙으로 repository에 넣고, background Codex task가 다음 작업을 주기적으로 수행하게 했다.

- principle 위반을 scan한다.
- domain과 layer의 quality grade를 갱신한다.
- 범위가 좁은 refactoring pull request를 연다.
- review가 단순한 변경은 자동 merge한다.

이는 garbage collection처럼 기술 부채를 작은 단위로 계속 회수한다. `doc-gardening`도 같은 원리로 stale documentation이 이후 agent context를 오염시키기 전에 제거한다.

## 적용할 때의 핵심 원칙과 한계

- Human attention을 가장 희소한 자원으로 보고, 반복 review와 상태 확인을 자동화한다.
- `AGENTS.md`에는 모든 규칙을 넣지 않고 지식 기반의 map만 둔다.
- 외부 문서, chat, 사람의 기억에만 있는 정보는 필요한 범위에서 repository-local artifact로 옮긴다.
- Agent가 UI·log·metric·trace를 직접 읽고 결과를 검증할 수 있게 한다.
- 중요한 규칙은 산문으로 반복하기보다 lint, structural test, schema, tool로 강제한다.
- 높은 생성 속도만큼 cleanup과 doc-gardening도 상시 실행한다.
- 짧은 pull request 수명과 최소 blocking gate는 수정 비용이 낮고 자동 검증이 충분한 이 사례의 trade-off다. 낮은 처리량이나 high-risk system에 그대로 적용할 원칙은 아니다.
- 완전한 agent-generated system이 여러 해 동안 architecture coherence를 유지하는지는 아직 검증되지 않았다.

원문의 결론은 software engineering의 규율이 사라진 것이 아니라 위치가 바뀌었다는 것이다. 규율은 code를 한 줄씩 작성하는 데서, agent가 복잡하고 신뢰할 수 있는 software를 만들 수 있도록 **환경, abstraction, feedback loop, control system을 설계하는 일**로 이동한다.

## 관련 영상

> [!note] 확인 범위
> 아래 내용은 사용자가 제공한 영상 transcript를 바탕으로 정리했다. transcript는 자동 생성본이라 고유명사·도구 이름에 오인식이 있을 수 있으며, 영상 화면(demo·diagram)은 확인하지 못했다.

### Extreme Harness Engineering — Ryan Lopopolo (Latent Space)

- **출처:** [Extreme Harness Engineering: 1M LOC, 1B toks/day, 0% human code or review](https://www.youtube.com/watch?v=CeOXx-XTYek) (2026-04-08 공개)
- **맥락:** 위 원문의 저자가 OpenAI Frontier 팀의 실험 과정과 후속 작업인 [Symphony](https://github.com/openai/symphony)를 설명한 인터뷰다.

#### 원문에 없던 운영 세부사항

- **실패를 decomposition 신호로 본다:** model이 작업을 해내지 못하면 prompt를 다시 쓰지 않고, 작업을 더 작은 building block으로 쪼개 도구를 먼저 만들게 했다. 초기 한 달 반은 직접 작성보다 약 10배 느렸지만, 이 비용으로 agent용 조립 환경을 갖췄다.
- **Build 시간을 1분 이내로 유지한다:** background shell이 생긴 뒤 model이 blocking 명령을 오래 기다리지 않게 되자, build system을 여러 차례 교체해 inner loop를 1분 이내로 맞췄다. 1분을 넘으면 build graph를 분해하는 신호로 삼는다. token이 싸고 병렬 실행이 가능하므로 build time 같은 invariant를 상시 gardening할 수 있다.
- **Agent가 환경을 띄운다:** 환경을 만든 뒤 agent를 넣는 대신 Codex를 진입점으로 실행하고, skill·script로 local observability stack을 필요할 때 띄우게 한다. reasoning model에는 정해진 state transition 상자보다 선택지와 context를 주는 편이 낫다는 판단이다.
- **Review agent 간 수렴 조건을 준다:** 작성 agent가 review agent의 지적을 모두 따르면 PR이 수렴하지 않았다. review agent에는 merge 쪽으로 기울고 P2보다 심각한 것만 제기하도록, 작성 agent에는 feedback을 보류하거나 반박할 수 있도록 선택권을 줬다.
- **Human review는 대부분 post-merge다:** 사람은 코드 작성자가 아니라 큰 조직의 tech lead처럼 표본을 보고 팀이 어디서 막히는지 추론한다. 개별 구현보다 tracing·metric을 기본 제공하는 공용 primitive를 쓰는지를 본다. native app이라 release branch 생성과 smoke test는 여전히 사람이 승인한다.
- **PR lifecycle 전체를 위임한다:** `$land` skill이 PR push, review·CI 대기, flaky test 수정, upstream merge와 conflict 해결, merge queue 진입까지 처리한다. 사람은 conflict 자체를 신경 쓰지 않는다.
- **장애 대응도 지식으로 남긴다:** timeout 누락으로 page가 오면 수정과 함께 "모든 network call에 timeout을 둔다"는 reliability 문서 갱신을 Codex에 요청한다. 이 문서는 작성 agent, test 추출, review agent가 함께 참조한다. Grafana dashboard JSON도 Codex가 작성하므로 alert·log·dashboard 사이의 공백을 한 번에 메울 수 있다.
- **Harness의 본질은 non-functional requirement를 context로 옮기는 일이다:** 문서, 오류 메시지에 해결 방법을 담은 lint, review agent는 모두 engineer 머릿속의 "좋은 코드" 기준을 agent에게 주입하는 수단이다. agent의 실수는 아직 적히지 않은 요구사항을 드러내는 신호다.
- **Skill은 적게 유지한다:** repository에는 skill이 6개 정도뿐이고, 빠진 흐름은 새 skill보다 기존 skill에 먼저 넣는다. 사람의 습관보다 agent 행동을 바꾸는 편이 싸다.
- **팀 단위 학습을 자동화한다:** 팀 전체의 Codex session log를 모아 매일 agent loop로 분석하고, 개선점을 repository에 반영한다. PR comment와 build 실패도 agent가 context를 놓친 신호로 수집한다.
- **Agent용 CLI는 token 효율이 중요하다:** 성공 출력은 숨기고 실패만 보여주도록 wrapper를 둔다(예: formatter의 silent 옵션, 재귀 test runner 출력 요약). MCP는 도구 정의가 context에 강제로 주입되고 compaction을 방해해 비관적으로 보며, Playwright MCP 대신 작은 CLI shim을 쓰게 됐다. UI 배치를 보여줄 때는 image를 ASCII art로 변환해 함께 주기도 한다.
- **Human legibility를 위한 도구가 불필요할 수 있다:** on-call engineer가 trace tarball 시각화 도구를 만들었지만, Codex에 tarball을 바로 주고 분석을 맡기면 됐다.
- **Dependency 내재화:** 수천 줄 규모의 dependency는 필요한 부분만 in-house로 구현할 수 있다. 다만 대규모 소프트웨어의 scale·security 검증이 쌓인 dependency는 예외라는 반론도 함께 다뤘다.
- **Harness는 on-policy여야 한다:** model 출력을 제한하는 별도 scaffold는 model이 발전하면 버려지기 쉽다. test·lint처럼 model이 이미 만드는 code 안에 guardrail을 두면 model 발전과 충돌하지 않는다.

#### Symphony와 ghost library

- engineer당 PR이 하루 5~10개로 늘자 여러 tmux pane을 오가는 context switching이 병목이 됐다. Symphony는 issue tracker(Linear)의 ticket마다 agent를 띄워 완료까지 끌고 가는 orchestrator로, model이 process supervision에 맞다고 판단해 Elixir로 구현했다.
- 사람의 review는 merge 가능 여부만 보는 저비용 판단이어야 한다. 불가하면 ticket을 rework 상태로 옮기고, service가 worktree와 PR을 버린 뒤 처음부터 다시 시작한다. 이때 왜 버려졌는지 원인을 먼저 고친다.
- 사람 여러 명이 agent 여러 개를 쓰면 상태 공유가 어려워진다. 팀은 45분 daily standup을 하고, repository를 약 500개 package로 잘게 나눠 서로 겹치지 않게 했다.
- Symphony는 구현 대신 spec으로 배포했다(ghost library). spec을 쓰고, 별도 Codex가 구현하고, 또 다른 Codex가 upstream과 비교해 spec을 고치는 loop를 반복해 재현 정확도를 높였다. Linear·GitHub 같은 구체 도구는 교체 가능한 요소로 적었다.
- agent가 PR에 동작 영상을 첨부하게 해, reviewer가 전체 trajectory 대신 압축된 증거로 판단하게 한다.

#### 아직 어려운 영역

- 새 제품 아이디어를 mock에서 동작하는 prototype으로 만드는 zero-to-one 작업
- 적절한 interface 형태를 모르는 대규모 refactoring과 monolith 분해

두 영역 모두 사람 머릿속의 요구사항을 context로 꺼내는 일이 병목이다. template, 강한 framework 선택 같은 scaffold로 결과 분산을 줄일 수 있다고 본다.
