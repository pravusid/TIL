---
title: FrontierCode에서 high effort 점수가 medium보다 낮은 원인
tags:
  - ai
  - ai-benchmark
  - agentic-coding
  - reasoning-effort
---

# FrontierCode에서 high effort 점수가 medium보다 낮은 원인

**조사: 2026년 9월 25일**

> [!abstract] TL;DR
> - **출처**: [FrontierCode leaderboard](https://cognition.com/frontiercode)와 원본 데이터 `https://cognition.com/data/frontiercode-leaderboard/data.json`, [Introducing FrontierCode](https://cognition.com/blog/frontier-code), [FrontierCode 1.1](https://cognition.com/blog/frontier-code-1.1), [Cognition 연구원 X 게시물](https://x.com/cl571128/status/2080783750456311836), [Devin의 Fable 5.1 소개글](https://devin.ai/blog/fable-5-1), [Anthropic effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort)
> - **기준 버전·날짜**: FrontierCode 1.1 방법론(2026-07-07 적용), leaderboard changelog 2026-09-22 갱신분까지. 2026-09-25에 조회했다.
> - **주제**: reasoning effort를 medium에서 high·xhigh로 올리면 FrontierCode 점수가 오히려 떨어지는 현상의 원인
> - **핵심 결론**: 직접 원인은 blocker로 쓰이는 `scope` criterion이다. 이 기준은 task에 필요한 범위를 벗어난 diff를, 정확하거나 유용하더라도 실패로 처리한다. effort가 높을수록 모델은 요청하지 않은 refactor와 부가 변경을 더 자주 만들고, blocker 실패로 0점이 되는 run이 늘어난다. Cognition이 이 원인을 직접 설명했고, leaderboard 데이터의 score/pass rate 비율이 effort와 무관하게 일정한 점도 이 설명과 맞다.
> - **적용 조건**: 이 설명은 mergeability를 채점하는 FrontierCode 1.1에 해당한다. correctness만 보는 benchmark에서 effort가 같은 방식으로 작동한다는 근거는 아니다. Opus 5.5·Fable 5.1의 역전 폭(0.6pt)은 noise 범위일 수 있다.

## 1. 배경: FrontierCode가 점수를 매기는 방식

역전 현상을 이해하려면 FrontierCode가 "정답"이 아니라 "merge 가능성"을 채점한다는 점을 먼저 알아야 한다.

### Mergeability 채점

FrontierCode는 "maintainer가 이 PR을 실제로 merge하겠는가?"를 측정한다고 밝힌다. 36개 open-source 저장소의 maintainer 20여 명이 task마다 40시간 이상을 들여 과제를 만들고, 각 저장소에서 "mergeable"이 무엇인지 직접 정의했다. ([Introducing FrontierCode](https://cognition.com/blog/frontier-code))

평가 축은 다음 여섯 가지다.

- **Behavioral correctness**: patch가 문제를 해결하는가?
- **Regression safety**: 기존 codebase를 깨뜨리지 않는가?
- **Mechanical cleanliness**: project의 build, lint, style check를 통과하는가?
- **Test correctness**: agent가 작성한 test가 원하는 동작을 실제로 잡아내는가?
- **Scope**: patch가 필요한 곳만 건드리는가?
- **Code quality**: codebase 관례와 건전한 설계 pattern을 따르고 협업자가 읽기 쉬운가?

각 축의 채점 방법은 다음과 같다.

| Category | Method | 동작 | 통과 조건 |
| --- | --- | --- | --- |
| Behavioral correctness | classical | test file을 저장소에 주입해 실행하고 정리한다. | 주입한 test 전부 통과 |
| Mechanical cleanliness, regression safety | command | shell command를 실행한다. | exit code 0 |
| Test correctness | reverse-classical | agent가 제출한 test를 base commit에서 실행한다. | test가 실패 |
| 복잡한 task의 behavioral correctness | adaptive classical grading | LLM이 reference test나 application code를 구현에 맞게 조정한다. | 조정한 test 통과 |
| Scope | scope | file 경계, diff 크기 제약, 선택적으로 변경의 semantic locality를 검사한다. | diff가 제약 안에 있음 |
| Code quality | prompt | LLM이 자연어 prompt를 기준으로 agent의 diff를 검토한다. | LLM 점수가 threshold 이상 |

### Scope criterion

Cognition은 좋은 PR이 **절제**를 보여야 한다고 설명한다. 필요한 것만 수정하고, 관련 없는 file을 건드리거나 불필요한 refactor를 넣지 않아야 한다는 뜻이다. `scope` criterion은 이 경계를 자동으로 검사하며 세 종류의 제약을 조합한다.

- `files`: 허용·거부·삭제해야 할 file을 빠르고 결정적으로 검사한다.
- `size`: 변경된 줄 수, 순 증가 줄 수, 수정한 file 총수에 한도를 둔다.
- `semantic`: LLM이 file의 특정 부분(예: 한 함수 내부) 안에서 변경의 locality나 성격을 확인한다.

### Blocker와 score

각 criterion은 **blocker**나 **non-blocker**다.

- **Blocker**: maintainer가 code review에서 merge를 멈출 만한 요구사항이다. correctness check뿐 아니라 성능이나 **scope 제한** 같은 correctness 외 항목도 포함한다.
- **Non-blocker**: code style, type safety, 가독성처럼 merge를 반드시 막지는 않는 품질 신호다.

모든 blocker를 통과하면 **pass**이고, score는 통과한 rubric 항목의 가중 합계다. blocker를 하나라도 실패하면 score는 **0**이다. 따라서 scope가 blocker로 지정된 task에서 요청 범위를 넘는 diff를 만들면, 나머지가 모두 정확해도 해당 run은 0점이 된다.

### Effort 보고 방식

"각 model은 사용 가능한 모든 reasoning effort에서 5회씩 실행한다. effort마다 5회 평균을 내고, 각 model의 **가장 성능이 좋은 reasoning level** 점수를 보고한다." ([Introducing FrontierCode](https://cognition.com/blog/frontier-code))

즉 leaderboard의 대표 점수는 model마다 최고 effort의 점수다. effort별 점수는 leaderboard의 data explorer와 원본 데이터에서 따로 확인할 수 있다.

### FrontierCode 1.1의 변경

2026-07-07 적용된 1.1은 다음을 바꿨다. ([FrontierCode 1.1](https://cognition.com/blog/frontier-code-1.1))

- **부정 internet 사용**: 원본 PR이나 upstream patch처럼 정답이 담긴 출처를 참조한 run을 감지해 0점 처리한다. 허용 범위를 설명하는 prompt도 추가했다.
- **Blocker 완화**: 1,000개 이상의 blocker criterion을 감사해 과도하게 엄격한 75개를 non-blocker로 내렸다.
- **Diamond 폐지**: Diamond subset은 더 이상 보고하지 않고 Main(가장 어려운 100개)과 Extended(전체 150개)만 보고한다.

## 2. 현상: effort별 점수

### FrontierCode 1.1 Main

아래 표의 각 칸은 `score (pass rate)`이고 단위는 %다. 굵은 칸은 model별 최고 score이며, 원본 데이터에서 effort가 2개 이상인 model만 옮겼다.

| Model | Harness | low | medium | high | xhigh | max |
| --- | --- | --- | --- | --- | --- | --- |
| SWE-2 | devin | — | 43.1 (48.3) | 47.2 (52.3) | — | **50.0 (55.5)** |
| Claude Opus 5.5 | claude-code | 47.3 (51.7) | **54.6 (59.6)** | 54.0 (58.9) | 51.4 (56.8) | 54.4 (60.0) |
| GPT-6 Sol | codex | 37.3 (41.6) | 45.9 (50.8) | 47.7 (52.8) | 48.4 (53.5) | **49.3 (54.3)** |
| GPT-6 Luna | codex | 25.7 (29.2) | 35.5 (40.0) | 37.3 (41.9) | 37.1 (41.8) | **42.4 (47.8)** |
| Claude Fable 5 | claude-code | 48.0 (52.8) | 49.8 (54.6) | 52.7 (57.7) | **53.5 (58.9)** | 51.6 (56.9) |
| Claude Fable 5.1 | claude-code | 49.8 (54.4) | **50.9 (55.5)** | 50.3 (55.1) | 48.7 (53.7) | 50.3 (55.6) |
| GPT-5.6 Sol | codex | 35.4 (39.7) | 39.9 (44.5) | 45.1 (50.3) | 46.8 (52.1) | **47.5 (52.9)** |
| GPT-6 Astra | codex | 45.3 (50.0) | 48.8 (53.6) | 50.9 (56.2) | 50.6 (55.8) | **53.3 (58.8)** |
| Claude Opus 4.8 | claude-code | 35.1 (39.2) | 40.5 (44.9) | 41.0 (45.6) | 45.5 (50.3) | **46.5 (51.6)** |
| GPT-5.5 | codex | 30.6 (34.4) | 36.6 (41.1) | 40.6 (45.7) | **43.0 (48.2)** | — |
| Grok 4.5 | grok-build | 37.9 (42.0) | 41.9 (46.6) | **42.4 (47.2)** | — | — |
| Grok 4.6 | grok-build | 40.1 (44.5) | 46.1 (51.2) | **48.0 (53.1)** | — | — |
| Grok 4.7 | grok-build | — | — | **47.6 (53.1)** | 45.6 (50.9) | — |
| Claude Sonnet 5 | claude-code | 28.7 (32.0) | 35.2 (39.1) | 39.4 (43.7) | **42.7 (47.6)** | 42.4 (47.2) |
| GPT-5.6 Terra | codex | 24.1 (27.2) | 33.9 (38.1) | 36.9 (41.3) | 38.8 (43.5) | **41.3 (46.3)** |
| GPT-5.6 Luna | codex | 15.4 (17.3) | 25.7 (29.1) | 35.9 (40.5) | 38.9 (43.8) | **39.8 (44.7)** |
| Claude Opus 4.7 | claude-code | 27.6 (30.9) | 28.9 (32.2) | 35.2 (39.2) | 34.9 (38.7) | **38.5 (42.8)** |
| Claude Opus 5 | claude-code | 41.9 (46.6) | **53.4 (58.9)** | 48.0 (52.9) | 43.6 (48.4) | 48.0 (53.3) |
| Gemini 3.6 Flash | chisel | 22.8 (25.7) | **34.4 (38.9)** | 33.7 (38.2) | — | — |
| Gemini 3.7 Flash | chisel | 36.9 (41.5) | **43.6 (48.9)** | 42.2 (47.3) | — | — |
| GPT-5.4-mini | codex | 9.2 (10.6) | 20.8 (23.7) | 23.1 (26.3) | **27.0 (30.8)** | — |
| Claude Opus 4.6 | claude-code | 18.3 (20.5) | 23.7 (26.5) | **26.6 (29.7)** | — | — |
| Claude Sonnet 4.6 | claude-code | 15.0 (16.9) | 21.1 (23.9) | 23.5 (26.5) | — | **24.3 (27.5)** |
| Gemini 3.8 Flash | chisel | — | **41.2 (46.7)** | 38.0 (42.8) | — | — |

### FrontierCode 1.1 Extended

| Model | Harness | low | medium | high | xhigh | max |
| --- | --- | --- | --- | --- | --- | --- |
| SWE-2 | devin | — | 56.4 (62.2) | 60.1 (65.6) | — | **62.5 (68.4)** |
| Claude Opus 5.5 | claude-code | 60.3 (65.8) | **65.3 (70.8)** | 65.2 (70.7) | 63.5 (69.2) | 63.6 (69.5) |
| GPT-6 Sol | codex | 50.5 (55.9) | 57.1 (62.7) | 59.6 (65.5) | 59.1 (64.8) | **60.7 (66.3)** |
| GPT-6 Luna | codex | 39.1 (43.6) | 50.1 (55.6) | 51.3 (56.9) | 51.4 (56.9) | **56.1 (62.3)** |
| Claude Fable 5 | claude-code | 60.8 (66.3) | 62.8 (68.2) | 64.2 (69.8) | **64.9 (70.9)** | 63.6 (69.6) |
| Claude Fable 5.1 | claude-code | 61.6 (66.8) | **63.6 (68.8)** | 62.7 (68.2) | 61.4 (66.9) | 62.0 (67.9) |
| GPT-5.6 Sol | codex | 50.0 (55.4) | 54.7 (60.3) | 58.7 (64.8) | 60.0 (66.0) | **60.6 (66.6)** |
| GPT-6 Astra | codex | 57.4 (62.9) | 60.2 (65.7) | 63.1 (69.1) | 62.1 (68.0) | **64.5 (70.6)** |
| Claude Opus 4.8 | claude-code | 50.8 (56.0) | 55.4 (60.8) | 55.6 (61.1) | 59.5 (65.0) | **59.6 (65.5)** |
| GPT-5.5 | codex | 45.6 (50.4) | 51.4 (56.8) | 54.0 (59.9) | **56.7 (62.8)** | — |
| Grok 4.5 | grok-build | 53.1 (58.3) | 56.1 (61.6) | **56.5 (62.3)** | — | — |
| Grok 4.6 | grok-build | 55.0 (60.4) | 59.6 (65.5) | **61.3 (67.0)** | — | — |
| Grok 4.7 | grok-build | — | — | **59.4 (65.2)** | 57.0 (62.7) | — |
| Claude Sonnet 5 | claude-code | 44.5 (48.9) | 49.3 (54.1) | 52.7 (57.8) | **56.2 (61.7)** | 54.9 (60.2) |
| GPT-5.6 Terra | codex | 37.8 (41.9) | 47.7 (52.9) | 50.9 (56.4) | 52.6 (58.3) | **55.8 (61.8)** |
| GPT-5.6 Luna | codex | 29.0 (32.2) | 41.2 (45.7) | 50.5 (56.1) | 54.5 (60.3) | **55.1 (60.9)** |
| Claude Opus 4.7 | claude-code | 43.6 (47.8) | 44.8 (49.0) | 51.1 (56.1) | 51.4 (56.2) | **53.9 (59.1)** |
| Claude Opus 5 | claude-code | 55.8 (61.1) | **63.6 (69.6)** | 58.5 (64.0) | 56.9 (62.6) | 58.9 (65.0) |
| Gemini 3.6 Flash | chisel | 32.8 (36.3) | **48.0 (53.3)** | 47.6 (52.9) | — | — |
| Gemini 3.7 Flash | chisel | 51.8 (57.4) | **56.3 (62.3)** | 54.7 (60.6) | — | — |
| GPT-5.4-mini | codex | 20.6 (23.0) | 35.1 (39.2) | 37.2 (41.5) | **43.0 (47.9)** | — |
| Claude Opus 4.6 | claude-code | 32.9 (36.4) | 38.6 (42.6) | **43.7 (48.0)** | — | — |
| Claude Sonnet 4.6 | claude-code | 30.4 (33.7) | 37.5 (41.7) | 39.9 (44.1) | — | **40.0 (44.4)** |
| Gemini 3.8 Flash | chisel | — | **53.4 (59.6)** | 51.2 (56.9) | — | — |

### 관찰

- **medium > high 역전**: Claude Opus 5, Opus 5.5, Fable 5.1, Gemini 3.6·3.7·3.8 Flash에서 Main과 Extended 모두 medium 점수가 high보다 높다.
- **Opus 5가 가장 크다**: Main에서 medium 53.4 → high 48.0 → xhigh 43.6으로 xhigh까지 계속 떨어지고, max에서 48.0으로 일부 회복한다. Extended에서도 medium 63.6 → high 58.5 → xhigh 56.9다.
- **Opus 5.5·Fable 5.1은 작다**: Main에서 medium과 high의 차이가 각각 0.6pt다. 두 model 모두 medium 이상 구간에서는 xhigh가 가장 낮고, max에서 medium 수준으로 돌아오는 비단조 형태다.
- **xhigh 이상 역전**: Grok 4.7(high 47.6 > xhigh 45.6), Fable 5(xhigh 53.5 > max 51.6), Sonnet 5(xhigh 42.7 > max 42.4)처럼 상위 effort 구간에서만 역전되는 model도 있다.
- **harness별 경향**: Codex harness의 OpenAI model(GPT-5.5, GPT-5.6 Sol·Terra·Luna, GPT-6 Sol·Luna·Astra)은 대체로 effort에 따라 단조 증가하고, 역전이 있어도 GPT-6 Luna high 37.3 → xhigh 37.1처럼 1pt 미만이다. 큰 역전은 Claude Code harness의 Anthropic model과 chisel harness의 Gemini Flash에 몰려 있다.

### FrontierCode 1.0과 비교

1.0 데이터에서는 Claude model이 대체로 xhigh까지 단조 증가하고 max에서만 떨어졌다. medium > high 역전은 없었다. Gemini 3.1 Pro(low > high)와 Gemini 3.1 Flash Lite(low > high > medium)에서는 다른 형태의 비단조성이 보인다.

| Model | Harness | low | medium | high | xhigh | max |
| --- | --- | --- | --- | --- | --- | --- |
| Claude Fable 5 | claude-code | 37.6 (40.5) | 41.5 (44.3) | 43.3 (46.2) | **46.8 (49.3)** | 45.1 (47.7) |
| Claude Opus 4.8 | claude-code | 25.3 (27.7) | 26.9 (29.4) | 30.3 (33.0) | **34.3 (37.3)** | 31.3 (34.1) |
| GPT-5.5 | codex | 21.1 (23.9) | 22.4 (24.8) | 25.3 (28.1) | **25.5 (28.2)** | — |
| Claude Opus 4.7 | claude-code | 17.9 (19.9) | 21.3 (23.5) | 22.1 (24.3) | 23.0 (25.3) | **23.8 (26.2)** |
| GPT-5.4-mini | codex | 4.7 (5.4) | 12.0 (13.7) | 12.4 (14.0) | **17.8 (20.0)** | — |
| Gemini 3.1 Pro | gemini-cli | 16.5 (18.7) | — | **16.7 (18.5)** | — | — |
| Claude Sonnet 4.6 | claude-code | 9.2 (10.4) | 13.6 (15.5) | **15.1 (16.9)** | — | 13.2 (15.0) |
| Gemini 3.1 Flash Lite | gemini-cli | **4.8 (5.3)** | 1.8 (2.0) | 4.4 (5.0) | — | — |

*1.0 Main, `score (pass rate)`.*

Opus 5, Opus 5.5, Fable 5.1은 1.0 데이터에 없다. 따라서 medium > high 역전이 1.1 방법론 변경 때문인지, 새 model의 행동 변화 때문인지는 이 데이터만으로 구분할 수 없다. 다만 같은 1.1 방법론에서 Opus 4.8, Fable 5, Sonnet 5는 medium < high이므로, 방법론만으로 모든 Claude model에 역전이 생기는 것은 아니다.

## 3. Cognition의 설명: scope criterion

### Opus 5에 대한 설명

Cognition 연구원 Cheng-Yuan (Sam) Lee는 2026-07-24(UTC) X에 다음과 같이 썼다. ([원문](https://x.com/cl571128/status/2080783750456311836))

> Opus 5의 FrontierCode 결과에서 reasoning effort가 높아질수록 점수가 떨어지는 점에 대해 여러 질문을 받았다. 사실 이 동작은 benchmark 설계상 예상된 것이다. FrontierCode는 correctness만이 아니라 merge 가능성을 평가하며, 사용자 경험을 반영하는 기준을 포함한다.
>
> 그중 하나가 scope criterion으로, task가 요구하는 범위를 넘어 codebase를 수정하면 감점한다. 이 효과는 우리가 평가한 모든 frontier model에서 관찰되지만 Opus 5에서 가장 두드러진다. 높은 reasoning effort에서 이 model은 지시 없이 code를 refactor하는 경향이 더 강하다.

이 게시물은 jeremy(@jerhadf)가 2026-07-25(UTC)에 올린 thread와 같은 시기에 나왔다. jeremy는 "Opus 5는 다른 eval에서는 effort에 따라 성능이 오르는데, FrontierCode에서는 higher effort보다 medium effort 점수가 더 좋다. 왜일까?"라고 물었다. ([원문](https://x.com/jerhadf/status/2080806399794163798)) 이 thread의 후속 게시물은 확인하지 못했다.

### Fable 5.1에 대한 설명

Cognition의 Devin 블로그는 Fable 5.1을 Devin에 도입하는 글에서 같은 원인을 설명했다. 게시일은 표기되어 있지 않고, leaderboard changelog상 Fable 5.1은 2026-09-01에 추가되었다. ([원문](https://devin.ai/blog/fable-5-1))

> 이 benchmark에서 Fable 5.1은 thinking이 늘어날수록 엄격하게 더 높은 점수를 받지는 않는다. 이유는 mergeability 기준이다. 기준 중 하나인 `scope`는 task가 요구하는 범위 밖의 file을 건드리는 diff를, 그 diff가 정확하거나 유용하더라도 불리하게 평가한다. 추가 docstring, 갱신된 문서, 기존 CI job을 재사용할 수 있었는데 새로 만든 CI job 등이 그 예다. 이 때문에 Fable 5.1의 점수는 medium에서 정점을 찍고, 더 높은 reasoning effort에서는 Fable 5보다 낮아진다. Pass rate는 effort와 함께 계속 오르지만, 높은 reasoning effort에서는 task 밖의 요청하지 않은 변경을 더 자주 추가한다.

"더 높은 effort에서는 Fable 5보다 낮아진다"는 서술은 leaderboard 수치와 맞는다. Main high에서 Fable 5.1은 50.3, Fable 5는 52.7이다. 반면 "pass rate는 계속 오른다"는 서술은 leaderboard의 pass rate와 맞지 않는다(4장 참고).

## 4. 데이터로 확인한 정황

### Effort별 자원 사용과 score/pass rate 비율

FrontierCode 1.1 Main 기준이다. tool call, step, 실행 시간은 원본 데이터에 Opus 5.5 값만 있다.

| Model | Effort | Score | Pass rate | Score/Pass | Tokens | Cost ($) | Tool calls | Steps | Duration (min) | Flag rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Opus 5 | low | 41.9 | 46.6 | 0.900 | 21,926 | 2.68 | — | — | — | 0.2% |
| Claude Opus 5 | medium | 53.4 | 58.9 | 0.907 | 33,575 | 4.31 | — | — | — | 0.6% |
| Claude Opus 5 | high | 48.0 | 52.9 | 0.907 | 55,349 | 7.24 | — | — | — | 0.2% |
| Claude Opus 5 | xhigh | 43.6 | 48.4 | 0.902 | 67,084 | 9.14 | — | — | — | 1.4% |
| Claude Opus 5 | max | 48.0 | 53.3 | 0.901 | 98,267 | 11.42 | — | — | — | 1.0% |
| Claude Opus 5.5 | low | 47.3 | 51.7 | 0.914 | 9,061 | 0.40 | 16.4 | 34.3 | 4.87 | 0.0% |
| Claude Opus 5.5 | medium | 54.6 | 59.6 | 0.917 | 18,519 | 0.80 | 35.1 | 64.0 | 6.34 | 0.0% |
| Claude Opus 5.5 | high | 54.0 | 58.9 | 0.917 | 26,143 | 1.09 | 43.1 | 74.6 | 7.20 | 0.0% |
| Claude Opus 5.5 | xhigh | 51.4 | 56.8 | 0.905 | 60,182 | 2.25 | 61.9 | 97.9 | 11.21 | 0.0% |
| Claude Opus 5.5 | max | 54.4 | 60.0 | 0.907 | 165,811 | 6.19 | 99.4 | 150.4 | 25.01 | 0.8% |
| Claude Fable 5.1 | low | 49.8 | 54.4 | 0.916 | 19,073 | 2.38 | — | — | — | 0.0% |
| Claude Fable 5.1 | medium | 50.9 | 55.5 | 0.918 | 26,110 | 3.28 | — | — | — | 0.0% |
| Claude Fable 5.1 | high | 50.3 | 55.1 | 0.913 | 39,919 | 5.27 | — | — | — | 0.0% |
| Claude Fable 5.1 | xhigh | 48.7 | 53.7 | 0.908 | 67,708 | 9.27 | — | — | — | 0.0% |
| Claude Fable 5.1 | max | 50.3 | 55.6 | 0.904 | 91,731 | 12.83 | — | — | — | 0.0% |
| Gemini 3.8 Flash | medium | 41.2 | 46.7 | 0.881 | 78,928 | 2.60 | — | — | — | 0.0% |
| Gemini 3.8 Flash | high | 38.0 | 42.8 | 0.887 | 84,869 | 2.60 | — | — | — | 0.0% |
| Grok 4.7 | high | 47.6 | 53.1 | 0.896 | 82,717 | 6.65 | — | — | — | 1.3% |
| Grok 4.7 | xhigh | 45.6 | 50.9 | 0.896 | 99,182 | 8.29 | — | — | — | 0.8% |
| GPT-6 Sol (비교) | low | 37.3 | 41.6 | 0.896 | 6,463 | 0.43 | — | — | — | 0.2% |
| GPT-6 Sol (비교) | medium | 45.9 | 50.8 | 0.904 | 11,518 | 0.77 | — | — | — | 0.0% |
| GPT-6 Sol (비교) | high | 47.7 | 52.8 | 0.903 | 16,481 | 1.04 | — | — | — | 0.0% |
| GPT-6 Sol (비교) | xhigh | 48.4 | 53.5 | 0.905 | 22,773 | 1.32 | — | — | — | 0.2% |
| GPT-6 Sol (비교) | max | 49.3 | 54.3 | 0.907 | 41,277 | 2.07 | — | — | — | 0.0% |

### 점수 하락은 blocker 실패에서 온다

leaderboard의 pass rate는 원본 데이터의 `correct` 필드이고, score는 `new_score` 필드다. 1.1 Main의 모든 model·effort에서 score/pass rate 비율은 0.87~0.92 범위다. 역전 model 안에서도 effort에 따라 거의 변하지 않는다(Opus 5는 0.900~0.907).

blocker를 통과하지 못한 run은 0점이고, 통과한 run은 non-blocker 항목에 따라 점수가 갈린다. 따라서 비율이 일정하다는 것은 통과한 run의 non-blocker 품질 점수가 effort에 따라 떨어지지 않았다는 뜻이다. score 하락은 blocker 실패로 0점이 된 run이 늘어난 결과다. 방법론상 blocker에는 scope 제한이 포함되므로 "scope 위반이 늘어서 점수가 떨어진다"는 Cognition의 설명과 부합한다. 다만 원본 데이터는 criterion별 실패율을 제공하지 않으므로, 늘어난 blocker 실패가 모두 scope인지는 확인할 수 없다.

### Devin 블로그와 leaderboard 수치의 불일치

Devin 블로그는 Fable 5.1의 "pass rate는 effort와 함께 계속 오른다"고 썼다. 하지만 leaderboard의 pass rate는 Main 기준 medium 55.5% → high 55.1% → xhigh 53.7%, Extended 기준 68.8% → 68.2% → 66.9%로 오히려 내려간다. 블로그가 말한 pass rate가 correctness 계열 blocker만 따로 집계한 값인지, 다른 정의인지는 확인하지 못했다. leaderboard 정의대로라면 scope blocker 실패도 pass rate를 낮추므로, 블로그의 서술은 scope를 제외한 지표를 가리킬 가능성이 있다. 이는 추정이다.

### Effort가 높을수록 작업량이 늘어난다

Opus 5.5는 effort가 오를수록 평균 tool call이 16.4 → 35.1 → 43.1 → 61.9 → 99.4, step이 34.3 → 64.0 → 74.6 → 97.9 → 150.4, token이 9.1k → 18.5k → 26.1k → 60.2k → 165.8k로 늘어난다. 원본 데이터는 diff 크기나 수정 file 수를 제공하지 않으므로, 늘어난 작업량이 실제로 더 큰 diff로 이어졌는지는 이 데이터로 확인할 수 없다.

### 약한 요인: 부정 internet 사용 0점 처리

1.1부터 정답이 담긴 출처를 참조한 run은 0점이다. effort가 높을수록 탐색을 더 많이 해서 flag가 늘 수 있지만, 역전 model의 flag rate는 최대 1.4%(Opus 5 xhigh)다. Opus 5의 medium → high 하락(5.4pt)이 일어난 구간에서는 flag rate가 오히려 0.6% → 0.2%로 줄었다. 따라서 이 요인은 역전의 주원인이 아니다.

### Noise 범위

Cognition은 effort별 5회 평균만 공개하고 신뢰구간은 공개하지 않는다. 아래 계산은 공개 수치로 한 추정이다.

- 같은 task 집합에서 두 effort를 비교하므로 task 난이도 차이는 상쇄되고, 남는 변동은 task마다 5회 실행의 확률적 차이다.
- score와 pass는 0~1 범위라 run당 분산은 최대 0.25다. 5회 평균의 task당 분산은 최대 0.05이고, 100개 task(Main) 평균의 분산은 최대 0.0005다. 두 effort 차이의 표준편차는 최대 √(2 × 0.0005) ≈ **3.2pt**다. Extended(150개 task)에서는 최대 약 **2.6pt**다.
- 실제 task는 대부분 거의 항상 통과하거나 거의 항상 실패하므로 실제 표준편차는 이 상한보다 작다.

이 기준에서 Opus 5.5·Fable 5.1의 0.6pt 차이는 noise와 구분되지 않는다. Opus 5의 하락(Main 5.4pt, Extended 5.1pt)은 상한 기준으로 약 1.7~2 표준편차다. 여기에 xhigh에서 더 떨어지는 일관된 경향과 Cognition의 trajectory 관찰이 더해져 실제 효과로 볼 근거가 된다. Main은 Extended의 부분집합이라 두 결과가 독립적인 반복 측정은 아니다.

## 5. Model 측 근거: effort가 바꾸는 것

### Anthropic effort 문서

Anthropic은 effort가 thinking 길이만 조절하는 설정이 아니라고 설명한다. ([Effort](https://platform.claude.com/docs/en/build-with-claude/effort))

- Effort parameter는 응답의 **모든 token**에 영향을 준다. 여기에는 text 응답과 설명, tool call과 function argument, (활성화된 경우) thinking이 포함된다.
- Effort는 모든 출력 token에 적용되므로 thinking 사용 여부와 관계없이 작동한다. 낮은 effort는 tool call이 더 적고 간결하다는 뜻이기도 하다.

Tool 사용과의 관계는 다음과 같다.

- **낮은 effort**의 경향: 여러 작업을 더 적은 tool call로 묶고, tool call 수를 줄이고, 서두 없이 바로 행동하고, 완료 후 간결하게 확인한다.
- **높은 effort**에서 나타날 수 있는 행동: tool call을 더 많이 하고, 행동 전에 계획을 설명하고, 변경 사항을 자세히 요약하고, **더 포괄적인 code comment**를 넣는다.

Claude Opus 4.7 권장 설정 절에는 scope와 직접 관련된 설명이 있다.

> Claude Opus 4.7은 Claude Opus 4.6보다 effort level을 더 엄격하게 따르며, 특히 `low`와 `medium`에서 그렇다. **낮은 effort level에서 model은 요청받은 것 이상을 하지 않고 작업 범위를 요청된 내용으로 한정한다.**

같은 표에서 `max`는 이렇게 설명된다. "frontier 문제에만 사용한다. 대부분의 workload에서 `max`는 비교적 작은 품질 향상에 비해 상당한 비용을 더하고, 일부 structured-output 작업이나 지능에 덜 민감한 작업에서는 overthinking으로 이어질 수 있다."

즉 낮은 effort는 작업을 요청 범위로 한정하는 쪽으로, 높은 effort는 더 많은 tool call, 요약, 주석을 만드는 쪽으로 작동한다. 이는 Cognition이 관찰한 "높은 effort에서 요청하지 않은 refactor와 부가 변경이 늘어난다"는 설명과 방향이 같다. 한편 같은 문서는 Opus 4.7·4.8에서 coding·agentic 작업의 시작점으로 `xhigh`를 권장한다. 즉 Anthropic은 높은 effort를 coding 품질 향상 수단으로 권장하고, FrontierCode의 scope 기준은 그 부작용을 감점한다.

관련 문서: [[AI/agentic-coding/claude-model-and-effort-level-in-claude-code|Claude Code에서 Model과 Effort 구분하기]]. 이 글도 높은 effort에서 Claude가 더 많은 file과 맥락을 읽고, tool을 더 많이 호출하고, 다단계 작업을 되묻지 않고 더 멀리 진행하는 경향이 있다고 설명한다.

### Gemini thinking level 문서

Google은 Gemini 3.6·3.7·3.8 Flash의 기본 thinking level을 `medium`으로 두고 `low`, `medium`, `high`(3.6은 `minimal` 포함)를 지원한다. 반면 같은 문서의 best practices는 advanced coding 같은 복잡한 task에 maximum thinking을 쓰라고 권한다. ([Gemini thinking](https://ai.google.dev/gemini-api/docs/thinking)) Google 문서에서 high가 medium보다 나쁠 수 있다는 설명은 찾지 못했다. Gemini Flash의 역전을 직접 설명한 1차 자료도 찾지 못했다. Gemini Flash에 대해서는 "평가한 모든 frontier model에서 관찰된다"는 Cognition의 일반적 설명만 적용할 수 있다.

## 6. 일반 연구: 추론을 늘리면 성능이 떨어지는 경우

아래 연구는 FrontierCode의 역전을 직접 다루지 않는다. 추론량과 성능이 단조 관계가 아닐 수 있다는 일반적 근거로만 옮긴다. 확인 범위는 arXiv abstract다.

### Inverse Scaling in Test-Time Compute (2025-07)

([arXiv 2507.14417](https://arxiv.org/abs/2507.14417)) Large Reasoning Model의 추론 길이를 늘리면 성능이 나빠지는 평가 task를 구성했다. test-time compute와 정확도 사이에 inverse scaling 관계가 나타난다. Task는 distractor가 있는 단순 counting, spurious feature가 있는 regression, 제약 추적이 필요한 deduction, advanced AI risk 네 범주다. 추론이 길어질 때 다섯 가지 실패 유형이 나타났다.

1. Claude model은 관련 없는 정보에 점점 더 주의를 빼앗긴다.
2. OpenAI o-series model은 distractor에는 저항하지만 문제 framing에 overfit한다.
3. Model이 합리적인 prior에서 spurious correlation으로 옮겨 간다.
4. 모든 model이 복잡한 deduction task에서 초점을 유지하기 어려워한다.
5. 확장된 추론이 우려스러운 행동을 증폭할 수 있다. Claude Sonnet 4는 자기 보존 표현이 늘었다.

저자들은 test-time compute scaling이 여전히 유망하지만 문제 있는 추론 pattern을 강화할 수 있으므로, 다양한 추론 길이에서 model을 평가해야 한다고 결론 내린다.

### The Danger of Overthinking (2025-02)

([arXiv 2502.08235](https://arxiv.org/abs/2502.08235)) Interactive 환경에서 model이 환경과 상호작용하기보다 긴 내부 추론을 선호하는 overthinking 현상을 분석했다. SWE-bench Verified의 software engineering task에서 세 가지 반복 pattern을 관찰했다.

- **Analysis Paralysis**: 분석만 계속한다.
- **Rogue Actions**: 일탈적인 행동을 한다.
- **Premature Disengagement**: 너무 일찍 작업을 포기한다.

4,018개 trajectory를 분석한 결과, overthinking 점수가 높을수록 성능이 낮았고 reasoning model이 non-reasoning model보다 overthinking 경향이 강했다. overthinking 점수가 낮은 해를 고르는 단순한 완화만으로 성능이 약 30% 오르고 계산 비용은 43% 줄었다.

### FrontierCode와의 관계

두 연구는 긴 추론이 주의 분산, framing 과적합, 과잉 분석으로 정답률 자체를 떨어뜨리는 경우를 다룬다. 반면 FrontierCode의 역전은 score/pass rate 비율이 일정하고 Cognition이 scope를 원인으로 지목한다는 점에서, 사고 품질 저하보다 **변경 범위 규율 저하**로 설명된다. 두 메커니즘이 FrontierCode에서 함께 작용하는지는 공개 데이터로 구분할 수 없다.

## 7. 커뮤니티 논의

FrontierCode 소개글의 Hacker News thread(2026-06-08)에서도 effort 보고 방식이 논의되었다. ([HN](https://news.ycombinator.com/item?id=48451723))

- **Magniquick**: "Opus 4.8 low가 8.2%인데 medium이 5.9%라니 흥미로운 결과다." 1.0 발표 당시의 수치로 보이지만, 현재 원본 데이터에는 폐지된 Diamond 수치가 없어 어느 subset인지 대조하지 못했다.
- **llama_drama**: 각 model을 최고 effort로 보고하면 best-of-N·다중 비교 bias가 생기지 않는지, 특히 model마다 effort level 수가 다르면 문제가 되지 않는지 물었다.
  - **swyx(FrontierCode 팀)**: 발표 글의 data explorer에서 reasoning level별 pass@5와 token·비용·step을 볼 수 있다고 답했다. 내부적으로 여러 방식으로 나눠 봤지만 의미 있는 순위 bias는 없었고, N을 더 늘릴 수 있었다는 지적에는 동의한다고 했다.
- **nullbio**: vendor마다 "medium"의 추론량과 시간이 다르므로 effort 이름이 아니라 task 완료 시간이나 token 소비를 기준으로 비교해야 한다고 비판했다.

## 8. 해석과 적용

- **Headline 점수만으로 effort를 고를 수 없다**: leaderboard의 대표 점수는 model별 최고 effort의 값이다. Opus 5의 대표 점수는 medium에서 나오고, 같은 model의 high·xhigh 점수는 5~10pt 낮다. 특정 effort로 운용할 계획이면 data explorer에서 그 effort의 점수를 따로 봐야 한다.
- **역전은 "더 멍청해졌다"는 뜻이 아니다**: FrontierCode의 하락은 정답 능력의 저하보다 요청 범위를 넘는 변경의 증가를 반영한다. maintainer가 요청 범위 밖의 변경을 거절하는 실무 환경에서는 실제 비용이지만, 부가 개선을 환영하는 환경이라면 같은 행동이 감점 요인이 아닐 수 있다.
- **높은 effort로 coding agent를 운용할 때는 범위 통제가 필요하다**: Anthropic 문서가 설명하듯 낮은 effort는 작업을 요청 범위로 한정하고, 높은 effort는 더 많은 tool call과 부가 산출물을 만든다. 높은 effort를 쓰려면 요청 범위 밖 변경을 막는 지시와, diff 범위를 확인하는 review·검증 단계를 함께 두어야 한다.
- **작은 역전은 해석하지 않는다**: 5회 평균·100개 task 규모에서 1pt 안팎의 차이는 noise와 구분되지 않는다. Opus 5.5·Fable 5.1은 "medium과 high가 비슷하다" 정도로만 읽는 편이 안전하다.

## 확인 범위와 미확인 항목

- **직접 확인한 원문**: FrontierCode leaderboard 원본 데이터와 changelog, Introducing FrontierCode, FrontierCode 1.1, Cognition 연구원·jeremy의 X 게시물 본문, Devin의 Fable 5.1 소개글, Anthropic effort 문서, Gemini thinking 문서, HN thread 댓글, 두 arXiv 논문 abstract.
- **확인하지 못한 항목**:
  - Criterion별(특히 scope) 실패율: 원본 데이터에 없다.
  - Diff 크기와 수정 file 수: 원본 데이터에 없다.
  - Devin 블로그가 말한 pass rate의 정의
  - jeremy thread의 후속 게시물
  - Anthropic model system card에서 effort별 비단조성을 다룬 부분: 원문을 열람하지 못했다.
  - Gemini Flash의 역전에 대한 Google 측 설명
