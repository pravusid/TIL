---
title: OpenAI API 프롬프트 캐싱
date: 2026-07-26
tags:
  - ai
  - agentic-coding
  - openai
  - prompt-caching
aliases:
  - OpenAI Prompt Caching
---

# OpenAI API 프롬프트 캐싱

- 원문: [Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)
- 정리일: 2026-07-26 (2026-12-25 원문 기준으로 갱신)
- 상위 문서: [[AI/prompt-caching|Prompt Caching]]

> [!abstract] 핵심
> OpenAI API의 Prompt Caching은 별도 코드 변경 없이 반복되는 프롬프트의 **정확히 일치하는 앞부분(prefix)** 을 재사용해 지연 시간과 입력 비용을 줄인다. GPT-5.6 이상에서는 캐시 쓰기가 유료이고, breakpoint와 TTL(최소 30분 또는 12시간)을 직접 정할 수 있다. 변하지 않는 지침·예시·도구를 앞에 두고 바뀌는 내용을 뒤에 둔다.

## 작동 원리

1. 숨겨진 OpenAI 시스템 내용 다음에 오는 초기 토큰의 해시와 서버 부하를 기준으로 요청을 라우팅한다. 해시에 쓰는 토큰 수는 모델별로 다르다.
2. 요청의 breakpoint 후보를 긴 prefix부터 짧은 prefix 순으로 조회한다.
3. 일치하는 항목이 있으면 저장된 KV 상태를 재사용하고 나머지만 처리한다.
4. 새 prefix는 breakpoint까지 캐시에 기록한다.

캐시는 개별 서버에 있다. 분당 약 15건을 넘는 트래픽은 다른 서버로 넘칠 수 있어, prefix가 같아도 적중이 보장되지는 않는다.

## 모델 세대별 차이

| 항목 | GPT-5.6 이상 | 이전 모델 |
| --- | --- | --- |
| Implicit breakpoint | 최신 적격 메시지의 끝 | 모델별 일정 간격 |
| Explicit breakpoint | 지원 | 미지원 |
| 최소 길이 | 1,024토큰 | 요청 설정에 따라 다름 |
| 캐시 쓰기 | `30m` 1.25배, `12h` 2.5배 | 추가 요금 없음 |
| 캐시 읽기 | 0.1배. GPT-6.1 Sol·Terra, GPT-6.2 Astra·Sol, GPT-6.3 Astra는 0.05배 | 모델별 캐시 입력 단가 |
| 수명 설정 | `prompt_cache_options.ttl` | `prompt_cache_retention` |
| `prompt_cache_key` | 캐시 집계를 나눌 때만 선택적으로 사용 | 라우팅 최적화에 사용 |

배수의 기준은 비캐시 입력 단가다. 쓰기 배수는 추가 요금이 아니라 해당 토큰의 전체 단가다.

## Breakpoint

- **Implicit(기본값)**: 최신 적격 메시지 끝에 자동으로 둔다. user 메시지, 연속된 tool 응답의 마지막, 맨 앞 developer 메시지 묶음의 마지막이 대상이다. 명시적 breakpoint도 함께 쓸 수 있다.
- **Explicit**: `prompt_cache_options.mode: "explicit"`로 지정하고 콘텐츠 블록에 `prompt_cache_breakpoint: { "mode": "explicit" }`를 둔다. 하나도 두지 않으면 캐시를 읽거나 쓰지 않는다. 마지막 breakpoint 뒤의 내용에는 쓰기 요금이 붙지 않는다.
- 한 요청의 캐시 쓰기는 최대 4개다. Implicit breakpoint도 1개로 센다.
- 조회 대상은 처음 2개와 최신 50개의 explicit breakpoint다. Implicit 모드는 이전 메시지 끝 최대 20개 등을 추가로 확인한다.
- 긴 prefix를 공유하고 뒷부분만 다른 요청은 공통 부분 끝에 explicit breakpoint를 둔다. 첫 요청의 implicit 캐시는 바뀌는 내용까지 포함하므로 다음 요청에서 재사용되지 않는다.
- 이미 보낸 메시지를 늘리지 말고 새 메시지를 추가한다. 메시지를 늘리면 이전 breakpoint가 메시지 중간이 되어 재사용되지 않을 수 있다.

## 캐시 수명

### GPT-5.6 이상

| `ttl` | 최소 수명 | 쓰기 단가 | 용도 |
| --- | --- | ---: | --- |
| `"30m"` (기본값) | 30분 | 1.25배 | 자주 이어지는 대화와 agent 단계 |
| `"12h"` (Responses API) | 12시간 | 2.5배 | 긴 간격으로 재사용하는 고정 지침·자료 |

