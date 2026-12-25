# Agent Memory — RLM으로 검색 알고리즘을 실행 시점에 만들기

## TLDR

- **출처** — Arjun Kumar(Hatchery)의 [Generating retrieval algorithms at test time](https://hatchery.build/blog/generating-retrieval-algorithms-at-test-time)(2026-12-23) · [실험 코드](https://github.com/clavia-labs/agent-memory-benchmarks/tree/main/benchmarks/frontier-memory). [[AI/agent-memory/bitter-lesson-raw-logs|원시 이벤트 로그 검색]]의 후속 글이다.
- **주제** — 수천만 tokens의 로그에서 과거의 교훈을 새 작업에 적용할 때, 검색 결과를 root context에 바로 넣지 않고 코드와 하위 모델로 먼저 걸러 내면 나아지는가?
- **결론** — Frontier Memory에서 RLM 구성은 세 모델의 통과율을 6.7~15.6점 높였고 과제당 비용은 거의 같았다. 저자는 SQL만 주기보다 SQL·코드·모델 호출을 조합할 수 있는 환경을 주라고 권한다.
- **적용 조건** — 로그가 context window보다 훨씬 크고, 필요한 정보가 여러 세션에 흩어진 작업. 과제 15개를 3회씩 실행한 결과라 일반화에는 주의가 필요하다.

## RLM이 푸는 문제

일반 Agent는 검색 결과를 모두 자기 context에 쌓는다. 필요한 정보가 드물게 흩어져 있으면 불필요한 내용이 context 대부분을 차지한다.

[Recursive Language Model(RLM)](https://arxiv.org/abs/2512.24601)은 root model에 상태가 유지되는 REPL을 준다. Root model은 코드로 자료를 거르고, 의미 판단은 하위 모델에 맡기며, 중간 결과를 context 밖에 저장한다.

## 실험 구성

[Frontier Memory](https://frontiermemory.com/)는 Letta가 만든 과제 15개짜리 벤치마크다. 세션 800개, 약 4,650만 tokens의 이력을 사용한다. 과제 prompt에는 사용자의 선호가 일부러 빠져 있다. 예를 들어 수백 세션 전에 다른 PR에서 언급한 “공개 라이브러리를 바꾸면 최소 실행 예제를 넣는다”는 관례를 지금 작업에 적용해야 통과한다.

| | 일반 Agent | RLM |
| --- | --- | --- |
| 로그 접근 | SQL, FTS5, vector 검색 도구 | JS REPL의 `threads.query(sql)` |
| 의미 처리 | root model이 직접 수행 | `infer.run`으로 Hydrogen을 병렬 호출 |
| 중간 결과 | root context에 누적 | `state`에 저장 |

두 구성 모두 같은 로그와 세션 요약, FTS5·vector 색인을 사용했다. 1편과 달리 `gpt-oss-120b`로 세션 요약을 미리 만들었으므로 사전 처리가 전혀 없는 구성은 아니다.

## 결과

| Root model | 일반 Agent | RLM | 차이 |
| --- | ---: | ---: | ---: |
| Hydrogen | 55.6% · $0.80 | 64.4% · $0.81 | +8.9점 |
| Opus 5.5 | 55.6% · $7.71 | 71.1% · $7.70 | +15.6점 |
| Neon | 68.9% · $2.67 | 75.6% · $2.60 | +6.7점 |

비용은 과제당 평균이다. RLM을 쓴 Hydrogen은 일반 구성의 Opus 5.5보다 약 10배 저렴하면서 통과율은 8.9점 높았다.

RLM은 root context에 들어가는 기억 관련 tokens를 20~40% 줄였다. 대신 중앙값 32만 7천 tokens를 REPL에 두고, 하위 모델을 중앙값 23회 호출해 압축했다.

## 관찰된 검색 전략

1. **기본 흐름** — SQL과 코드로 로그를 자르고, 하위 모델이 조각을 병렬로 구조화한다. Root model은 결과를 종합하고 남은 불확실성을 줄일 후속 query를 실행한다.
2. **사용자의 말투로 검색** — Neon은 사용자가 작업을 마무리하는 메시지 끝에 공통 규칙을 덧붙인다는 점을 발견했다. 그 말투를 흉내 낸 vector query로 선호를 찾아 3회 중 2회 통과했다. 주제어로 검색한 일반 Neon은 모두 실패했다.
3. **승인·거절 세션 비교** — Opus 5.5는 과거 세션을 승인된 것과 거절된 것으로 나누고 마지막 단계를 비교해 계산 규칙을 알아냈다. RLM은 3회 모두, 일반 구성은 3회 중 1회 통과했다.

두 번째와 세 번째 전략은 작업 중에 얻은 단서가 있어야 세울 수 있다. 저자가 “검색 알고리즘을 실행 시점에 생성한다”고 표현한 이유다.

## 설계에 적용할 점

- 고정된 검색 pipeline을 정교하게 만들기보다 조합할 수 있는 기본 도구를 제공한다.
- 검색 원문은 context 밖에 두고, 걸러 낸 결과와 근거 위치만 root model에 전달한다.
- 하위 모델에는 저렴하고 빠른 모델을 쓰고 출력 schema를 지정한다.

두 번째 항목의 “근거 위치”는 이 문서에서 덧붙인 권장 사항이다. 하위 모델의 요약도 틀릴 수 있어 원문으로 돌아갈 경로가 필요하다.

## 해석할 때 주의할 점

- **표본 크기** — 구성별 45회 실행이므로 한 번의 성공이 약 2.2점이다. Neon의 6.7점은 성공 3회 차이다.
- **Prompt의 영향** — RLM prompt는 `state`와 병렬 map-reduce 사용을 직접 권했다. 기본 흐름까지 모델이 스스로 발견했다고 보기는 어렵다.
- **비용 산정** — Opus 5.5는 실제 API 비용이고, Hydrogen과 Neon은 기록된 token 수에 Gemini 4 정가를 적용한 값이다.
- **남은 과제** — 찾아낸 검색 알고리즘을 저장해 다음 작업에서 개선하는 방식은 질문으로만 제시했다.

상위 문서 — [[AI/agent-memory|Agent Memory]]
