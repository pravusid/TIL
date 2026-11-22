---
title: Claude 대화 중 Effort 변경과 프롬프트 캐싱
date: 2026-09-25
tags:
  - ai
  - agentic-coding
  - claude
  - claude-code
  - prompt-caching
---

# Claude 대화 중 Effort 변경과 프롬프트 캐싱

- Claude API: [Change effort mid-conversation | Claude API](https://platform.claude.com/docs/en/build-with-claude/effort#change-effort-mid-conversation-beta)
  - [What invalidates the cache | Claude API](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#what-invalidates-the-cache)
  - [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) (2026-09-01, 2026-09-03 항목)
- Claude Code: [Changing effort level | Claude Code](https://code.claude.com/docs/en/prompt-caching#changing-effort-level), [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) (v2.1.260)
- 정리일: 2026-09-25 (위 문서의 2026-09-25 시점 내용 기준)

> [!abstract] TL;DR
> - **주제:** Claude API의 per-message effort(beta)와 Claude Code `/effort` 변경 시 prompt cache 유지
> - **핵심 결론:** top-level `output_config.effort`를 바꾸면 렌더링된 프롬프트가 달라져 캐시가 깨진다. top-level 값은 그대로 두고 `messages`에 `{"role": "system", "content": [], "output_config": {"effort": ...}}` 메시지를 넣으면 그 앞의 prefix가 유지된다. Claude Code는 Opus 5.5·Fable 5.1에서 `/effort`를 바꿔도 기본적으로 캐시를 유지한다.
> - **적용 조건:** Claude API는 Fable 5.1·Mythos 5.1·Opus 5.5·Opus 5와 beta header `mid-conversation-output-config-2026-07-01`이 필요하다. Claude Code는 API key 또는 Claude 구독으로 Opus 5.5·Fable 5.1을 쓸 때만 해당한다(Fable 5.1은 v2.1.260부터).

## 원리

- 프롬프트 캐싱은 요청 처음부터 연속으로 일치하는 prefix만 재사용한다. ([[AI/agentic-coding/prompt-caching-in-agents|에이전트에서 프롬프트 캐싱이 작동하는 방식]])
- top-level effort 값은 프롬프트 렌더링에 포함되므로, 값을 바꾸면 이전 턴까지 포함한 prefix가 달라진다.
- per-message effort는 top-level 값을 첫 요청 그대로 두고, 대화 이력 중간에 effort 변경 메시지를 추가한다. 변경 지점 **이전** 내용은 바뀌지 않으므로 캐시된 prefix가 그대로 일치한다.
- 변경 메시지는 이후 턴에도 계속 유효하므로 대화 이력에서 제거하지 않고 원래 위치에 유지해야 한다.

## Claude API: Per-message effort (beta)

Claude API에서 대화 후반을 다른 effort로 실행하는 방법은 두 가지다.

| 방법 | 지원 모델 | 캐시 |
| --- | --- | --- |
| Per-message effort (beta) | Claude Fable 5.1, Claude Mythos 5.1, Claude Opus 5.5, Claude Opus 5 | 유지 |
| 다음 요청의 top-level `output_config.effort` 변경 | 모든 effort 지원 모델 | 처음부터 다시 생성 |

- beta header `mid-conversation-output-config-2026-07-01`이 필요하다.
- per-message effort를 지원하지 않는 모델(Claude Fable 5 포함)은 400 오류를 반환한다: `output_config.effort requires a model that supports per-turn effort; this model does not`
- `content`가 비어 있고 `output_config.effort`에 새 수준을 담은 `role: "system"` 메시지를 추가한다.
  - 새 수준은 다음 `user` 턴부터 적용되고, 이후 메시지가 다시 바꿀 때까지 유지된다.
  - 그 메시지 이전 내용은 바뀌지 않으므로 캐시된 prefix가 그대로 일치한다.
- effort만 담은 system 메시지는 텍스트가 없어 [mid-conversation system message의 배치 규칙](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages#limitations)을 적용받지 않는다. `messages`의 첫 항목이나 `assistant` 턴과 다음 `user` 턴 사이 등 어디든 둘 수 있다.
- 값은 수준 이름(`low`, `medium`, `high`, `xhigh`, `max`)을 사용한다.

`high`로 시작한 뒤 반복적인 후속 요청에서 `low`로 낮추는 예시다.

```bash
# Effort-only system message: the new level takes effect from the next user turn.
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "anthropic-beta: mid-conversation-output-config-2026-07-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-fable-5-1",
    "max_tokens": 4096,
    "output_config": {"effort": "high"},
    "messages": [
      {"role": "user", "content": "Plan a migration from SQLite to PostgreSQL in three short steps."},
      {"role": "assistant", "content": "1. Export the SQLite data. 2. Create the PostgreSQL schema. 3. Import the data and verify row counts."},
      {"role": "system", "content": [], "output_config": {"effort": "low"}},
      {"role": "user", "content": "Summarize the plan in one sentence."}
    ]
  }'
```

추가 사항:

- Claude Fable 5.1에서는 요청 간 top-level 값 변경보다 이 방식을 권장한다. top-level 변경은 캐시를 재시작할 뿐 아니라, 이전 응답이 이전 수준으로 작성되어 모델이 그에 맞춰 일관성을 유지하려는 경향 때문에 조정 효과도 덜 안정적이다.
- prompt caching 문서의 "What invalidates the cache" 표는 effort 변경이 항상 messages 캐시를 무효화하고, tools·system 캐시에는 thinking 파라미터와 같은 모델별 영향을 준다고 설명한다. 단, per-message effort 지원 모델에서 `messages` 안의 `role: "system"` 메시지로 전달한 effort 변경은 캐시된 prefix를 유지한다는 예외를 명시한다.
- 모델의 기본값과 같은 effort를 명시하는 것은 생략한 것과 같아 캐시를 무효화하지 않는다.
- per-message effort를 지원하지 않는 모델로 긴 세션에서 캐싱에 의존한다면, 시작 시 effort를 정하고 대화 내내 고정한다.
- 출시 이력(release notes):
  - 2026-09-01: Claude API에서 Claude Fable 5.1, Claude Mythos 5.1, Claude Opus 5 대상 beta 공개
  - 2026-09-03: Google Cloud에서도 같은 beta header로 Claude Fable 5.1, Claude Mythos 5.1, Claude Opus 5 지원
  - Claude Opus 5.5는 effort 문서의 지원 모델 목록에 포함되어 있다. release notes에서 Opus 5.5 지원 시점은 확인하지 못했다.

관련 정리: [[AI/agentic-coding/claude-api-prompt-caching|Claude API 프롬프트 캐싱]]

## Claude Code: `/effort` 변경 시 캐시 유지

- 대부분의 모델은 effort 수준마다 캐시가 따로 있어, 세션 중 effort를 바꾸면 다음 요청이 전체 대화 이력을 캐시 적중 없이 다시 읽는다. 캐시가 아직 유효하면 Claude Code는 변경 전에 확인을 요청한다.
- **Opus 5.5와 Fable 5.1을 API key 또는 Claude 구독으로 사용하면** effort를 바꿔도 캐시가 기본적으로 유지되며, Claude Code는 확인 없이 새 수준을 적용한다.
- 다음 경우에는 적용되지 않는다.
  - Amazon Bedrock, Google Cloud의 Agent Platform, Claude apps gateway 사용
  - `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` 설정
  - 조직의 HIPAA 구성
- v2.1.260 CHANGELOG: "Improved `/effort` on Claude Fable 5.1 so changing effort mid-session no longer invalidates the prompt cache". 이전 버전에서는 Fable 5.1도 effort 변경 시 캐시가 무효화됐다.
- Claude Code 문서는 이 동작이 per-message effort beta를 사용한다고 명시하지 않는다. 다만 지원 모델과 `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`로 비활성화된다는 조건이 API의 per-message effort beta와 일치한다.
- Opus 5.5에 이 동작이 적용된 Claude Code 버전은 CHANGELOG에서 확인하지 못했다.

관련 정리: [[AI/agentic-coding/claude-code-prompt-caching|Claude Code 프롬프트 캐싱]], [[AI/agentic-coding/claude-model-and-effort-level-in-claude-code|Claude Code에서 Model과 Effort 구분하기]]