- TTL은 최소 수명이며 삭제 시점이 아니다. 지정한 시간보다 더 오래 남을 수 있다.
- `prompt_cache_breakpoint.ttl`로 breakpoint마다 다르게 지정할 수 있다.
- 30분 캐시를 읽으면 그 시점부터 최소 30분으로 갱신된다. 12시간 캐시는 읽어도 12시간이 다시 시작되지 않는다.
- 30분 항목을 12시간으로 올리면 해당 토큰 전체에 12시간 쓰기 단가를 다시 낸다.

### 이전 모델

- `in_memory`: 보통 비활성 5~10분, 최대 1시간 유지한다.
- `24h`: 보통 약 30분, 최대 24시간 유지한다. `gpt-5.5`, `gpt-5.5-pro`는 이 값만 지원한다.
- 둘 다 지원하는 모델의 기본값은 ZDR 미사용 조직이 `24h`, ZDR 사용 조직이 `in_memory`다.

## `prompt_cache_key`

- **GPT-5.6 이상**: 라우팅은 자동이므로 캐시 최적화에 필요하지 않다. 고객·사용자별 집계를 분리하거나, 캐시 적중 여부로 다른 사용자의 프롬프트를 추측하는 것을 막을 때 쓴다. 키가 다르면 prefix가 같아도 캐시를 공유하지 않는다.
- **이전 모델**: 같은 prefix를 쓰는 요청에 같은 키를 쓴다. 키 하나당 분당 약 15건을 목표로 하고, 트래픽이 많으면 일관된 규칙으로 여러 키에 나눈다.

## 캐시를 깨뜨리는 변경과 대안

| 변경 | 캐시를 유지하는 방법 |
| --- | --- |
| Reasoning effort, 응답 형식 | GPT-6 이상 지원 모델에서 [[AI/agentic-coding/openai-change-reasoning-mid-conversation\|`configuration_update`]] 추가 |
| 사용할 도구 제한 | `tools`는 그대로 두고 `tool_choice: "none"` 또는 `allowed_tools` 사용 |
| 도구 추가 | tool search(`defer_loading: true`) 또는 `additional_tools` 항목 사용 |
| 턴마다 다른 개발자 지침 | GPT-6.2 이상은 top-level `instructions`가 `input` 뒤에 붙어 앞의 캐시를 유지 |
| HTTP와 WebSocket 전환(도구 이미지 포함) | `image.context_compression`을 같은 값으로 명시 |

- GPT-6.2 이상에서 top-level `instructions`는 매 요청 비캐시 단가로 과금된다. 재사용할 지침은 `input` 맨 앞의 `developer` 메시지에 둔다.
- 모델, 도구 정의·순서, `parallel_tool_calls`, `text.verbosity` 변경도 prefix에 영향을 줄 수 있다.
- Compaction은 이전 대화를 교체하므로 다음 요청의 캐시 재사용이 줄 수 있다. ([[AI/prompt-caching#Compaction과 캐싱|Compaction과 캐싱]])

## 사전 워밍

GPT-5.6 이상에서는 Responses API에 `prompt_cache_options.prewarm: true`를 보내 출력 없이 캐시를 준비할 수 있다. 쓰기 요금은 선택한 TTL의 단가로 부과된다.

## 사용량 확인

- Responses API의 `usage.input_tokens_details`에서 `cached_tokens`(읽기)와 `cache_write_tokens`(쓰기)를 확인한다.
- `cache_write_tokens_details`는 쓰기를 `ttl_30m_tokens`와 `ttl_12h_tokens`로 나눈다. 두 값의 합이 `cache_write_tokens`이므로 중복해서 더하지 않는다.
- [Prompt Caching Dashboard](https://platform.openai.com/usage?usage_section=prompt-caching)로 적중률을, [Prompt Cache Diagnostics](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics)로 미스 원인을 확인한다.

## 참고할 점

- 캐시는 조직 간에 공유되지 않으며, 지역 처리 경계를 넘어 재사용되지 않는다.
- 원문이 아니라 KV tensor를 저장하고, 최대 24시간 보존한다. ZDR과 함께 쓸 수 있다.
- 캐싱은 출력 생성 방식을 바꾸지 않는다. 같은 요청의 출력이 같아진다는 보장도 없다.
- 수동으로 캐시를 비울 수 없다.
- 캐시된 토큰도 TPM rate limit에 포함된다.
