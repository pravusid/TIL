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
- 정리일: 2026-07-26

> [!abstract] 핵심
> OpenAI API의 Prompt Caching은 별도 코드 변경 없이 반복되는 프롬프트의 **정확히 일치하는 앞부분(prefix)** 을 재사용해 지연 시간과 입력 비용을 줄이는 기능이다. 캐시 적중을 높이려면 변하지 않는 지침·예시·도구를 앞에 두고, 사용자별로 달라지는 내용을 뒤에 둔다. 기본 캐싱은 1,024토큰 이상인 요청에 적용된다.

## 작동 원리

1. 요청 앞부분의 해시(일반적으로 첫 256토큰이지만 모델별로 다름)를 기준으로 캐시 서버에 요청을 라우팅한다.
2. 해당 서버에서 동일한 프롬프트 prefix를 조회한다.
3. 일치하면 캐시된 prefix를 읽어 지연 시간과 입력 처리 비용을 줄인다.
4. 일치하지 않으면 전체 프롬프트를 처리하고, 자동 캐싱 대상 prefix를 이후 요청을 위해 저장할 수 있다.

캐시는 프롬프트의 임의 구간이 아니라 **처음부터 연속된 동일 prefix** 에 대해서만 적중한다. 이미지와 도구 목록도 요청 간에 동일해야 한다. `prompt_cache_key`를 함께 사용하면 공통 prefix를 가진 요청을 같은 캐시로 라우팅하는 데 도움이 된다.

### `prompt_cache_key` 사용

- 공통 prefix를 공유하는 요청에 같은 키를 일관되게 사용한다.
- GPT-5.6 계열 이상에서는 implicit·explicit 캐시 모두에 대해 더 안정적인 매칭을 사용하려면 키를 지정해야 한다.
- 키 하나에 모든 prefix를 합친 트래픽은 대략 분당 15건 수준으로 유지한다. 더 높은 트래픽은 여러 키로 나누되, 같은 prefix가 계속 같은 키를 사용하도록 안정적으로 매핑한다.

## 명시적 캐시 브레이크포인트

GPT-5.6 계열 이상에서는 Responses API와 Chat Completions API에서 재사용할 prefix의 끝을 명시할 수 있다.

- `prompt_cache_options.mode: "implicit"` (기본값): 최신 메시지에 암묵적 브레이크포인트를 두고, 추가한 명시적 브레이크포인트도 사용한다.
- `prompt_cache_options.mode: "explicit"`: 암묵적 브레이크포인트를 끄고 명시한 브레이크포인트만 사용한다. 명시된 브레이크포인트가 없으면 해당 요청은 캐시를 사용하지 않으며 캐시 쓰기 비용도 발생하지 않는다.
- 콘텐츠 블록에 `prompt_cache_breakpoint: { "mode": "explicit" }`를 추가하면 그 블록과 앞의 모든 콘텐츠가 캐시 prefix가 된다. 브레이크포인트 뒤의 내용은 바뀌어도 앞의 캐시를 무효화하지 않는다.
- TTL은 요청 단위 `prompt_cache_options.ttl`로 지정하며 현재 유일한 값은 `30m`이다. 이는 최소 보존 시간이지 최대 보존 시간이 아니다.
- 한 요청에서 새로 쓸 수 있는 브레이크포인트는 최대 4개, 조회 대상으로 고려하는 브레이크포인트는 대화 내 최신 50개다. 여러 개가 일치하면 가장 긴 prefix를 사용한다.
- Responses API는 `input_text`, `input_image`, `input_file` 블록을, Chat Completions API는 `text`, `image_url`, `input_audio`, `file`, `refusal` 블록을 지원한다.
- `prompt_cache_breakpoint.mode`에는 `explicit`만 사용할 수 있으며, 지원하지 않는 블록에 표시하면 `400 invalid_request_error`가 반환된다. 구형 모델은 새 옵션 필드를 거부할 수 있다.

## 캐시 보존 정책

GPT-5.6 계열 이상과 그 이전 모델은 설정 방식이 다르다.

