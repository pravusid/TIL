# 장시간 실행하는 Claude Code 세션의 권한과 검증 설계

## TLDR

- 출처는 Lydia Hallie의 [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/)다. 2026-12-16에 발행했으며 Opus 5.5 등 당시 모델과 Claude Code를 다룬다. CLI 버전은 명시하지 않았다.
- 여러 세션을 몇 시간씩 돌릴 때는 사람이 매번 맡던 판단을 어디서 수행할지 정한다. 모델이 구현 방법을 고르고, Claude Code와 실행 환경이 접근을 제한하며, CI와 리뷰가 병합 가능 여부를 확인한다.
- 먼저 한 세션에서 접근 제한과 완료 조건을 검증한다. 특히 cloud에서 실행하는 Project thread에는 저장소의 deny 규칙과 hook이 적용되지 않는다.

## 1. CLAUDE.md에 판단에 필요한 맥락만 남긴다

모델을 바꿀 때마다 `/context`로 지침의 크기를 보고 `/doctor prompt-audit`로 CLAUDE.md와 skill 수정안을 검토한다. 사용자가 승인해야 변경된다.

- 코드에서 읽을 수 있는 디렉터리 설명과 과거 모델의 실수 방지책은 재검토한다. 코드에 드러나지 않는 구형 서비스 의존성과 정확한 테스트 명령은 남긴다.
- 인증 helper를 항상 쓰라고 강조하면 무관한 코드에도 적용할 수 있다. API route에서 만료된 토큰을 갱신하려고 쓴다고 범위와 이유를 적는다.
- 추론 강도는 effort로 정하고, 릴리스처럼 순서가 중요한 절차는 skill로 옮긴다. 포맷처럼 도구가 판정할 규칙은 linter나 hook을 먼저 마련한다. 특정 skill에만 필요한 제약을 전역 deny로 확대하지 않는다.

## 2. 명령 승인과 실행 중 접근을 따로 관리한다

### Auto mode가 판단하는 범위

Auto mode는 프로젝트 파일 읽기·편집 등을 제외한 작업 대부분을 별도 모델이 분류한다. 연속 3회 또는 누적 20회 차단하면 사용자에게 승인을 요청한다. Anthropic이 유료 참가자 1,053명에게 위험한 명령을 의도적으로 제시한 실험에서 사람은 약 14%, 분류기는 89%를 잡았다. 일상적인 세션의 사고 확률은 이 실험으로 알 수 없다. 저자는 운영 인프라 변경을 사람이 확인하라고 권한다.

`/permissions`에서 이전 allow 규칙을 점검한다. 예컨대 `Bash(git push *)`는 강제 push까지 분류 없이 허용할 수 있다. 개인 설정의 `autoMode.classifyAllShell`을 `true`로 두면 모든 shell 명령을 분류한다. `claude -p`에는 `--permission-mode auto`를 직접 지정한다.

`/auto-mode-setup`으로 초안을 만들고 `claude auto-mode critique`로 모호한 규칙을 찾는다. `~/.claude/settings.json`의 `autoMode`에서 신뢰 범위는 `environment`, 허용은 `allow`, 명시적 요청이 필요한 일은 `soft_deny`, 요청해도 거절할 일은 `hard_deny`로 나눈다. 각 목록에서 `"$defaults"`를 빼면 기존 기본값을 대체한다.

### 되돌리기 어려운 작업은 deny 규칙으로 막는다

대화의 금지 지시는 compaction 때 사라질 수 있다. 비밀 노출이나 미커밋 변경 삭제처럼 한 번의 실수로 손실이 생기는 작업은 저장소 루트의 `.claude/settings.json`에서 `permissions.deny`로 제한하고 루트에서 실행한다. Claude Code가 분류 전에 검사한다. 설치한 mod가 승인에 개입하는 환경은 우선순위를 확인한다.

`Read(/.env)`는 루트 파일, `Read(.env)`는 하위 경로까지 대상으로 한다. `.env.production`은 별도 규칙이 필요하다. Bash 규칙은 명령 문자열을 대조하므로 같은 효과를 내는 다른 명령이나 실행 중 의존성이 여는 파일까지 포괄하지 못한다.

### 로컬 sandbox에서 명령의 영향을 제한한다

발행 당시 Linux와 WSL2에서는 먼저 `bubblewrap`과 `socat`을 설치해야 했고, 네이티브 Windows에서는 sandbox를 지원하지 않았다. `/sandbox`를 켜면 테스트가 불러온 의존성에도 파일과 네트워크 제한이 적용된다. 원문 예시에서 `sandbox` 아래 설정을 발췌했다.

