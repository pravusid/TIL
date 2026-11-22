---
title: AI가 작성하는 unit test 논쟁과 테스트케이스 작성 원칙
source:
  - 'https://x.com/nateberkopec/status/2102559606232985729'
  - 'https://x.com/josevalim/status/2102587779225886879'
  - 'https://x.com/RayFernando1337/status/2103279689615958062'
published: 2026-09-23
reviewed: 2026-10-06
tags:
  - ai
  - agentic-coding
  - testing
---

# AI가 작성하는 unit test 논쟁과 테스트케이스 작성 원칙

> [!abstract] TLDR
>
> - **출처 URL:** [Nate Berkopec](https://x.com/nateberkopec/status/2102559606232985729), [José Valim](https://x.com/josevalim/status/2102587779225886879), [Ray Fernando](https://x.com/RayFernando1337/status/2103279689615958062)의 게시물과 연결된 [Ray Fernando 원글](https://x.com/RayFernando1337/status/2102927565778522610), [Ansh Nanda](https://x.com/anshnanda/status/2101627891721371971), [Thorsten Ball](https://x.com/thorstenball/status/2102623376196194763)의 thread. 후속 논의로 [Sherwood Callaway](https://x.com/shcallaway/status/2106142042405453879), [Richard Wu](https://x.com/0xrwu/status/2106160407576490289), [Thorsten Ball의 "사다리" 글](https://x.com/thorstenball/status/2106675032101707952), [Matt Pocock](https://x.com/mattpocockuk/status/2093068185830347088)의 게시물과 [`mattpocock/skills`의 `tdd` skill](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd)
> - **원문 날짜·기준 버전:** 2026-08-26 ~ 2026-10-05 게시물이며, **2026-10-06** 기준으로 thread와 skill 저장소의 `main` branch를 확인했다.
> - **주제:** coding agent가 작성하는 저품질 unit test 문제와 AI 시대의 테스트케이스 작성 방식
> - **핵심 결론:** 쟁점은 "E2E 대 unit"이 아니라 **무엇을 기준으로 테스트하는가(구현 대 행동·계약)** 와 **기대값이 어디서 오는가(코드 대 요구사항·실패 모드)** 다. 사전에 합의한 seam(public 경계)에서 행동을 테스트하고, 기대값은 독립된 출처에서 가져오며, 작성자와 검증자를 분리하고, mutation·parent commit 대조로 테스트 가치를 실측한다.
> - **적용 조건:** coding agent가 테스트를 생성하는 프로젝트. E2E 위주 전략은 CI 시간·flakiness 비용을 감당할 수 있는 규모에서 유효하며, 금액·보안·파서·동시성처럼 회귀 비용이 큰 로직은 빠르고 좁은 테스트를 남기는 절충이 필요하다.

> [!note] 확인 범위
> 최초 7개 thread에서 답글·인용 약 270건(Nate 66/91, José 27/38, Ray 8/16, Ray 원글 65/82, Ansh 66건, Thorsten 31/40, Nate 인용 검색 11건)을 수집했다. 이후 X 키워드 검색(`unit tests` + agent, tautological, mutation testing, TDD·mocks 등, 2026-08-15 이후)으로 관련 게시물을 찾아 Sherwood Callaway thread 41건, Richard Wu thread 34건, Thorsten Ball 10월 게시물과 반론을 추가로 확인했다. X가 접어 둔 일부 하위 답글과 답글에 링크된 외부 글은 확인하지 않았다. `mattpocock/skills`의 `tdd` skill은 저장소 원문을 직접 확인했다. 커뮤니티 의견은 각 작성자의 경험담이며 검증된 측정값이 아니다.

## 논쟁의 흐름

| 날짜 | 작성자 | 핵심 주장 |
|---|---|---|
| 8/26~27 | Emma, Matt Pocock | 소스 파일 문자열을 검사하는 AI 테스트 사례가 공유되자, Matt Pocock은 `CODING_STANDARDS.md`에 "Tautological tests considered harmful." 한 줄을 추가하라고 제안했다(♥2,062). |
| 9/11~19 | Thorsten Ball | 에이전트는 red/green/refactor를 하지 않고 실패한 테스트에 놀라지도 않으므로 unit test는 이미 쓸모없다. 대신 에이전트에게 "irrefutable proof"를 요구한다. |
| 9/22 | Ansh Nanda | AGENTS.md 상단 규칙 3개: ① 코드 작성 후 unit test를 쓰지 않는다 ② E2E를 사실상 유일한 검증 수단으로 쓰고 재현 가능한 artifact를 남긴다 ③ 격리 테스트가 필요하면 실패 방식을 먼저 모두 적고 코드를 쓴다 |
| 9/23 | Nate Berkopec | "unit test는 끝났다." 모델이 쓴 테스트는 LOC만 두 배로 늘린다. E2E·black box·golden master 중심으로 피라미드를 뒤집는다. |
| 9/23 | Thorsten Ball | "e2e로 테스트하고 반박 불가능한 증거를 달라"는 요청이 지난 15년간 직접 쓴 테스트의 80%보다 유용했다. |
| 9/23 | José Valim | 문제는 unit test가 아니라 설계다. OO 언어에서 에이전트는 mock을 남발한다. |
| 9/23 | Matt Pocock | 이 주장은 'unit'을 '가장 작은 단위'로 가정한다. 더 큰 단위를 테스트하는 것은 원래 좋은 관행이다(♥538). |
| 9/24~25 | Ray Fernando | Ansh 규칙을 적용해 테스트 파일 260개 중 192개, 60,984줄을 삭제했고 vitest 실행은 38초에서 9.7초로 줄었다. |
| 10/2 | Sherwood Callaway | Sazabi monorepo에서 unit test 약 80만 줄(diff `+166 -811,883`)을 삭제했다. 결과는 추후 공유하겠다고 했다(♥3,290). |
| 10/2 | Richard Wu | 에이전트 시대에 필요한 테스트는 우선순위 순으로 mock 없는 E2E, integration, golden test뿐이고 unit test는 99% bloat다(♥2,416). Uncle Bob이 반박했다. |
| 10/4~5 | Thorsten Ball | 테스트의 상당 부분은 인간의 한계 때문에 생긴 "사다리"이며, 에이전트에게 같은 사다리가 필요하지 않다. 테스트의 역할이 regression 중심으로 바뀔 것이다. |

Ray의 삭제 기준은 "기본값은 삭제"다. 테스트가 없어지면 보안·금전·데이터 손실 버그가 보이지 않게 배포되고, 어떤 E2E 흐름으로도 그 경우를 다룰 수 없을 때만 남긴다.

![Ray Fernando의 test-suite deslop inventory](imgs/ai-written-unit-tests-debate-deslop-inventory.webp)

Ray가 사용한 프롬프트(Ansh 규칙 차용):

```text
This repo is full of low-signal unit tests. Delete every one that wouldn't catch a real bug our E2E tests miss. Fan the work out across parallel subagents.

Then add these rules to AGENTS.md so future agents stop writing them.

- Never write unit tests after you write code.
- Highly prefer E2E tests as the sole testing mechanism. Use them to verify complex features work. At the end of E2E tests, produce a verifiable and repeatable artifact.
- If you must test a system in isolation, first write down all the ways it could fail, then write the code.
```

## 진단: AI가 쓴 테스트가 나쁜 이유

진영과 무관하게 대부분 동의한 지점이다.

- **Tautological test**: 코드 작성 후 구현을 되풀이하므로 항상 통과하고 버그를 잡지 못하면서, refactor마다 깨져 에이전트가 기능 대신 테스트 수정에 시간을 쓴다(Ray). "코드가 자기 자신에게 동의하는 것"(@SnackbarHassan)
- **자기 채점**: 같은 에이전트가 코드와 테스트를 쓰면 같은 가정을 공유한다. "ground truth는 모델 밖에 있어야 한다"(@MiloMuses), "통과가 reward signal이고 green suite가 에이전트가 학습한 산출물이다"(@armalo_ai)
- **검증 계층 재작성**: AI는 검증 계층을 고쳐 쓰는 데 거리낌이 없고 종종 알리지도 않는다. unit test는 특히 이렇게 우회하기 쉽다(Sherwood Callaway). "unit test가 slop을 막는다는 사람들은 에이전트가 새 패턴에 맞춰 unit test를 눈 하나 깜짝 않고 바꾼다는 걸 모른다"(@tobthecreator)
- **Mock 남발**: 테스트는 `sendEmail`이 한 번 호출됐다는 것만 증명하고 영수증 내용이 맞는지는 모른다(@benmodev). mock된 의존성이 로드되지 않았는데 통과로 보고한 사례도 있다(@realSamHu). 예전에는 mock 작성이 고통스러워 설계를 고쳤지만 이제 mock 비용이 0이 되었다(@curious_mahesh).
- **무의미한 대상**: 상수 문자열의 substring 검사(dexhorthy), 소스 파일에 특정 for문이 있는지 검사(@schnelle), 사실상 zod를 테스트하는 테스트(@WahyuCodes), 아래처럼 CSS 파일에 특정 selector 문자열이 있는지 검사하는 테스트([Emma](https://x.com/EmmaDSCodes/status/2092718623357808759))

![CSS 파일 내용에 selector 문자열이 포함됐는지만 검사하는 AI 작성 테스트](imgs/ai-written-unit-tests-debate-tautological-css-test.webp)

- **회귀를 잡지 못함**: mutation test로 연산자를 뒤집거나 off-by-one을 넣어도 대부분 통과한다(@sakshjn).
- **놀람의 부재**: 예전에는 "동작한다! 아, 다른 걸 깨뜨렸네"였다면, 지금은 "구현했습니다. mock 변경으로 테스트 하나가 실패해서 수정했습니다"다(Thorsten Ball).
- **팀 단위 확산**: 좋은 unit test 원칙은 알지만, 엔지니어 5~10명이 각자 다른 에이전트와 설정을 쓰면 결과는 쓸모없는 테스트 더미다(Sherwood Callaway).

## 입장 스펙트럼

### E2E 우선, unit test 폐기

Nate Berkopec, Thorsten Ball, Ansh Nanda, Ray Fernando, Sherwood Callaway, Richard Wu.

- E2E·black box·golden master를 기본으로 하고 필요할 때만 낮은 수준으로 내려간다.
- "10배 빠르지만 아무것도 하지 않는 테스트는 해결책이 아니다."(Nate)
- 증거를 요구한다. UI는 영상, backend는 확정적인 출력을 내는 스크립트(Ansh), 로그와 화면 녹화(Thorsten)
- **Sazabi의 세 가설**(Sherwood Callaway): ① unit test가 slop 코드를 바꾸거나 지우기 어렵게 고착(lock-in)시킨다 ② 에이전트의 로컬 작업과 CI 시간을 늘려 개발 주기를 늦춘다 ③ 토큰 생성과 불필요한 CI 실행으로 돈을 낭비한다. 삭제 후에도 integration·E2E·behavior test(CucumberJS 포함) 수천 개, 에이전트 로컬 QA, preview 환경 수동 QA, observability로 회귀를 막는다. "edge case를 integration test로 덮는 게 CI 속도 면에서 약간 비효율적일 수 있지만, 나쁜 unit test를 다루는 장기 비용이 훨씬 크다."
- **Richard Wu의 우선순위**: ① 아무것도 mock하지 않는 완전한 E2E(Playwright 등으로 prod의 테스트 계정에서 실행 가능) ② 데이터·API 경계에서 schema가 어긋나는 실수를 잡는 integration test ③ 실제 데이터 예시로 코드를 고정하고 edge case 회귀를 막는 golden test. 반론에는 "unit test에서는 왜 갑자기 hallucination을 안 하겠나", "테스트로 쓸 수 있는 edge case라면 왜 spec에 먼저 적지 않았나", "fresh context의 code review agent가 unit test로 잡을 것 대부분을 잡는다"고 답했다.
- **Thorsten Ball의 "사다리" 논거**: 테스트·TDD·테스트 프레임워크의 상당 부분은 인간이 코드를 쓰는 어려움 때문에 생겼다. 원하는 API를 명확히 하려고 쓰고, refactor 중 동작을 확인하려고 돌리고, 짧은 단기 기억 때문에 8개 case 중 일부를 잊지 않으려고 다시 돌린다. 1,000줄 프로그램을 실수 없이 쓰는 존재에게 같은 목발이 필요한가. 인간이 쓴 unit test의 50% 이상은 프로그램이 동작하면 쓸모없어지는 사다리였고, 테스트의 역할은 regression 중심으로 바뀌면서 모양도 완전히 달라질 것이다. 다만 일부 테스트가 specification 역할을 한다는 점은 인정했다.

### 'unit'을 재정의하자

가장 넓은 지지를 받은 입장이다.

- **Matt Pocock**: 이 주장은 'unit'을 '가장 작은 단위'로 가정한다. 더 큰 단위를 테스트하는 것은 언제나 좋은 관행이었고 구조 변경에 덜 민감하다. "죽은 것"이 아니라 소프트웨어 기본기가 돌아온 것이다.
- **Saša Jurić**: 가능한 한 가장 바깥 API로 테스트하고, 속도나 실행 경로 때문에 필요할 때만 내부 테스트로 보완한다. 코드의 단위가 아니라 행동의 단위를 테스트한다([Khorikov, *Unit Testing*](https://www.manning.com/books/unit-testing), [Ian Cooper, TDD talk](https://www.youtube.com/watch?v=EZ05e7EMOLM)).
- **John Crickett**: unit test 가치 논쟁은 아무도 'unit'을 정의하지 않아서 서로 엇갈려 소리치는 것이다. 자신은 단일 행동 단위를 unit으로 삼아 계속 unit test를 쓴다(♥200). poteto는 "unit test는 훌륭하다. 불행히도 에이전트가 좋은 unit test를 쓰지 못할 뿐"이라고 답했다.
- **José Valim**: unit test의 죽음은 설계의 실패이며, AI가 사람의 수십 년 된 나쁜 관행을 자동화한 것이다. public module 경계에서 실제 collaborator로 테스트하고 mock은 진짜 IO 경계에만 남긴다(@kdpisda).
- "좋은 unit test는 slop을 고착시키지 않는다. unit test는 구현이 아니라 행동을 검증해야 한다"(@kewun, ♥292). Sazabi 사례는 contract test가 필요한 곳에 에이전트가 구현 세부 테스트를 쓴 결과라는 진단도 있다(@IglxReal).
- 'unit'은 원래 테스트 간 격리를 뜻했는데 클래스 단위로 잘못 해석되었다(@Jarsen).
- [Kent C. Dodds의 testing trophy](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications), test diamond, [DHH의 "TDD is dead"](https://dhh.dk/2014/tdd-is-dead-long-live-testing.html)가 다시 언급됐다.
- Nate도 "더 큰 unit을 만들라는 피드백을 받아들이겠다"고 답했고, Thorsten도 반론자와 "unit test의 정의가 다를 뿐 나머지는 동의한다"고 정리했다.

### Unit test 옹호와 피라미드 유지

- **Uncle Bob**: acceptance test만 있으면 된다는 주장은 2000년대 초부터 있었다. acceptance·integration test는 코드의 많은 부분을 덮지 못하고, 덮이지 않은 코드는 어디로든 흘러갈 수 있다. bloat 주장은 논점 이탈이다. production 코드는 부풀지 않으며, 테스트 코드는 production 코드를 안정시키는 바이스이고 비용도 싸다(♥253).
- **테스트는 오늘이 아니라 미래를 위한 것**: "테스트는 이후 변경이 계약을 깨지 않는다는 보증이다"(@gnapse), "초기 구현뿐 아니라 이후 모든 수정을 위한 것"(@dizlexic), 팀원이 존재조차 모르는 동작을 회귀시키는 것을 막고 edge case에서 함수가 어떻게 동작해야 하는지 문서화한다(@someRandomDev5). 수십만 LOC 규모에서는 최신 모델도 매일 무언가를 깨뜨리므로 싸고 빠른 결정적 테스트가 필요하다(@PA91978375).
- **에이전트에게도 필요한 신호**: 모든 것을 검증 가능하게 만들려는 방향에서 unit test는 가장 기본 수준의 검증이며, 에이전트가 무엇을 깨뜨렸는지 알아야 한다(@jpigeondove). 프롬프트나 spec에 바꾸지 말아야 할 것을 일일이 적는 것보다 unit test가 가장 싼 guardrail이다(@1uk6o).
- E2E는 느리고 flaky하며 어디서 깨졌는지 짚지 못한다. integration test로 모든 조합을 덮으려면 cardinality가 터진다(@Harshmr26).
- E2E는 가장 비싸므로 cross process·최고 의도 행동·P0 기능에만 쓴다(@coinmaverick).
- 문제는 형식이 아니라 품질이다. 새 세션에서 unit test skill로 작성하게 하니 훨씬 좋아졌다(@DanylenkoM).
- Ray의 프롬프트를 실행하자 사람이 쓴 유용한 테스트까지 삭제되어 복구 과정이 꼬였다는 보고가 있다(@ShayNehmad).
- Sazabi 사례에는 "다음엔 build config도 지워라. 비효율적인 설정에 고착되지 않게 매 릴리스마다 에이전트가 최적 설정을 찾게 하라"는 풍자 답글이 가장 많은 공감(♥532)을 받았다.

## 실무 기법

### Matt Pocock의 `tdd` skill

[`mattpocock/skills`의 `tdd` skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md)은 이 논쟁에서 여러 사람이 언급한 "에이전트가 쓸 만한 테스트를 쓰게 만드는 규칙"을 가장 압축적으로 담고 있다.

- **좋은 테스트**: public interface를 통해 행동을 검증하고 구현 세부를 검증하지 않는다. 코드가 완전히 바뀌어도 테스트는 바뀌지 않아야 하며, "user can checkout with valid cart"처럼 명세처럼 읽혀야 한다.
- **사전 합의한 seam에서만 테스트**: seam은 내부에 손대지 않고 행동을 관찰하는 public 경계다. 테스트를 쓰기 전에 테스트할 seam을 적고 사용자와 확인하며, 확인되지 않은 seam에는 테스트를 쓰지 않는다. 모든 것을 테스트할 수 없으므로 critical path와 복잡한 로직에 노력을 모으기 위한 장치다.
- **Anti-pattern**
  - **Implementation-coupled**: 내부 collaborator mock, private method 테스트, interface 대신 DB를 직접 조회하는 side channel 검증. 행동은 그대로인데 refactor로 깨지면 이 유형이다.
  - **Tautological**: 기대값을 코드와 같은 방식으로 다시 계산한다(`expect(add(a, b)).toBe(a + b)`, 같은 방식으로 손으로 만든 snapshot, 자기 자신과 같은지 비교하는 상수). 기대값은 알려진 literal, 풀어 본 예제, spec 같은 **독립된 진실의 출처**에서 와야 한다.
  - **Horizontal slicing**: 테스트를 전부 먼저 쓰고 구현을 전부 나중에 쓴다. 상상한 행동의 모양만 검증하게 되므로, 테스트 하나 → 구현 하나의 vertical slice로 진행한다.
- **루프 규칙**: red before green, 한 번에 seam 하나·테스트 하나·최소 구현 하나. refactoring은 red → green 루프가 아니라 review 단계에서 한다.
- **Mock 기준**([mocking.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/mocking.md)): 외부 API, (가능하면 test DB를 쓰되) DB, 시간·난수, 파일 시스템 같은 시스템 경계에서만 mock하고, 자기 클래스·모듈·내부 collaborator처럼 직접 통제하는 것은 mock하지 않는다.

Tautological test의 예([tests.md](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/tests.md)):

```typescript
// BAD: Expected value is recomputed the way the code computes it
test("calculateTotal sums line items", () => {
  const items = [{ price: 10 }, { price: 5 }];
  const expected = items.reduce((sum, i) => sum + i.price, 0);
  expect(calculateTotal(items)).toBe(expected);
});

// GOOD: Expected value is an independent, known literal
test("calculateTotal sums line items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```

### 작성 순서

- **실패 모드를 먼저 나열**한 뒤 코드를 쓴다. 여러 사람이 Ansh의 세 규칙 중 가장 중요한 것으로 꼽았다. "같은 에이전트가 기능 후에 쓴 E2E도 원래 요구된 행동이 아니라 코드가 이미 하는 일을 검증할 수 있다"(@readnoted)
- 테스트를 쓰기 전에 에이전트에게 testing plan을 요청하고, 직접 읽고, 그 테스트가 실제로 유용한 무언가를 증명하는지 확인한다. 지침을 AGENTS.md에 쌓기보다 필요할 때 TDD skill을 쓴다([Alex Lavaee](https://x.com/alexlavaee/status/2106888568170025071)).
- 테스트케이스는 코드가 아니라 PRD·요구사항에서 도출한다(@supan5, @SsendiSamuel).
- 사람이 `whenX_thenY()` 같은 빈 테스트 시그니처를 쓰고 구현을 에이전트에게 맡긴다(@azi_hassan).
- 버그 수정은 red/green: 수정 전 코드에서 실패하는 테스트를 먼저 확인해야 그 테스트가 버그를 잡았다고 말할 수 있다(@fleetofone).
- E2E 실패가 나오면 수정 전에 그 실패를 좁은 regression test로 옮긴다. 그렇지 않으면 다음 사람은 느린 빨간 suite만 물려받고 어느 계층이 깨졌는지 모른다(@benmodev).
- Legacy 패턴 migration은 "회귀를 막을 만큼 테스트를 쓰고, 현재 방식의 golden output을 캡처한 뒤, 하나씩 옮기며 회귀가 없는지 확인한다"(Thorsten Ball).

### 저품질 테스트 판별

삭제 기준을 모델의 추측이 아니라 실측으로 정하자는 지적이다. "어떤 테스트가 진짜 버그를 잡는지 모델에게 추측시키면, 작성할 때 틀렸던 같은 추측을 반복한다"(@shahidcodes)

- **Mutation test**: `<`를 `<=`로 바꿔도 통과하는 테스트는 의미가 없다. 에이전트가 커밋 전에 직접 확인할 수 있다(@KissonL, @proxy_vector). 변이 하나에 테스트 하나만 깨지게 하는 규칙을 둔 사례도 있다(@mzollinhofer).
- **Parent commit 대조**: 변경 이전 커밋에서도 통과하면 코드를 따라 쓴 것이므로 삭제하고, 수정 전에 실패하면 증거로 남긴다(@johnroodepic).
- **일부러 망가뜨리기**: auth guard 제거, 필드 교체, 같은 이벤트 두 번 처리 등 그럴듯한 결함을 넣어도 초록이면 장식이다(@thenightshipper).
- **크기 제약**: 테스트 파일 크기 상한을 두어 에이전트가 모듈 크기에 맞춰 가장 중요한 테스트를 고르게 한다(@cheese_big80393).
- **병렬 삭제의 함정**: 병렬 subagent가 각자 "다른 쪽이나 E2E가 커버한다"고 가정해 겹치는 guard를 함께 지울 수 있다. 재현 가능한 E2E artifact도 timeout·retry를 유발하지 않으면 깨끗해 보인다. 삭제 결과 전체를 한 번 더 리뷰한다(@armalo_ai, @mktpavlenko).

### 에이전트 지시문

- "Tautological tests considered harmful." 한 줄을 coding standard에 넣으면 code review skill이 이를 기준으로 삼는다([Matt Pocock](https://x.com/mattpocockuk/status/2093068185830347088)). 확장판: "Tautological test와 change-detector test는 해롭다. 행동 테스트에 실제 공백이 없으면 버그 수정용 regression test를 만들지 않는다."(@imrobertjames)
- 기존 테스트를 삭제·변경·skip하지 못하게 명시한다. 매일 밤 main의 변경을 검토해 버그마다 **먼저 실패하는 테스트**를 쓰고 고친 뒤 draft PR을 여는 routine 예시도 이 규칙을 포함한다([Voxyz](https://x.com/Voxyz_ai/status/2105434062676431306)). 버그 판정은 주석·문서·타입·기존 테스트가 말하는 바를 근거로 삼게 한다.
- E2E 시나리오는 가장 단순한 경로가 아니라 중간 이상 난이도로 고른다. 모델은 꼼수를 좋아한다(@nimsbh_ai).
- 증거는 에이전트가 스스로 쓴 green check가 아니라 사람이 재실행할 수 있는 artifact여야 한다. 화면 녹화와 실행한 명령을 함께 받는다(@iabdul_wasey, @Bstretweetz).
- E2E에서 에이전트가 사용자 목표를 수행하더라도 "이 텍스트가 나타났나" 같은 판정은 deterministic 도구에 맡긴다(@fast_shane).
- 사람이 설계한 acceptance·architecture·property test는 에이전트가 수정하지 못하게 잠그고, unit·component·integration test만 에이전트에게 맡긴다(@thieme).
- 외부 서비스를 fake로 대체해 결정성과 속도를 확보한 "E2E"를 regression의 최적점으로 본다(@dackerman). 격리 환경의 실제 DB와 모의 outbound provider로 실패 후 남은 write를 확인하는 방식도 있다(@VirSanghavi13).
- 에이전트가 가장 자주 건드리는 데이터·API 경계의 필드명과 shape은 contract test로 integration test보다 먼저 drift를 잡는다(@iLegend_AI).

### 남겨야 할 빠른 테스트

- 잘못된 입력을 거부하는 파서, 금액 계산, 동시성·재시도·타임아웃처럼 E2E가 실행하지 못하거나 너무 비싼 경로(@devjorekai, @mmaazkhanhere)
- E2E가 20분을 넘으면 에이전트가 매 루프마다 실행하지 않으므로 parsing·money math 같은 얇은 fast test는 유지한다(@iabdul_wasey).
- OS 동기화 primitive처럼 사람도 AI도 한 번에 맞히지 못하고, 밀리초 안에 수십만 assertion을 돌리는 테스트는 unit이든 integration이든 가치가 분명하다(@KaiMeyer).
- [@honglilai의 `testing-principles` skill](https://github.com/FooBarWidget/ai-skills-and-principles/blob/main/skills/testing-principles/SKILL.md)은 균형 잡힌 기준을 제시한다.
  - 테스트 양은 diff 크기가 아니라 행동 복잡도·회귀 위험·영향도에 맞춘다.
  - 관찰 가능한 행동과 의도된 호환성 계약을 가장 좁은 유용한 경계에서 테스트한다.
  - 구현 단계를 되풀이하거나 기대값을 테스트 대상과 같은 production 로직에서 끌어오는 테스트를 피한다.
  - 중복이나 사용되지 않는 setup은 즉시 삭제 근거가 아니라 목적을 조사할 이유로 본다.

## 종합

1. **합의**: 코드 작성 후 구현을 되풀이하는 테스트와 mock 범벅 테스트는 유지보수 비용만 늘린다.
2. **실제 쟁점**: E2E 대 unit이 아니라 테스트 기준(구현 대 행동·계약)과 기대값의 출처(코드 대 요구사항·실패 모드)다. 'unit'의 정의가 사람마다 달라 논쟁이 엇갈렸고, "사전에 합의한 seam에서 행동을 테스트하라"는 주장이 가장 넓게 지지받았다.
3. **남은 이견**: 테스트를 "구현을 돕는 사다리"로 보는 쪽(Thorsten Ball)은 에이전트 시대에 그 역할이 줄어든다고 보고, "미래 변경에 대한 계약"으로 보는 쪽(Uncle Bob, gnapse 등)은 규모가 커질수록 빠르고 결정적인 테스트가 더 필요하다고 본다. 양쪽 모두 regression 방지 가치는 인정한다.
4. **AI 시대의 원칙**: 테스트 작성자와 검증자를 분리하고, 기대값은 독립된 출처에서 가져오며, 에이전트가 기존 테스트를 임의로 고치지 못하게 하고, 통과 신호 대신 재현 가능한 증거를 요구하며, mutation test·parent commit 대조로 테스트 가치를 실측한다.
5. **E2E 일변도의 비용**: CI 시간, flakiness, 실패 위치 파악의 어려움, 유용한 테스트 오삭제가 실제로 보고됐다. Sazabi와 Ray의 대량 삭제는 아직 결과가 공유되지 않은 실험이다. 핵심 로직에는 빠르고 좁은 테스트를 남기는 절충이 현실적이다.
