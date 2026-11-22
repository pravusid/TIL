# Durable AgentHarness 설계

> [!abstract] TL;DR
>
> - **출처 URL:** [Durable AgentHarness design](https://github.com/earendil-works/pi/blob/harness-v2/j4/packages/agent/docs/harness-v2.md)
> - **원문 날짜·기준 버전:** 이동하는 branch `harness-v2/j4`의 HEAD [`f7f933c6e0a127bd2b56336338512092fec0399d`](https://github.com/earendil-works/pi/blob/f7f933c6e0a127bd2b56336338512092fec0399d/packages/agent/docs/harness-v2.md)에서 확인한 설계 문서를 기준으로 했다. 이 파일의 마지막 변경 commit은 [`5cfa30cc2c9efe107e322302f612c7cae56eaec2`](https://github.com/earendil-works/pi/commit/5cfa30cc2c9efe107e322302f612c7cae56eaec2)이고 commit 시각은 **2026-08-07 19:58:51 UTC**다.
> - **주제:** Pi의 `AgentHarness`가 run을 durable operation으로 기록하고, 여러 lane을 한 session에서 병렬 실행하며, crash 뒤에 안전한 boundary부터 복구하는 session·record·storage·API 설계.
> - **핵심 결론:** correctness의 중심은 effect보다 먼저 durable intent record를 쓰고, effect 결과를 미리 할당한 ID의 append-only entry로 닫는 규칙이다. Session tree와 lane별 operation log를 분리하고, single writer·lane mutation line·injected effects boundary를 결합하면 crash recovery, race 통제, deterministic test를 같은 실행 절차로 다룰 수 있다.
> - **적용 조건:** accepted prompt를 process crash 뒤에도 이어가야 하고, 한 session에서 독립적인 thread를 병렬로 실행하며, memory·JSONL·SQLite backend를 같은 contract로 지원하는 harness에 적합하다. 이 설계는 single writer를 전제로 하며 exactly-once 외부 side effect, provider stream 중간 재개, multiple writer, replication은 보장하지 않는다.
> - **확인 범위:** 원문의 목표·불변식, operation record, recovery, public API, event·hook, storage, effects boundary, deferred request, fork·subagent, telemetry, test 전략과 구현 상태를 정리했다. 이 문서는 목표 설계이자 작업 계획이므로 아래 내용을 현재 release의 완성된 API로 간주하면 안 된다.

## 전체 구조

`AgentHarness`는 하나의 session을 열고 그 session에 대해 run을 실행한다. Application이나 UI는 prompt, steer, abort, configuration을 harness에 보내고 snapshot과 event를 받는다. Extension은 event로 실행을 관찰하고 hook으로 실행을 가로채 바꿀 수 있다.

```mermaid
graph TD
  UI[Application / UI] -->|prompt · steer · abort · config| H[AgentHarness]
  H -->|snapshot · event| UI
  H --> L[Lane: main · thread ...]
  L --> P[Step primitives]
  P --> M[LLM provider]
  P --> T[Tools]
  H --> S[Session]
  S --> B[(Memory · JSONL · SQLite)]
  H -. telemetry .-> O[Observability]
```

Harness 안의 여러 lane은 병렬로 실행된다. 각 lane은 한 번에 operation 하나만 실행하며, 모든 lane의 durable write는 session의 단일 storage append path에서 순서가 정해진다.

## 설계 목표와 경계

### 목표

- **Durable runs:** accepted prompt는 durable operation이다. Crash 뒤에 새 process가 마지막 safe boundary에서 run을 이어간다.
- **Lanes:** 한 session에서 여러 대화 thread를 독립적으로 실행한다. Lane마다 leaf, operation log, queue가 있으며 서로 병렬로 움직인다.
- **No partial outcomes:** crash가 operation 중간에 발생해도 operation이 아직 일어나지 않았거나 recovery가 완료할 수 있는 상태만 남긴다.
- **Hooks와 events의 분리:** event는 passive observation이고 hook은 context, request, tool, run boundary를 바꾸는 interception point다.
- **Deterministic stepping:** storage write, provider request, tool, hook, timer 같은 모든 effect를 injected boundary로 통과시켜 test가 effect 전후에서 멈추고 crash를 재현할 수 있게 한다.
- **UI consistency:** client는 atomic snapshot 하나를 받은 뒤 live event stream을 이어받는다.
- **Single writer:** session 하나는 harness 하나만 쓴다. 여러 lane의 write는 그 harness 안에서 직렬화한다.
- **v3 read compatibility:** 기존 coding-agent v3 JSONL session은 열어서 idle 상태로 복구할 수 있어야 한다.

### 명시적 non-goal

- Hook이 직접 수행한 HTTP call이나 file write를 exactly once로 만들지 않는다. Crash-safe 외부 effect가 필요한 hook은 operation ID 등을 key로 사용해 idempotent하게 구현해야 한다.
- Provider의 partial stream은 저장하거나 중간부터 재개하지 않는다. Interrupted stream은 retry하거나 포기한다.
- 두 process가 같은 session에 동시에 쓰는 multiple writer와 diverged copy의 replication은 다루지 않는다.
- `packages/coding-agent`를 새 `AgentHarness`로 migration하는 작업은 범위 밖이다. Compatibility는 지원 대상 v3 session을 새 JSONL repository가 읽는 데 한정된다.

## Session은 네 종류의 durable state를 가진다

| 상태 | 역할 |
|---|---|
| Tree | Message, model·thinking·tool configuration, compaction summary, branch summary, custom entry로 이루어진 append-only conversation tree다. Entry는 `parentId`로 연결되고 수정·삭제되지 않는다. |
| Lanes | 각 lane의 이름과 leaf pointer다. 새 entry는 해당 leaf에 연결되고 lane leaf를 이동시킨다. |
| Lane operation logs | Operation 시작, step attempt, tool 시작, queue acceptance, 종료를 lane별 flat record sequence로 남긴다. Recovery가 실행 상태를 재구성하는 근거다. |
| Global facts | Session name과 entry label처럼 최신 write가 이기는 session 범위 값이다. History는 append-only로 보존한다. |

Tree와 global fact는 passive shared data다. Lane은 active state다. Lane은 leaf, 최대 하나의 열린 operation, queue, pending write를 소유한다. Operation record는 실행을 설명하므로 model context에 들어가는 tree entry와 분리한다.

모든 state write는 session 전체의 단조 증가 `seq`를 공유한다. 이 sequence가 서로 다른 lane의 write와 global fact history를 한 durable order로 정렬한다.

## Lane, branch, fork를 구분한다

Lane은 conversation tree의 위치와 그 위치에서 직렬화되는 작업을 묶은 이름이다. 원문은 lane을 자기 worktree에서 checkout한 Git branch에 비유한다.

- 모든 session은 `main` lane을 가진다.
- Application은 Slack thread나 email thread 같은 외부 identity로 lane을 만들 수 있다.
- Lane 생성은 entry를 복사하지 않는다. 같은 leaf의 두 lane은 다음 append에서 자연스럽게 갈라진다.
- Lane은 삭제하거나 rename하지 않는다.
- Lane마다 model, thinking level, active tool configuration이 다를 수 있다.

Fork는 isolation을 위한 별도 session copy다.

| 목적 | 선택 |
|---|---|
| 같은 history 위에서 platform thread를 실행 | 같은 session의 별도 lane |
| subagent, export, clone처럼 실행과 비용 원장을 격리 | fork session |

Fork는 entry만 복사하고 operation record와 queue를 복사하지 않으므로 idle에서 시작한다. `branch` scope는 root부터 fork point까지 한 path와 `main`만 복사하고, `tree` scope는 모든 entry와 lane pointer를 복사한다. Subagent session ID는 parent session ID와 tool call ID에서 deterministic하게 만들 수 있으므로 safe replay가 중복 child를 만들지 않고 기존 child에 다시 연결된다.

## Operation, turn, step

Lane이 수행하는 durable work 단위는 operation이다.

- **Run:** accepted prompt부터 tool call, steering, follow-up, auto-compaction까지 포함하고 pending work가 없을 때 끝난다.
- **Compaction:** 오래된 context를 summary entry로 바꾼다.
- **Navigation:** lane leaf를 기존 entry로 옮기고 필요하면 abandoned branch summary를 추가한다.

Run은 여러 turn으로 구성된다. Turn은 assistant step 하나와 그 assistant가 요청한 tool batch 전체다. Step은 assistant message, compaction summary, branch summary처럼 retry할 수 있는 단위다. Tool call도 `tool_started`부터 tool-result entry까지 하나의 step으로 취급한다.

Operation은 실행 전에 accepted 상태를 durable하게 기록한다. Run은 최종적으로 `completed`, `failed`, `aborted` 중 하나로 끝나며, compaction과 navigation은 hook이 effect 전에 거절한 `declined`도 가질 수 있다.

## Durability rule: effect 전에 intent를 기록한다

원문의 중심 규칙은 다음 한 문장이다.

> Effect를 시작하기 전에 무엇을 할지와 어떤 ID의 결과를 만들지를 intent record에 쓰고, effect 뒤에는 정확히 그 ID의 entry를 append한다.

Harness는 미래 결과 entry의 ID를 미리 할당한다. `step_attempt`, `tool_started`, queue·deferred-write record가 이 provisioned ID를 가진다. Recovery는 해당 ID의 entry가 있는지만 조회해 intent의 완료 여부를 판단한다.

```text
R operation_started
E user message
R step_attempt(resultEntryId = a1)
E assistant tool call(id = a1)
R tool_started(resultEntryId = t1)
  tool effect
E tool result(id = t1)
R step_attempt(resultEntryId = a2)
E assistant final message(id = a2)
R operation_finished(completed)
```

각 record와 entry는 독립적으로 durable하다. Multi-record transaction은 필요하지 않다. Intent와 result 사이에서 crash가 나면 recovery가 intent type과 replay policy에 따라 effect를 완료·retry하거나 synthetic result로 닫는다.

### 비용은 별도 ledger에 기록한다

Provider request는 실패하거나 overflow 결과가 버려져 tree entry가 생기지 않아도 비용을 만들 수 있다. 따라서 usage는 entry 존재 여부와 분리한 record로 기록한다.

- Provider request가 settle되면 classification이나 retry 결정 전에 usage record를 쓴다.
- Safe tool replay가 두 번 실행되면 두 execution을 모두 기록한다.
- Entry의 usage는 생성 당시 immutable snapshot이고, effective cost는 해당 entry ID에 연결된 usage record의 합이다.
- Session cost는 모든 lane의 usage record 합이다.
- Application은 `adjustment` record로 harness 밖의 비용이나 correction을 추가할 수 있다.

이 ledger도 provider가 usage를 report하지 못한 mid-stream death나 settle 직후 process crash 같은 irreducible window까지 없애지는 못한다.

## Queue, deferred write, checkpoint

실행 중 lane에 들어오는 input은 두 경로로 나뉜다.

| 경로 | 의미 | Abort 시 처리 |
|---|---|---|
| `steer` | 현재 작업을 교정한다. | 제거하고 payload를 caller에게 돌려준다. |
| `followUp` | model이 멈추려 할 때 같은 run에서 후속 작업을 시작한다. | 제거한다. |
| `nextRun` | 다음 run의 초기 message로 예약한다. | 유지한다. |
| Deferred write | 실행 중 들어온 tree entry나 configuration fact를 다음 checkpoint에서 적용한다. | 유지하고 reconciliation 중에도 적용한다. |

Acceptance call은 full payload를 operation log에 먼저 기록하고 resolve한다. 실제 tree entry는 model이 처음 볼 checkpoint에서 append한다. 따라서 record와 entry 사이에 crash가 나도 accepted input은 사라지지 않는다.

Turn 사이 checkpoint는 다음 순서로 동작한다.

1. Pending deferred write를 적용한다.
2. Queued steering을 소비한다.
3. 다음 request가 context에 맞지 않으면 compact한다.

Tool call이 있으면 model이 tool result를 볼 수 있도록 다음 turn을 강제한다. 단, batch의 모든 result가 `terminate: true`이면 automatic continuation을 억제한다. Tool continuation과 steering이 끝난 뒤 follow-up을 소비하며, 더 할 일이 없을 때 run을 종료한다.

Provider context는 한 lane의 연속 request에서 tail에만 append한다. 중간 삽입은 KV cache를 무효화하기 때문이다. Compaction만 의도적으로 이 규칙을 깨고 context 크기를 줄인다.

## Crash recovery

Session open은 lane을 서로 독립적으로 복구하며 write나 effect를 시작하지 않는다.

1. `findOpenOperations(lane, { limit: 2 })`로 열린 operation을 찾는다. 0개는 idle, 1개는 suspended, 2개는 corruption이다.
2. Idle lane은 마지막 run 뒤의 `nextRun` record만 bounded query로 복원한다.
3. Suspended lane은 열린 operation 이후의 자기 record와 operation anchor부터 자기 leaf까지의 entry만 읽는다.
4. Provisioned ID와 configuration은 point lookup과 bounded branch lookup으로 확인한다.

Reducer는 durable prefix에서 abort 상태, attempt 수, unresolved tool batch, deferred handle, pending queue·write, missing initial message, structural target을 계산한다. Live execution도 같은 state definition을 사용하므로 restored state와 live state가 같은 reduction 결과를 가져야 한다.

`resume()`은 reduction 결과에 따라 다음 순서로 이어간다.

- 누락된 initial message를 먼저 append한다.
- abort marker가 있으면 unresolved tool call을 synthetic result로 닫고 operation을 `aborted`로 종료한다.
- 미완료 tool batch는 call별로 skip, replay, synthetic result를 선택한다.
- deferred handle은 provider에서 redeem한다.
- terminal failure 뒤에 새 queue input이 없으면 `failed`로 닫는다.
- 미완료 step은 durable attempt cap 안에서 같은 step을 retry한다.
- 그 외에는 다음 checkpoint로 간다.

Recovery append는 이미 존재하는 provisioned ID를 건너뛴다. Recovery 도중 다시 crash가 나도 다음 recovery가 더 짧은 나머지 작업만 수행하므로 idempotent하다.

### Tool replay policy

Crash 뒤에 tool effect가 실제로 실행되었지만 result entry가 없을 수 있다. Harness는 persisted `tool_started.replay`와 현재 tool declaration이 모두 `safe`일 때만 다시 실행한다. 하나라도 `never`이면 interrupted synthetic result를 쓴다.

이 규칙은 unknown external side effect를 exactly once로 만들지 않는다. 대신 duplicate execution을 감수할 수 있다고 tool이 명시한 경우에만 replay한다.

## Public API와 UI model

`AgentLane`은 한 lane의 operation surface다. `AgentHarness` 자체는 `main` lane interface를 구현한다. 주요 API는 다음 범주로 나뉜다.

- Operation: `prompt`, `skill`, `promptFromTemplate`, `compact`, `navigateTree`, `resume`, `abort`
- Queue: `steer`, `followUp`, `nextRun`, `cancelQueued`
- Configuration과 tree view: model, thinking, active tool, session query
- Manual drive: `peekAction`, `executeAction`, `runToCompletion`

Method는 remote proxy도 같은 interface를 구현할 수 있도록 대부분 async이며, operation call은 throw 대신 tagged result로 resolve하도록 설계한다. Lane 하나가 busy여도 다른 lane에는 영향을 주지 않는다.

### Snapshot 뒤에 event를 gap 없이 잇는다

UI는 current state를 snapshot으로 받은 뒤 event stream을 이어받는다. `watch()`는 snapshot을 capture하는 순간부터 event를 buffer하고, caller가 snapshot을 client에 보낸 다음 `start(listener)`를 호출하면 buffer를 순서대로 flush한 뒤 live delivery로 전환한다.

```text
watch() → snapshot + buffer 시작
snapshot을 client에 전송
start(listener) → buffered events flush → live events
```

Event는 passive하고 persistence나 replay를 제공하지 않는다. Reconnect는 새 snapshot을 받는 방식이다. Listener failure는 실행을 중단하지 않고 `handler_error`로 보고한다.

## Events와 hooks를 분리한다

- **Event:** 실행 후의 committed fact와 progress를 관찰한다. Handler가 throw해도 run을 바꾸지 않는다.
- **Hook:** awaited interception point다. Context, request option, provider payload, response, tool args·result, compaction·navigation decision을 바꿀 수 있다.

Hook handler는 registration order대로 실행된다. 일반적인 hook failure는 해당 handler를 건너뛰고 남은 handler를 실행한다. 다만 policy bypass를 막기 위해 `before_tool` failure는 tool을 block하는 fail-closed 동작을 한다.

Durable state에 영향을 주는 hook output은 다음 effect 전에 저장한다.

- `before_run` 결과는 `operation_started`에 저장한다.
- `before_tool`이 바꾼 effective args는 `tool_started`에 저장한다.
- `after_tool`의 result patch와 `terminate`는 tool-result entry에 저장한다.

Persisted output은 retry나 resume에서 다시 계산하지 않는다. 반대로 request-level hook은 실제 provider request가 retry되면 다시 실행된다. Hook 자체의 외부 side effect는 harness가 알 수 없으므로 재실행 가능한 handler는 idempotent해야 한다.

## Storage contract

Memory, JSONL, SQLite는 같은 `SessionStorage` semantics를 구현한다.

- 모든 entry, record, fact, lane move는 session 전체의 하나의 monotonic `seq`를 사용한다.
- Storage는 모든 lane의 concurrent write를 linearize하고 atomic commit 안에서 `seq`를 할당한다.
- Write promise가 resolve하면 durable하며 그 뒤 event를 emit한다.
- Durable payload는 JSON-serializable이어야 한다.
- 한 write가 실패하면 harness 전체를 fault 상태로 만들고 storage에는 valid prefix만 남긴다.
- Serving layer는 session당 single writer를 강제하고, SQLite는 writer lease와 fence로 이를 추가 검증한다.

### JSONL

JSONL은 session당 파일 하나를 쓰고 header 뒤에 mutation 하나당 line 하나를 append한다. 마지막 line이 torn 상태면 acknowledged되지 않은 write로 보고 truncate할 수 있지만, 중간 malformed line은 corruption으로 거부한다. Process-crash durability는 제공하지만 `fsync`를 통한 power-loss durability는 약속하지 않는다.

기존 v3 file은 read-only open에서 rewrite하지 않는다. 첫 v4 write 때 temporary file과 rename을 사용해 한 번만 format 4로 변환한다. 이 변환이 설계가 허용한 유일한 migration이다.

### SQLite

SQLite는 entry, record, lane, fact, shared sequence, writer lease를 table로 나눈다. `branch_entries`와 `branch_tips`는 parent chain query를 빠르게 하기 위한 private read cache다. Restore query는 lane과 operation 범위의 index seek와 bounded scan으로 끝나며 다른 lane의 traffic을 읽지 않는다.

## Effects boundary와 lane mutation line

### Effects boundary

Durable write, provider request, tool execution, deferred fetch, hook, timer는 모두 injected `Effects` interface를 통과한다. Procedure는 storage, model, tool, hook runner에 직접 접근하지 않는다.

- `drive: "automatic"`은 effect를 바로 실행한다.
- `drive: "manual"`은 각 effect 전에 멈추고 JSON-safe action description을 노출한다.

Manual mode의 test는 원하는 boundary에서 process를 close하고 같은 backend를 다시 열어 실제 recovery procedure를 검증한다. Production과 test는 같은 procedure를 사용하고 effect gate만 다르다.

### Lane mutation line

Lane마다 process-local FIFO를 두고 state-dependent decision과 최대 하나의 durable write를 한 job 안에서 실행한다.

```text
현재 LaneState 검증 → 최대 한 번 durable write → LaneState 갱신
```

Provider, tool, hook, retry sleep 같은 느린 외부 effect는 FIFO job 안에서 실행하지 않는다. Effect 사이에 state가 바뀔 수 있으므로 commit 시점에 lane state를 다시 검증한다.

이 구조는 `prompt` 대 `prompt`, `steer` 대 finish, abort 대 queue consumption, `nextRun` 대 acceptance, queue cancel 대 consumption 같은 race를 두 개의 완전한 순서 중 하나로 제한한다. Cross-lane write만 storage sequence가 임의의 interleaving으로 linearize한다.

## Deferred provider request

Provider가 background response나 batch API를 지원하면 일반 content 대신 durable `DeferredHandle`을 반환할 수 있다. Harness는 handle이 든 assistant message를 저장하고 lane을 suspended 상태로 둔다.

`resume()`은 새 request를 만들지 않고 provider의 `fetchDeferred`로 handle을 redeem한다.

- 결과가 준비되면 일반 assistant message로 이어간다.
- 아직 pending이면 같은 handle로 다시 suspended 상태가 된다.
- expired·unknown·auth failure 같은 terminal error는 error message를 append하고 run을 실패시킨다.
- Provider가 다른 handle로 바꾸어 반환하면 durable fact를 몰래 교체하는 defect로 처리한다.
- Abort 시 `cancelDeferred`가 있으면 best effort로 호출한다.

Partial stream은 이 mechanism의 대상이 아니다. Deferred request는 provider가 즉시 durable handle을 준다는 점에서 interrupted stream과 다르다.

## Telemetry

Telemetry는 `AsyncLocalStorage` 같은 runtime ambient context에 의존하지 않고 parent context를 명시적으로 전달한다. Core는 exporter를 제공하지 않으며 application이 OpenTelemetry, Sentry, log backend 등의 adapter를 넣는다.

- Pi는 `pi.ai.*`, `pi.harness.*`, `pi.session.*` span과 `pi.*` attribute vocabulary를 소유한다.
- Adapter가 외부 semantic convention으로 변환할 수 있지만 core vocabulary는 고정한다.
- Prompt, message content, tool argument, provider payload 같은 sensitive content는 default telemetry에 넣지 않는다.
- In-memory reference implementation으로 span parentage, status, event, secret absence를 deterministic하게 test한다.

## Test 전략

원문은 서로 다른 correctness claim을 세 tier로 나눈다.

| Tier | 검증 대상 | 방법 |
|---|---|---|
| A — reduction and resume | 주어진 durable prefix에서 recovery가 올바른가 | Session API로 crash state의 record·entry를 미리 채우고 harness를 열어 `resume()` 결과를 검증한다. Memory 기준 suite를 JSONL·SQLite에도 반복한다. |
| B — writer conformance | Live execution이 올바른 durable prefix를 쓰는가 | Instrumented session으로 entry·record·lane move·fact·hook의 정확한 순서와 “intent before effect”를 검증한다. |
| C — deterministic interleavings | 모든 crash boundary와 race order가 안전한가 | Manual effects gate에서 action 하나씩 실행하고 각 prefix를 snapshot·reopen·resume한다. Race catalog의 양쪽 순서를 모두 실행한다. |

Tier C는 action boundary를 기계적으로 순회하므로 새 effect가 trace에 추가되면 새 crash site도 함께 test 대상이 된다. Automatic mode와 manual mode는 같은 scripted provider에서 동일한 durable log와 outcome을 만들어야 한다.

## 확인한 버전의 구현 상태

이 문서는 완성된 reference manual뿐 아니라 dependency와 reservation을 가진 implementation plan이다. 확인한 source의 checkbox 기준으로 다음 package가 완료되어 있다.

- Scaffold: `F0`
- Legacy test inventory·storage/query salvage: `QA1`, `QA2`
- Recovery query·validity·reducer: `R0`, `R1`, `R2`
- JSONL format 4 metadata·storage·repository·crash handling: `J0`–`J3`
- Telemetry contract와 typed schema: `I0`

`R3`, v3 normalization과 conversion인 `J4`–`J6`, hook·event·effects primitive의 나머지, runtime integration `H0`–`H8`, compaction·navigation, observability·final audit는 아직 unchecked다. 일부 package에는 source 문서상 reservation이 있다.

따라서 설계에 적힌 public method와 guarantee 전체가 branch에서 구현 완료되었다고 추정하면 안 된다. 실제 사용 여부는 해당 commit의 code와 test를 함께 확인해야 한다.

## 설계의 핵심 trade-off

이 설계는 distributed transaction이나 event sourcing framework를 도입하지 않는다. 대신 다음 제약을 결합한다.

1. Session당 writer는 하나다.
2. Tree, fact, record는 append-only history로 둔다.
3. Effect 전 intent와 provisioned ID를 durable하게 쓴다.
4. Lane별 decision은 mutation line에서 직렬화한다.
5. External effect의 불확실성은 replay declaration과 synthetic result로 닫는다.
6. 모든 effect를 한 boundary로 통과시켜 production procedure 자체를 crash test한다.

이 선택은 process crash 뒤의 복구 가능성과 deterministic testability를 높인다. 대신 multi-writer·replication·exactly-once external effect를 별도 문제로 남기고, hook과 tool 작성자에게 idempotency·replay safety를 명시할 책임을 준다.