| 설정 | 효과 |
|---|---|
| `enabled: true` | shell 명령과 자식 프로세스를 격리한다 |
| `autoAllowBashIfSandboxed: false` | 명령 승인 검사도 유지한다 |
| `allowUnsandboxedCommands: false` | 격리 밖에서 재시도하지 못하게 한다 |
| `failIfUnavailable: true` | 격리할 수 없으면 Claude Code 시작을 막는다 |
| `credentials.envVars`의 `mode: "deny"` | 지정한 환경 변수를 명령 실행 전에 제거한다 |

저자는 악성 코드에 대한 완전한 격리를 보장하지 않는다고 강조한다. 저장소 설정이 개인 설정을 완화할 수 있다. 기본 설정에서는 sandbox 안의 명령도 로컬 파일 대부분을 읽을 수 있다. 일부 데스크톱 세션과 구버전에서는 SSH 키도 기본으로 차단하지 않으므로 `Read(~/.ssh/**)` 규칙을 유지한다. HTTPS 로그인 공유 여부를 확인하고 새 세션에서 빌드와 테스트를 실행한다. 테스트 실행기 전체를 격리 예외로 두지 않는다. Claude 자체 파일 도구, MCP 서버와 hook은 이 sandbox 밖에서 실행된다.

### 장시간 작업은 cloud 환경에서 먼저 재현한다

프로젝트별로 설치 절차와 네트워크 접근 범위를 정한다. 기본값인 `Limited`에서 비공개 코드를 다룰 때는 `Allow package managers`를 끄고 패키지 레지스트리를 포함해 필요한 호스트만 추가한다. `None`을 선택해도 GitHub, 개인 환경의 connector, Claude Code 자체 요청용 Anthropic API, network secret을 지정한 호스트에는 연결할 수 있다.

Claude가 환경 변수를 읽을 수 있으므로 환경 변수에는 설정과 테스트용 값만 넣는다. 실제 API 키는 권한을 최소화해 network secret으로 등록한다. 요청이 실행 환경 밖으로 나간 뒤 키가 추가되므로 Claude가 키 값을 보지 않고 API를 사용할 수 있다. 기본 브랜치를 보호한다. 새 세션에서 기존 테스트 결과가 로컬과 같은지 확인한다.

GitHub App을 연결했다면 브랜치를 push하고 `/remote-env`로 환경을 선택한 뒤 `claude --cloud`로 시작한다. 원격에 브랜치가 없으면 기대한 규칙이 빠질 수 있다. 저장소에 GitHub App이 없으면 `claude --cloud`가 로컬 저장소를 업로드한다. 이때 Git이 추적하는 파일의 미커밋 변경도 포함한다. 개인 설정은 cloud에 전달되지 않는다.

## 3. 완료 조건을 테스트부터 병합까지 유지한다

### 구현 전에 통과 기준을 검토한다

인증 API 교체라면 기존 로그인 유지처럼 겉보기에는 놓치기 쉬운 동작을 소수의 acceptance test로 작성하고 현재 실패 이유를 확인한다. End-to-end는 실제 흐름, property test는 다양한 입력에서의 불변식, differential test는 같은 입력에 대한 신구 구현의 차이를 확인한다. 사람이 검토한 테스트를 먼저 커밋한다.

테스트를 보호하려면 `permissions.deny`에 `Edit(/tests/acceptance/**)`를 추가한다. 로컬 sandbox 설정은 cloud 세션에 전달되지 않으므로 스크립트가 테스트를 바꿀 수 있다. 병합 직전에 `git diff`로 테스트 디렉터리를 처음 검토한 커밋과 비교하고, 병합 후에는 임시로 추가한 deny 규칙을 제거한다.

`.claude/skills/verify/SKILL.md`에 앱을 직접 실행해 변경 경로와 실패해야 할 상황을 시도하고 증거를 남기는 절차를 적는다. 새 clone에서 절차를 따라 보고 `/verify`로 실행한다.

### Stop hook에서 실패를 Claude에 돌려준다

빠른 검사를 `scripts/check.sh`로 모으고 느린 검사는 CI에 둔다. 원문은 hook이 로컬 sandbox 밖에서 실행되므로 cloud에서만 검사하도록 예시를 구성한다.

| Stop hook 종료 코드 | Claude Code의 처리 |
|---|---|
| `0` | 종료를 허용한다 |
| `2` | 종료를 막고 stderr를 Claude에 전달해 수정을 이어간다 |
| `1` 등 그 외 | hook 오류로 취급해 검사 실패 상태에서도 종료할 수 있다 |

