# 자료 출처와 수집 방법

URL은 기존 보고서에서 확인한 형태다. 페이지 구조가 바뀌었으면 벤더 사이트나 검색으로 현재 위치를 찾는다.

## 수집 방법

- 웹 문서는 TIL 공통 규칙의 Defuddle·`agent-browser` 규칙을 따른다.
- X 게시물은 로그인 제한이 잦다. `agent-browser`로 시도하고, 실패하면 검색 결과나 공개 syndication으로 본문을 확인한 뒤 확인 범위를 적는다.
- Reddit은 차단되는 경우가 많다. 접근하지 못하면 "확인하지 못함"으로 적는다.
- 차트 수치는 페이지 데이터, 접근성 label, 표를 우선한다. 좌표를 읽은 값은 근사값으로 표시한다.
- 동적 리더보드(Artificial Analysis, Vals AI, CursorBench 등)는 현재 유효한 행과 대체된 행을 구분하고 확인일을 적는다. 요약·행별 데이터·주석이 충돌하면 채택한 값과 근거를 남기고, 해소하지 못한 차이는 명시한다. 미등재 판단은 실제 확인한 표·필터·데이터 범위로 한정한다.
- 2차 요약(GeekNews, X 요약 스레드)의 수치는 원문으로 역추적해 확인한다.

## 초판: 출시 D+0~3

### 벤더 공식 자료

| 벤더 | 자료 | 확인할 내용 |
| --- | --- | --- |
| Anthropic | 출시 발표 (`anthropic.com/news/...`, `anthropic.com/claude-...`) | 공식 벤치마크 표와 측정 조건(effort, fallback, harness, 표준오차), 비용 대비 성능 주장, 고객 사례 |
| Anthropic | 모델 개요·가격 (`platform.claude.com/docs/en/about-claude/models/...`) | 모델 ID, 모달리티, 컨텍스트, 최대 출력, 단가·캐시 단가 |
| Anthropic | [effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort), `prompting-claude-<model>`, [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) | effort 목록·기본값·용도, effort sweep, 재실행 정책 결과, `max_tokens` 권장값 |
| Anthropic | system card, [release notes](https://platform.claude.com/docs/en/release-notes/overview), [Claude Code CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) | safeguard, 정렬, 도구 사용 평가, 기본 모델·effort 변경, API 변경 |
| OpenAI | 출시 발표 (`openai.com/index/...`) | effort별 차트(점수·작업당 비용), 경쟁 모델 비교 조건 |
| OpenAI | 모델 문서 (`developers.openai.com/api/docs/models/<id>`), [latest model guide](https://developers.openai.com/api/docs/guides/latest-model), reasoning guide | 가격과 가격 구간, effort 목록, 캐시 설정 |
| OpenAI | Help Center 사용량 문서, system card | 구독 사용량·Fast mode, alignment 평가 |

### 출시일 전후 독립 평가

| 출처 | 위치 | 확인할 내용 |
| --- | --- | --- |
| Artificial Analysis | `artificialanalysis.ai/models/<slug>`, `/articles/<slug>`, `/evaluations/<name>`, [Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) | Intelligence Index 버전·effort별 점수·작업당 비용·출력 토큰, 구성 평가, fallback 적용 여부 |
| Vals AI | `vals.ai/models/<vendor>_<model-id>`, `vals.ai/benchmarks/<name>` | Vals Index, 도메인 평가, fallback 실패 처리 수치, 과제당 비용·시간 |
| CursorBench | [cursor.com/cursorbench](https://cursor.com/cursorbench) | 버전, effort별 점수·작업당 비용·토큰·단계 |
| ARC Prize | `arcprize.org/results/<model>`, leaderboard | effort별 점수·과제당 비용 |
| Zapier AutomationBench | [zapier.com/benchmarks](https://zapier.com/benchmarks) | release 버전, 점수·과제당 비용, fallback 여부 |
| Agent Arena | [arena.ai/leaderboard/agent](https://arena.ai/leaderboard/agent) | Net Improvement, P50 비용, 신뢰구간 |

### 초기 반응

| 채널 | 방법 | 기록할 내용 |
| --- | --- | --- |
| GeekNews | `news.hada.io` 검색 후 `agent-browser` | 요약 원문 링크, 댓글 |
| Hacker News | `hn.algolia.com` 검색 후 item 페이지 | 점수, 댓글 수, 주요 찬반, 확인일 |
| Lobsters | `lobste.rs/search?q=<모델>&what=stories` 검색 후 story URL에 `.json`을 붙여 조회 | 점수, 댓글 수, 주요 찬반, 확인일 |
| X | 평가자·개발자·벤더 직원 게시물 | 개별 URL, 요지, 확인 범위 |

## 갱신: D+7~14

- 보고서의 `갱신 대기 자료` 항목을 먼저 확인한다.
- 코딩: [DeepSWE](https://deepswe.datacurve.ai/), [VulcanBench](https://www.vulcanbench.com/benchmarks.html), [SlopCodeBench](https://www.scbench.ai/), [Terminal-Bench](https://www.tbench.ai/), [FrontierCode](https://cognition.com/frontiercode), [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/)
- Harness 비교: [OpenBench](https://minghinmatthewlam.github.io/openbench/), [FrontierHarness](https://frontierharness.org/)
- 지식작업·글쓰기: [GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa), Whats_AI(X), [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench)
- 종합: Epoch AI (`epoch.ai/models/<id>`)
- `AI/ai-benchmarks.md`에 등록된 벤치마크 중 작업 유형 표(evaluation-rules.md §2)에 해당하는 항목

## 재계산 이벤트

| 이벤트 | 확인할 자료 | 처리 |
| --- | --- | --- |
| 가격 변경 | 벤더 가격 발표·가격 페이지 | 기존 작업당 비용을 새 단가로 환산하고 추정치로 표시한다 |
| 같은 모델군 신규 모델 | 해당 모델의 초판 자료 | 새 모델의 초판 절차를 먼저 실행한다 |
| 성능 변동 보고 | [MarginLab tracker](https://marginlab.ai/trackers/claude-code/), [AI Stupid Level](https://aistupidlevel.info/), 사용자 분석 | 모델 자체 변경, inference regime 변경, harness·제품 버전 변경을 구분한다 |
