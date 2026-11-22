---
title: Codex 도구 레퍼런스
tags:
  - AI/gpt
  - codex
  - tools
  - reference
source: https://codex-tool-reference.simonw.chatgpt.site/
checked: 2026-09-07
---

# Codex 도구 레퍼런스

> [!info] TL;DR
> - **출처:** [Codex Tool Reference snapshot](https://codex-tool-reference.simonw.chatgpt.site/)
> - **원문 날짜·전역 버전:** 홈페이지에 별도 날짜나 전역 릴리스 버전은 표기되지 않았다. `control-browser`처럼 개별 본문에 표시된 날짜·버전은 해당 항목에만 적었다.
> - **확인일:** 2026-09-07
> - **주제:** 현재 공개 snapshot에 노출된 Codex callable tool 232개(223 registry + 9 direct session controls)와 44개 main skill 파일의 역할과 연결 관계.
> - **핵심 결론:** **tool은 호출 가능한 endpoint**, **skill은 언제 어떻게 호출할지를 정하는 instruction bundle**이다. 실제 작업에서는 목적과 side effect를 먼저 정하고, 적절한 tool/skill을 조합해야 한다.
> - **적용 조건:** 이 문서는 비공식 공개 snapshot의 확인 범위만 다룬다. 현 세션의 권한·연결 앱·설정에 따라 가용성이 달라지며, 모든 Codex API를 보장하지 않는다.

## 1. 이 문서를 읽는 법

원문은 `232 interfaces`를 도구 레지스트리와 직접적인 세션 제어로 묶고, 별도로 완전한 main skill 페이지 44개를 제공한다. 이 문서는 그중 **non-`mcp_*` prefix 도구 22개**를 상세 요약하고, skill은 [[AI/gpt/codex-tool-reference-skills|Codex skill 레퍼런스]]에서 다룬다. `mcp_*` 계열의 개별 도구 상세는 범위에서 제외했다. 단, 원문이 별도 builtin으로 공개한 `list_mcp_resource_templates`, `list_mcp_resources`, `read_mcp_resource`는 포함한다.

### Tool과 skill의 구분

- **Tool:** 호출 시 입력 schema와 반환값이 있는 실행 surface다. 파일을 바꾸거나 프로세스를 시작하고, 사용자 입력을 받거나, 외부 페이지를 가져오는 등 실제 동작을 수행한다.
- **Skill:** trigger, routing, 품질 기준, handoff, side-effect 경계를 설명하는 재사용 지침 묶음이다. skill 이름 자체가 callable endpoint라는 뜻은 아니다.
- **연결:** 예를 들어 `documents` skill은 `exec_command`나 파일 편집 tool과 함께 쓰일 수 있고, `visualize-data` skill은 chart를 렌더링할 적절한 surface를 선택하도록 안내한다. skill별 자세한 목적과 workflow는 [[AI/gpt/codex-tool-reference-skills|Codex skill 레퍼런스]]에 있다.

## 2. 전체 구조와 선택 원칙

원문은 다음과 같이 묶인다.

1. **Runtime & files:** 실행, 파일 편집, local inspection, 계획.
2. **Sub-agents & coordination:** agent를 만들고 메시지·중단·대기.
3. **Skills:** 사용 가능한 skill을 발견하고 본문을 읽음.
4. **Plugins:** 지원되지만 현재 활성화되지 않은 plugin 설치 제안.
5. **MCP resources:** MCP 서버가 노출한 resource 목록·템플릿·본문 읽기.
6. **Web & live data / Image generation:** 웹 접근과 raster 이미지 생성.

실무 선택은 “무엇을 만들까”보다 먼저 “어떤 실행 surface와 side effect가 필요한가”를 정하는 순서가 안전하다.

- 단발성 local 명령·검사는 `exec_command`; 수정은 `apply_patch`; 이미지 확인은 `view_image`.
- 긴 PTY 프로세스는 `exec_command`의 `session_id`와 `write_stdin`으로 유지한다.
- 현재 세션 안에서 여러 callable tool을 JS로 조합하거나, yield된 작업을 기다릴 때는 `functions.exec`/`functions.wait`를 쓴다.
- 사용자 결정이 필요한 경우 `functions.request_user_input`; 작업 단계 공유는 `update_plan`.
- 병렬·장기 협업이 실제로 필요한 경우에만 `collaboration.*`을 사용한다. agent 수명과 파일 소유권을 명확히 한다.
- 현재 환경의 skill을 확인하려면 `skills__list` → 필요한 package의 `skills__read` 순서로 진행한다.
- 문서·대시보드·pet 등 고수준 작업은 먼저 관련 skill을 읽고, 그 지침에서 지정한 tool과 검증 절차를 따른다.

## 3. Non-`mcp_*` 도구 22개

아래 **원문 계약·제약**은 공개된 설명과 schema를 요약한다. **실무 권장**과 **연결 workflow**, 2·4·5절의 선택·검증 조언은 작성자의 해석이며 원문 API의 추가 의무 조건이 아니다. 반환형이 `unknown` 또는 `any`인 도구는 원문이 구체적인 반환 구조를 보장하지 않는다.

### 3.1 Runtime & files — 8개

#### `apply_patch`

- **목적:** 파일을 patch 형식으로 정밀 편집한다. 원문은 freeform 입력 tool로 정의한다.
- **주요 입력·출력:** patch 문자열을 입력하고 성공/실패 결과를 반환한다. JSON wrapper가 아니라 patch 본문을 직접 전달한다.
- **원문 계약:** FREEFORM 문자열을 전달하며 JSON으로 감싸지 않는다.
- **실무 권장:** 대상 범위와 문맥을 정확히 잡고, 작은 patch 단위로 편집한 뒤 diff와 파일 상태를 확인한다.
- **연결 workflow:** `view_image`·`exec_command`로 현재 상태를 조사 → `apply_patch`로 수정 → `exec_command`로 lint/test와 `git diff --check`를 실행한다.

#### `exec_command`

- **목적:** shell command를 실행하고, 필요하면 계속 살아 있는 process를 다룬다. `tty`를 생략하거나 `false`로 지정하면 plain pipes를 사용하고, `tty: true`일 때만 PTY를 할당한다.
- **주요 입력·출력:** `cmd`, 선택적 `workdir`, `shell`, `tty`, `yield_time_ms`, 출력 예산과 승인 관련 필드를 받는다. 완료 시 exit code와 output을, 장기 실행 시 `session_id`를 반환한다.
- **원문 계약:** `sandbox_permissions`의 기본값은 `use_default`다. `require_escalated`를 사용할 때만 승인 질문인 `justification`과 재사용 승인 prefix인 `prefix_rule`을 지정한다.
- **실무 권장:** 실행 권한·작업 디렉터리를 확인하고, 장기 프로세스는 `session_id`와 종료 결과를 추적한다.
- **연결 workflow:** `exec_command` 시작 → `session_id` 확보 → `write_stdin`으로 입력·polling → 종료 code 확인. 파일 수정은 command 직접 편집보다 `apply_patch`가 재현성이 높다.

#### `functions.exec`

- **목적:** fresh V8 isolate에서 JavaScript를 평가해 여러 callable tool을 조합·오케스트레이션한다.
- **주요 입력·출력:** raw JavaScript source를 받고, 내부에서 전역 `tools` 객체의 tool을 호출한다. Promise 결과를 반환하며, yield되면 cell 식별자를 통해 `functions.wait`로 이어간다.
- **제약:** Node, filesystem, network, console을 직접 사용할 수 없다. 일반 JSON이나 markdown fence로 감싸지 않는 raw source여야 한다.
- **연결 workflow:** 단일 tool 호출보다 조합이 이득일 때 `functions.exec` → 즉시 결과 또는 yielded cell → `functions.wait`; shell이 필요하면 `exec_command`로 분리한다.

#### `functions.request_user_input`

- **목적:** 답을 좌우하는 짧은 추가 정보나 선호를 최대 세 질문으로 수집한다.
- **주요 입력·출력:** 각 질문의 `header`, `id`, 질문문, 옵션의 `label`·`description` 배열을 입력한다. 사용자 선택/응답을 반환한다.
- **원문 제약:** Default 또는 Plan mode에서만 사용할 수 있고 1~3개의 짧은 질문으로 제한한다.
- **실무 권장:** 이미 충분히 명확한 요청에는 불필요한 질문을 추가하지 않는다.
- **연결 workflow:** 불확실성이 결과를 바꾸는지 판단 → `functions.request_user_input` → 응답을 받아 다음 tool/skill 선택. 단순 사실 확인이나 불필요한 A/B 질문은 피한다.

#### `functions.wait`

- **목적:** `functions.exec`가 yield한 cell을 기다리거나 중단한다.
- **주요 입력·출력:** `cell_id`, 선택적 `yield_time_ms`, `max_tokens`, `terminate`를 받아 새 출력 또는 최종 결과를 반환한다.
- **제약:** 먼저 `functions.exec`가 “Script running with cell ID …”를 반환한 경우에만 사용한다. 독립적인 대기 tool이나 `exec_command` session 대체재가 아니다.
- **연결 workflow:** `functions.exec` → cell ID → `functions.wait` 반복 → 완료 결과 수집. 중단이 필요하면 `terminate: true`를 사용한다.

#### `update_plan`

- **목적:** 작업 계획과 진행 상태를 세션에 공유한다.
- **주요 입력·출력:** `explanation`과 `step`·`status` 배열(`pending`, `in_progress`, `completed`)을 입력한다. 계획 갱신 결과를 반환한다.
- **제약:** 한 번에 `in_progress`인 단계는 최대 하나다. 계획은 실행 자체가 아니며, 실제 변경·검증 tool을 대신하지 않는다.
- **연결 workflow:** 큰 작업을 단계로 분해 → 첫 단계만 `in_progress` → 각 단계 완료 후 상태 갱신 → 마지막 검증 단계에서 `completed` 처리.

#### `view_image`

- **목적:** local image를 읽어 시각적으로 검사한다.
- **주요 입력·출력:** 이미지 `path`와 선택적 `detail`(`high`/`original`)을 받고, 이미지 data URL과 detail을 반환한다.
- **제약:** local filesystem에 이미 존재하는 이미지용이며 이미지 생성·편집 tool이 아니다. 문서·슬라이드·차트 QA에서 실제 결과를 확인할 때 사용한다.
- **연결 workflow:** artifact를 render/export → `view_image`로 inspect → clipping·overlap·색상·가독성 문제를 수정 → 다시 render한다.

#### `write_stdin`

- **목적:** 실행 중인 `exec_command`의 unified exec session에 문자 입력을 보내거나 상태를 polling한다. session이 반드시 PTY인 것은 아니다.
- **주요 입력·출력:** `session_id`, 선택적 `chars`, `yield_time_ms`, `max_output_tokens`를 입력하고 최신 output·exit code·session 상태를 반환한다.
- **제약:** 유효한 unified exec session이 먼저 있어야 한다. session이 끝난 뒤 재사용할 수 없고, 빈 `chars`는 입력이 아니라 polling으로 해석된다.
- **연결 workflow:** `exec_command`가 반환한 `session_id`를 보관 → `write_stdin`으로 대화형 입력/대기 → 종료와 exit code를 확인한다.

### 3.2 Sub-agents & coordination — 6개

#### `collaboration.followup_task`

- **목적:** 이미 존재하는 non-root agent에 후속 작업을 전달하고 idle이면 turn을 시작한다.
- **주요 입력·출력:** `target`과 `message`를 입력한다. 메시지 전달 또는 turn trigger 결과를 반환한다.
- **원문 계약:** 기존 non-root agent를 대상으로 하며, 실행 중인 agent에는 sampling 중 message boundary 또는 진행 중인 tool 호출 완료 후 전달한다.
- **실무 권장:** 동일 파일을 동시에 편집하지 않도록 소유권을 조정한다.
- **연결 workflow:** `collaboration.spawn_agent`로 만든 agent의 산출물을 확인 → 추가 수정·검증을 `followup_task`로 전달 → 필요하면 `wait_agent`로 결과를 받는다.

#### `collaboration.interrupt_agent`

- **목적:** 특정 agent의 현재 turn을 중단하되 agent 자체는 계속 사용 가능하게 둔다.
- **주요 입력·출력:** `target`을 입력하고 이전 상태를 반환한다.
- **원문 계약:** 현재 turn을 중단하고 이전 상태를 반환한다. agent는 이후 메시지와 후속 작업에 계속 사용할 수 있다.
- **실무 권장:** 원문은 파일 rollback이나 프로세스 정리를 보장하지 않으므로 부분 산출물·프로세스·lock 상태를 별도로 확인한다.
- **연결 workflow:** 위험한 loop나 중복 작업 감지 → `interrupt_agent` → 현재 파일·상태 검토 → 후속 turn 또는 수동 정리.

#### `collaboration.list_agents`

- **목적:** 현재 root thread tree의 live agent 목록과 상태를 조회한다.
- **주요 입력·출력:** 선택적 `path_prefix`로 범위를 좁히고 agent 상태/경로 정보를 반환한다.
- **실무 권장:** 목록 조회를 작업 완료의 증거로 삼지 말고 해당 agent의 결과와 산출물을 확인한다.
- **연결 workflow:** 협업 전 `list_agents`로 중복을 확인 → 필요한 경우 `followup_task`/`send_message` → `wait_agent`로 완료 통지를 기다린다.

#### `collaboration.send_message`

- **목적:** 기존 agent에 메시지를 전달하되 새 turn은 시작하지 않는다.
- **주요 입력·출력:** `target`과 `message`를 입력하고 전달 결과를 반환한다.
- **원문 계약:** 메시지는 신속하게 전달하지만 새 turn을 시작하지 않는다. idle agent에 후속 작업을 시작하려면 `followup_task`를 사용한다.
- **실무 권장:** 메시지에 파일 소유권·검증 기준·중단 조건을 명확히 쓴다.
- **연결 workflow:** 실행 중인 agent에 짧은 보정·주의를 보낼 때 `send_message`; 실제 후속 수행이 필요하면 `followup_task`로 전환한다.

#### `collaboration.spawn_agent`

- **목적:** 별도 agent turn을 만들어 병렬 조사·구현·검토를 수행한다.
- **주요 입력·출력:** `task_name`, `message`, 선택적 `model`, `reasoning_effort`, `fork_turns`를 입력하고 새 agent 정보를 반환한다.
- **원문 계약:** 새 agent는 같은 tool과 공유 filesystem 접근 권한을 가지며 자체 subagent도 생성할 수 있다.
- **실무 권장:** 변경 범위와 owner를 사전에 정하고, 충돌·검토 비용이 커지지 않도록 필요한 작업만 분리한다.
- **연결 workflow:** 독립적인 작업만 명시 → `spawn_agent` → `list_agents`로 상태 확인 → `wait_agent`; 같은 문서를 여러 agent가 동시에 쓰지 않는다.

#### `collaboration.wait_agent`

- **목적:** live agent의 mailbox 업데이트·완료 알림을 기다린다.
- **주요 입력·출력:** 선택적 `timeout_ms`를 받고 메시지나 final-status notification을 반환한다.
- **원문 계약:** live agent의 queued message와 final-status notification을 기다리며, 새 사용자 입력이 현재 turn에 전달돼도 대기가 일찍 끝날 수 있다.
- **실무 권장:** 대기 종료를 모든 agent의 성공으로 해석하지 말고 산출물과 diff를 직접 확인한다.
- **연결 workflow:** `spawn_agent`/`followup_task` → `wait_agent` → 결과·파일 검증 → 필요 시 `send_message` 또는 follow-up.

### 3.3 Skills discovery — 2개

#### `skills__list`

- **목적:** authority가 소유한 사용 가능 skill 목록을 조회한다.
- **주요 입력·출력:** `authority`(`orchestrator` 또는 `executor`)와 선택적 `cursor`를 받고 skill의 authority, package, 이름, 설명, main resource, 다음 cursor를 반환한다.
- **제약:** 목록만으로 skill 본문이나 bundled resource를 읽은 것은 아니다. 페이지가 여러 개면 반환된 `next_cursor`를 이어 사용한다.
- **연결 workflow:** 작업 목적에 맞는 skill 후보 탐색 → `skills__list` → package 선택 → `skills__read`로 본문을 읽고 지침을 적용한다.

#### `skills__read`

- **목적:** 선택한 skill의 `SKILL.md` 또는 지정 resource 한 페이지를 읽는다.
- **주요 입력·출력:** `package`, 선택적 완전한 `resource`, `cursor`를 입력하고 resource 식별자·본문·skill root·다음 cursor를 반환한다.
- **원문 계약:** 반환된 package를 그대로 사용하고, 다른 파일은 완전한 `skill://` resource 식별자로 지정한다. `next_cursor`를 `cursor`로 넘기면 캐시된 같은 snapshot을 이어 읽고, 생략하면 다시 읽는다. executor-backed skill의 `skill_root`는 해당 filesystem의 절대경로다.
- **연결 workflow:** `skills__list`에서 package 확보 → `skills__read`로 main definition 확인 → 필요할 때만 linked resource를 추가로 읽고 실행한다.

### 3.4 Plugins — 1개

#### `request_plugin_install`

- **목적:** 현재 활성 tool에 없지만 지원 목록에 있는 recommended plugin의 설치를 제안한다.
- **주요 입력·출력:** `plugin_id`와 한 줄 `suggest_reason`을 입력하고 설치 제안 결과를 반환한다.
- **원문 제약:** 사용자가 특정 plugin 사용을 명시했고, tool search가 소진됐으며, plugin이 `recommended_plugins`에 있을 때만 사용한다. 인접 기능 추천이나 막연한 유용성 판단으로 호출하지 않으며, **다른 도구와 병렬로 호출하지 않는다**.
- **연결 workflow:** 현재 tool·skill 검색 → 명시 요청·recommended 목록·미가용 조건 모두 확인 → `request_plugin_install` → 설치/승인 결과에 따라 원래 workflow를 재개한다.

### 3.5 MCP resources — 3개

#### `list_mcp_resource_templates`

- **목적:** MCP 서버가 제공하는 parameterized resource template을 나열한다.
- **주요 입력·출력:** 선택적 `server`, `cursor`를 받고 template 목록과 다음 cursor를 반환한다.
- **실무 권장:** template은 resource 형태를 찾는 discovery 자료로 사용한다. template에서 URI를 구성했다는 이유만으로 읽기 조건을 충족했다고 보지 않는다.
- **연결 workflow:** `list_mcp_resource_templates`로 형태 확인 → `list_mcp_resources`에서 실제 URI 확인 → 확인된 URI만 `read_mcp_resource`에 전달한다.

#### `list_mcp_resources`

- **목적:** MCP 서버가 노출한 실제 resource를 나열한다.
- **주요 입력·출력:** 선택적 `server`, `cursor`를 입력하고 resource URI와 metadata, 다음 cursor를 반환한다.
- **실무 권장:** resource가 노출됐다는 사실을 임의 접근·변경의 승인으로 해석하지 않는다. 다음 읽기 단계에서는 목록의 server와 URI를 사용한다.
- **연결 workflow:** `list_mcp_resources`로 URI 확인 → 필요하면 `read_mcp_resource`로 특정 resource를 읽는다.

#### `read_mcp_resource`

- **목적:** MCP 서버의 확인된 URI에서 특정 resource를 읽는다.
- **주요 입력·출력:** `server`와 `uri`를 입력하고 resource 본문/결과를 반환한다.
- **원문 제약:** `server`는 `list_mcp_resources`의 `server` 필드와 일치해야 하며, `uri`는 반드시 `list_mcp_resources`가 반환한 URI 중 하나여야 한다.
- **연결 workflow:** `list_mcp_resources` → 반환된 server/URI 선택 → `read_mcp_resource` → 결과를 해당 skill 또는 분석에 전달한다. template 탐색만으로 이 선행 조건을 대체할 수 없다.

### 3.6 Web & live data — 1개

#### `web__run`

- **목적:** 검색, 페이지 open/click/find, image query, finance·weather·sports·time 등 인터넷 기반 조회를 수행한다.
- **주요 입력·출력:** `search_query`, `open`, `find`, `click`, `image_query`, 도메인별 live-data 배열, `response_length`를 조합해 받고 결과와 citation reference를 반환한다.
- **원문 제약:** 한 호출의 `search_query`는 최대 4개이며, 4개일 때 `response_length`는 `medium` 또는 `long`이어야 한다. 결과 인용은 주장을 직접 지지하는 URL을 사용하며 내부 reference ID를 최종 응답에 노출하지 않는다.
- **실무 권장:** 민감한 작업·인증·삭제의 권한 판단은 일반 정보 조회와 구분한다.
- **연결 workflow:** `skills__read`로 관련 skill의 source 규칙 확인 → `web__run` 검색/열기 → 필요한 본문을 교차 확인 → 결과에 직접 링크를 붙인다. Browser가 필요한 경우에도 `control-browser` skill의 우선순위를 따른다.

### 3.7 Image generation — 1개

#### `image_gen__imagegen`

- **목적:** 설명에서 새 raster 이미지를 만들거나 기존 이미지에 지시한 편집을 적용한다.
- **주요 입력·출력:** `prompt`와, 편집 시 `referenced_image_paths` 또는 대화 이미지 수를 지정하는 `num_last_images_to_include` 중 하나를 입력한다. 생성 결과/이미지 artifact를 반환한다.
- **원문 제약:** 새 생성에는 두 이미지 참조 옵션을 생략하고, 편집에는 두 방식 중 하나만 사용한다. local 이미지를 아직 보지 않았다면 먼저 `view_image`로 확인한다.
- **실무 권장:** raster 생성이 적합한지 `imagegen` skill의 선택 기준과 함께 판단한다. SVG·HTML·vector가 더 적합한 작업을 배제하는 기준은 tool schema가 아니라 해당 skill에서 다룬다.
- **연결 workflow:** `imagegen` skill의 generate/edit intent와 input image 역할 결정 → `image_gen__imagegen` → 결과를 inspect하고 필요한 경우 제한적으로 반복한다. `answers-images`는 검색 이미지, `visualize`는 대화형 visual이므로 구분한다.

## 4. 세 가지 실행 수명주기 비교

| surface | 시작 | 진행/대기 | 종료·검증 | 적합한 경우 |
|---|---|---|---|---|
| `exec_command` session | 기본 plain pipes, `tty: true`일 때만 PTY로 shell command 실행 | 반환된 `session_id`에 `write_stdin` 입력·polling | exit code와 마지막 output 확인; process가 끝난 뒤 session은 재사용하지 않음 | shell, CLI, 장기 프로세스, 대화형 프로그램 |
| `functions.exec` cell | fresh V8 isolate에서 raw JS 실행 | nested `tools` 호출; yielded cell은 `functions.wait`로 재개 | Promise 결과 또는 wait의 최종 결과; Node/fs/network 직접 사용 불가 | 여러 callable tool 조합, 조건부 오케스트레이션 |
| `collaboration` agent | `spawn_agent`로 별도 turn 생성 | `send_message`/`followup_task`, 상태는 `list_agents`, 결과는 `wait_agent` | agent 결과뿐 아니라 공유 worktree diff와 산출물을 직접 검토 | 독립적으로 분리 가능한 조사·구현·검토 |

세 surface는 서로 대체 관계가 아니다. shell process가 필요한데 `functions.exec`를 고르거나, 짧은 patch에 agent를 만들면 불필요한 복잡성이 생긴다. 반대로 장기 분석을 한 turn에 몰아넣거나 여러 agent가 같은 파일을 쓰면 수명·소유권 문제가 생긴다.

## 5. 실무 선택 기준

1. **변경의 위치:** local 파일이면 `exec_command`로 inspect하고 `apply_patch`로 편집한다. 결과가 이미지면 `view_image`로 시각 QA한다.
2. **대기 단위:** OS process는 `session_id`/`write_stdin`; tool orchestration은 cell/`functions.wait`; 독립 작업은 agent/mailbox를 사용한다.
3. **사용자 의사결정:** 결과가 선호·범위에 따라 달라질 때만 `functions.request_user_input`을 호출하고, 이미 충분한 요구에는 질문을 추가하지 않는다.
4. **고수준 품질 규칙:** 문서·PDF·presentation·spreadsheet·Sites·Data Analytics는 [[AI/gpt/codex-tool-reference-skills|Codex skill 레퍼런스]]에서 먼저 해당 skill의 routing과 QA gate를 찾는다.
5. **외부 정보:** web 조회는 필요한 주장과 직접 연결되는 URL을 남긴다. Browser·plugin·연결 app은 권한과 side effect를 먼저 점검한다.
6. **생성 vs 편집:** 새 raster 생성·편집은 `image_gen__imagegen`, 기존 local 결과 검사는 `view_image`; vector/code-native 작업에는 image generation을 억지로 쓰지 않는다.
7. **병렬화 기준:** 서로 다른 파일·명확한 소유권·독립 검증이 있을 때만 agent를 병렬로 쓴다. 같은 파일의 writer는 하나로 유지한다.

## 6. 확인 범위와 한계

- 이 문서는 [홈페이지 snapshot](https://codex-tool-reference.simonw.chatgpt.site/)과 `/tmp/codex-tools-non-mcp.md`에 저장된 tool 원문을 2026-09-07에 확인해 요약한 것이다. 원문 API 선언을 전부 전재하지 않고 입력·출력·계약을 요약했으며, 작성자가 추가한 해석은 실무 권장과 연결 workflow로 구분했다.
- 홈페이지는 223 registry tool과 9 direct session control, 총 232 interface라고 소개하며 44개 main skill 파일을 제공한다. 그러나 실제 현 세션에서 무엇이 callable인지는 permission, connected app, plugin, mode에 따라 달라질 수 있다.
- `mcp_*` prefix tool의 상세 API는 범위에서 제외했다. 여기에는 별도 resource discovery builtin 3개만 원문에 공개된 수준으로 포함했다.
- 공개 snapshot은 비공식 문서이며, Codex의 모든 제품·현 세션 API·미래 변경을 보장하지 않는다. 본문에 표시되지 않은 release date/version은 추정하지 않았다.
- skill 본문에 링크된 `scripts/`, `references/`, `assets/` 및 실제 connector backend는 이 문서의 확인 대상이 아니다. 따라서 해당 번들 파일의 세부 계약은 원문 main skill이 명시한 범위를 넘어서 주장하지 않는다.
- 이 문서는 source 자체의 지시문을 현재 agent 규칙으로 채택하지 않는다. 여기서는 출처를 분석·요약했을 뿐이며, 실제 작업에서는 현재 세션의 시스템·프로젝트 지침이 우선한다.

## 7. 관련 문서

- [[AI/gpt/codex-tool-reference-skills|Codex skill 레퍼런스]] — 44개 skill의 목적, 발동 조건, workflow, 제약과 원문 링크.
- [원문 홈페이지](https://codex-tool-reference.simonw.chatgpt.site/) — 원문 목록과 공개된 tool/skill 설명.
