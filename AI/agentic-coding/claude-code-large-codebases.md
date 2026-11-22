# 대규모 코드베이스에서 Claude Code를 운영하는 방법

> [!abstract] TL;DR
>
> - **출처 URL:** [How Claude Code works in large codebases: Best practices and where to start](https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start)
> - **원문 날짜·기준 버전:** **2026-05-14** 공개된 영문 원문. 별도 문서 버전은 명시되지 않았다.
> - **주제:** 수백만 줄 monorepo, 오래된 legacy system, 여러 repository에 걸친 분산 환경에서 Claude Code를 도입·운영하는 방법.
> - **핵심 결론:** 대규모 코드베이스에서 Claude Code의 성능은 model만큼 harness에 좌우된다. 팀은 작은 계층형 `CLAUDE.md`로 출발점을 제공하고, hooks·skills·plugins·LSP·MCP·subagents를 필요한 순서로 추가하며, 설정을 지속해서 관리해야 한다.
> - **적용 조건:** Git과 일반적인 디렉터리 구조를 사용하고 engineer가 주로 코드를 변경하는 환경에 우선 적용된다. 비전통적 version control, 대규모 binary asset, 비개발자 중심 기여 환경에는 추가 구성이 필요하다.
> - **확인 범위:** Claude Code의 탐색 방식, harness 구성 요소, Anthropic이 관찰한 성공적인 대규모 배포 패턴과 적용 한계를 정리했다.

## 대규모 코드베이스를 탐색하는 방식

Claude Code는 전체 코드베이스를 미리 embedding한 중앙 index에 의존하지 않는다. 개발자의 현재 working tree에서 파일 시스템을 순회하고, 파일을 읽고, `grep`으로 검색하고, 참조를 따라간다. 따라서 활발하게 변경되는 저장소에서도 오래된 index가 삭제·변경 전 코드를 반환하는 문제를 피할 수 있다.

이 agentic search에는 대가가 있다. Claude가 어디서 시작할지 모르면 광범위한 검색으로 context window를 소진한다. 모호한 패턴을 거대한 저장소 전체에서 찾게 하기보다 `CLAUDE.md`, skill, 명확한 디렉터리 구조로 출발점과 탐색 범위를 제공해야 한다.

## Model만큼 harness가 중요하다

Anthropic은 대규모 배포용 harness를 다섯 extension point와 두 보조 capability로 설명한다. 각 요소는 서로 다른 문제를 해결하므로 기본 context부터 구축하고 필요한 기능을 순차적으로 추가한다.

| 구성 요소 | 역할 | 적합한 용도 | 흔한 오용 |
| --- | --- | --- | --- |
| `CLAUDE.md` | session마다 자동으로 읽는 project context | 공통 규칙, 코드베이스 지식 | 재사용 가능한 전문 지식까지 모두 적재 |
| hooks | event에 따라 실행되는 script | 자동 검사, session 학습 반영 | 자동화할 일을 prompt 기억에 의존 |
| skills | 필요할 때만 불러오는 지침 묶음 | 특정 업무의 workflow와 전문 지식 | 모든 내용을 `CLAUDE.md`에 작성 |
| plugins | skills·hooks·MCP 설정을 묶어 배포 | 검증된 구성을 조직 전체에 공유 | 좋은 구성을 개인 지식으로 방치 |
| LSP | symbol 단위 code intelligence | 정의·참조 탐색, typed language | 자동으로 제공된다고 가정 |
| MCP servers | 내부 도구·데이터·API 연결 | 문서, ticket, analytics, 구조화 검색 | 기본 harness보다 먼저 구축 |
| subagents | 별도 context에서 특정 task 수행 | 탐색과 편집 분리, 병렬 작업 | 같은 context에서 탐색과 편집을 혼합 |

권장되는 구축 순서는 다음과 같다.

