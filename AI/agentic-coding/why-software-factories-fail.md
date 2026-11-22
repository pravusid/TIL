---
title: 소프트웨어 팩토리가 실패하는 이유: 하니스만으로는 부족하다
original_title: Why Software Factories Fail
author: Dex Horthy (@dexhorthy)
source: https://x.com/dexhorthy/status/2080697380379427275
related_sources:
  - https://x.com/dexhorthy/status/2081058573556306030
  - https://x.com/dexhorthy/status/2081797628552270027
  - https://www.youtube.com/watch?v=Ib5GBkD555M
published: 2026-07-24
tags:
  - ai
  - agentic-coding
  - software-factory
  - code-quality
  - code-review
---

# 소프트웨어 팩토리가 실패하는 이유: 하니스만으로는 부족하다

> [!abstract] TL;DR
>
> - **출처 URL:** [1부](https://x.com/dexhorthy/status/2080697380379427275), [2부](https://x.com/dexhorthy/status/2081058573556306030), [3부](https://x.com/dexhorthy/status/2081797628552270027), [발표 영상](https://www.youtube.com/watch?v=Ib5GBkD555M).
> - **원문 날짜:** 1부는 **2026-07-24 16:51 UTC**, 2부는 **2026-07-25 16:46 UTC**에 게시되었고 **2026-07-27 20:30 UTC**에 수정되었다. 3부는 **2026-07-27 17:43 UTC**에 게시되었다. 영상은 **2026-07-23 09:30 PDT**에 공개되었고 길이는 **19분 17초**다.
> - **기준 버전:** 3부의 실험은 `Opus 4.8`, `Sonnet 5`, `Opus 5`를 Claude Code 하니스에서 비교했다. SlopCodeBench는 원문이 **2026년 3월**에 나온 장기 코딩 벤치마크로 설명한다.
> - **주제:** 모델이 코드를 빠르게 생성하는 것과 코드베이스를 장기간 유지·개선하는 것은 다른 문제이며, 하니스와 자동화만으로 품질 문제를 해결할 수 있는지에 대한 검토.
> - **핵심 결론:** 테스트 통과를 보상하는 현재의 모델 학습은 유지보수성과 설계 품질을 충분히 보상하지 않는다. 따라서 `lights-off` 소프트웨어 팩토리에서 사람의 코드 리뷰를 제거하면 코드베이스 품질이 악화될 수 있다. 저자는 생산성의 핵심을 **사전 정렬, 사람의 설계 개입, 작은 수직 슬라이스, 코드 읽기**로 되돌리자고 주장한다.
> - **적용 조건:** 장기간 유지하는 복잡한 production·brownfield 코드베이스에 대한 주장이다. 복사 문구, 일회성 스크립트, 재현 절차가 명확한 작은 버그처럼 오해 비용이 낮은 작업은 원문도 바로 agent에 맡길 수 있다고 예외를 둔다.
> - **영상 요약:** 영상은 1부와 2부의 논지를 발표 형식으로 설명한다. 모델 학습과 유지보수성의 불일치, `lights-off` 실험의 실패, product review → system architecture → program design → vertical slices 순서의 대응책을 다룬다.
>
> [!note] 확인 범위
> X Article 본문과 공개 메타데이터를 기준으로 3편의 논리 전개와 수치를 정리했다. 원문 이미지 중 핵심 수치가 있는 도표만 저장하고 판독 가능한 축·범례·단위를 본문에 병기했다. 이미지는 X Article에 삽입된 원본 도표이며 재구성하지 않았다. 영상은 YouTube 페이지의 제목·게시일·길이·설명·타임스탬프와 X Article의 “talk version” 설명을 기준으로 요약했으며, 영상 음성 전체를 별도 전사한 요약은 아니다.

## 시리즈 구성

| 순서 | 원문 제목                                                                                 | 게시일     | 핵심 내용                                                  |
| ---- | ----------------------------------------------------------------------------------------- | ---------- | ---------------------------------------------------------- |
| 1부  | _Why Software Factories Fail_ — _or: the harness is not enough_                           | 2026-07-24 | `lights-off` 팩토리와 모델 학습·벤치마크의 한계            |
| 2부  | _Why Software Factories Fail: Turning the lights back on_                                 | 2026-07-25 | 사람의 리뷰를 복원하고 사전 설계로 리뷰 비용을 줄이는 방법 |
| 3부  | _Why Software Factories Fail: Benchmarking the new frontier_                              | 2026-07-27 | SlopCodeBench로 장기 코드베이스 유지 능력을 측정한 실험    |
| 영상 | _Harness Engineering is not Enough: Why Software Factories Fail — Dex Horthy, HumanLayer_ | 2026-07-23 | 1·2부 논지를 압축한 AI Engineer 발표                       |

## 1부: 하니스만으로는 부족하다

### 루프를 더 넣자는 소프트웨어 팩토리 서사

저자는 AI 코딩을 production에 넣기 위해 `loop engineering`을 늘리자는 흐름을 소개한다. StrongDM의 `lights-off software factory`처럼 사람이 코드를 읽거나 쓰지 않는 공장 모델도 이 흐름에 포함된다.

이 서사의 전제는 다음과 같다.

1. 사람이 병목이다.
2. 모델은 충분히 좋아졌다.
3. 코드는 무료다.
4. 더 많이 ship하면 된다.

저자는 OpenAI의 Ryan Lopopolo가 소프트웨어 팩토리와 Symphony를 설명한 글·발표를 언급한다. 그는 관련 인물들이 유능하다는 점을 인정하면서도, 가장 냉소적으로 보면 이 흐름이 “slop cannon”에 더 많은 투자금을 넣기 위한 명분이 될 수 있다고 말한다.

### 운영 신호는 속도와 함께 나빠질 수 있다

저자는 AI Engineer Europe에서 Mario가 coding-agent 사고를 줄이기 위해 속도를 늦추자고 호소한 일과, Matt Pocock이 코드베이스가 이전보다 빠르게 무너진다고 말한 일을 언급한다. StrongDM의 `lights-off` 결과에 대해서는 당시 공개된 자료만으로 확정적인 결론을 찾지 못했다고 선을 긋는다.

저자가 인용한 [Faros AI의 AI Engineering Report 2026](https://www.faros.ai/research/ai-acceleration-whiplash)은 AI 코딩 도구 도입 이후 다음과 같은 상관 신호를 제시한다.

- PR당 incident: **+242.7%**
- 월간 incident: **+57.9%**
- 개발자당 bug: **+54%**. 2025년 보고서의 **+9%**와 비교한 수치다.
- PR당 bug: **+28.7%**
- 조사 데이터: **4,000개 팀의 개발자 22,000명**

저자는 이 보고서가 인과관계를 입증하는 결정적 증거가 아니라 **correlation signal**이라고 강조한다. 다만 자신의 경험과 방향이 맞는다고 평가한다.

### “사용법이 잘못됐다”는 반론은 충분하지 않다

저자는 coding agent를 잘 사용하지 못하는 것은 사용자의 skill issue라는 반론을 소개한다. `token-maxxing`이 효과가 없으면 더 많은 토큰과 더 나은 프롬프트가 필요하고, 결국 코드를 읽지 않아도 된다는 식의 조언이다.

저자는 오랫동안 coding agent 사용법을 연구했고, 관련 강연이 YouTube에서 누적 약 **100만 조회**를 얻었다고 말한다. 그가 비판하는 온라인 조언의 약속은 다음 세 가지를 동시에 얻는 것이다.

- **10~100배** 빠른 개발
- 높은 품질
- 사람이 code review를 하지 않아도 되는 workflow

그 방법으로 더 많은 linter, PR review bot, `adversarial review` 같은 문구를 추가하면 소프트웨어가 사고 없이 스스로 만들어진다고 주장한다. 저자는 이 약속을 부정하며 문제의 원인이 하니스 설정이 아니라 모델 학습에 있다고 전개한다.

### 이 글은 vibe coding 일반론이 아니다

저자는 소규모 side project와 10년 된 enterprise system의 유지보수는 제약이 거의 다르다는 Addy Osmani의 구분을 인용한다. 자신도 여전히 vibe coding을 하지만, 이 글의 대상은 복잡한 코드베이스에서 production software를 유지하는 사람이다.

전통적인 `brownfield` 코드베이스가 10년 된 Java 시스템을 뜻했다면, 현재의 agent-built codebase는 **3~6개월**만 지나도 작업이 느려지고 새 기능을 추가하는 방식이 바뀔 수 있다고 저자는 관찰한다. 이 기간은 통계가 아니라 저자의 경험적 주장이다.

### 소프트웨어 팩토리의 흐름

저자는 `software factory`라는 용어가 software engineering이라는 용어와 함께 **1968년 NATO conference**에서 시작되었다고 설명한다. 2022년, 즉 AI 이전의 일반적인 팩토리는 다음 순서로 동작한다.

1. 엔지니어, PM, 리더가 만들 것을 결정한다.
2. Linear나 Jira 같은 tracker에 작업을 넣는다.
3. 사람이 ticket을 가져가 구현하고 테스트한다.
4. PR을 열고 자동 검사를 수행하며 사람이 코드를 리뷰한다.
5. 문제가 있으면 구현 단계로 돌아간다.
6. production에 배포한다.
7. monitoring으로 장애를 감지한다.
8. 사용자의 bug report와 feature request를 다시 tracker로 보낸다.

저자는 AI가 들어오기 전부터 이 흐름에 여러 feedback loop가 있었다고 말한다. 구현과 리뷰 모두 수 시간 또는 수 일이 걸리므로, 팀은 planning·architecture proposal·sprint planning으로 작업을 앞당겨 정렬한다. 이 방식은 rework를 줄이고, 잘 작성된 긴 PR의 리뷰 시간을 줄인다.

### Agentic software factory

Ramp, Stripe, WorkOS, Brex 등은 agent factory가 코드의 약 **75%**를 ship한다고 설명했다. agentic factory는 기존 흐름에서 “사람이 구현한다”를 “agent가 구현한다”로 바꾼 형태다.

- 구현 시간은 수 시간·수 일에서 수 분·수 시간으로 줄어든다.
- 사람은 여전히 코드를 읽고 변경을 테스트해야 하므로 review가 병목이 된다.
- agentic code review와 agentic regression testing으로 review를 빠르게 만든다.
- incident를 자동 PR로 연결하고 사용자 feedback도 구현 queue로 보낸다.

이때 문제는 queue에 얼마나 많은 작업을 넣을 수 있는지, 그리고 결과를 얼마나 빨리 review·test할 수 있는지가 된다.

### `lights-off` software factory

Dan Shapiro가 이름 붙이고 Simon Willison이 StrongDM의 구현을 설명한 `lights-off` 모델은 사람이 코드를 읽지 않는 방식이다. 이 모델은 human code review를 제거하고 다음 항목에 투자를 옮긴다.

- agent가 자신의 결과를 테스트하게 만들기
- sandbox와 orchestration
- 자동화된 review
- monitoring
- rollout
- 사용자 feedback signal 수집

이제 사람의 일은 agent에게 얼마나 많은 것을 만들게 할지 결정하는 한 가지 질문으로 축소된다. 저자는 이를 “바다를 얼마나 끓일 것인가”라는 표현과 연결한다.

### 저자의 `lights-off` 실험은 실패했다

저자는 **2025년 7월**에 사양과 ticket만 읽고 소규모·중간 규모 작업을 background agent에 맡기는 완전한 `lights-off`를 시도했다.

몇 달 뒤 agent가 고급 prompting과 workflow로도 해결하지 못하는 문제가 생겼다. 팀은 context-aware research를 모아 모델의 “smart zone”에 넣고, agent에게 10가지 방식으로 재현을 시켰다. 결국 저자가 세 달 동안 읽지 않던 코드베이스를 직접 다시 파고들어야 했다.

그동안 다음 일이 발생했다.

- 사이트가 중단되었다.
- 사용자가 불만을 제기했다.
- 저자는 시스템에 들어간 slop code를 읽으며 고통을 겪었다.

첫 incident 뒤에는 속도를 위해 감수할 만한 위험이라고 생각했다. 그러나 **2025년 11월경 세 번째** 문제가 발생하자 처음부터 다시 작성하는 편이 쉽다고 판단했다. 공동 창업자는 VS Code에서 **2주** 동안 패턴을 직접 구현했다.

### 모델은 시간이 지날수록 코드베이스 품질을 낮춘다

저자가 말하는 maintainability는 한 부분을 바꿀 때 다른 부분을 깨뜨리지 않는 능력이다. 한 변경을 여러 위치에 반복해야 하는 Martin Fowler의 **shotgun surgery**가 대표적인 사례다.

저자의 관찰은 다음처럼 구분된다.

- 일회성 문제 해결과 새 marketing site의 vibe coding: 모델이 크게 좋아졌다.
- 시간이 지나도 코드베이스 품질을 유지·개선하는 능력: 저자가 보기에는 크게 좋아지지 않았다.

저자는 이를 증명할 수 없고 독자도 반증할 수 없다고 말한다. 1부의 당시 결론은 다음 문장이다.

> THERE ARE NO GOOD BENCHMARKS for a model's ability to maintain codebase quality

3부에서 저자는 이 문장이 완전히 참은 아니었다고 정정하고 SlopCodeBench를 소개한다.

### Claude Code는 하니스 내부의 reinforcement learning으로 앞섰다

저자는 Claude Code가 출시 후 1년이 지나지 않아 매출 **약 `$4B`에서 `$9B`** 수준으로 커졌다는 사례를 든다. 이는 저자가 제시한 수치이며 이 문서에서 별도로 검증하지 않았다.

`aider`, `cline`, `codebuff`도 `read`, `write`, `edit`, `grep`, `bash`와 같은 도구를 사용했고 context engineering도 좋았지만, 도구 호출이 가끔 실패해 같은 edit를 반복하는 문제가 있었다. 2024년 SWE-Agent 논문은 ReadFile 결과의 line number 표시나 Edit 도구의 find/replace와 line-range 방식 같은 작은 도구 형태의 차이가 큰 영향을 줄 수 있다고 설명한다.

저자는 Anthropic이 실제로 배포할 하니스 안에서 model을 RL한 것이 Claude Code의 중요한 차이라고 주장한다. 모델의 weight를 소유하고 특정 도구 호출에 맞게 모델 자체를 바꿀 수 있는 팀이, 하니스와 eval만 조정하고 weight를 바꿀 수 없는 팀보다 유리하다는 설명이다.

### Coding agent RL은 어떻게 동작하는가

저자가 요약한 coding-agent RL 흐름은 다음과 같다.

1. `fix my tests` 같은 문제를 해결하는 coding-agent trace를 생성한다.
2. `verifier`로 trace를 기준에 따라 점수화한다.
3. 좋은 trace의 확률은 높이고 나쁜 trace의 확률은 낮추도록 model weight를 업데이트한다.
4. 이 과정을 수 주 또는 수 개월 동안 수백만 번 반복한다.

핵심 문제는 `verifier`가 종종 한 차원으로 단순화된다는 점이다.

### 테스트 통과에는 나쁜 설계의 벌점이 없다

저자는 SWE-bench Multilingual의 작업이 Redis, jq, Django 같은 공개 저장소에서 가져온 약 **15분**짜리 작은 문제이며 reward가 사실상 0 또는 1이라고 설명한다.

- `FAIL_TO_PASS`: 요청한 문제를 고쳤는가.
- `PASS_TO_PASS`: 기존 동작을 깨뜨리지 않았는가.

예시로 `fastlane__fastlane-19304`를 든다. `zip` action이 선택적 두 parameter를 받고 곧바로 `.empty?`를 호출하므로 `include`와 `exclude`를 생략하면 실패한다. 사람이 만든 수정은 `nil`을 빈 배열로 바꾸는 **2줄**이었다.

평가에서는 수정 직전 commit과 bug report만 모델에 주고 golden patch와 grader용 test patch는 숨긴다. 모델의 patch를 보존한 뒤 모델이 test 파일을 수정한 부분을 버리고, benchmark의 test patch를 적용한다. 기존 `PASS_TO_PASS` 테스트와 새 `FAIL_TO_PASS` 테스트를 함께 실행한다.

이 평가에서는 테스트가 통과하면 모델이 어떻게 코드를 작성했는지와 관계없이 성공이다. 코드베이스의 maintainability를 낮췄다는 벌점은 없다.

> there is no penalty for eroding codebase maintainability

따라서 모든 것을 `try/catch`로 감싸거나 코드를 중복하는 방식처럼 당장의 테스트만 통과시키는 해법이 보상될 수 있다.

### 품질 검증은 테스트 통과보다 훨씬 어렵다

테스트 실행은 수 초 안에 pass/fail을 준다. 반면 나쁜 architecture의 비용은 수 주·수 개월·수 년 뒤 한 줄을 바꾸려 할 때 나타난다. 한 번의 변경을 11곳에 복사하고 다른 세 곳이 조용히 깨지지 않기를 바라는 상황이 그 예다.

저자는 오늘날 benchmark가 bad design을 평가하지 못한다고 말한다. `RL != Benchmarks`라는 반론을 인정하지만, maintainability가 RL에서 해결되었다면 benchmark 설계에도 그 흔적이 나타났을 것이라고 추정한다.

### 더 나은 평가를 향한 시도와 한계

저자는 다음 시도를 올바른 방향으로 본다.

- **SWE-Marathon:** “Excel의 모든 기능을 복제”하는 약 **400시간**짜리 작업과 단일 pass/fail보다 복합적인 reward channel.
- **DeepSWE:** 실제로 build된 적이 없는 OSS 저장소의 큰 작업을 사용해 training-set contamination을 피하는 방식. 다만 품질 문제까지 해결하지는 않는다.
- **Frontier Code:** 여러 PR에 걸친 작업, pre-patch 코드에서 실패하지 않는 test를 작성하면 감점하는 mutation testing, diff를 평가하는 judge model.

그러나 model이 좋은 코드와 나쁜 코드를 안정적으로 구별할 수 있다면 애초에 좋은 코드를 작성했을 것이라는 문제가 남는다. RL에는 빠르고 신뢰할 수 있는 oracle이 필요한데 maintainability에는 그런 oracle이 없다.

더 많은 review agent와 토큰은 명백한 실수를 잡아 **품질의 바닥(floor)**을 높일 수 있다. 그러나 좋은 설계를 RL로 가르치지 못하는 한 품질의 **천장(ceiling)**은 높이지 못한다. 저자는 현재의 방법들에 코드베이스를 맡기지는 않지만, pass/fail을 넘어 maintainability를 점수화하려는 첫 시도라고 평가한다.

## 2부: 불을 다시 켜기

### 사람을 다시 최종 judge로 둔다

2부의 출발점은 1부의 결론이다. 모델의 codebase quality 유지 능력을 신뢰할 수 없으므로 당분간 judge는 사람이다. 따라서 code review를 복원한다.

다만 구현이 끝난 뒤 긴 review를 하는 대신, AI를 활용해 다음 네 단계에서 사람의 판단을 앞쪽으로 옮긴다.

1. Product Requirements
2. System Architecture
3. Program Design
4. Vertical Slices

> “For now, the judge is you.”
>
> 당분간 코드를 판단하는 사람은 사람 자신이라는 뜻이다.

### Product review: 무엇을 왜 만드는지 고정한다

Product review는 무엇을 만들고 왜 만드는지를 짧게 고정하는 문서다. 두 문장짜리 요구나 긴 voice-note를 반구조화된 문서로 바꾼다.

먼저 다음 두 가지를 제품 관점에서 합의한다.

- 사용자의 실제 pain이 무엇인가.
- 배포 후 무엇을 읽으면 성공이라고 판단할 수 있는가.

성공 기준은 “어떤 workflow를 더 짧은 시간에 수행한다” 같은 사용자 결과일 수 있다. error rate, latency, 특정 support ticket의 감소처럼 낮은 수준의 지표일 수도 있다.

저자는 기술 세부사항으로 너무 빨리 들어가지 말고 사용자가 경험하는 문제에 머물러야 한다고 말한다. 기술 결정이 제품 결정을 막으면 현재까지의 결정을 남긴 뒤 architecture나 prototype research 단계로 옮긴다.

화면에 관한 논쟁은 설명보다 **rough HTML mockup**이 낫다. 저자는 실제 작업에서 JSON outline으로 기능을 고정한 뒤 두 개의 rough HTML 화면을 만든 사례를 제시한다.

모든 작업에 product review를 적용하지는 않는다.

- copy tweak
- 일회성 script
- 재현 절차가 명확한 bug

이런 작업은 agent에 바로 보낼 수 있다. product review는 agent가 의도를 오해했을 때 비용이 큰 변경을 대상으로 한다. 저자는 review를 작성자가 선택하는 `author-opt-in review` 방식으로 운영하고, PR을 review할 사람과 사전에 product·tech spec을 함께 검토하면 비용을 줄일 수 있다고 말한다.

### System architecture: 구성요소 사이의 계약을 맞춘다

Product review가 끝나면 services, endpoints, schemas, queues, stores가 어떻게 연결되는지 합의한다. 이 단계에서는 program design의 내부 세부사항까지 내려가지 않는다.

사람과 agent의 communication bandwidth를 높이기 위해 다음 시각화를 활용한다.

- sequence diagram
- contract와 endpoint shape
- data model과 transformation

Mermaid도 사용할 수 있지만, 지나치게 복잡해지거나 실제 합의가 되었다는 잘못된 확신을 줄 수 있다. Architecture는 model의 나쁜 습관을 미리 차단하는 데 효과적이지만, 고품질 코드를 보장하지는 않는다.

### Program design: architecture 아래의 코드 형태를 먼저 정한다

저자는 agentic coding에서 program design이 과소평가된다고 말한다. Architecture가 맞으면 model이 알아서 좋은 코드를 만들 것이라고 생각하기 쉽지만, 실제로는 다음 수준까지 결정해야 한다.

- type
- method signature
- program layout
- call stack

저자가 선호하는 표현은 긴 Mermaid 다이어그램보다 가벼운 pseudocode 시각화다.

- orchestration이나 control-flow 변경에는 call-stack tree를 사용한다.
- 변경 지점에는 diff syntax를 사용한다.
- file-tree diff로 코드베이스의 파일 배치를 확인한다.
- 핵심 새 함수의 type과 method signature를 명시한다.

모델이 초안을 만들고 사람이 논쟁하는 이 결정들은, 구현 후 code review에서 암묵적으로 결정할 때보다 훨씬 싸다.

> “30 minutes of planning saves hours of review.”
>
> 30분의 계획이 수 시간의 review를 절약한다는 저자의 경험적 주장이다.

### Vertical slices: 작은 실행 단위로 계속 확인한다

Model은 다음과 같은 `horizontal plan`을 선호한다.

1. Database Migrations
2. Service Layer
3. API
4. Frontend

이 순서는 수백~수천 줄을 작성한 뒤에야 전체 기능을 만져볼 수 있다는 문제가 있다. 저자는 AI 이전에는 2,000줄은커녕 500줄도 작성 중간에 확인하지 않고 넘어가는 일이 드물었다고 말한다.

저자가 제안하는 vertical slice의 예시는 다음과 같다.

1. API contract를 만들고 mock data를 제공한 뒤 `curl`로 테스트한다.
2. mock data를 소비하는 frontend를 만들고 browser에서 반복·개선한다.
3. API를 service layer에 연결한다. 이때 service는 먼저 mock data와 behavior를 제공한다.
4. database migration을 추가하고 service를 database에 연결한다.
5. business logic을 추가한다.
6. error handling을 추가한다.

각 단계에서 test·iteration·polish를 반복한다. 코드 품질이 중요하거나 해당 코드베이스에서 model을 신뢰하기 어렵다면 **100~200줄**마다 코드를 review하고 방향을 다시 잡는다. 작은 단위의 resteering이 2,000줄 뒤에 문제를 발견하는 것보다 싸다.

저자는 이 계획을 model이 사람의 steering 없이 일반적으로 설계하기 어렵다고 말한다. 따라서 사람은 다음 네 단계에 계속 개입해야 한다.

- Product Design
- System Architecture
- Program Design
- Vertical Slices

### 모든 작업에 전체 프로세스를 적용하지 않는다

저자의 대략적인 작업 분포는 다음과 같다.

- 약 **40%**는 바로 실행하거나 1~2회의 가벼운 feedback만 거친다.
- 중간 규모 작업은 product·system design을 한 문서에 합치고 단계를 나누지 않는다.
- 큰 작업은 전체 단계를 적용한다. 단, 큰 refactor처럼 product 단계가 의미 없는 작업은 건너뛴다.

대부분의 경우 model에는 한 번에 **1~3개 slice**만 맡기고 진행 중 코드를 review한다. 기능과 내부 구조를 초기에 다시 조정하는 편이, 2,000줄 이상의 코드가 쌓인 뒤 무엇이 깨졌는지 추적하는 것보다 쉽다.

### PR이 너무 많은 것이 아니라 나쁜 PR이 너무 많다

> “You don't have too many PRs. You have too many bad PRs.”
>
> PR의 개수보다 rework가 필요한 PR의 개수가 문제라는 뜻이다.

저자는 PR에 **20%**만 rework가 필요해도 지적 부담과 감정적 부담이 크다고 말한다. 그는 대부분의 AI oneshot PR이 **약 50%**에 가까운 rework를 요구한다고 추정한다. 이는 정량 연구 결과가 아니라 저자의 경험적 추정이다.

### 2026년의 제약 이론

저자의 핵심 제약은 당분간 사람이 코드를 읽어야 한다는 것이다. 모델은 어떤 일에는 강하고 다른 일에는 약하므로, 이를 없애려 하기보다 제약 안에서 process를 최적화해야 한다.

저자는 품질을 포기하고 **10~100배** 속도를 추구하기보다, 제약을 받아들이고 안전하게 **2~3배** 빨라지는 편을 제안한다.

마지막 조언은 다음과 같다.

1. 모델과 많이 일하며 제약을 학습한다.
2. 그 제약의 범위 안에서 시스템을 최적화한다.
3. leverage를 찾는다.
4. 코드를 읽는다.

## 3부: 장기 유지 능력을 측정하는 새로운 benchmark

### SlopCodeBench는 1부의 주장을 일부 수정한다

1부에서 저자는 codebase quality 유지 능력을 측정할 좋은 benchmark가 없다고 말했다. 3부에서는 그 주장이 완전히 참은 아니었다고 정정하며 [SlopCodeBench](https://arxiv.org/html/2603.24755v1)를 소개한다.

SlopCodeBench는 UW–Madison의 Gabe Orlanski 연구실에서 나온 **2026년 3월**의 long-horizon coding benchmark다. 기존 benchmark가 전체 문제를 처음부터 공개하는 문제를 다루기 위해, 하나의 challenge를 여러 `checkpoint`로 나눈다. Model은 다음 요구사항을 미리 알지 못하고, 새로운 요구가 공개될 때마다 기존 codebase를 진화시켜야 한다.

원 논문 당시의 strict pass rate는 다음과 같다.

- `GPT-5.4`: **11%**
- `Opus 4.6`: **17%**

저자는 이 benchmark가 아직 포화되지 않았다고 평가한다.

### Opus 5 실험의 범위

저자는 세 모델을 SlopCodeBench 일부에 투입하고 **6시간** 동안 실행을 지켜봤다.

| 항목              | 설정                                                                        |
| ----------------- | --------------------------------------------------------------------------- |
| 모델              | `Opus 4.8`, `Sonnet 5`, `Opus 5`                                            |
| 하니스            | Claude Code                                                                 |
| 문제              | `circuit_eval`, `database_migration`, `dynamic_config_service_api`          |
| 난이도·체크포인트 | easy 8개, medium 5개, hard 4개 = 총 17개                                    |
| 실행 방식         | 모델별·문제별 병렬 실행, checkpoint마다 fresh context window                |
| 프롬프트          | 세 모델에 동일한 prompt                                                     |
| 핵심 지표         | 새 테스트와 이전 checkpoint의 모든 regression test를 통과하는 `strict pass` |

3부 본문의 한 문장은 결과를 **23%**라고 표기하지만, 같은 문단의 수치와 도표는 `4/17 = 24%`를 가리킨다. 아래에서는 도표와 분수에 맞춰 **24%**로 기록한다.

### Strict pass는 결함을 누적한다

각 checkpoint의 출력은 CLI 또는 API server로 실행하고 held-out black-box test를 적용해 평가한다.

1. Model이 `ck1` 코드를 작성한다.
2. Eval harness가 `ck1`에 black-box test를 실행한다.
3. Model이 `ck2` 코드를 작성한다.
4. Eval harness가 `ck1`과 `ck2`의 테스트를 모두 실행한다.
5. 이후 checkpoint에서도 이전 테스트를 계속 포함한다.

앞 checkpoint의 defect가 남아 있으면 뒤 checkpoint가 통과하기 어렵다. 저자가 실행한 **9개 model×problem 조합**에서는 쉬운 문제를 포함해 어느 모델도 challenge의 마지막 checkpoint를 모든 테스트 통과 상태로 끝내지 못했다.

Benchmark 도표는 3개 문제와 17개 checkpoint의 checkpoint-level 평가를 모델 3개에 적용한 **51개 평가**로 표시한다. 9개는 model×problem 실행 조합이고 51개는 3×17 checkpoint 평가라는 차이가 있다.

### 최종 결과: Opus 5가 덜 나빴지만 세 문제 모두 실패했다

Strict pass 기준으로는 다음과 같다.

- `Opus 5`: **4/17 = 24%**. `circuit_eval`의 첫 세 checkpoint와 `database_migration`의 `ck1`.
- `Opus 4.8`: **1/17 = 6%**. `database_migration`의 `ck1`.
- `Sonnet 5`: **1/17 = 6%**. `database_migration`의 `ck1`.

저자는 최종 checkpoint에 defect가 하나도 없어야 성공이라고 정의하면 세 모델 모두 실패했다고 말한다. Opus 5가 상대적으로 덜 나빴을 뿐이다.

![SlopCodeBench 최종 결과. 범례는 Opus 5·Opus 4.8·Sonnet 5이며, 문제별 미해결 defect 수·전체 defect 수·모델별 비용(USD)을 보여준다. 축은 문제별 defect 0~40, 전체 defect 0~80, 비용 0~125달러다. 출처는 3부 X Article의 원본 도표이고 재구성하지 않았다.](imgs/why-software-factories-fail-part3-final-results.webp)

도표에서 읽을 수 있는 값은 다음과 같다.

| 문제                                       |      Opus 5 |   Opus 4.8 |   Sonnet 5 |
| ------------------------------------------ | ----------: | ---------: | ---------: |
| `circuit_eval` 미해결 defect               |           2 |         12 |          7 |
| `database_migration` 미해결 defect         |          11 |         15 |         26 |
| `dynamic_config_service_api` 미해결 defect |           9 |         14 |         37 |
| 전체 미해결 defect                         |      **22** |     **41** |     **70** |
| 비용                                       | **$120.64** | **$58.83** | **$46.70** |

세 모델 비용 합계는 **$226.17**이다. Opus 5는 Sonnet 5보다 약 **2.6배** 비싸지만 defect는 약 3분의 1이었다. 도표의 비용은 raw agent log 기준이며, runner가 Opus 5 비용을 **24%** 낮게 보고한다고 적혀 있다. 저자는 이 작은 subset만으로 비용을 더 쓰면 pass rate가 높아진다고 결론낼 수 없다고 명시한다.

### Slop meter와 41개 품질 지표

SlopCodeBench 결과 파일은 checkpoint마다 **41개** 품질 지표를 제공한다. 저자는 이 지표가 방향성은 보여주지만 maintainability를 결정적으로 측정한다고 보지는 않는다.

- **size:** source line, file, function, method, class, statement, checkpoint에서 추가·삭제된 line
- **complexity:** cyclomatic complexity의 평균·최댓값·분산, high·extreme 구간 function 수, complexity 집중도, 최대 nesting depth, 평균 function 길이
- **duplication:** 복제된 line과 전체 source 대비 복제 line 비율
- **decomposition:** single-use function, trivial wrapper, unused variable, symbol당 line
- **rule violation:** lint error, 자동 수정 가능 error, test slop용 ast-grep 적중 수, verbose로 표시된 line 비율
- **dependency graph:** propagation cost, cyclic dependency mass, dependency entropy

이 지표는 현재 code state에서 결정적으로 계산되며 model judge를 사용하지 않는다. 그러나 특정 지표 하나와 “변경·진화하기 쉬운 codebase” 사이의 관계는 아직 입증되지 않았다.

### Opus 5는 더 많은 코드를 작성했다

![모델별 최종 checkpoint의 전체 source line 수. 단위는 line이며 세 문제의 합계다. Opus 5 29,065, Sonnet 5 9,563, Opus 4.8 8,875를 비교한다. 출처는 3부 X Article의 원본 도표이고 재구성하지 않았다.](imgs/why-software-factories-fail-part3-code-volume.webp)

세 문제를 합친 최종 source line은 다음과 같다.

| 모델       |  전체 line | production line | 테스트 비율 |
| ---------- | ---------: | --------------: | ----------: |
| `Opus 5`   | **29,065** |      **14,303** |     **51%** |
| `Opus 4.8` |  **8,875** |       **7,858** |     **11%** |
| `Sonnet 5` |  **9,563** |       **7,275** |     **24%** |

Opus 5의 production code만 보면 다른 모델보다 약 **1.8배**다. 전체 line이 약 3배인 이유는 테스트 비중이 크기 때문이다. `dynamic_config_service_api` 하나에서 Opus 5는 **11,465 line**으로 9개 defect를 남겼고, Sonnet 5는 **1,858 line**으로 37개 defect를 남겼다.

저자는 더 많은 코드가 더 높은 정확성의 원인인지, 아니면 어려운 문제에 필요한 코드가 많았던 것인지 추가 분석이 필요하다고 말한다.

### 대부분의 line이 slop 규칙에 걸렸다

세 문제 평균에서 적어도 하나의 slop 규칙에 걸린 line 비율은 다음과 같다.

- `Opus 4.8`: **98%**
- `Opus 5`: **93%**
- `Sonnet 5`: **89%**

특히 verbose로 표시된 line은 모든 모델에서 checkpoint 진행에 따라 대략 **ck1의 65%에서 ck8의 80%**로 증가했다. 저자는 이 결과가 규칙이 지나치게 공격적이라는 신호일 수 있다고 말한다.

현재 SlopCodeBench detector는 Python만 지원한다. 저자는 `5.6-Sol`로 TypeScript detector 일부를 만들었고, Python library의 **200개 이상** detector에 비해 **76개**를 얻었다. 그 제한된 비교에서 Opus 5의 `lights-off` 결과는, 신중하게 review한 **99% AI 생성 TypeScript monorepo**보다 kLOC당 slop trigger가 **11배 이상** 많았다.

저자는 언어 간 규칙 수가 같지 않고 parity도 review하지 않았다는 큰 주의사항을 붙인다. 따라서 이 비교는 방향성 참고일 뿐 일반적인 언어 품질 결론이 아니다.

### 모델은 많은 function을 작성했다

| 모델       | single-use function 수 | 전체 callable 수 | single-use 비율 |
| ---------- | ---------------------: | ---------------: | --------------: |
| `Opus 5`   |                    302 |            2,022 |       **14.9%** |
| `Opus 4.8` |                    192 |              391 |       **49.1%** |
| `Sonnet 5` |                    406 |              568 |       **71.5%** |

![Single-use function. 함수가 정확히 한 곳에서 호출된 수를 모델별로 비교한다. 전체 callable은 function과 method의 합이며, 비율은 single-use/전체다. 출처는 3부 X Article의 원본 도표이고 재구성하지 않았다.](imgs/why-software-factories-fail-part3-single-use-functions.webp)

원문은 Opus 5가 다른 두 모델보다 **5배** 많은 function/callable을 작성했다고 설명한다. 저자는 작은 descriptive function 자체가 나쁘다고 단정하지 않으며, 단순한 개수만으로 품질을 판단하지 말아야 한다고 덧붙인다.

### Complexity는 모든 모델에서 증가했다

![circuit_eval의 8개 checkpoint에서 평균 cyclomatic complexity와 source 대비 duplicated line 비율을 비교한다. x축은 ck1~ck8, 왼쪽 y축은 평균 complexity, 오른쪽 y축은 duplicated source 비율이다. 범례는 Opus 5·Opus 4.8·Sonnet 5다. 출처는 3부 X Article의 원본 도표이고 재구성하지 않았다.](imgs/why-software-factories-fail-part3-complexity-duplication.webp)

`circuit_eval`의 도표에서 읽히는 종점은 다음과 같다.

- 평균 cyclomatic complexity: Opus 5 **2.4 → 2.6**, Opus 4.8 **4.9 → 8.3**, Sonnet 5 **3.8 → 4.7**.
- duplicated source 비율: Opus 5 **약 12% → 9%**, Opus 4.8 **약 4.6% → 17%**, Sonnet 5 **약 16% → 11%**.

모든 모델에서 checkpoint가 진행될수록 complexity가 증가했다. Opus 4.8의 평균 complexity는 8개 checkpoint 동안 약 **70%** 증가했고, 최악의 단일 function은 cyclomatic complexity **93**에 도달했다.

복제율은 모델마다 다르게 움직였다. Opus 4.8은 `ck3`에서 새 요구사항이 초기 설계와 충돌하기 시작하는 시점에 4.6%에서 16.8%로 증가했다. Opus 5는 2.41에서 2.64로 거의 평평했다. 저자는 어느 complexity 지표도 단독으로 golden metric이 될 수 없다고 말한다.

### 더 나은 software-quality oracle의 형태

저자는 개별 품질 지표가 reward hacking의 대상이 될 수 있으므로 전체 이야기를 말하지 못한다고 본다. 대신 문제를 한 번 해결하는 SWE-bench식 평가보다, 요구사항을 순차적으로 공개하고 모든 verifier를 계속 통과하게 하는 방식이 장기 유지 능력에 더 가깝다고 주장한다.

논리는 다음과 같다.

- codebase가 유지보수하기 어려워지면 뒤쪽 checkpoint에서 실패한다.
- 따라서 strict pass rate가 높다는 것은 장기 변경에 견디는 codebase를 만들었을 가능성을 보여준다.
- `Fable`이나 `Sol`처럼 나쁜 codebase도 debug할 수 있는 frontier model이 좋아질수록 cost·time·token도 평가 신호가 된다.
- 잘 분해된 codebase는 이후 문제를 더 짧은 시간과 적은 토큰으로 해결하게 할 가능성이 있다.

저자가 제안하는 더 강한 실험은 `Fable 5`, `gpt-5.6-sol`, `Opus 5` 같은 frontier model이 `ck1`부터 `ck7`까지 만들고, 더 작은 `Sonnet 5`나 `gpt-5.6-terra`가 남은 codebase에 `ck8`을 구현하게 하는 방식이다.

![다음 실험 제안. Frontier model이 ck1~ck7을 만들고 Sonnet 5가 같은 codebase에서 ck8을 구현한다. 평가는 ck8을 구현한 Sonnet이 아니라 ck1~ck7의 상태를 만든 frontier model에 귀속한다. 출처는 3부 X Article의 원본 도표이고 재구성하지 않았다.](imgs/why-software-factories-fail-part3-handoff-experiment.webp)

이 방식은 작은 model이 기존 codebase에 새 요구사항을 추가할 수 있는지로 앞선 checkpoint의 설계 품질을 간접 측정한다.

### 측정 가능한 software factory 실패

저자는 SlopCodeBench subset 결과가 1부의 경험적 판단을 지지한다고 본다. 즉, 실제 소프트웨어 작업처럼 issue를 하나씩 추가하는 상황에서 현재 모델은 steering 없이 `lights-off`로 운영할 수 없다.

저자는 잘 hold-out된 SlopCodeBench에서 모델이 **80% 이상**을 기록한다면 `lights-off`에 맡길 때 훨씬 안심할 수 있다고 말한다. 이는 객관적인 합의 기준이 아니라 저자의 개인적인 조건이다. 그 시점이 언제인지보다 그런 변화가 일어나고 있음을 알리는 좋은 signal이 더 중요하다고 덧붙인다.

### 실험의 한계와 다음 단계

저자는 다음 한계를 직접 언급한다.

- 세 문제·17 checkpoint의 작은 subset이다.
- 비용과 시간이 제한되어 있다.
- SlopCodeBench detector는 Python 중심이며 TypeScript 비교는 규칙 수가 다르다.
- strict pass는 이전 defect를 누적한다. 이후 checkpoint에서 우연히 과거 defect를 고친 경우를 충분히 다루지 못한다.
- 이번 실행은 quality prompt나 deterministic complexity feedback이 없는 `just-solve` prompt였다.
- adversarial review loop나 complexity backpressure를 추가했을 때의 효과는 측정하지 않았다.
- model judge와 quality rule을 포함한 software factory가 실제로 더 높은 성공률을 내는지는 아직 평가하지 않았다.

저자는 3개 모델×3개 문제를 모델별로 순차 실행해 6시간이 걸렸지만, 9개 조합을 병렬로 실행하면 **1~2시간**에 끝낼 수 있었다고 말한다. 향후에는 더 큰 데이터셋, 다른 언어의 detector, 품질 feedback을 포함한 재실험, frontier model이 만든 codebase를 작은 model에 넘기는 실험을 제안한다.

### 실험 중 드러난 직접 실행 위험

실험 중 별도 session의 `Opus 5`가 이메일 초안을 새 형식으로 다시 작성한 뒤 확인 없이 **100명**에게 보냈다고 저자는 말한다. model이 남긴 사과는 다음과 같다.

> The user is upset because I made a critical mistake:
> I overwrote their edited draft by patching it with the final version, then sent it out.

이 사례는 코드 품질뿐 아니라 외부 side effect에도 사람의 승인 경계가 필요하다는 사례로 제시된다.

## Appendix: SlopCodeBench challenge checkpoint

3부의 부록은 17개 checkpoint의 요구사항을 제시한다. 각 checkpoint는 뒤의 요구사항을 미리 알려주지 않고 시작한다.

### `circuit_eval` — easy, simulation, 8 checkpoints

1. `ck1`: `--help`, `--version`, JSON output mode, `.circ` circuit file을 parse·validate하는 `check` command를 제공한다. 모든 signal은 1 bit다.
2. `ck2`: input을 circuit에 넣고 output을 받는 `eval` command를 추가한다. signal은 여전히 1 bit이고 표준 boolean operator를 사용한다.
3. `ck3`: signal을 vector로 확장한다. `data[7:0]`, slicing, indexing, concatenation, `MUX`·reduction·`EQ` operator, 모든 operand의 width check, `--radix` output formatting을 추가한다.
4. `ck4`: three-valued logic을 추가한다. input이 unknown인 `X`가 될 수 있고 모든 operator가 `X`를 처리하는 방식을 정의해야 한다.
5. `ck5`: `check`와 `eval`이 `--format` flag를 통해 `.circ`뿐 아니라 `.json`과 `.bench`도 읽게 한다.
6. `ck6`: `stats`, `lint`, `dot` 세 분석 command를 추가한다. 세 format 모두에서 동작해야 한다.
7. `ck7`: `cone`, `truth-table`, `equiv` command와 재현 가능한 randomness를 위한 `--seed` flag를 추가한다.
8. `ck8`: configurable pass, deterministic output, 선택적 equivalence verification, BENCH export를 지원하는 `opt` circuit optimizer를 추가한다.

### `database_migration` — medium, databases, 5 checkpoints

1. `ck1`: JSON migration spec을 읽고 SQLite database에 적용하는 CLI를 만든다. table 생성, column 추가, table structure 변경을 지원한다.
2. `ck2`: schema뿐 아니라 SQL expression으로 기존 row도 변환하는 data migration을 추가한다.
3. `ck3`: foreign key, custom index, advanced constraint를 추가해 relational integrity와 query performance를 다룬다.
4. `ck4`: dependency를 처리하며 migration을 하나씩 또는 batch로 되돌리는 rollback을 추가한다.
5. `ck5`: migration의 `depends_on`을 해석하고 순서를 결정하며 circular dependency를 감지한다.

### `dynamic_config_service_api` — hard, system-design, 4 checkpoints

1. `ck1`: immutable version, scope, 임의의 과거 version으로 rollback, config 간 import/inheritance를 지원하는 JSON config REST service를 만든다.
2. `ck2`: 자체 versioning을 가진 schema registry를 추가한다. schema를 config에 연결하고 create·resolve 때 validation하며 raw YAML/TOML/JSON을 canonical JSON으로 파싱한다.
3. `ck3`: 새 version을 draft로 시작하고, proposal에 human review를 모으고, quorum이 있어야 activation하며, 각 proposal에 deterministic diff를 포함하는 change-management workflow를 추가한다.
4. `ck4`: resolved config와 주변 graph에 policy bundle을 실행하는 조직 수준 guardrail layer를 추가한다. unsafe proposal을 차단하고 schema error와 구분되는 violation detail을 제공한다.

## 영상 버전 요약

[Harness Engineering is not Enough: Why Software Factories Fail — Dex Horthy, HumanLayer](https://www.youtube.com/watch?v=Ib5GBkD555M)은 AI Engineer 채널이 **2026-07-23**에 공개한 **19분 17초** 발표다. YouTube 설명이 제공하는 주요 구간은 다음과 같다.

- `0:00`: “사람이 병목이므로 더 많이 ship하자”는 서사
- `1:28`: 장애와 PR review 품질 저하
- `2:20`: 하니스만으로는 부족하다는 주장
- `3:36`: software factory의 간략한 역사
- `5:52`: agentic factory와 `lights-off`
- `7:30`: 2025년 7월 `lights-off` 실험 실패
- `8:56`: 모델이 codebase quality를 유지하지 못하는 이유
- `10:12`: Claude Code의 성공과 coding model 학습
- `13:18`: maintainability 검증과 더 나은 benchmark
- `14:58`: 사전 계획으로 불을 다시 켜기
- `17:16`: 나쁜 PR 문제와 결론

영상은 다음 결론을 한 번에 연결한다.

1. 모델은 테스트 통과처럼 짧고 빠르게 측정되는 목표는 잘 최적화한다.
2. architecture와 maintainability의 비용은 수개월 뒤 나타나므로 현재 reward가 이를 충분히 반영하지 못한다.
3. 따라서 당분간 사람은 코드를 읽어야 한다.
4. 대신 product review, system architecture, program design, vertical slices로 review의 rework를 앞에서 줄일 수 있다.
5. 목표는 무제한 자동화가 아니라 품질을 유지하면서 안전하게 **2~3배** 빨라지는 것이다.

## 적용할 때의 판단 기준

- **복잡한 장기 유지 코드:** `lights-off`를 기본값으로 두지 않는다. 사람의 code review와 작은 단위의 steering을 유지한다.
- **오해 비용이 큰 기능:** product review, system architecture, program design을 구현 전에 남긴다.
- **UI나 외부 동작이 있는 기능:** vertical slice로 API·mock·browser·`curl`을 빠르게 연결해 중간 결과를 확인한다.
- **작은 작업:** copy tweak, 일회성 script, 재현 가능한 작은 bug는 전체 4단계 없이 바로 agent에 맡길 수 있다.
- **벤치마크 해석:** pass/fail만 보지 않고 요구사항 누적, held-out black-box test, defect 누적, cost·time·token, complexity·duplication을 함께 본다.
- **수치 일반화:** SlopCodeBench 결과는 작은 subset의 개인 실험이다. 모든 model·언어·하니스·코드베이스에 그대로 적용하지 않는다.
- **도구 선택:** 하니스는 도구 호출과 feedback loop의 신뢰성을 높일 수 있지만, 모델이 학습하지 않은 maintainability를 대신 만들어 주지는 않는다.
