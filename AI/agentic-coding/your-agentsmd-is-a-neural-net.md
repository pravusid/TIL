# AGENTS.md는 신경망처럼 훈련해야 한다

> [!tldr] TLDR
> - **출처:** [Your AGENTS.md is a Neural Net](https://blog.kunchenguid.com/p/your-agentsmd-is-a-neural-net) — Kun Chen, 2026-08-23
> - **원문 기준 버전:** 명시 없음
> - **주제:** 코딩 에이전트의 사용자 수준·프로젝트 수준 메모리 파일을 관리하는 방법
> - **핵심 결론:** 사용자 수준 `AGENTS.md`는 사람이 직접 관리하고, 프로젝트 수준 `AGENTS.md`는 고정된 token budget 안에서 실제 session transcript를 근거로 조금씩 갱신해야 한다. 단일 실패 사례에 반응해 규칙을 덧붙이는 방식은 비대화와 노후화를 낳는다.
> - **적용 조건:** 코딩 에이전트가 session transcript를 로컬에 남기고, 사람이 변경안을 검토할 수 있는 프로젝트에 적용한다. 원문이 제안한 수치는 예시 또는 backpass의 gate이며 모든 프로젝트에 검증된 보편 기준으로 제시되지는 않는다.

## 프로젝트 메모리 파일이 망가지는 네 가지 방식

몇 달 이상 된 프로젝트 메모리 파일은 흔히 다음 상태 중 하나가 된다.

- **비어 있음:** 도구가 파일만 만들었고 유용한 정보가 없어, 에이전트가 session마다 같은 사실을 다시 찾는다.
- **비대함:** 에이전트의 실수마다 규칙을 추가해 수백 줄이 된다. 모든 session이 이 비용을 부담하고, 중요한 지시도 희석된다.
- **낡음:** 교체된 build system 같은 과거 정보를 계속 지시한다. 에이전트는 잘못된 규칙을 따르거나 파일 전체를 무시하게 된다.
- **분기됨:** `AGENTS.md`와 `CLAUDE.md`가 서로 달라 harness마다 다른 지시를 받는다.

공통 원인은 일화적인 관찰에 반응해 파일을 건별로 편집한다는 점이다. 추가는 쉽지만 통합과 삭제는 잘 하지 않는다. 그러나 무엇을 바꿔야 하는지 판단할 자료는 이미 Claude Code, Codex, pi, opencode, grok, Cursor 등이 남긴 session transcript에 있다. transcript에는 요청, 에이전트의 행동, 준수·위반한 규칙, 사용자의 교정, 다시 찾아낸 정보가 기록된다.

## 사용자 수준 파일과 프로젝트 수준 파일은 다르게 관리한다

### 사용자 수준 AGENTS.md는 사람이 직접 쓴다

전역 `~/.claude/CLAUDE.md` 또는 `~/AGENTS.md`에는 개발 비용보다 품질을 우선하는지, 수정 전에 버그를 end-to-end로 재현하는지와 같은 개인의 선호와 의견을 둔다. 이런 선호는 드물게 바뀌므로 파일을 작게 유지하며 사람이 의도적으로 작성한다. 저자는 도구나 에이전트가 이 파일을 “최적화”해서는 안 된다고 주장한다.

### 프로젝트 수준 AGENTS.md는 신경망처럼 훈련한다

프로젝트 파일은 해당 저장소의 system prompt에 항상 들어가 에이전트 행동을 조정한다. 저자는 이를 기본 모델 위에 적용되는 fine-tuned LoRA에 비유한다. 따라서 임의로 편집하기보다 token budget을 정하고 실제 실행 결과로 반복 개선한다.

## 신경망 훈련과 AGENTS.md 개선의 대응 관계

신경망 훈련은 다음 순서로 진행된다.

1. **Weights:** 행동을 결정하는 숫자다.
2. **Forward pass:** weights를 바꾸지 않고 입력을 실행해 출력을 얻는다.
3. **Loss:** 실제 출력과 원하는 출력의 차이다.
4. **Backward pass:** loss에 책임이 있는 weights를 찾아 차이가 줄어드는 방향으로 조금 조정한다.
5. **Gradient step:** 작은 변경을 반복한다. learning rate가 너무 크면 요동하고, 너무 작으면 진전이 없다.

단일 사례는 잡음일 수 있으므로 여러 사례를 batch로 묶어 갱신한다. 신경망 크기가 커질수록 더 많은 지식을 담지만 inference 비용도 커진다.

![weights에서 forward pass로 loss를 계산하고 backward pass로 weights를 조금 조정하는 한 번의 훈련 단계](imgs/your-agentsmd-is-a-neural-net-training-loop.webp)

> 원문 그림이며 재구성하지 않았다. 축·단위·범례는 없다. 핵심 흐름은 `weights → forward pass → loss(wanted - got) → backward pass → weights`이고, 큰 rewrite 한 번이 아니라 작은 단계를 반복한다.

이 개념을 프로젝트 메모리에 대응하면 다음과 같다.

| 신경망 | 프로젝트 메모리 |
|---|---|
| weights | 프로젝트 `AGENTS.md` |
| model size | 항상 불러오는 파일의 token budget |
| forward pass | 파일을 읽고 작업하는 각 agent session |
| loss | 에이전트 행동과 원하는 행동의 차이 |
| backward pass | transcript를 읽고 효과가 있던 지시와 실패 원인을 찾아 파일을 갱신하는 과정 |

예를 들어 schema를 다시 찾거나, pnpm 저장소에서 `npm test`를 실행하거나, 존재하는 규칙을 어기거나, 잘못된 규칙을 따른 사건이 loss다. 대부분의 팀은 각 session에서 forward pass만 실행하고, loss를 근거로 weights를 조정하는 backward pass를 하지 않는다.

![5,000-token budget 안에서 AGENTS.md의 각 규칙을 독립 단위로 보고 긍정·부정 근거를 집계한 예시](imgs/your-agentsmd-is-a-neural-net-agents-loop.webp)

> 원문 그림이며 재구성하지 않았다. 축과 단위는 없고 budget 단위는 token이다. 각 목록·문단을 주소 지정 가능한 단위로 취급한다. 청록색은 유지할 긍정 근거, 빨간색은 위반 또는 잘못된 규칙의 부정 근거, 회색은 skill로 추출할 좁은 규칙을 뜻한다. 그림의 예시 budget은 `5,000 tok`이다.

## 사람이 수행하는 backward pass의 원칙

### Transcript를 유일한 근거로 삼는다

지난주에 짜증 났던 기억이 아니라 session log에서 loss를 찾아야 한다. `AGENTS.md`의 각 목록 항목이나 문단을 독립적으로 추적하며 다음을 묻는다.

- 어느 session에서 이 지시가 필요했는가?
- 에이전트가 지시를 따랐는가, 어겼는가, 아니면 지시가 틀렸는가?
- 기존 지시가 다루지 않은 반복 실패는 무엇인가?

### 여러 session을 batch로 모은 뒤 갱신한다

한 session의 실패는 우연일 수 있다. 여러 사례에서 반복되는 pattern과 noise를 구별한 뒤 수정해야 한다. 이 제약만으로도 일회성 사건에 대응한 규칙이 쌓이는 현상을 줄일 수 있다.

### 한 번에 작은 변경만 적용한다

한 pass에서 약 5개 정도의 추가·삭제·수정·skill 추출만 수행한다. 파일 전체를 rewrite하면 기존에 잘 작동하던 부분까지 잃을 수 있다.

### Budget을 지키고 좁은 지시는 skill로 옮긴다

항상 불러오는 파일의 budget을 정한다. 원문은 예시로 `5,000 tokens`를 든다. 한계에 가까워지면 새 내용을 추가할 때 그만큼 삭제하거나 skill로 추출해야 한다.

- 대략 20% 이상의 session에서 필요하거나 safety-critical인 넓은 지시는 메모리 파일에 둔다.
- 감지 가능한 trigger가 있는 좁은 지시는 skill로 옮긴다.
- 좁지만 감지 가능한 trigger가 없는 지시는 삭제 후보로 본다.

## backpass가 개선 loop를 자동화하는 방식

저자는 수작업의 transcript 탐색, tool-call noise 제거, 인용 검증, token 계산을 자동화하려고 MIT license의 [backpass](https://github.com/kunchenguid/backpass)를 만들었다. 최근 작업한 저장소에서 다음 명령을 실행한다.

```bash
npx -y backpass
```

한 번의 실행은 하나의 gradient step에 해당한다.

![disk의 transcript 수집부터 사람이 변경안을 검토하고 승인된 내용을 AGENTS.md에 반영하기까지의 backpass pipeline](imgs/your-agentsmd-is-a-neural-net-backpass-pipeline.webp)

> 원문 그림이며 재구성하지 않았다. 축·단위·범례는 없다. 흐름은 `collect samples → distill → calculate loss → aggregate gradients → gradient descent → human review`이며, 승인한 변경만 `AGENTS.md`에 반영되어 다음 실행의 입력이 된다. 그림에는 6개 harness store, distill 단계의 약 96% 축소, transcript마다 저비용 model call 1회, 마지막 고성능 model call 1회가 표시된다.

Pipeline의 세부 동작은 다음과 같다.

1. 일반적인 agent harness의 로컬 transcript store에서 표본을 모으고 `cwd` 또는 git remote로 저장소와 연결한다.
2. 요청, 응답, 각 tool call의 한 줄짜리 형태처럼 loss signal에 필요한 내용만 남긴다. 이 단계는 model 없이 transcript를 96~99% 줄인다.
3. transcript마다 저비용 model call을 한 번 실행해 각 지시 단위의 근거를 만든다. verbatim quote가 없는 근거는 prompt가 아니라 code에서 버린다.
4. 단위별 긍정·부정 횟수, relevance 비율, 여러 session에서 발견된 유사한 gap을 deterministic하게 집계한다. 두 session보다 적게 나타난 gap은 버린다.
5. 고성능 reasoning call 한 번으로 변경안을 만들고 기계적 gate를 적용한다.

Gate는 한 번에 최대 5개 변경, 새 규칙마다 2개 session의 근거, 모든 변경마다 인용, 변경 후 budget 준수를 요구한다. 위반하면 위반 내용을 명시해 정확히 한 번 다시 요청하고, 두 번째에도 실패하면 아무것도 쓰지 않고 명시적으로 실패한다. token 차이는 model의 보고가 아니라 실제 text로 계산한다.

## 사람이 최종 변경을 통제한다

`backpass apply`는 각 변경안의 diff와 근거를 제시한다. 사용자가 각각 승인하거나 거절하며, 승인 전에는 아무것도 쓰지 않는다. 거절한 변경은 기억하여 새로운 근거 없이 다시 제안하지 않는다.

주요 flag는 훈련 개념에 다음처럼 대응한다.

| flag | 조절 대상 |
|---|---|
| `--budget` | model size |
| `--max-edits` | learning rate |
| `--min-gap-evidence` | batch size |
| `--since` | training window |

저자는 활성 저장소마다 일주일에 한 번 실행하고, 과도한 제안은 거절하며 나머지만 승인하는 주기를 사용한다. 저자가 강조하는 핵심은 단순히 에이전트에게 파일 정리를 맡기는 것이 아니라 **실제 transcript만 입력으로 사용하고, verbatim quote만 근거로 인정하며, 고정 budget·작은 step·최소 batch·사람의 write gate를 적용하는 것**이다.