1. root와 subdirectory의 `CLAUDE.md`로 공통·지역 context를 나눈다.
2. lint·format처럼 결정적으로 실행할 작업과 session 학습을 hooks로 자동화한다.
3. 특정 업무의 전문 지식은 progressive disclosure를 지원하는 skills로 분리한다.
4. 검증된 skills·hooks·MCP 구성을 plugins로 조직에 배포한다.
5. 여러 언어와 거대한 symbol graph를 정확히 탐색하도록 LSP를 연결한다.
6. 기본 환경이 작동한 뒤에 내부 도구와 데이터를 MCP servers로 노출한다.
7. 탐색 결과가 main context를 잠식하지 않도록 read-only subagent와 편집 agent의 역할을 나눈다.

## 성공적인 배포에서 관찰된 세 가지 패턴

### 코드베이스를 탐색 가능하게 만든다

- **`CLAUDE.md`를 작고 계층적으로 유지한다.** root에는 전체 구조와 중요한 함정, pointer만 두고 subdirectory에는 해당 영역의 규칙을 둔다.
- **관련 subdirectory에서 session을 시작한다.** Claude는 상위 디렉터리의 `CLAUDE.md`도 읽으므로 root context를 잃지 않으면서 탐색 범위를 줄일 수 있다.
- **test·lint 명령을 영역별로 제공한다.** 한 service만 바꿨는데 전체 suite를 실행하면 시간과 context가 낭비된다. 다만 의존성이 깊은 compiled-language monorepo에서는 별도 build 구성이 필요할 수 있다.
- **생성물과 third-party code를 제외한다.** `.claude/settings.json`의 `permissions.deny` 등 version-controlled 설정으로 불필요한 파일을 공통 제외한다. 생성기 자체를 개발하는 사람은 local 설정으로 예외를 둔다.
- **디렉터리 구조가 설명하지 못하면 codebase map을 만든다.** 최상위 폴더와 역할을 한 줄씩 설명하고, 규모가 크면 하위 `CLAUDE.md`로 다음 단계 지도를 제공한다.
- **문자열 대신 symbol로 탐색하게 한다.** LSP는 같은 이름의 다른 함수가 섞이는 일을 막고, Claude가 파일을 열기 전에 정의와 참조를 좁힌다.

### 설정을 정기적으로 다시 검토한다

현재 model의 약점을 보완하려고 만든 지침은 다음 model에서 불필요하거나 방해가 될 수 있다. 예를 들어 모든 refactoring을 단일 파일 변경으로 제한하는 규칙은 과거 model에는 도움이 되었어도 coordinated cross-file edit가 가능한 model에는 제약이 된다. 도구에 native 기능이 추가되면 같은 동작을 우회 구현한 hook도 overhead가 된다.

Anthropic은 3~6개월마다 의미 있는 configuration review를 수행하고, 주요 model 공개 뒤 성능 향상이 정체된 것처럼 보일 때도 재검토할 것을 권한다.

### 도입과 관리의 소유자를 정한다

성공적인 조직은 광범위한 사용 권한을 열기 전에 소규모 infrastructure team이나 담당자 한 명이 plugins, MCP, permissions, `CLAUDE.md` 관례를 준비했다. 담당자는 설정을 최신 상태로 유지하고 개인별 성공 사례를 조직 표준으로 전환한다.

규제 산업이나 대규모 조직에서는 승인된 skills, 필수 code review, 제한된 초기 접근 범위를 먼저 정하고 신뢰가 쌓이면 확대한다. Engineering, information security, governance 담당자가 초기부터 함께 요구사항과 rollout roadmap을 정하는 방식이 가장 원활했다.

## 적용 시 주의점

원문의 패턴은 수백만 줄 monorepo, 수십 년 된 legacy system, 여러 repository의 microservices, C·C++·C#·Java·PHP 등 다양한 환경에서 관찰한 일반적인 출발점이다. 그러나 정량 실험이나 모든 환경에 통하는 보장으로 제시된 것은 아니다.

특히 수십만 개 폴더와 수백만 개 파일을 가진 환경, non-Git version control, game engine의 대형 binary asset처럼 일반적인 source tree와 다른 환경에서는 계층형 `CLAUDE.md`만으로 충분하지 않을 수 있다. 각 조직은 기존 build system, ownership, governance에 맞춰 탐색 범위와 extension을 조정해야 한다.
