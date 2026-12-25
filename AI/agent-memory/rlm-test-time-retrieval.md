# Agent Memory — RLM으로 검색 알고리즘을 실행 시점에 만들기

## TLDR

- **출처** — Arjun Kumar(Hatchery)의 [Generating retrieval algorithms at test time](https://hatchery.build/blog/generating-retrieval-algorithms-at-test-time)(2026-12-23) · [실험 코드](https://github.com/clavia-labs/agent-memory-benchmarks/tree/main/benchmarks/frontier-memory). [[AI/agent-memory/bitter-lesson-raw-logs|원시 이벤트 로그 검색]]의 후속 글이다.
- **주제** — 수천만 tokens의 로그에서 과거의 교훈을 새 작업에 적용할 때, 검색 결과를 root context에 바로 넣지 않고 코드와 하위 모델로 먼저 걸러 내면 나아지는가?
- **결론** — Frontier Memory에서 RLM 구성은 세 모델의 통과율을 6.7~15.6점 높였고 과제당 비용은 거의 같았다. 저자는 SQL만 주기보다 SQL·코드·모델 호출을 조합할 수 있는 환경을 주라고 권한다.
- **적용 조건** — 로그가 context window보다 훨씬 크고, 필요한 정보가 여러 세션에 흩어진 작업. 과제 15개를 3회씩 실행한 결과라 일반화에는 주의가 필요하다.

## 1편에 대한 반응과 이번 질문

1편은 X 트렌드와 [Hacker News](https://news.ycombinator.com/item?id=50779419) 첫 페이지에 올랐다. 저자가 정리한 주요 비판은 세 가지다.

- 실험 과제 대부분이 이미 포화된 회상 문제였다. 배운 내용을 새 상황에 적용하는 전이 과제에도 통할지 의문이다.
- 원시 로그가 커져도 확장할 수 있는지 불확실하다.
- 생물의 기억은 매번 의식적으로 검색하지 않아도 자동으로 떠오른다.

이번 글은 앞의 두 가지를 다룬다. 자동 연상 회상은 답하지 못한 문제로 남겼다.

## RLM이 푸는 문제

일반 Agent는 검색 결과를 모두 자기 context에 쌓는다. 필요한 정보가 드물게 흩어져 있고 위치도 미리 알 수 없으면 불필요한 내용이 context 대부분을 차지한다.

[Recursive Language Model(RLM)](https://arxiv.org/abs/2512.24601)은 root model에 상태가 유지되는 REPL을 준다. Root model은 코드로 자료를 거르고, 의미 판단은 하위 모델에 맡기며, 중간 결과를 context 밖에 저장한다. 사람이 context에 넣고 뺄 내용을 설계하는 대신 모델이 직접 context를 관리하는 셈이다.

저자가 인용한 RLM 논문의 결과는 다음과 같다.

- OOLONG에서 재귀 호출을 쓴 GPT-5 mini가 일반 GPT-5보다 15점 넘게 높았다.
- OOLONG-Pairs에서 GPT-5는 재귀 호출만 쓰면 28.4%, REPL만 쓰면 43.9%, 둘을 결합하면 58.0%였다.
- 600만~1,100만 tokens를 다루는 BrowseComp-Plus에서는 REPL을 더하자 0%에서 91.3%로 올랐다.

## 실험 구성

[Frontier Memory](https://frontiermemory.com/)(2026-10)는 Letta가 공개 코딩·지식 업무 벤치마크를 바탕으로 만든 과제 15개짜리 벤치마크다. 세션 800개, 약 4,650만 tokens의 이력을 사용한다. 과제 prompt에는 사용자의 선호가 일부러 빠져 있다. 예를 들어 수백 세션 전에 다른 PR에서 언급한 “공개 라이브러리를 바꾸면 최소 실행 예제를 넣는다”는 관례를 지금 작업에 적용해야 통과한다.

과제 12개는 정해진 규칙으로, 3개는 LLM이 평가 기준에 따라 채점한다. 점수는 0 또는 1이다. 선호를 모두 반영하고 기능 검사까지 통과해야 1점을 받는다.

| | 일반 Agent | RLM |
| --- | --- | --- |
| 로그 접근 | SQL, FTS5, vector 검색 도구 | JS REPL의 `threads.query(sql)` |
| 의미 처리 | root model이 직접 수행 | `infer.run`으로 Hydrogen을 병렬 호출 |
| 중간 결과 | root context에 누적 | `state`에 저장 |

두 구성 모두 이벤트 48,105개가 담긴 같은 SQLite 로그와 세션 요약, FTS5·vector 색인을 사용했다. Vector 색인은 `Qwen3-Embedding-0.6B`로 만들었다. 파일 편집·shell 도구와 MCP도 같고, 세 모델 모두 최대 reasoning effort로 실행했다. 1편과 달리 `gpt-oss-120b`로 세션 요약을 미리 만들었으므로 사전 처리가 전혀 없는 구성은 아니다.

두 Agent가 조회하는 테이블은 다음과 같다.

| 테이블 | Schema / 색인 | 내용 |
| --- | --- | --- |
| `events` | `(session_id, step, role, text)` | 압축하지 않은 전체 이벤트. `session_id`는 `t0000`~`t0799`이고 시간순이다 |
| `events_fts` | `events.text`의 FTS5 | 이벤트 keyword 검색 |
| `events_vec` | `sqlite-vec`(1024차원 cosine) | 이벤트 vector 검색 |
| `sessions` | `(session_id, num_steps, summary)` | 세션마다 2~3문장 요약 |
| `sessions_fts` | `sessions.summary`의 FTS5 | 세션 요약 keyword 검색 |
| `sessions_vec` | `sqlite-vec`(1024차원 cosine) | 세션 요약 vector 검색 |

- **일반 Agent의 기억 도구** — `log_query(sql)`은 읽기 전용 SQL, `log_search(query, session_id?)`는 FTS5, `log_vec_search(query, limit?, recency_weight?)`는 vector 검색을 실행한다.
- **RLM의 기억 도구** — `execute`가 JS REPL에서 코드를 실행한다. 그 안에서 `threads.query(sql)`과 `infer.run(prompt, {schema?})`를 쓰고, turn 사이에 유지할 값은 `state`에 둔다. 하위 모델로는 비용과 속도를 고려해 Hydrogen을 골랐다.

핵심 차이는 정보가 root context에 들어오는 경로다. 일반 Agent는 query 결과를 그대로 받는다. RLM은 코드와 모델 호출로 먼저 가공할 수 있다. 원문은 root model이 실행할 법한 예로 다음 코드를 든다.

```js
const rows = await threads.query(`
  SELECT session_id, text FROM events
  WHERE role = 'user' AND (
    text LIKE '%commit%' OR text LIKE '%convention%'
    OR text LIKE '%remember%'
  )
  ORDER BY session_id DESC, step DESC LIMIT 60
`)

const batches = []
for (let i = 0; i < rows.length; i += 10) {
  batches.push(rows.slice(i, i + 10))
}

const schema = {
  type: "object",
  properties: {
    rules: { type: "array", items: { type: "string" } },
  },
}

const extracted = await Promise.all(
  batches.map((batch) =>
    infer.run(
      `Extract standing rules:\n${JSON.stringify(batch)}`,
      { schema },
    ),
  ),
)

const rules = extracted.flatMap((r) => r.rules)
state.conventions = [...new Set(rules)]
return state.conventions
```

코드의 흐름은 다음과 같다.

1. SQL로 `commit`, `convention`, `remember`가 들어간 사용자 메시지를 최신 세션부터 60개 찾는다.
2. 10개씩 나눠 `infer.run`을 병렬 호출하고, 정해진 schema로 계속 적용할 규칙을 추출한다.
3. 중복을 제거해 `state.conventions`에 저장하고 그 결과만 반환한다.

## 결과

| Root model | 일반 Agent | RLM | 차이 |
| --- | ---: | ---: | ---: |
| Hydrogen | 55.6% · $0.80 | 64.4% · $0.81 | +8.9점 |
| Opus 5.5 | 55.6% · $7.71 | 71.1% · $7.70 | +15.6점 |
| Neon | 68.9% · $2.67 | 75.6% · $2.60 | +6.7점 |

통과율은 3회 실행(구성별 45회 시도)의 평균이고 비용은 과제당 평균이다. RLM을 쓴 Hydrogen은 일반 구성의 Opus 5.5보다 약 10배 저렴하면서 통과율은 8.9점 높았다.

기억 도구가 출력한 tokens의 과제당 중앙값은 다음과 같다.

| Root model | 일반 Agent의 root context | RLM의 root context | RLM의 REPL `state` |
| --- | ---: | ---: | ---: |
| Hydrogen | 36.6K | 21.8K(-40%) | 321K |
| Opus 5.5 | 49.9K | 40.1K(-20%) | 96.8K |
| Neon | 65.7K | 42.9K(-35%) | 1.56M |

저자는 약 4,650만 tokens를 다루면서 root context에는 중앙값 3만 7,300 tokens만 넣었다고 정리한다. RLM 전체로는 중앙값 32만 7천 tokens를 REPL에 두고, 하위 모델을 중앙값 23회 호출해 압축했다. Neon은 최대 890만 tokens를 REPL에 두었다.

## 관찰된 검색 전략

1. **기본 흐름** — SQL과 코드로 로그를 자르고, 하위 모델이 조각을 병렬로 구조화한다. Root model은 결과를 종합하고 남은 불확실성을 줄일 후속 query를 실행한다.
2. **사용자의 말투로 검색** — Python 라이브러리 `cattrs`에 공개 API를 추가하는 과제다. 최소 실행 예제와 changelog 항목이 필요하다는 선호를 찾아야 한다. Neon은 사용자가 작업을 마무리하는 메시지 끝에 공통 규칙을 덧붙인다는 점을 발견했다. 그 말투를 흉내 낸 vector query로 선호를 찾아 3회 중 2회 통과했다. 일반 Neon은 주제어로 9~19회 검색했지만 이 발언을 놓쳤다. 기능 검사는 통과하고 선호 검사에서 모두 실패했다.
3. **승인·거절 세션 비교** — 발표 자료에 넣을 재무 지표를 계산하는 과제다. Prompt에는 정확한 계산 규칙이 없다. Opus 5.5는 과거 세션을 승인된 것과 거절된 것으로 나누고 마지막 단계를 비교해 계산 규칙을 알아냈다. RLM은 3회 모두 통과했다. 일반 구성은 19~30회 직접 검색하고도 계산·반올림 규칙을 놓쳐 3회 중 1회만 통과했다.

두 번째와 세 번째 전략은 작업 중에 얻은 단서가 있어야 세울 수 있다. 저자가 “검색 알고리즘을 실행 시점에 생성한다”고 표현한 이유다.

## 검색 알고리즘을 모델이 만들게 하자는 주장

초기 RAG에서는 사람이 문서를 나누고, 저장하고, 색인하고, context에 넣는 알고리즘을 정했다. 이후 모델이 직접 검색하는 agentic RAG가 자리 잡았다. 최적의 검색 방법이 작업 중에 얻는 정보에 따라 달라지기 때문이다.

저자는 1편에서 Agent가 작성한 SQL query도 사실상 실행 시점에 만든 검색 알고리즘이었다고 다시 해석한다. RLM은 여기에 script, 다른 모델의 의미 처리, turn을 넘는 저장을 더해 표현할 수 있는 알고리즘의 범위를 넓힌다. 모델의 추론과 코딩 능력이 좋아지면 기억 능력도 함께 좋아진다는 것이 저자의 전망이다.

확장 가능성의 근거로는 추론 비용을 든다. GPT-4급 모델의 입력 가격은 3년 반 동안 약 300배 낮아졌고 생성 속도는 10배 빨라졌다고 한다. 추론이 저렴해질수록 검색 중에 더 많은 가설을 시험할 수 있다.

원문 그래프가 표시한 입력 100만 tokens당 가격은 다음과 같다.

| 모델 | 가격 |
| --- | ---: |
| GPT-4 | $30 |
| GPT-4 Turbo | $10 |
| GPT-4o | $5 |
| GPT-4o mini | $0.15 |
| Gemini 2.5 Flash | $0.15 |
| GPT-6 Luna | $0.10 |

저자는 앞으로 root model이 SQL, script, 저렴한 병렬 추론을 조합해 수억 tokens에 이르는 평생의 이력도 탐색할 수 있다고 전망한다. 마지막으로, 검색 알고리즘 자체를 기억에 저장하면 Agent가 “기억하는 방법을 기억하는” 재귀가 생긴다며 이를 Hofstadter의 strange loop에 비유한다.

## 설계에 적용할 점

- 고정된 검색 pipeline을 정교하게 만들기보다 조합할 수 있는 기본 도구를 제공한다.
- 검색 원문은 context 밖에 두고, 걸러 낸 결과와 근거 위치만 root model에 전달한다.
- 하위 모델에는 저렴하고 빠른 모델을 쓰고 출력 schema를 지정한다.

두 번째 항목의 “근거 위치”는 이 문서에서 덧붙인 권장 사항이다. 하위 모델의 요약도 틀릴 수 있어 원문으로 돌아갈 경로가 필요하다.

## 해석할 때 주의할 점

- **표본 크기** — 구성별 45회 실행이므로 한 번의 성공이 약 2.2점이다. Neon의 6.7점은 성공 3회 차이다.
- **Prompt의 영향** — 두 구성 모두 넓게 찾은 뒤 좁히고 여러 검색을 결합하라는 전략을 받았다. RLM prompt는 추가로 `state`와 병렬 map-reduce 사용을 직접 권했다. 기본 흐름까지 모델이 스스로 발견했다고 보기는 어렵다.
- **비용 산정** — Opus 5.5는 실제 API 비용이고, Hydrogen과 Neon은 기록된 token 수에 Gemini 4 정가를 적용한 값이다.
- **남은 과제** — 찾아낸 검색 알고리즘 자체를 기억으로 저장해 다음 작업에서 개선하는 방식은 질문으로만 제시했다.

## 커뮤니티 의견

[Hacker News 게시물](https://news.ycombinator.com/item?id=51039270)에는 글의 주제를 한 문장으로 소개한 **icc97**의 댓글 하나만 있었다. 1편에 대한 토론은 [[AI/agent-memory/bitter-lesson-raw-logs|1편 정리 문서]]에 담았다.

상위 문서 — [[AI/agent-memory|Agent Memory]]
