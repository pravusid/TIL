---
title: mise
tags:
  - tools
---

# mise

## registry 선택원칙

- 출처:
  - [설계 철학 #4054](https://github.com/jdx/mise/discussions/4054)
  - [registry 정책](https://github.com/jdx/mise/blob/main/AGENTS.md)
  - [pnpm 권고 #7622](https://github.com/jdx/mise/discussions/7622)
  - [Codex npm 전환 #10893](https://github.com/jdx/mise/pull/10893)
  - [Aqua 복귀 #10922](https://github.com/jdx/mise/pull/10922)
  - [pnpm registry](https://github.com/jdx/mise/blob/main/registry/pnpm.toml)
  - [Codex registry](https://github.com/jdx/mise/blob/main/registry/codex.toml)

- 기준: 2026-09-08 확인한 `main` 정책·registry 및 2026년 7월 Codex PR. 설치된 mise 버전에 따라 기본 backend는 달라질 수 있다.

### 선택 원칙

- **사용자는 registry shorthand를 기본으로 쓰고, backend 선택은 mise registry에 맡긴다.**

- **shorthand 우선**: `pnpm`, `ripgrep`, `codex`처럼 도구 이름만 지정한다.
  - mise는 도구 이름을 적절한 설치 backend로 연결해 배포 방식의 차이를 추상화한다.
  - `pnpm = "12.3.4"`는 registry에 선택을 맡기고, `"npm:pnpm" = "12.3.4"`는 npm backend를 지정한다.
- **명시적 backend는 예외적으로 사용**한다.
  - registry entry가 없거나 특정 backend의 버그·기능 차이를 우회해야 하는 경우.
  - 공식 배포 경로가 npm뿐인 경우에도 `npm:*`는 정상적인 선택이다.
  - registry 등재 정책은 사용자에게 해당 backend 사용을 금지하는 규칙이 아니다.
- **현재 registry 기여 정책의 우선순위**:
  - `packslip:` → `aqua:`·`github:`·`gitlab:` → `conda:` → `npm:`·`pipx:`·`gem:`·`cargo:`·`go:`·`dotnet:`.
  - 프로젝트가 signed release manifest를 제공하면 `packslip:`를 우선한다.
  - packslip이 없고 Aqua registry에 도구가 있으면 `aqua:`를 선호한다. SLSA·cosign 검증은 도구의 지원 여부에 따라 적용된다.
  - 언어 package manager backend는 별도 runtime·toolchain 및 PATH 의존성이 있어 registry 등재 기준이 높다.
  - **원문 보정**: 제공 보고서의 “Aqua/GitHub가 Tier 1”은 현재 정책과 다르다.
- **preferred backend는 고정된 정답이 아니다**: 실제 artifact의 기능 완전성·검증 가능성·설치 신뢰성이 중요하다.
- **backend 목록의 첫 번째가 기본 선택**이며 나머지는 대안이다.
  - 이를 “설치 실패 시 다음 backend로 반드시 자동 재시도”하는 목록으로 해석하지 않는다.
  - mise는 `pnpm`, `aqua:pnpm/pnpm`, `npm:pnpm`을 의존성 관리에서 같은 logical tool의 표현으로 취급한다.

### 사례

- **pnpm**
  - 확인한 registry 순서: `aqua:pnpm/pnpm` → `npm:pnpm`.
  - jdx 권고: `mise use pnpm`. npm을 의도적으로 선택할 때만 `mise use npm:pnpm`을 사용한다.
  - 제공 보고서의 pnpm 12 lifecycle script·aube 승인·shim 문제는 첨부 출처에서 직접 확인하지 못했으므로 일반적인 선택 근거에서 제외한다.
- **Codex**
  - #10893: `codex-code-mode-host` 누락으로 tool calling이 깨지는 문제를 이유로 공식 npm package를 우선하도록 변경.
  - #10922: helper를 포함하는 공식 `codex-package-*` archive를 Aqua가 설치하도록 수정된 점을 근거로 Aqua 우선으로 복귀.
  - 수정은 npm 전환 뒤에 발생한 것이 아니라, 복귀 PR 설명상 이미 mise `v2026.7.1`에 포함되어 있었다.
  - 확인한 registry 순서: `aqua:openai/codex` → `npm:@openai/codex`.

### 설정 예시

```toml
[tools]
pnpm = "12.3.4"
ripgrep = "latest"
codex = "latest"
```

- 위 버전은 문법 예시이며 프로젝트에 필요한 버전으로 지정한다.
- npm backend를 선택할 이유가 있으면 `pnpm` 항목 대신 `"npm:pnpm" = "12.3.4"`를 사용한다.