테스트가 반환하는 `1`을 hook에서 `2`로 변환하고 검사 출력을 stderr로 보낸다. 이때 stdout이 비어 있고 stderr에 `no such file`이 포함되면 Claude Code가 hook 스크립트 자체가 없다고 오인할 수 있다. 그래서 원문 예시는 `exit 2` 직전에 `echo "Checks failed"`로 stdout에도 메시지를 남긴다.

기본 10분 제한을 넘겨 hook이 취소되면 종료할 수 있다. `/hooks`로 등록을 확인하고 해결할 수 없는 실패를 언제 보고할지도 정한다.

### 모든 PR에서 같은 CI를 실행하고 검사 자체를 보호한다

CI에서 같은 스크립트와 느린 검사를 실행한다. workflow, hook, acceptance test와 판정에 관여하는 설정을 CODEOWNERS에 넣고 브랜치 규칙에서 담당자 승인과 지정한 GitHub Actions 검사 성공을 요구한다. 필수 CI job은 이름으로 지정하고 결과 제공자를 GitHub Actions로 고정한다. GitHub는 건너뛴 job도 성공으로 처리하므로 필수 job은 조건 없이 실행한다. 새 커밋이 들어오면 기존 승인을 취소하도록 설정하고, 실패하는 PR로 실제 병합 차단을 확인한다. 배포용 비밀은 일반 PR 검사에서 분리한다.

### 작성자와 리뷰어, 병합 권한을 분리한다

새 세션이 `/code-review`로 결함을 찾고 작성 세션이 수정한다. `REVIEW.md`에는 피해가 큰 실패와 보고할 기준을 적는다. Code Review와 `/code-review`는 이미 병합된 `REVIEW.md`를 자동으로 읽는다. 리뷰용 GitHub Action은 이 파일을 자동으로 읽지 않는다. 사소한 지적까지 자동 수정하면 검사가 계속 반복된다.

`/autofix-pr`나 `/ship`으로 후속 대응을 맡겨도 병합 여부는 브랜치 규칙이 결정한다. `/ship`은 공개 저장소를 제외하면 미커밋 변경도 함께 커밋하며, 사용자 권한으로 테스트를 실행한다. 먼저 `git status`를 확인하고 병합 권한이 있는 사람을 모두 신뢰할 수 있는 저장소에서만 사용한다. 로컬 세션이 PR에 대응하는 동안에는 기기가 잠자기 모드로 들어가지 않게 하고 같은 브랜치를 유지한다.

저자 팀은 신뢰하는 작성자의 문서 변경은 자동 리뷰와 보안 검사 통과 후 사람 승인 없이, 일반 변경은 1명, 최고 위험 변경은 2명이 검토한다. 위험도는 작성자가 임의로 고르지 않도록 경로별로 정한다. 놓친 결함은 주기적으로 테스트나 lint 규칙으로 옮긴다.

## 4. 한 세션에 여러 작업을 맡긴다

Claude Code Projects의 coordinator가 작업별 thread를 시작하고 진행을 추적한다. 다음은 발행 당시 원문의 환경별 비교를 재구성한 표다.

| 항목 | 로컬 | 단일 저장소 cloud 세션 | cloud Project thread |
|---|---|---|---|
| 루트 CLAUDE.md | 적용 | 적용 | 적용 |
| Auto mode | 기본 | 선택 상태 확인 | 기본 |
| 저장소 deny 규칙과 hook | 적용 | 적용 | 미적용 |
| 저장소 skill | 적용 | 적용 | 대체로 적용 |
| PR의 CI | 적용 | 적용 | 적용 |

단일 저장소 cloud 세션에서도 내장 GitHub 도구는 저장소 deny 규칙과 hook의 적용 밖에 있다. Project thread는 기본 브랜치에서 시작하므로 검사 스크립트와 verify skill을 먼저 병합한다. 모든 thread가 써도 되는 호스트·비밀만 제공하고 계정의 connector도 확인한다.

작업별 목표와 제외 범위, 선행 PR, 제출할 검사 결과를 적는다. 같은 파일을 바꾸는 작업은 순차 실행한다. 동시 실행 수를 프롬프트로 요청해도 강제되지는 않는다. 발행 당시 Projects는 beta, 일정이나 이벤트로 작업을 시작하는 `/schedule`은 research preview였다. 저자는 이 구성을 한 번 검증한 뒤 더 큰 작업으로 넓히길 권한다.