| 대상 | 설정 | 의미 |
| --- | --- | --- |
| GPT-5.6 계열 이상 | `prompt_cache_options.ttl: "30m"` | 해당 요청이 기록한 브레이크포인트의 최소 캐시 수명. 30분 이후에도 더 오래 보존될 수 있음 |
| 이전 모델 | `prompt_cache_retention` | 캐시의 최대 보존 정책. GPT-5.6 계열 이상에서는 deprecated |

이전 모델에서 `prompt_cache_retention: "in_memory"`를 사용하면 캐시는 일반적으로 비활성 5~10분 뒤 만료되며 최대 1시간까지 유지될 수 있다. `24h` 확장 보존은 `gpt-5.5`, `gpt-5.5-pro`, `gpt-5.4`, `gpt-5.2`, `gpt-5.1` 계열, `gpt-5`, `gpt-4.1` 등 지원 모델에서 사용할 수 있다. 조직의 ZDR 설정에 따라 기본 보존 정책이 달라질 수 있다.

## 요구사항과 비용 확인

- 캐싱은 1,024토큰 이상인 프롬프트에서 사용할 수 있다. 1,024토큰 미만 요청도 usage에 `cached_tokens` 필드는 표시되지만 값은 0이다.
- Responses API에서는 `usage.input_tokens_details.cached_tokens`, Chat Completions API에서는 `usage.prompt_tokens_details.cached_tokens`로 캐시 읽기를 확인한다.
- GPT-5.6 계열 이상은 `cache_write_tokens`로 캐시에 기록한 토큰 수를 보고하며, 캐시 쓰기에는 캐시되지 않은 입력 토큰 단가의 **1.25배**가 부과된다. GPT-5.6 이전 모델은 캐시 쓰기 자체에 추가 요금이 없다.
- 캐시된 입력은 캐시 입력 단가로 청구된다. 읽기와 쓰기를 모두 기록해 캐시 쓰기 비용보다 이후 읽기 절감액이 큰지 비교해야 한다.
- 캐시 대상에는 전체 메시지 배열(시스템·사용자·어시스턴트), 이미지, 사용 가능한 도구 목록, Structured Outputs 스키마가 포함될 수 있다. 이미지의 `detail` 값처럼 토큰화에 영향을 주는 설정도 동일해야 한다.

## 실전 적용 원칙

1. **안정적인 내용을 앞에 둔다.** 시스템 지침, 공통 규칙, 예시, 도구 정의, 스키마를 앞에 배치하고 사용자 질문·검색 결과·파일 내용처럼 변하는 값은 뒤에 둔다.
2. **키를 안정적으로 재사용한다.** 테넌트·프로젝트·지식베이스 등 공통 prefix의 논리적 단위별로 `prompt_cache_key`를 정하고, 같은 prefix에 같은 키를 유지한다.
3. **재사용 경계를 명시한다.** 긴 프롬프트에서 안정적인 파일·지식베이스·도구 정의 뒤에 명시적 브레이크포인트를 둔다. 캐시 경계를 직접 통제할 필요가 있을 때만 `explicit` 모드를 사용한다.
4. **usage를 관찰한다.** `cached_tokens`와 `cache_write_tokens`를 로그·대시보드에서 추적하고, 브레이크포인트 위치와 키 분할을 조정한다.
5. **동일 prefix 요청을 꾸준히 보낸다.** 캐시가 축출되지 않도록 같은 prefix를 공유하는 요청 흐름을 유지한다.

## 참고할 점

- 캐시는 조직 간에 공유되지 않으며, 동일한 프롬프트라도 같은 조직의 구성원만 사용할 수 있다. 구체적인 데이터 보존·ZDR·데이터 레지던시 정책은 OpenAI의 [Your data](https://developers.openai.com/api/docs/guides/your-data)를 확인한다.
- 프롬프트 캐싱은 출력 토큰 생성 과정이나 응답 생성 방식 자체를 바꾸지 않으므로, 비결정적 요청의 출력이 같아진다는 보장은 없다.
- 수동으로 캐시를 비우는 기능은 제공되지 않는다.
- 캐시된 토큰도 TPM rate limit에는 포함된다.
