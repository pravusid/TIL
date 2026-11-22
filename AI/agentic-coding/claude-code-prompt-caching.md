---
title: Claude Code 프롬프트 캐싱
date: 2026-07-26
tags:
  - ai
  - agentic-coding
  - claude-code
  - prompt-caching
aliases:
  - Claude Code Prompt Caching
---

# Claude Code 프롬프트 캐싱

- 원문: [Prompt caching](https://code.claude.com/docs/ko/prompt-caching)
- API 정리: [[claude-api-prompt-caching|Claude API 프롬프트 캐싱]]
- API 원문: [Prompt caching](https://platform.claude.com/docs/ko/build-with-claude/prompt-caching)
- 정리일: 2026-07-26

> [!abstract] 핵심
> Claude Code는 기본적으로 프롬프트 캐싱을 자동 사용한다. 매 턴 전체 컨텍스트를 다시 보내지만, 이전 요청과 정확히 일치하는 **프리픽스(prefix)** 는 캐시에서 읽고 변경된 부분만 처리한다. 따라서 중간에 모델·Effort·도구 정의 등을 바꾸면 다음 요청이 느리고 비싸질 수 있다.

## 작동 원리

Claude Code의 각 API 요청은 시스템 프롬프트, 프로젝트 컨텍스트, 이전 대화와 도구 결과, 새 메시지로 구성된다. API는 요청의 앞부분을 이전 요청과 정확히 비교한다. 프리픽스 중간의 내용이 조금이라도 바뀌면 그 지점 이후를 다시 계산하며, 파일별·세그먼트별로 독립 캐싱하지는 않는다.

요청은 대체로 다음 계층 순서로 정렬된다.

| 계층 | 내용 | 일반적인 변경 시점 |
| --- | --- | --- |
| 시스템 프롬프트 | 핵심 지침, 도구 정의, 출력 스타일 | Claude Code 업그레이드, 로드된 도구 집합 변경 |
| 프로젝트 컨텍스트 | `CLAUDE.md`, 자동 메모리, 범위가 지정되지 않은 규칙 | 세션 시작, `/clear`, `/compact` 이후 |
| 대화 | 사용자 메시지, Claude 응답, 도구 결과 | 매 턴 |

대화 계층의 변경은 시스템 프롬프트와 프로젝트 컨텍스트의 캐시를 유지한다. 반대로 시스템 프롬프트가 바뀌면 그 뒤의 모든 프리픽스가 달라진다. **모델**과 **Effort**도 캐시 키의 일부이므로 각각 모델별·노력 수준별 캐시를 가진다.

## 캐시를 무효화하는 작업

다음 작업은 보통 다음 요청에서 캐시 미스를 일으킨다. 한 번 전체 기록을 다시 읽은 뒤에는 새로운 프리픽스가 캐시된다.

- **모델 전환**: `/model` 전환, `opusplan`에서 Plan 모드 진입·이탈, 자동 모델 폴백. 모델마다 캐시가 분리된다.
- **Effort 변경**: `/effort` 변경. 적용 전 확인 대화가 표시된다.
- **빠른 모드 활성화**: 첫 빠른 모드 요청에 캐시 키의 일부인 헤더가 추가된다. 세션 초기에 켜는 편이 낫다.
- **MCP 도구 정의 변경**: 도구가 프리픽스에 로드된 경우 서버 연결·해제·도구 목록 변경이 캐시를 깨뜨린다. 지연 로드(deferred) 도구는 기존 캐시 뒤에 추가되므로 캐시를 유지한다.
- **플러그인 변경**: Skills, commands, agents 등은 캐시를 깨뜨리지 않지만 MCP 서버를 제공하는 플러그인은 MCP 규칙을 따른다. 변경은 `/reload-plugins` 또는 새 세션에서 적용된다.
- **기본 도구 전체 거부**: `Bash`, `WebFetch`, `*` 같은 거부 규칙으로 도구 자체를 제거하면 시스템 프롬프트가 바뀐다. `Bash(rm *)`처럼 호출 범위만 제한하는 규칙은 해당하지 않는다.
- **대화 압축**: `/compact`는 기록을 요약으로 바꿔 대화 계층을 새로 만든다. 압축 자체는 기존 캐시를 읽어 요약을 생성한다.
- **Claude Code 업그레이드·세션 재개**: 시스템 프롬프트가 달라져 첫 요청에서 전체 기록을 다시 처리할 수 있다.

## 캐시를 유지하는 작업

- 저장소의 파일 편집은 과거에 읽은 내용을 소급 변경하지 않는다. 필요할 때만 새 `system-reminder`와 함께 파일을 다시 읽는다.
- 세션 중 루트·사용자 수준 `CLAUDE.md`를 편집해도 즉시 적용되지 않는다. `/clear`, `/compact` 또는 재시작 후 반영된다.
- 출력 스타일 변경도 시스템 프롬프트에 포함되므로 다음 `/clear` 또는 재시작까지 적용되지 않는다.
- 권한 모드 전환은 캐시 안전하다. 단, `opusplan`에서는 모델 전환이 발생한다.
- Skills, commands, `/recap`, `/rewind`는 기존 프리픽스를 유지한다. 잘못된 경로를 버릴 때 `/rewind`를 사용하면 이미 캐시된 지점에서 다시 시작할 수 있다.
- 서브에이전트는 독립적인 대화·캐시를 사용하며 부모 캐시에는 영향을 주지 않는다. 반면 포크는 부모의 시스템 프롬프트·도구·기록을 상속하므로 첫 요청에서 부모 캐시를 읽는다.

## 캐시 수명과 TTL

캐시는 비활성 시간이 지나면 만료되며, 캐시를 읽는 요청마다 타이머가 재설정된다. Claude Code에서 선택 가능한 TTL은 5분과 1시간이다.

| 환경 | 기본 TTL | 1시간 TTL |
| --- | --- | --- |
| Claude 구독 | 1시간 | 기본값 |
| 사용량 한도를 넘어 크레딧으로 과금되는 구독 사용 | 5분 | - |
| API 키·Bedrock·Google Cloud Agent Platform·Microsoft Foundry·AWS Claude Platform | 5분 | `ENABLE_PROMPT_CACHING_1H=1` |

`FORCE_PROMPT_CACHING_5M=1`로 인증 방식과 무관하게 5분 TTL을 강제할 수 있다. TTL은 캐시가 따뜻하게 유지되는 시간과 캐시 쓰기 비용에 영향을 준다.

## 캐시 범위

Claude Code 캐시는 사실상 **머신과 작업 디렉터리**에 종속된다. 같은 저장소라도 worktree마다 작업 디렉터리가 다르므로 캐시를 공유하지 않는다. 같은 디렉터리에서 병렬 실행하는 세션은 동일한 프리픽스를 읽을 수 있지만, 순차 세션은 시작 시점의 git 상태 스냅샷까지 일치해야 한다.

## 성능 확인

상태 줄의 `current_usage`에서 다음 값을 확인할 수 있다.

| 필드 | 의미 |
| --- | --- |
| `cache_creation_input_tokens` | 이번 턴에 캐시에 기록한 토큰 수. 캐시 쓰기 요금이 적용된다. |
| `cache_read_input_tokens` | 이번 턴에 캐시에서 읽은 토큰 수. 표준 입력 요금의 약 10%로 과금된다. |

읽기 토큰이 생성 토큰보다 꾸준히 많으면 캐싱이 잘 작동하는 편이다. 생성 토큰이 매 턴 높다면 모델·Effort·MCP·도구 정의 등 프리픽스가 계속 바뀌는 원인을 확인한다. 조직 단위 분석에는 OpenTelemetry의 캐시 읽기·생성 토큰 지표를 사용할 수 있다.

## 실전 운영 원칙

1. 세션 시작 시 모델, Effort, 빠른 모드 여부를 먼저 결정한다.
2. 긴 세션 중 모델·Effort를 바꾸거나 MCP/플러그인을 재구성하는 작업을 한데 몰아 수행한다.
3. 작업 경계에서 `/compact`를 실행하고, 완전히 잘못된 경로는 `/rewind`로 되돌린다.
4. `CLAUDE.md`나 출력 스타일을 바꿨다면 `/clear` 또는 재시작으로 새 설정을 로드한다.
5. 사용량이 예상보다 높을 때 `cache_creation_input_tokens`와 `cache_read_input_tokens`를 먼저 확인한다.

## 프롬프트 캐싱 비활성화

정상적인 사용에서는 캐싱을 유지하는 것이 권장된다. 디버깅이나 모델별 비교가 필요할 때 다음 환경 변수를 사용할 수 있다.

- `DISABLE_PROMPT_CACHING`: 모든 모델
- `DISABLE_PROMPT_CACHING_HAIKU`: Haiku
- `DISABLE_PROMPT_CACHING_SONNET`: Sonnet
- `DISABLE_PROMPT_CACHING_OPUS`: Opus
- `DISABLE_PROMPT_CACHING_FABLE`: Fable
