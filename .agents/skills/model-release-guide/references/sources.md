# 자료 출처와 수집 방법

URL은 기존 보고서에서 확인한 형태다. 페이지 구조가 바뀌었으면 벤더 사이트나 검색으로 현재 위치를 찾는다.

## 수집 방법

- 웹 문서는 TIL 공통 규칙의 Defuddle·`agent-browser` 규칙을 따른다.
- X 게시물은 로그인 제한이 잦다. `agent-browser`로 시도하고, 실패하면 검색 결과나 공개 syndication으로 본문을 확인한 뒤 확인 범위를 적는다. 검색 결과로만 확인한 내용은 반응의 요지에만 쓰고 수치에는 쓰지 않는다.
- Reddit은 차단되는 경우가 많다. 접근하지 못하면 "확인하지 못함"으로 적는다.
- 차트 수치는 페이지 데이터, 접근성 label, 표를 우선한다. 좌표를 읽은 값은 근사값으로 표시한다.
- 동적 리더보드(Artificial Analysis, Vals AI, CursorBench 등)는 현재 유효한 행과 대체된 행을 구분하고 확인일을 적는다. 요약·행별 데이터·주석이 충돌하면 채택한 값과 근거를 남기고, 해소하지 못한 차이는 명시한다. 미등재 판단은 실제 확인한 표·필터·데이터 범위로 한정한다.
- 화면이 차단되면 운영자가 직접 공개한 dataset, CSV, 페이지 내장 데이터를 찾는다. CAPTCHA·로그인 차단은 우회하지 않는다. 운영자 배포본도 없으면 확인 실패로 적고, 검색 결과 요약에만 나온 수치는 문서에 쓰지 않는다.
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
| FrontierCode | [cognition.com/frontiercode](https://cognition.com/frontiercode) | 버전, Main·Extended 구분, effort별 점수·작업당 비용 |
| Agent Arena | [arena.ai/leaderboard/agent](https://arena.ai/leaderboard/agent). 차단되면 [공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset) | 공개 지표명과 척도, P50 비용, 95% 구간 |

### 초기 반응

| 채널 | 방법 | 기록할 내용 |
| --- | --- | --- |
| GeekNews | `news.hada.io` 검색 후 `agent-browser` | 요약 원문 링크, 댓글 |
| Hacker News | `hn.algolia.com` 검색 후 item 페이지 | 점수, 댓글 수, 주요 찬반, 확인일 |
| Lobsters | `lobste.rs/search?q=<모델>&what=stories` 검색 후 story URL에 `.json`을 붙여 조회 | 점수, 댓글 수, 주요 찬반, 확인일 |
| X | 평가자·개발자·벤더 직원 게시물 | 개별 URL, 요지, 확인 범위 |

## 갱신

정식 갱신, 조기 갱신, 재확인은 모두 벤더마다 한 번 공식 변경을 확인한다. 가격 페이지, 모델 목록, release notes에서 가격, 기본 effort, 신규 모델을 보고, 바뀐 것이 있으면 아래 재계산 이벤트로 처리한다. 특정 이벤트의 반영만 요청받았으면 이 확인을 생략한다.

조기 갱신은 보고서의 `갱신 대기 자료` 항목만, 재확인은 그중 SKILL.md 2단계의 재확인 대상만 확인한다. 정식 갱신은 아래를 모두 확인한다.

- 보고서의 `갱신 대기 자료` 항목을 먼저 확인한다.
- `출시일 전후 독립 평가` 표의 출처를 현재 버전으로 다시 확인한다.
- `AI/ai-benchmarks.md`의 다음 분류에 있는 항목을 모두 확인한다. 일부 출처만 보고 끝내면 권장을 바꿀 결과를 놓친다.
  - 코딩 에이전트, 터미널 에이전트, Harness 비교, 실무·경제 활동 에이전트, 지식·추론, 글쓰기, Long-context, 보안·안전장치
- 수집 전에 확인할 항목을 근거 표에 먼저 적는다.
- Epoch AI 평가는 모델 페이지(`epoch.ai/models/<id>`)나 공개 데이터(`https://epoch.ai/data/benchmark_data.zip`)로 한 번에 확인한다.

## 재계산 이벤트

이벤트가 영향을 주는 보고서의 `이후 변경` 표에 한 줄을 추가한다.

| 이벤트 | 확인할 자료 | 처리 |
| --- | --- | --- |
| 가격 변경 | 벤더 가격 발표·가격 페이지 | 점수는 다시 수집하지 않는다. 모든 단가가 같은 비율로 바뀌었거나 토큰 구성이 공개됐으면 작업당 비용을 새 단가로 환산해 추정치로 표시한다. 아니면 CSV에서 `구 단가`로 제외한다. 출력이 `계산 불가`이면 규칙 참고값을 `계산 불가(구 단가)`로 적고 기존 권장을 유지한다 |
| 기본 effort 변경 | 모델 문서, release notes, 제품 CHANGELOG | effort를 명시한 측정값은 그대로 두고 다시 계산하지 않는다. 기본 설정으로 측정한 값은 실제 effort를 확인해 표기를 고친다. 운영안, 가이드의 effort 목록·기본값과 구독 절, 호환성 서술에 미치는 영향만 다시 판단한다 |
| 같은 모델군 신규 모델 | 해당 모델의 초판 자료 | 새 모델의 초판을 먼저 실행하고, 대체된 모델은 CSV에서 `이전 세대`로 제외한다 |
| 대기 자료의 신규 공개·정정 | 보고서의 `갱신 대기 자료`에 적힌 출처 | 해당 비교 단위만 다시 계산하고 대기 자료의 상태와 확인일을 고친다 |
| 성능 변동 보고 | [MarginLab tracker](https://marginlab.ai/trackers/claude-code/), [AI Stupid Level](https://aistupidlevel.info/), 사용자 분석 | 모델 자체 변경, inference regime 변경, harness·제품 버전 변경을 구분한다 |
