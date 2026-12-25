---
title: OpenAI 대화 중 Reasoning Effort 변경과 프롬프트 캐싱
date: 2026-09-25
tags:
  - ai
  - agentic-coding
  - openai
  - prompt-caching
---

# OpenAI 대화 중 Reasoning Effort 변경과 프롬프트 캐싱

- 원문: [Change reasoning mid-conversation | OpenAI API](https://developers.openai.com/api/docs/guides/reasoning?api-mode=responses#change-reasoning-mid-conversation)
- 정리일: 2026-09-25 (2026-12-25 원문 기준으로 갱신)
- 상위 문서: [[AI/prompt-caching|Prompt Caching]]

> [!abstract] TL;DR
> - **주제:** Responses API에서 대화 도중 reasoning effort를 바꾸면서 prompt cache prefix를 유지하는 `configuration_update` 항목
> - **핵심 결론:** 요청 수준 `reasoning.effort`는 첫 요청 값 그대로 두고, 다음 user 메시지 앞에 `{"type": "configuration_update", "reasoning": {"effort": ...}}`를 넣는다. 변경 지점 앞의 내용이 바뀌지 않으므로 원래 prompt prefix가 유지된다.
> - **적용 조건:** GPT-6 이상 지원 모델의 standard·single-agent 모드에서 reasoning effort와 응답 형식(`text.format`)을 바꿀 수 있다. 자동 compaction과는 함께 쓸 수 있지만, 자동 truncation과 standalone `/responses/compact`는 update가 든 이력을 거부한다.

## 원리

- 프롬프트 캐싱은 요청 처음부터 연속으로 일치하는 prefix만 재사용한다. ([[AI/agentic-coding/prompt-caching-in-agents|에이전트에서 프롬프트 캐싱이 작동하는 방식]])
- 요청 수준 `reasoning.effort`를 바꾸는 대신 대화 이력 중간에 update 항목을 추가하면, 그 앞의 내용은 바뀌지 않아 캐시된 prefix가 그대로 일치한다.
- update는 이후 응답에도 계속 적용되므로 대화 이력에서 제거하지 않고 원래 위치에 유지해야 한다.

## `configuration_update`

어려운 작업에는 reasoning effort를 올리고, 반복적인 후속 요청에는 낮추기 위해 `configuration_update` 항목을 사용한다. 요청 수준의 `reasoning.effort`는 바꾸지 않고 응답 사이에 update를 추가하므로 원래 prompt prefix가 유지된다.

- 지원 범위: GPT-6 이상 지원 모델의 standard, single-agent 모드. `reasoning.effort`와 `text.format`을 바꿀 수 있고, 하나만 바꾸면 다른 값은 유지된다.
- 위치: HTTP Responses 요청 또는 WebSocket `response.create` 요청의 `input` 배열에서 다음 user 메시지 **앞**에 추가한다.
- 적용 범위: 다음 응답과 이후 응답 모두에 적용되며, 다른 update가 덮어쓸 때까지 유지된다.

```json
{
  "type": "configuration_update",
  "reasoning": {
    "effort": "high"
  }
}
```

첫 요청을 `low`로 시작하고, 후속 요청에서 `high`로 올리는 예시다. 두 요청 모두 요청 수준 `reasoning.effort`는 `low`로 유지한다.

```python
from openai import OpenAI

client = OpenAI()
model = "gpt-6-astra"

response = client.responses.create(
    model=model,
    reasoning={"effort": "low"},
    input="Draft a database migration plan.",
    store=True,
)
print(response.output_text)

response = client.responses.create(
    model=model,
    previous_response_id=response.id,
    reasoning={"effort": "low"},
    input=[
        {
            "type": "configuration_update",
            "reasoning": {"effort": "high"},
        },
        {
            "role": "user",
            "content": "Analyze the failure modes and propose rollback steps.",
        },
    ],
    store=True,
)
print(response.output_text)
```

## 제약과 주의사항

- update는 `previous_response_id`로 유지하거나, 대화 이력을 직접 관리할 때는 원래 위치에 그대로 다시 넣는다.
- 응답의 `reasoning.effort`는 update로 선택한 값이 아니라 요청 수준 설정을 계속 보고한다.
- `configuration_update` 두 개를 이력에서 바로 인접하게 두면 API가 거부한다.
- `context_management`를 이용한 자동 compaction과 함께 쓸 수 있다. API가 compaction 항목 바로 뒤에 최신 설정을 담은 `configuration_update`를 새로 내보내므로 순서대로 다시 보낸다.
- 자동 truncation과 standalone `/responses/compact` endpoint는 update가 포함된 이력을 거부한다. Standalone을 쓰려면 update를 빼고 요청한 뒤, 반환된 결과 뒤에 최신 설정을 다시 추가한다.
- `compaction_trigger` 항목으로 명시적 compaction은 할 수 있다. 이 경우 API가 update를 내보내지 않으므로, 다음 user 메시지 앞에 바꿨던 설정을 모두 담은 `configuration_update`를 직접 추가한다.
- 일반 프롬프트 캐싱 요구사항은 그대로 적용된다. ([[AI/agentic-coding/openai-api-prompt-caching|OpenAI API 프롬프트 캐싱]])
- 응답 실행 중에 사용자 지시를 보내려면 [Mid-turn steering](https://developers.openai.com/api/docs/guides/steering)을 사용한다.
