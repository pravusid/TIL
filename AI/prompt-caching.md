# Prompt Caching

> [!abstract] TL;DR
> - **출처:** 각 섹션의 공식 문서와 하네스 소스 링크
> - **기준일:** 2026-12-25에 확인한 공식 문서와 소스 commit
> - **주제:** provider별 input prompt caching, compaction과 캐시의 관계, 코딩 하네스별 캐싱 정책과 side chat 처리
> - **핵심 결론:** 캐시는 요청 처음부터 정확히 일치하는 prefix만 재사용한다. Compaction **요약 요청**은 기존 prefix를 그대로 보내면 캐시를 재사용할 수 있지만, compaction **다음 요청**은 대화 부분의 캐시를 새로 만든다. 코딩 하네스는 TTL·breakpoint·cache key를 대신 정하므로 같은 모델이라도 API 직접 호출과 정책이 다르다.
> - **적용 조건:** 가격·TTL·지원 모델은 자주 바뀌므로 비용을 계산하기 전에 원문을 확인한다.

## 실전 원칙

1. 모델·도구·fast mode는 세션 초기에 정한다. Effort는 캐시를 유지하는 모델인지 확인하고 바꾼다.
2. `/compact`는 작업 경계에서, 캐시가 유효할 때 실행한다. 오래 비울 예정이고 대화가 길며 버릴 맥락이 많으면 떠나기 전에 실행한다. 요약 출력과 캐시 재작성에도 비용이 들므로 짧은 대화나 원문이 중요한 작업은 그대로 둔다. Codex 로그인 환경은 [[#유휴 시간별 기준]]을 따른다. Pi처럼 요약 요청이 기존 캐시를 읽지 않는 하네스에서는 서두를 필요가 없다.
3. 이전 맥락이 필요 없으면 `/compact` 대신 새 세션을 시작한다. Claude Code·Codex·Antigravity CLI는 `/clear`, Pi는 `/new`다.
4. 잘못된 방향으로 진행했다면 Claude Code에서는 `/rewind`로 이미 캐시된 prefix로 돌아간다.
5. 긴 대화에서 Codex 저장형 side chat은 이미 연 것을 이어 쓰고, Antigravity CLI `/btw`는 질문을 모아서 한다. 새로 열 때마다 전체 이력을 비캐시로 처리할 수 있다. ([[#Side chat과 캐싱]])
6. 부모 이력이 필요한 subagent는 부모와 같은 모델·지침으로 띄운다. 다른 모델을 쓸 때는 전체 이력 대신 필요한 내용만 넘긴다.
7. 직접 에이전트를 만든다면 요약 요청에도 API가 허용하는 범위에서 원래 시스템 프롬프트·도구·대화를 유지한다.
   - Claude: 시스템 프롬프트 끝에 별도 breakpoint를 둔다. On-demand compaction은 결과가 없는 도구 호출로 끝나거나 `running` 상태의 도구 결과가 있는 이력을 거부한다.
   - OpenAI: 재사용할 지침을 `input` 맨 앞 `developer` 메시지에 둔다. Standalone compaction은 `configuration_update`가 든 이력을 거부하므로 빼고 호출한 뒤 최신 설정을 다시 추가한다.
   - Gemini 4: breakpoint를 지정할 수 없으므로 고정 내용을 앞에 둔다.

## 문서 목록

공통

- [[AI/agentic-coding/prompt-caching-in-agents|에이전트에서 프롬프트 캐싱이 작동하는 방식]] — KV cache, 라우팅, 도구 변경, pruning 손익
- [Claude Code 구축에서 얻은 교훈: 프롬프트 캐싱이 전부임 (x.com/trq212)](https://news.hada.io/topic?id=26835)
  - 원문: [Lessons from building Claude Code: Prompt caching is everything](https://claude.com/blog/lessons-from-building-claude-code-prompt-caching-is-everything)

Claude

- [[AI/agentic-coding/claude-api-prompt-caching|Claude API 프롬프트 캐싱]]
- [[AI/agentic-coding/claude-code-prompt-caching|Claude Code 프롬프트 캐싱]]
- [[AI/agentic-coding/claude-change-effort-mid-conversation|Claude 대화 중 Effort 변경과 프롬프트 캐싱]]

OpenAI

- [[AI/agentic-coding/openai-api-prompt-caching|OpenAI API 프롬프트 캐싱]]
- [[AI/agentic-coding/openai-change-reasoning-mid-conversation|OpenAI 대화 중 Reasoning Effort 변경과 프롬프트 캐싱]]

Compaction

- [[AI/agentic-coding/how-compaction-works-in-pi|Pi의 Compaction 작동 방식]]

## Provider별 API 비교

Breakpoint는 캐시할 prefix의 끝 지점이다. 자동으로 정하면 implicit, 직접 지정하면 explicit이라고 한다.

| Provider | 적용 방식 | TTL | 쓰기 비용 | 읽기 비용 | 최소 토큰 |
| --- | --- | --- | --- | --- | --- |
| Claude API | `cache_control`로 opt-in. 자동 또는 명시적 breakpoint | 5분(기본), 1시간 | 1.25배(5분), 2배(1시간) | 기본 0.1배. Opus·Sonnet 5.5 이상 0.05배, Fable·Mythos 5.1 이상 0.025배 | 모델별 512~4,096 |
| OpenAI API (GPT-5.6 이상) | 기본 적용. implicit 또는 explicit breakpoint | 최소 30분(기본), 최소 12시간(Responses API) | 1.25배(30분), 2.5배(12시간) | 0.1배. GPT-6.1 Sol·Terra, GPT-6.2 Astra·Sol, GPT-6.3 Astra는 0.05배 | 1,024 |
| Gemini API (Gemini 4) | implicit만 지원 | 보장 없음(최대 24시간 best-effort) | 현재 추가 요금 없음 | 0.05배 | 4,096 |

- 배수의 기준은 캐시되지 않은 입력 단가다.
- **프롬프트가 길면 기준 단가 자체가 오른다.** 캐시된 토큰도 길이에 포함된다.
  - Haiku 5.5: 100K 토큰을 넘으면 입력·캐시·출력 단가가 모두 5배다.
  - OpenAI의 Long 단가가 있는 모델: 272K 토큰을 넘으면 요청 전체의 입력·출력에 Long 단가(입력·캐시는 2배)를 적용한다.
- Gemini 4는 **2027-01-12부터** 캐시 쓰기에 1.25배를 부과하고, 기본 최소 TTL 5분을 적용한다. Batch API는 이번 변경에서 제외된다. 요청별로 새 캐시 쓰기를 끌 수 있다.
- Gemini 4는 후속 turn에서 추가된 토큰이 2,050개보다 적으면 이전 요청의 마지막 2,050토큰을 일반 단가로 다시 처리한다. 추가된 토큰에는 모델 출력·thinking·도구 호출과 결과·새 메시지가 모두 포함된다.
- DeepSeek API는 별도 설정 없이 disk cache를 적용한다. 적중량은 `prompt_cache_hit_tokens`로 확인한다.

출처: [Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching), [Gemini](https://ai.google.dev/gemini-api/docs/caching), [DeepSeek](https://api-docs.deepseek.com/guides/kv_cache)

## Compaction과 캐싱

Compaction은 캐시 동작이 서로 다른 두 단계로 나뉜다. 아래는 두 단계를 별도 요청으로 보내는 Claude Code의 예다. 서버 측 자동 compaction에서는 두 단계가 한 API 요청 안에서 이어질 수 있다.

```text
평소 요청       [tools][system][기존 대화]
1. 요약 요청    [tools][system][기존 대화][요약 지시]   ← 앞부분이 같으면 캐시 읽기
2. 다음 요청    [tools][system][요약][새 메시지]        ← 요약부터 새로 캐시
```

### 1. 요약 요청: prefix를 유지하면 캐시를 재사용할 수 있다

- 요약 요청은 요약할 긴 대화를 다시 보낸다. 대화보다 앞에 있는 시스템 프롬프트나 도구를 바꾸면 prefix가 그 지점부터 달라져 대화를 캐시 없이 다시 처리한다. GPT-6.2 이상의 top-level `instructions`는 `input` 뒤에 붙으므로 예외다.
- Claude Code는 원래 대화와 같은 시스템 프롬프트·도구·대화를 보내고 마지막에 요약 지시만 추가한다.
- 캐시가 만료된 뒤 요약하면 prefix가 같아도 대화 전체를 다시 처리한다. 오래 멈춘 세션을 재개한 직후의 `/compact`가 비싼 이유다.
- 예: Opus 5.6에서 200K 토큰을 요약하면 입력 비용은 전체를 캐시에서 읽으면 $0.04, 일반 입력으로 처리하면 $0.80이다. 전체를 새로 캐시에 쓰면 5분 TTL은 $1.00, 1시간 TTL은 $1.60이다. 요약 출력 비용은 별도다.

### 2. 다음 요청: 대화 캐시를 새로 만든다

- 요약이 기존 대화를 대체하므로 요약 지점부터 prefix가 달라진다. 최근 대화를 원문 그대로 남겨도 그 앞이 바뀌었으므로 기존 캐시를 쓰지 못한다.
- 시스템 프롬프트와 도구는 그대로이고 그 끝에 유효한 캐시 경계가 있으며 최소 토큰을 채우면 계속 재사용된다.
- 새 대화는 짧으므로 다시 캐시하는 비용도 작다. 적중률이 떨어져도 총 입력 비용은 줄 수 있어, 적중률이 아니라 총비용으로 비교한다.

### 하네스별 실제 적용 여부

| 하네스 | 요약 요청 | 다음 요청 | 근거 |
| --- | --- | --- | --- |
| Claude Code | 적용. 캐시가 유효할 때 99%(2건), 로컬 시각으로 만료 판정되면 5~8%(8건). v2.1.310, 사용자 1명 | 시스템 프롬프트·도구만 적용. v2.1.334~2.1.345의 macOS Desktop 앱에서 0이 된 사례 있음 | 공식 문서, 사용자 측정 [#105017](https://github.com/anthropics/claude-code/issues/105017)·[#113724](https://github.com/anthropics/claude-code/issues/113724) |
| Codex (원격 방식) | 적용. 90% 이상(프록시 경유 GPT-5.6 Sol, 사용자 1명) | 공통 prefix만 적용 가능 | 소스, 사용자 측정 [oh-my-pi #10786](https://github.com/can1357/oh-my-pi/issues/10786) |
| Codex (로컬 방식) | top-level 도구를 쓴 대화는 적중하기 어려움 (추론) | 공통 prefix만 적용 가능 (추론) | 소스 |
| Antigravity CLI | 대체로 적용. 약 740K 토큰 이하 61건 중 60건이 94~99.7%, 약 774K 이상 10건은 모두 0%. v1.5.26·Desktop, Gemini 4 Neon | 캐시를 처음부터 다시 만든다는 보고(v1.4.2) | CHANGELOG v1.4.4(요약 요청에 도구 정의 유지), 사용자 측정 [#2565](https://github.com/google-antigravity/antigravity-cli/issues/2565)·[#1291](https://github.com/google-antigravity/antigravity-cli/issues/1291) |
| Pi | 기존 대화 캐시는 적용 안 됨 | 공통 prefix만 적용 가능 | 소스 |

사용자 측정은 특정 버전과 환경의 결과이며 공식 수치가 아니다.

적중이 깨지는 원인은 다음과 같다.

- **캐시 만료 판정:** v2.1.310에서 플러그인 fork로 서버 캐시를 유지한 사용자 1명은 요약 요청 10건 중 8건이 5~8%만 적중했다고 보고했다. 이 사용자는 번들 분석을 근거로, Claude Code가 로컬 시각으로 만료를 판정하고 대화의 캐시 marker를 생략한 것으로 추정했다. (#105017, 실제 요청은 캡처하지 않음)
- **요청 형태 차이:** Cache key만 맞춰서는 부족하고 도구·instructions·이력의 직렬화까지 같아야 한다. oh-my-pi는 같은 `prompt_cache_key`를 썼는데도 시스템 프롬프트의 직렬화 차이로 요약 요청의 적중률이 0%였다. ([#10789](https://github.com/can1357/oh-my-pi/pull/10789)에서 수정)
- **요약 전 이력 자르기:** 앞부분을 잘라내면 prefix 전체가 달라진다. Antigravity CLI에서는 약 786K 토큰을 넘기면 이력 앞부분이 잘려 캐시 재사용이 깨진다는 보고가 있다. ([#2028](https://github.com/google-antigravity/antigravity-cli/issues/2028)) 한도에 닿기 전에 compaction한다.

직접 확인할 때는 요약 요청의 **캐시 읽기 토큰 ÷ 전체 입력 토큰**을 계산한다.

- Claude의 전체 입력은 `input_tokens + cache_creation_input_tokens + cache_read_input_tokens`다. OpenAI의 `input_tokens`에는 캐시 읽기가 이미 포함되어 있다.
- 다음 요청의 적중률 하락은 정상이므로 요약 요청과 따로 본다.
- 요약 요청이 0%라면 만료, prefix 불일치, breakpoint(marker) 누락, 최소 길이 미달을 확인한다. 서버 라우팅이나 캐시 축출 때문일 수도 있다.

### Provider별 compaction API

| 방식 | 캐시 관련 동작 |
| --- | --- |
| Claude [on-demand](https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand) (beta) | 요청의 모델·시스템 프롬프트·도구·thinking 설정으로 요약한다. 나머지 대화와 같은 시스템 프롬프트·도구를 보내야 한다. 반환된 `compaction` block에 `cache_control`을 두면 요약까지 캐시한다 |
| Claude [token threshold](https://platform.claude.com/docs/en/build-with-claude/compaction-threshold) (beta) | 시스템 프롬프트 끝에 별도 breakpoint를 둬야 compaction 뒤에도 시스템 캐시를 읽는다. 없으면 시스템 프롬프트까지 요약과 함께 다시 쓴다 |
| Claude [context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) (beta) | 요약이 아니라 오래된 도구 결과·thinking을 지운다. 지운 지점부터 캐시가 깨진다. 도구 결과는 `clear_at_least`로 최소 삭제량을, thinking은 `keep`으로 보존 범위를 정한다 |
| OpenAI [server-side·standalone](https://developers.openai.com/api/docs/guides/compaction) | compaction 후 첫 요청의 캐시 재사용이 줄 수 있다 |

- Claude compaction 비용은 최상위 `usage`가 아니라 `usage.iterations`를 합산해 계산한다.
- Claude 문서는 on-demand 요약 호출의 캐시 적중을 명시적으로 보장하지 않는다. 같은 시스템 프롬프트·도구를 보낸 뒤 `usage.iterations`로 확인한다.
- 대화 중간에 바꾼 effort는 방식에 따라 compaction 뒤에 이어지지 않으므로 다시 지정한다. ([[AI/agentic-coding/claude-change-effort-mid-conversation|Claude]], [[AI/agentic-coding/openai-change-reasoning-mid-conversation|OpenAI]])

## 코딩 하네스의 캐싱 정책

코딩 하네스에서는 하네스가 요청을 조립하므로 사용자가 바꿀 수 있는 범위가 제한된다. 요약 요청의 캐시는 [[#하네스별 실제 적용 여부]]를 참고한다.

| 하네스 | 캐시 적용 | TTL | 사용자 설정 |
| --- | --- | --- | --- |
| Claude Code | 자동 | 구독 한도 내 메인 대화 1시간, 그 외 기본 5분 | `promptCacheTtl`, `subagentPromptCacheTtl` |
| Codex | 자동. 기본 `prompt_cache_key`는 세션 ID | ChatGPT 로그인: 만료 없다고 발표됐으나 다른 사용자 측정은 2시간 이상 유휴 후 대부분 미스. 보수적 운영 기준 30분([[#유휴 시간별 기준]]). API key: 모델 기본값, GPT-5.6 이상 최소 30분 | 설정 문서에 TTL 항목 없음 |
| Antigravity CLI | 자동 | 공식 문서에 명시 없음 | TTL 설정 없음. compaction 시점은 `AGY_CLI_AUTO_COMPACT_OVERRIDE` |
| Pi | provider별 힌트 전송 | 기본 `short`(provider 기본값, Anthropic은 5분) | `PI_CACHE_RETENTION`, `cacheWarming` |

### Claude Code

- **TTL이 로그인 방식과 요청 종류에 따라 다르다.** API 기본값은 5분이지만, 구독 한도 안의 메인 대화에는 1시간을 요청한다. 한도를 넘어 usage credits를 쓰거나 API key·cloud provider를 쓰면 5분이다.
- **Subagent·compaction·fork는 별도 버킷이다.** 구독에서도 기본 5분이다. `subagentPromptCacheTtl`로 바꾼다.
- **Idle compaction이 있다.** 1시간 TTL을 쓰는 대화가 기본 200,000토큰 이상이고 약 1시간 유휴 상태면, 캐시가 만료되기 전에 자동으로 요약한다. 대화형 터미널, VS Code 채팅 패널, Desktop 앱 Code 탭의 로컬·SSH 세션에서만 실행된다. 자동 compaction이 켜져 있고 컴퓨터가 깨어 있어야 하며, VS Code와 Desktop에서는 `precomputeCompactionEnabled`도 `false`가 아니어야 한다. `idleCompaction: false`로 끈다.
- **확인:** `/usage`의 `Prompt cache (main)`에서 적중률, 마지막 미스의 추정 원인, 캐시 유효 여부를 본다.

상세와 설정별 최소 버전: [[AI/agentic-coding/claude-code-prompt-caching|Claude Code 프롬프트 캐싱]]

출처: [Prompt caching](https://code.claude.com/docs/en/prompt-caching), [Settings reference](https://code.claude.com/docs/en/settings-reference)

### Codex

- **과금이 로그인 방식에 따라 다르다.** Codex credit에는 별도 캐시 쓰기 요금이 없다. API key로 쓰면 API 가격을 따르므로 GPT-5.6 이상은 캐시 쓰기 요금을 낸다.
- **캐시 읽기도 credit을 쓴다.** 예를 들어 Standard 속도에서 GPT-6.2 Sol은 1M 토큰당 입력 50, 캐시 입력 2.5 credits다.
- **유효시간도 로그인 방식에 따라 다르다.** 상세는 [[#Codex 로그인 사용자의 캐시 무기한 유지]]를 참고한다.
  - ChatGPT 로그인: 캐시를 만료 없이 유지한다고 발표됐다. 다만 자체 측정에서는 4시간 이상, 다른 사용자 측정에서는 2시간 이상 쉬었다 재개하면 대부분 캐시를 읽지 못했다.
  - API key: OpenAI API의 모델 기본값을 따른다. GPT-5.6 이상은 최소 30분이며 더 오래 남을 수 있다. GPT-5.5는 보통 약 30분, 최대 24시간이다. (Codex가 기본으로 TTL을 지정하지 않는다는 소스에 근거한 추론)
- **Effort 변경:** 이 기능이 켜진 모델에서는 요청의 effort를 첫 값으로 고정하고 `configuration_update`를 추가해 기존 prefix를 유지한다.
- **Compaction:**
  - 원격 방식(OpenAI·Azure·Bedrock 등)은 일반 요청의 도구·instructions·effort·출력 형식을 최대한 유지해 기존 prefix를 보존하려 한다. 일부 구형 모델은 출력 형식을 보내지 않으며, 컨텍스트 한도를 넘으면 도구 출력을 줄여 prefix가 달라질 수 있다.
  - 로컬 방식은 요약 요청에 top-level 도구 정의를 채우지 않는다. 일반 요청에서 top-level 도구를 썼다면 prefix가 달라져 캐시 적중이 어렵다. 이력 안에 기록된 도구 선언(`AdditionalTools`)은 남을 수 있다. 요약 후에는 이력을 최근 user 메시지(기본 최대 20,000토큰)와 요약 중심으로 교체하므로, 다음 요청은 변경 지점 앞의 공통 prefix만 재사용할 수 있다. (캐시 적중 여부는 소스에서 추론)

위 effort·compaction 동작은 공식 문서가 아니라 소스에서 확인한 내부 구현이므로 버전에 따라 바뀔 수 있다.

출처: [Codex pricing](https://learn.chatgpt.com/docs/pricing), [Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference), openai/codex `f8cc658`의 [client.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/client.rs), [compact.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/compact.rs), [compact_remote_v2_attempt.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/compact_remote_v2_attempt.rs), [reasoning_effort.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/session/reasoning_effort.rs)

#### Codex 로그인 사용자의 캐시 무기한 유지

**발표는 사실이지만 "항상 적중"으로 믿고 쓰기는 어렵다.** 2026-12-25 기준으로 수정됐다는 근거는 없고, 최신 측정에서도 미스가 재현된다.

- **발표 내용:** Codex를 이끄는 Tibo Sottiaux가 2026-10-21(UTC) X에 로그인한 Codex·Work 사용자의 캐시를 "forever" 유지하며, 오래된 대화를 재개해도 적중이 보장된다고 썼다. 대상 모델은 언급하지 않았고, API에는 12시간 옵션만 추가됐다.
- **근거와 수정 여부:** 공식 문서에서는 이 정책이 확인되지 않는다. Codex 소스의 TTL 값은 `30m`과 `12h`뿐이므로 무기한 유지는 서버 정책으로 추정된다. 관련 이슈, CLI 0.180.0(12-23) 릴리스 노트, [Codex changelog](https://learn.chatgpt.com/docs/changelog)에도 원인 설명이나 수정 공지는 없다.

ChatGPT 로그인 환경에서 자체 측정한 결과다. 대부분 GPT-6.3 Astra를 사용했다. 재사용할 수 있던 토큰의 50% 미만만 캐시에서 읽었으면 미스로 셌고, thread 첫 요청·compaction 다음 요청·자동 리뷰 모델은 뺐다.

| 유휴 시간 | 요청 수 | 미스 |
| --- | --- | --- |
| 5분 미만 | 2만 건 이상 | 0.1% 미만 |
| 5~30분 | 186 | 0 (0%) |
| 30분~2시간 | 41 | 4 (약 10%) |
| 2~4시간 | 11 | 2 (약 18%) |
| 4시간 이상 | 41 | 39 (95%) |

- 4시간 이상 지나도 적중한 사례가 있다. 4시간은 이 표본에서 보이는 경계이며 확인된 TTL이 아니다.
- 미스 뒤 다음 요청은 대부분 90% 이상 적중으로 회복된다. 재개할 때 이력의 대부분을 한 번 비캐시로 처리하는 형태다.
- 원인은 확인되지 않았다. 캐시 만료·축출, 라우팅, prefix 변경, 집계 오류가 모두 가능하며, 사용 한도에서 어떻게 차감되는지도 공개되지 않았다.

다른 사용자 측정도 긴 유휴에서는 같은 방향이다. 4시간 미만은 환경마다 차이가 크다. 미스의 정의가 측정마다 다르므로 비율을 직접 비교하지 않는다.

| 측정 | 기간 | 결과 |
| --- | --- | --- |
| [#70463 댓글](https://github.com/openai/codex/issues/70463) (macOS, GPT-6.2 Sol) | 12-15~22 | 2시간 이상 17건 중 16건이 캐시 읽기 0 |
| [#68640 댓글](https://github.com/openai/codex/issues/68640) (Linux, GPT-6.2 Sol) | 12-21 | 약 3~19시간 뒤 재개한 6건 모두 약 3~11%만 적중 |
| [OpenAI 포럼](https://community.openai.com/t/codex-persistent-caching-appears-to-be-broken-repeated-loss-of-5-10-of-the-5-hour-limit-when-resuming-the-same-conversation/1447060) (Windows, GPT-6.3 Astra) | 12-22~24 | 약 5~19시간 뒤 재개한 5건 모두 5~9%만 적중 |
| [#70700](https://github.com/openai/codex/issues/70700) (macOS, CLI 0.180.0-alpha.5.1 포함) | 11-25~12-25 | 전체 입력의 50% 미만만 적중한 비율: 6시간 이상 21건 중 21건, 2~6시간 8건 중 7건 |
| [#68640 댓글](https://github.com/openai/codex/issues/68640)의 시간 통제 테스트 (Windows, GPT-6.2 Sol, 한 thread) | 12-20~21 | 약 38분 33초까지 7건 모두 적중, 약 39분 전후 4건 중 2건 0, 약 39분 31초~60분 9건 모두 0 |

##### 유휴 시간별 기준

30분을 보수적인 운영 기준으로 잡는다. 2시간은 안전 한도가 아니다. 30분~2시간의 미스율은 자체 측정에서 약 10%였지만, 다른 사용자 측정은 50% 미만 적중 기준 14%(#70700), 캐시 읽기 0 기준 27~50%(#70463과 댓글)였다.

| 비우는 시간 | 권장 행동 |
| --- | --- |
| 30분 이내 | 그대로 이어서 쓴다 |
| 30분~2시간 | 기본은 그대로 둔다. 약 10만 토큰을 넘고 버릴 맥락이 많으면 떠나기 전에 `/compact`를 실행한다. 직접 확인한 이 구간의 적중률이 높으면 그대로 둬도 된다 |
| 2시간 이상 또는 복귀 시점을 모를 때 | 약 5만 토큰 이상이고 버릴 맥락이 많으면 떠나기 전에 `/compact`를 실행한다. 짧거나 원문이 중요한 대화는 그대로 두고, 맥락이 필요 없으면 새 대화로 시작한다 |

- 토큰 기준은 추산한 대략값이다. GPT-6.2 Sol 단가에서 요약을 4~8K 토큰으로 잡고, 미스로 늘어나는 입력 비용과 `/compact`의 요약 입력·출력·캐시 재작성 비용을 비교했다. 손익분기는 미스율 95%에서 약 3만~6만, 30%에서 약 10만~20만, 10%에서 50만 토큰 이상이다. 복귀 후 이력이 짧아져 줄어드는 비용과 맥락 손실은 넣지 않았다.
- 30분은 측정에 근거한 실무 기준이다. OpenAI API의 GPT-5.6 이상 최소 유지 시간과 같지만, ChatGPT 로그인에 적용된다는 공식 설명은 없다. 30분 안에서도 드물게 미스가 난다.
- `/compact`는 떠나기 전에 실행해야 효과가 있다. 유휴 30분 미만에 실행한 요약 요청 111건의 적중률은 99.7%였다. 오래 비운 뒤 실행하면 요약 요청 자체가 미스일 가능성이 크다.
- 적중 여부는 재개 후 첫 요청의 `cached_input_tokens`로 확인한다.

출처: [Tibo Sottiaux의 발표](https://x.com/thsottiaux/status/2112712984644784534), [OpenAI API changelog](https://developers.openai.com/api/docs/changelog) (12시간 캐싱, 2026-10-20), openai/codex `f8cc658`의 [turn_input.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/protocol/src/turn_input.rs), [turn_processor.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/app-server/src/request_processors/turn_processor.rs), [CLI 0.180.0 릴리스 노트](https://github.com/openai/codex/releases/tag/rust-v0.180.0)

#### Codex fork·subagent의 첫 요청

부모 이력을 물려받은 fork도 첫 요청에서 캐시를 놓칠 수 있다. 자체 측정에서 fork 66건 중 58건이 미스였다.

| 부모와의 차이 | 첫 요청 미스 |
| --- | --- |
| 다른 모델을 쓴 subagent | 31건 중 31건 |
| 같은 모델, developer 지침 변경 | 27건 중 27건 |
| 같은 모델의 subagent | 8건 중 0건 (적중률 98.1%) |

- 모델과 지침 차이가 미스의 원인이라는 점은 추론이다. 지침이 바뀐 fork에는 cache key 차이도 함께 작용했을 수 있다.
- Side chat도 fork의 한 종류다. ([[#Codex의 side chat]])

### Antigravity CLI

- **구독 한도에서 캐시 읽기의 비중이 작다.** 캐시된 입력(`cache_read_tokens`)은 비캐시 입력(`input_tokens`)보다 한도를 훨씬 적게 쓴다. 정확한 비율은 공개되지 않았다.
- **`agy -p`를 매번 새로 실행하면 불리하다.** 새 대화는 첫 turn에 시스템 프롬프트·도구·workspace를 캐시 없이 처리한다.
  - 여러 turn을 자동화할 때는 `agy --input-format stream-json --output-format stream-json`으로 한 프로세스를 유지한다.
- **TTL은 공식 문서에서 찾지 못했다.** 사용자들은 약 5분으로 보고하지만 확정된 값이 아니다.
- **Compaction:**
  - `/compact`로 직접 실행하거나 자동 임계값에서 실행된다. `AGY_CLI_AUTO_COMPACT_OVERRIDE`에 토큰 수(`600K`)나 비율(`60%`)을 지정해 임계값을 바꾼다. 기본 임계값은 약 512K로 보고된다.
  - 요약 요청은 대체로 캐시를 읽는다. 다만 1M 모델에서 약 786K 한도 근처까지 가면 적중률이 0%라는 보고가 여러 건 있으므로 임계값을 그보다 충분히 낮게 둔다. ([[#하네스별 실제 적용 여부]])
  - Claude Code 같은 idle compaction은 기능 요청 단계다. 자리를 비우기 전에 `/compact`를 직접 실행한다.
- **확인:** `json` 출력의 `usage`, `stream-json` 출력의 `step_update.usage`에서 `cache_read_tokens`를 본다.

출처: [Headless mode](https://antigravity.google/docs/cli/headless/), [CHANGELOG](https://github.com/google-antigravity/antigravity-cli/blob/main/CHANGELOG.md) (v1.6.4까지 확인), [한도와 캐시에 대한 저장소 collaborator 답변](https://github.com/google-antigravity/antigravity-cli/issues/1411#issuecomment-6681347816), 사용자 보고 [#1694](https://github.com/google-antigravity/antigravity-cli/issues/1694)·[#2028](https://github.com/google-antigravity/antigravity-cli/issues/2028)

### Pi

- `PI_CACHE_RETENTION=long`은 지원되는 Anthropic 모델에 1시간 TTL을 요청한다. OpenAI API key로 쓰면 구형 모델에 `24h`를 요청하고, GPT-5.6 이상에서는 기본값과 같은 `30m`이라 효과가 없다. ChatGPT 로그인에서는 TTL 필드를 보내지 않는다.
- `cacheWarming`(기본 `"idle"`)은 실행 중과 실행 사이 최대 30분 동안 캐시 갱신 요청을 자동으로 보낸다. 지원 모델에서 예상 절감액이 $0.05 이상일 때만 보내며, 갱신 비용도 사용량에 포함된다. 전역 설정만 적용되므로 Pi `settings.json`에서 `"off"`로 끈다.
- Compaction은 대화를 텍스트로 직렬화해 전용 시스템 프롬프트로 요약하므로 기존 대화 캐시를 읽지 못한다. 일회성 요청이므로 캐시 쓰기를 피하도록 `cacheRetention: "none"`을 전달하지만, 실제 효과는 provider와 adapter에 따라 다르다.
- 대신 요약에 다른 모델을 써도 기존 대화의 캐시를 잃는 추가 손해가 없다.

출처: earendil-works/pi `b0f6168`의 [settings.md](https://github.com/earendil-works/pi/blob/b0f6168147972926192fbf500d320666c042328c/packages/coding-agent/docs/settings.md), [compaction.md](https://github.com/earendil-works/pi/blob/b0f6168147972926192fbf500d320666c042328c/packages/coding-agent/docs/compaction.md), [compaction.ts](https://github.com/earendil-works/pi/blob/b0f6168147972926192fbf500d320666c042328c/packages/coding-agent/src/core/compaction/compaction.ts), [anthropic-messages.ts](https://github.com/earendil-works/pi/blob/b0f6168147972926192fbf500d320666c042328c/packages/ai/src/api/anthropic-messages.ts), [openai-responses.ts](https://github.com/earendil-works/pi/blob/b0f6168147972926192fbf500d320666c042328c/packages/ai/src/api/openai-responses.ts)

## Side chat과 캐싱

Side chat(`/btw`, `/side`)은 현재 대화를 읽되 본 대화 이력에는 남기지 않는 곁가지 질문이다. 질문은 짧아도 기본적으로 요청에 부모 이력 전체가 들어가므로, 부모 캐시를 재사용하는지가 비용을 좌우한다. 전달하는 이력과 쓸 수 있는 도구는 하네스와 모드에 따라 다르다.

| 하네스 | 부모 캐시 재사용 (첫 요청) | 근거 |
| --- | --- | --- |
| Claude Code `/btw` | 적용. 본 대화의 캐시가 유효할 때 약 99%(자체 측정 3건, 역산) | 공식 문서, 자체 측정 |
| Codex `/side`·`/btw` (임시형) | 적용. 97~98%(프록시 경유 합성 테스트 2회) | 소스, 사용자 측정 [t3code #54349](https://github.com/pingdotgg/t3code/issues/54349) |
| Codex `/side`·`/btw` (저장형) | 거의 적용 안 된다는 측정. 자체 측정 4건 모두 0% | 소스, 자체 측정, 사용자 측정 [#64145](https://github.com/openai/codex/issues/64145) |
| Antigravity CLI `/btw` | 적용 안 된다는 보고. 캐시 읽기 0 | 사용자 측정 ([포럼](https://discuss.ai.google.dev/t/please-cache-btw/208584), [블로그](https://asubedi.com.np/blog/why-antigravity-eats-weekly-quota-fast/)) |
| Pi (`pi-btw` 확장) | 대화 이력은 적용되기 어려움 (추론) | 확장 소스 |

Side chat의 문답은 기본적으로 본 대화 이력에 추가되지 않으므로, 본 대화의 기존 prefix를 바꾸지 않는다. 문답을 본 대화로 옮기는 명령(`pi-btw`의 `/btw:inject` 등)은 예외다.

### Claude Code의 `/btw`

- 공식 문서는 본 대화의 캐시가 유효하면 답변 외의 비용이 거의 들지 않는다고 설명한다. 도구 없이 현재 컨텍스트로만 한 번 답한다.
- 본 대화 캐시가 만료된 뒤 물으면 전체 이력을 다시 처리한다. v2.1.339부터 `/btw`는 `subagentPromptCacheTtl`이 아니라 `promptCacheTtl`을 따른다.
- 답변에서 `f`를 눌러 만든 fork는 시스템 프롬프트·도구·이력을 그대로 물려받으므로 첫 요청이 부모 캐시를 읽는다. 일반 subagent는 별도 캐시로 시작한다.
- **부모 캐시를 그대로 읽었다.** 자체 측정에서 부모 요청 직후 실행한 `/btw` 3건은 부모가 캐시한 양을 그대로 읽었고, 적중률은 약 99%였다. 모두 v2.1.339의 TTL 정책 변경 전 사례다. 요청별 usage가 없어, 다른 미기록 요청이 섞이지 않은 사례의 누적 사용량에서 역산했다.
- **본 대화의 캐시도 유지됐다.** 자체 측정에서 `/btw` 뒤 1시간 안에 이어진 본 대화 요청 40건 중 39건이 직전 prefix의 90% 이상을 다시 읽었고, 나머지 1건도 90%에 근접했다.
- **오래 쉰 뒤의 효과는 확인하지 못했다.** v2.1.339 CHANGELOG는 쉰 뒤 `/btw`를 쓰면 다음 메시지가 전체 대화를 다시 과금하던 문제를 고쳤다고 한다. 다만 수정 이후 버전에서 1시간 넘게 쉰 뒤 `/btw`를 쓴 자체 측정 1건은 이어진 본 대화에서 이력 대부분을 다시 캐시에 썼다. `/btw`의 정상 완료 여부를 알 수 없어 수정이 듣지 않은 사례인지는 불명이다.
- **자체 측정에서 fork의 첫 요청 29건은 적중률 중앙값이 97.9%였다.** 0%였던 4건은 모두 부모와 모델이 달랐다.

출처: [Side questions with /btw](https://code.claude.com/docs/en/interactive-mode#side-questions-with-%2Fbtw), [Prompt caching](https://code.claude.com/docs/en/prompt-caching#subagents-and-the-cache), [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) v2.1.339

### Codex의 side chat

`/side`와 `/btw`는 같은 기능이다. 부모 이력을 fork하고 그 **뒤에** side chat용 지침을 붙이므로 이력 prefix는 유지된다. 임시형인지 저장형인지는 명령이 아니라 실행 환경에 따라 정해지며, cache key가 서로 다르다.

| 구분 | 임시형 (temporary) | 저장형 (attached) |
| --- | --- | --- |
| 기록 | 저장하지 않음 | 부모에 딸린 별도 대화로 저장 |
| 다시 열기 | 닫으면 불가 | Codex를 재시작해도 사이드바에서 가능 |
| Cache key | 부모의 session ID | 자기 session ID |
| 첫 요청 | 부모 캐시 재사용 가능 | 부모 캐시를 거의 읽지 못함 |
| 유리한 경우 | 긴 대화에서 한 번만 물을 때 | 여러 번 이어 묻거나 나중에 다시 볼 때 |

- 저장형 미스의 원인 후보는 cache key 차이다. [OpenAI API 문서](https://developers.openai.com/api/docs/guides/prompt-caching)는 key가 캐시 재사용을 그룹별로 나눈다고 설명하지만, side chat 미스의 원인을 직접 밝힌 자료는 찾지 못했다. 같은 부모에서 일반 Fork의 첫 요청은 90%(#64145)와 대부분 미스(t3code #54349)로 측정이 엇갈린다.
- **CLI에서는 `features.tui_workspace`(기본 켜짐)가 켜져 있으면 전체 화면과 scrollback 모드 모두 저장형을 우선한다.** 로컬 이력을 저장할 수 없으면 임시형을 쓴다. (근거: 소스, [PR #64207](https://github.com/openai/codex/pull/64207). `/side` 문서는 전체 화면만 언급) Desktop 앱에서도 저장형의 미스가 보고됐다. (#64145)
- **긴 유휴 없이도 미스가 난다.** 자체 측정에서 부모 요청 후 10분 이내에 연 저장형 4건(CLI, GPT-6.3 Astra)은 첫 요청의 캐시 읽기가 모두 0이었다. 후속 요청이 있는 3건은 두 번째 요청부터 자체 캐시로 회복됐다.
- 긴 대화에서는 인자 없는 `/side`로 기존 side chat을 다시 열어 이어 묻는다. 저장형에서 `/side <질문>`은 매번 새 side chat을 만든다. 본 대화가 쉬고 있으면 본 대화에서 묻고, 그 질문을 다음 지시로 수정해 문답을 이력에서 빼는 방법도 있다. (#64145의 우회책. 수정 후 첫 요청 적중률 98.4~99.9%, 사용자 1명의 5회)

출처: [`/side` 문서](https://learn.chatgpt.com/docs/developer-commands), openai/codex `f8cc658`의 [session.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/session/session.rs), [client.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/client.rs), [side.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/tui/src/app/side.rs), [side_conversation.rs](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/context-fragments/src/side_conversation.rs)

### Antigravity CLI의 `/btw`

- 공식 문서는 이력을 복사한 새 대화를 만들어 답한다고 설명하고 캐시는 언급하지 않는다. CLI는 후속 질문을 지원하지 않아 `/btw`마다 새로 fork하므로, 여러 질문은 한 번에 담는다. v1.5.0부터 읽기·검색 같은 도구도 호출할 수 있다.
- 사용자 측정에서는 본 대화의 캐시가 유효한데도 첫 요청의 `cache_read_tokens`가 0이었다. (v1.5.23에서 19,071토큰, 다른 측정에서 17,697토큰) Fork 안의 두 번째 단계는 캐시를 읽었다.
- 측정자들은 fork가 새 대화 ID를 받기 때문으로 추정한다. 확인한 v1.6.4까지의 CHANGELOG에서 이를 고쳤다는 항목은 찾지 못했다.

출처: [/btw](https://antigravity.google/docs/commands/btw/), [Slash commands](https://antigravity.google/docs/slash-commands/), [CHANGELOG](https://github.com/google-antigravity/antigravity-cli/blob/main/CHANGELOG.md)

### Pi의 side chat

- 공식 문서와 소스에서 내장 side chat은 찾지 못했다. 확장마다 동작이 다르며, 아래는 [`pi-btw`](https://github.com/dbachelder/pi-btw)(`574a2b4`) 기준이다.
- `/btw`는 별도 sub-session을 만들고, 부모 시스템 프롬프트 **끝에** 전용 지침과 도구 목록을 덧붙인다. 도구 구성도 부모와 다를 수 있다. 대화 이력보다 앞부분이 바뀌므로 이력의 캐시는 재사용하기 어렵다. (추론. 실제 적중률은 측정하지 않음)
- `/btw:tangent`는 본 대화를 넘기지 않으므로 입력 자체가 작다. 맥락이 필요 없는 질문에 유리하다.
