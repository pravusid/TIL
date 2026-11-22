---
title: Claude Code skill로 verification loop 만들기
date: 2026-07-22
tags:
  - ai
  - evaluation
  - claude-code
  - skills
  - verification
aliases:
  - Building verification loops in Claude Code with skills
---

# Claude Code skill로 verification loop 만들기

> [!tldr] TLDR
> - 출처: [Building verification loops in Claude Code with skills](https://claude.com/blog/building-verification-loops-in-claude-code-with-skills) (Anthropic)
> - 원문 날짜·기준 버전: 2026-07-22 게시, 2026-08-20 수정. 원문은 당시 Claude Code의 skill, built-in `/verify`, `skill-creator`를 기준으로 한다.
> - 주제: 반복적인 수동 검증 절차를 Claude Code skill로 바꾸고 자동 실행 범위를 단계적으로 넓히는 방법
> - 핵심 결론: 가장 자주 반복하는 수동 후속 검사를 명확한 절차와 실행 조건을 가진 skill로 만들고, 먼저 실제 task에서 검증한 뒤 standalone → embedded 또는 chained → 모든 PR 순서로 확장한다.
> - 적용 조건: Claude Code에서 project skill을 작성하거나 `skill-creator`를 사용할 수 있어야 한다. Built-in 또는 plugin-managed skill처럼 직접 수정할 수 없는 skill에는 embedded 방식 대신 wrapper chain을 사용한다.

## Verification loop를 skill로 만든다

Verification loop는 산출물을 만든 뒤 사람이 반복하던 확인과 수정을 agent가 수행하도록 명문화한 절차다. Skill에는 최소한 다음 내용을 둔다.

- 무엇을 검사하는지와 언제 실행하는지
- 검사할 artifact와 구체적인 판정 기준
- 사용할 수 있는 `allowed-tools`
- 위반을 보고하는 형식
- 발견한 문제를 수정하고 다시 확인하는 절차

가장 빠른 방법은 `skill-creator`가 workflow를 인터뷰하게 하는 것이다.

```text
/skill-creator Create a skill for verifying frontend changes end-to-end. Interview me about my workflow.
```

직접 작성하려면 project의 `.claude/skills/<name>/SKILL.md`에 frontmatter와 평문 절차를 둔다. 예를 들어 log hygiene skill은 error path의 log call을 읽고 request ID 포함 여부와 민감한 payload 제외 여부를 확인한 뒤, 위반을 `file:line`으로 보고하고 수정하도록 정의할 수 있다.

## 실행 위치를 선택한다

### Standalone

산출물이 생긴 뒤 사용자가 의도적으로 호출한다. 모든 변경에 필요하지 않은 cross-cutting 검사에 적합하다.

- pre-commit security scan
- pre-PR accessibility audit
- repository 전체 license header 확인

매번 수동으로 호출해야 한다. 거의 모든 변경 뒤에 실행한다면 embedded 또는 chained로 옮길 시점이다.

### Embedded

산출물을 만드는 skill 본문에 검증 단계를 직접 넣는다. 특정 workflow에만 속한 검사에 적합하며, producing skill이 검증을 자동 실행한다.

이 방식은 사용자가 직접 작성했거나 project 수준에서 관리하는 skill처럼 `SKILL.md`를 수정할 수 있을 때만 사용한다. Update 때 덮어쓰는 built-in·plugin-managed skill에는 적용하지 않는다. 여러 workflow에 걸친 검사는 standalone으로 분리한다.

### Chained

한 skill이 끝날 때 다음 skill을 호출한다. 예를 들어 `/code-review` 뒤에 `/simplify`, `/verify`, UI 변경 시 `/design` 검사를 이어 붙일 수 있다. 수정할 수 없는 기존 skill에는 custom wrapper를 만든다.

```text
# .claude/skills/safe-refactor/SKILL.md
Run /simplify on the current diff first.
When /simplify finishes, invoke /verify-no-public-api-changes.
```

Chaining은 반복 습관을 실행 contract로 바꾸지만, 단계별 독립 실행의 유연성을 줄이고 token 사용량을 늘릴 수 있다. 넓게 배포하기 전에 실제 task로 검증한다.

### On every PR

개인 workflow에서 chain이 안정되면 같은 skill, rubric, standard를 모든 PR의 gate로 확장할 수 있다. 이 단계에서는 작성자가 호출을 기억했는지와 무관하게 팀 전체에 같은 검증을 적용한다. Chain이 자주 바뀌는 동안에는 team-wide gate 도입을 보류한다.

## 도입 순서

1. 최근 가장 자주 반복한 수동 후속 작업 하나를 고른다.
2. Built-in `/verify`가 이미 문제를 해결하는지 먼저 시험한다.
3. 새 팀원에게 전달하듯 절차를 평문으로 쓴다.
4. `skill-creator`에 전달하거나 `.claude/skills/`에 직접 작성한다.
5. Fresh task에서 실제로 검사가 실행되는지 확인하고 skill의 description과 절차를 조정한다.
6. Skill chaining으로 end-to-end verification flow를 실험한다.
7. Workflow가 안정된 뒤에만 모든 PR로 확대한다.

검증 단계가 실행되지 않으면 appended instruction만 늘리기보다 skill description과 앞선 지시가 해당 단계를 호출하도록 충분히 설계됐는지 점검한다. Verification loop는 자동화 범위를 한 번에 넓히는 것이 아니라, 작은 수동 검사를 재현 가능하게 만든 뒤 검증된 절차만 상위 workflow로 승격하는 방식으로 구축한다.
