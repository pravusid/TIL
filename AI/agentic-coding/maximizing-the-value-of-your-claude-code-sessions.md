---
title: Claude Code 세션의 토큰 효율 극대화
date: 2026-08-14
tags:
  - ai
  - agentic-coding
  - claude-code
  - context-engineering
aliases:
  - Maximizing the value of your Claude Code sessions
---

# Claude Code 세션의 토큰 효율 극대화

> [!tldr] TLDR
> - 출처: [Maximizing the value of your Claude Code sessions](https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions) (Anthropic)
> - 원문 날짜·기준 버전: 2026-08-14. 원문은 전체 Claude Code 버전을 명시하지 않으며, `/autocompact` 예시는 Claude Code v2.1.221 이상을 전제로 한다.
> - 주제: Claude Code 세션의 토큰 비용과 context를 효율적으로 관리하는 방법
> - 핵심 결론: 비용은 **context에 들어간 토큰 수 × 토큰이 남아 있는 턴 수 × 동시에 실행하는 context 수**에 좌우된다. 작업별로 짧고 관련성 높은 context를 유지하고, 불필요한 파일 탐색과 명령 출력을 줄여야 한다.
> - 적용 조건: Claude Code의 `/model`, `/effort`, `/context`, `/clear`, `/compact`, `/rewind`, subagent 등을 사용하는 세션에 적용한다. Prompt cache TTL과 비용은 구독 또는 API key 사용 여부에 따라 달라진다.

## 세션 비용의 구조

Claude Code 요청은 입력과 출력 두 단계로 처리된다.

- **입력 토큰**: 시스템 프롬프트, `CLAUDE.md`, 사용자 메시지, 이전 대화, 읽은 파일과 명령 출력이다.
- **출력 토큰**: 모델의 thinking, tool call, 사용자에게 보이는 응답이다. 원문 기준으로 출력 토큰은 입력 토큰보다 약 5배 비싸다.
- **Effort**: `/effort`가 thinking 양을 조절한다. 단순 작업에서는 세션 시작 시 낮은 Effort를 선택하거나 `MAX_THINKING_TOKENS=0`으로 thinking을 끌 수 있다. 단, 원문은 Fable 5를 예외로 명시한다.

세션에 한 번 들어온 파일과 명령 출력은 이후 모든 턴에 다시 전송된다. Prompt cache가 재전송 비용을 낮추지만, 해당 내용은 계속 비용과 context 공간을 사용한다.

## Prompt cache를 유지하는 방법

Claude Code는 앞선 요청과 정확히 일치하는 prefix를 cache에서 읽는다. Cache read는 일반 입력 가격의 0.1배이며, cache write는 최대 2배이지만 한 번 쓴 prefix는 이후 턴에서 반복해서 읽을 수 있다.

다음 변경은 cache를 무효화하거나 다시 채우게 한다.

- 세션 중 `/model` 또는 `/effort` 변경
- Fast mode 활성화
- 대화를 요약으로 교체하는 `/compact`
- Cache TTL 만료: 구독은 1시간, API key는 기본 5분이며 `ENABLE_PROMPT_CACHING_1H=1`로 1시간을 사용할 수 있다.
- 오래된 세션 재개: cache 만료와 시작 시 시스템 프롬프트 재구성으로 전체 context를 다시 처리할 가능성이 높다.

따라서 모델, Effort, Fast mode는 세션 시작이나 `/clear` 직후에 결정한다. 잘못 진행한 최근 턴만 버릴 때는 전체 대화를 다시 쓰는 `/compact`보다 prefix를 유지하는 `/rewind`가 저렴하다. 장시간 자리를 비우기 전에는 cache가 남아 있을 때 `/compact`를 실행하는 편이 낫다.

## Context 유입량 줄이기

새 세션에서 `/context`를 실행하면 첫 메시지를 보내기 전부터 들어 있는 시스템 프롬프트, 도구 정의, `CLAUDE.md` 등을 확인할 수 있다.

- `CLAUDE.md`에는 항상 필요한 구체적 지침만 둔다. Workflow별 지침은 사용할 때만 로드하는 skill로 옮긴다.
- 사용하지 않는 MCP server는 `/mcp`로 끈다.
- 파일을 알고 있다면 모호한 요청 대신 정확한 파일을 지정한다. `@파일명`으로 첨부하면 첫 요청에 파일이 들어가 별도의 Read 턴을 줄일 수 있다.
- 같은 파일을 이미 첨부했다면 다시 `@`-mention하지 않는다. 이후 턴에 다시 첨부하면 복사본이 추가될 수 있다.
- 테스트와 빌드에는 quiet flag를 사용한다. 자주 쓰는 명령과 quiet flag를 `CLAUDE.md`에 기록하면 탐색 턴과 명령 출력이 함께 줄어든다.
- Claude Code는 30,000자보다 큰 Bash 출력을 파일로 보내고 짧은 preview만 context에 넣는다. 오히려 이 임계값보다 작지만 장황한 출력이 이후 턴마다 반복되는 문제가 생길 수 있다. `BASH_MAX_OUTPUT_LENGTH`로 기준을 조정할 수 있다.

## Context가 머무는 시간 줄이기

긴 세션의 후반 턴은 앞선 모든 턴을 다시 포함한다. 서로 다른 작업의 context를 한 세션에 계속 쌓지 않는다.

- 새 작업을 시작할 때 `/clear`를 사용한다.
- 같은 작업에서 이전 단계가 끝났다면 `/compact`를 사용하고, 보존할 내용을 명시한다.
- 세션을 다시 찾을 필요가 있다면 `/clear` 전에 `/rename`한다.
- 1M context 모델에서 자동 압축 기준을 낮추려면 Claude Code v2.1.221 이상에서 `/autocompact 200k`를 사용할 수 있다.
- `/loop`는 실행할 때마다 전체 세션 context를 포함하는 새 턴을 만든다. 반복 작업은 별도의 새 세션에서 실행한다.

## Subagent 사용 기준

Subagent는 부모 대화를 받지 않는 독립 context에서 작업하고, 최종 응답만 부모 세션으로 돌려준다. 로그 분석처럼 출력은 많지만 중간 결과를 부모 context에 보존할 필요가 없는 작업에 적합하다.

작은 작업에는 새 시스템 프롬프트와 파일 재탐색 비용이 더 커질 수 있다. 반복되는 noisy task는 Haiku 또는 Sonnet을 지정한 전용 subagent로 분리한다.

## 우선 점검 순서

1. 세션 시작 시 작업에 맞는 모델과 Effort를 선택한다.
2. 새 작업마다 `/clear`하고, 같은 작업의 완료된 단계는 `/compact`한다.
3. 파일을 직접 지정하고 명령 출력을 조용하게 유지한다.
4. 출력이 많고 중간 결과가 불필요한 작업만 subagent에 맡긴다.
