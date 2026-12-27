# Agents

## Protocols

- <https://github.com/zed-industries/agent-client-protocol>
- <https://github.com/openai/codex/tree/main/codex-rs/app-server>

## Sandboxing

### devcontainers

- <https://containers.dev/> (agent 실행환경 격리)
- <https://code.visualstudio.com/docs/devcontainers/containers>
- <https://zed.dev/docs/dev-containers>

### OS native

- <https://github.com/anthropic-experimental/sandbox-runtime>

### docker

- <https://docs.docker.com/ai/sandboxes/>
- <https://github.com/dagger/container-use> (agent 실행환경 격리, 병렬작업)

### 기타

- <https://github.com/firecracker-microvm/firecracker> Secure and fast microVMs for serverless computing
- <https://github.com/superradcompany/microsandbox> easy and fast microVMs for running untrusted workloads
- <https://github.com/vercel-labs/just-bash> A sandboxed bash interpreter for AI agents
- <https://github.com/trailofbits/coop> Isolated VM environment for running Claude Code and Codex
- [OpenShell](https://github.com/ai-openshell/openshell) — 파일·시스템 호출·네트워크 접근 정책을 적용하는 자율 에이전트용 샌드박스 런타임
- [Microsoft eXecution Container (MXC)](https://github.com/microsoft/mxc) — 코드와 도구를 격리해 실행하는 SDK. OpenShell은 Windows 네이티브 실행에 MXC를 사용한다.

## Proxy

- <https://github.com/router-for-me/CLIProxyAPI>
- <https://github.com/automazeio/vibeproxy>
- <https://github.com/kaitranntt/ccs>
- <https://github.com/manaflow-ai/subrouter> routes Codex/Claude Code traffic across multiple ChatGPT Pro/Claude Max subscriptions

## [[vs-code]] Github Copilot Chat

- <https://github.com/github/awesome-copilot>

### Github Copilot Chat Prompts

- [[vs-code#Prompt]]
- <https://github.com/microsoft/vscode-copilot-chat/blob/main/src/extension/prompts/node/agent/agentPrompt.tsx>

## [[cursor]]

- [[cursor#Prompt]]
- <https://docs.cursor.com/ko/welcome>

## Claude Code

> closed source

- <https://github.com/anthropics/claude-code>
- <https://github.com/zebbern/claude-code-guide>
- <https://github.com/hesreallyhim/awesome-claude-code>

### Claude Code Privacy

- <https://privacy.anthropic.com/en/articles/10023580-is-my-data-used-for-model-training>
- <https://docs.anthropic.com/en/docs/claude-code/security>
- <https://github.com/anthropics/claude-code?tab=readme-ov-file#data-collection-usage-and-retention>

consumer products

> We will not use your Inputs or Outputs to train our generative models (i.e. Claude), unless you’ve explicitly reported the materials to us (for example via our feedback mechanisms as noted below) or you’ve explicitly opted in to training (for example by joining our trusted tester program).

commercial products

> By default, we will not use your inputs or outputs from our commercial products to train our models.

claude code

> We may use feedback to improve our products and services, but we will not train generative models using your feedback from Claude Code. Given their potentially sensitive nature, we store user feedback transcripts for only 30 days.

### Claude Prompts

- <https://platform.claude.com/docs/ko/release-notes/system-prompts>
- <https://github.com/marckrenn/cc-mvp-prompts>
- [Document the difference between ultrathink and Thinking Mode On/Off](https://github.com/anthropics/claude-code/issues/9072)

### Claude Code Context

> 클로드 코드에 추가된 `/context` 명령어를 실행해보면 context 구성을 확인해 볼 수 있다

![claude-code-context](./agents/claude-code-context.png)

- tool search tool
  - <https://www.anthropic.com/engineering/advanced-tool-use>
  - <https://news.ycombinator.com/item?id=46038047>

## Codex CLI

<https://github.com/openai/codex>

### Codex CLI Prompts

- <https://github.com/openai/codex/tree/main/codex-rs/models-manager>
- <https://github.com/openai/codex/tree/main/codex-rs/prompts/templates>

### Codex CLI plan mode

- <https://github.com/openai/codex/issues/2101>
- <https://github.com/openai/codex/discussions/7355>
- <https://cookbook.openai.com/articles/codex_exec_plans>
- skills 추가하면서 plan skill 내장됨

### Codex CLI tips

- [subagent hacking](https://www.youtube.com/watch?v=5eJqXtevlXg)
- [Codex Best practices](https://developers.openai.com/codex/learn/best-practices)

## opencode

<https://github.com/sst/opencode>

### opencode CLI Prompts

<https://github.com/sst/opencode/tree/dev/packages/opencode/src/session/prompt>

### opencode plugins

- <https://github.com/numman-ali/opencode-openai-codex-auth>

## Kiro

<https://kiro.dev/docs/getting-started/>

### Set Up Steering Files (AGENTS.md ...)

Kiro는 핵심 프로젝트 컨텍스트를 설정하는 세 가지 필수 파일을 자동으로 생성합니다:

- 제품 개요(product.md): 제품의 목적, 목표 사용자, 주요 기능 및 비즈니스 목표를 정의합니다. 이는 Kiro가 기술적 결정의 "이유"를 이해하고 제품 목표에 부합하는 솔루션을 제안하는 데 도움이 됩니다.
- 기술 스택(tech.md): 선택한 프레임워크, 라이브러리, 개발 도구 및 기술적 제약 사항을 문서화합니다. Kiro가 구현을 제안할 때, 다른 대안보다 확립된 스택을 선호합니다.
- 프로젝트 구조(structure.md): 파일 구성, 명명 규칙, 가져오기 패턴 및 아키텍처 결정을 요약합니다. 이를 통해 생성된 코드가 기존 코드베이스에 원활하게 통합될 수 있습니다.

### Build Features with Specs

사양(Specs)은 다음 세 단계를 거쳐 높은 수준의 기능 아이디어를 상세한 구현 계획으로 전환합니다.

- 요구사항(Requirements): EARS 표기법을 사용한 인수 기준을 포함하는 사용자 스토리
- 설계(Design): 기술 아키텍처 및 구현 접근 방식
- 작업(Tasks): 개별적이고 추적 가능한 구현 단계

## security

- <https://github.com/openai/codex-security>
- <https://github.com/vercel-labs/deepsec/>

## multiplexer + agents

- <https://github.com/warpdotdev/warp>
- <https://github.com/manaflow-ai/cmux>
- <https://github.com/muxy-app/muxy>
- <https://github.com/superset-sh/superset>
- <https://github.com/stablyai/orca>
- <https://www.conductor.build/>
- <https://super.engineering/>
