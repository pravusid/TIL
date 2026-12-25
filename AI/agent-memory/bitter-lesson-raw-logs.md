# Agent Memory — 원시 이벤트 로그를 직접 검색하는 방식

## TLDR

- **출처** — Arjun Kumar(Hatchery)의 [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory)(2026-12-02) · [벤치마크 코드](https://github.com/clavia-labs/agent-memory-benchmarks)
- **주제** — 기억을 미리 추출·정리하지 않고 Agent가 이벤트 로그를 SQL과 전문 검색(FTS5)으로 조회하면 전용 기억 시스템을 대체할 수 있는가?
- **결론** — 저자의 실험에서 원시 로그 검색은 5개 벤치마크 대부분에서 전용 시스템과 같거나 더 높은 점수를 냈다. 사전 압축은 미래의 질문을 추측하다가 정보를 잃으므로, 압축을 질문 시점으로 미루자는 주장이다.
- **적용 조건** — SQL을 잘 작성하는 강한 모델일수록 유리하다. 약한 모델에는 Wiki 정리가 여전히 도움이 되고, 지연 시간이 중요한 서비스에는 캐시와 색인이 필요하다.

## 기억 시스템을 나누는 기준

저자는 기억을 “미래의 불확실성을 줄이는 과거의 정보”로 정의한다. 기억 시스템은 세 단계로 나뉜다.

- **Encoding** — 경험에서 정보를 추출해 저장한다.
- **Consolidation** — 저장된 내용을 나중에 찾기 쉽게 다듬는다.
- **Retrieval** — 현재 질문에 필요한 정보를 context로 가져온다.

각 단계는 결과를 보고 다음 행동을 조정하는 closed-loop와, 정해진 규칙대로 실행하는 open-loop로 다시 나뉜다.

| 시스템 | 저장 형태 | Encoding | Consolidation | Retrieval |
| --- | --- | --- | --- | --- |
| Compaction | 요약 | open-loop | 없음 | open-loop |
| Mastra | 날짜별 요약 | open-loop | open-loop | open-loop |
| Mem0 | 개별 사실의 vector | open-loop | 없음 | open-loop(`top_k`) |
| Supermemory | 사실과 시간 그래프 | open-loop | open-loop | open-loop |
| Codex | 요약과 원본 transcript | open-loop | open-loop | 혼합 |
| Letta / Claude | Git 파일 또는 Wiki | closed-loop | open-loop | closed-loop |
| 원시 로그 | 변경하지 않는 이벤트 로그 | 없음(추가만) | 없음 | closed-loop(FTS5 + SQL) |

## 실험 결과

원시 로그 방식은 모든 turn을 그대로 저장하고 Agent에 검색과 읽기 전용 SQL 도구만 준다.

### 비용과 정확도

DolphinBench 600개 과제를 GPT-5.6 Luna로 실행한 결과다. Graphon V1과 Supermemory는 각 팀의 자체 보고값이다.

| 시스템 | 통과율 | 총 실행 비용 |
| --- | ---: | ---: |
| 원시 로그 | 85.7% | $4.73 |
| Graphon V1 | 84.0% | $11.84 |
| Supermemory | 83.0% | $71.18 |
| Mem0 | 70.7% | $96.21 |
| Hindsight | 69.5% | $84.65 |
| Honcho | 68.5% | $142.85 |
| Built-in | 65.7% | $61.48 |

- **LongMemEval V1** — S 94.6%, M 92.2%로 선두라고 보고했다.
- **LongMemEval V2** — 79.8%로 AgentRunbook-C(81.2%)보다 낮다. AgentRunbook-C도 원본 transcript를 `grep`으로 조사하므로 접근 방식은 비슷하다.
- **BEAM** — 100K~10M tokens의 네 구간에서 모두 선두라고 보고했다.

### 모델이 강할수록 커지는 이득

| 모델 | 원시 로그 | 전체 이력을 context에 투입(500K) |
| --- | ---: | ---: |
| GPT-6 Luna | 87.2% · $2.47 | 74.0% · $23.66 |
| GPT-6.1 Terra | 90.5% · $20.32 | 82.8% · $152.22 |
| GPT-6.1 Sol | 93.8% · $36.38 | 91.7% · $309.15 |

GPT-6 Luna에서 GPT-6.1 Sol로 바꿨을 때의 점수 상승폭은 BEAM-100K에서 6.4점, BEAM-10M에서 13.8점이다. 저자는 이력이 길수록 모델 성능 차이가 커진다고 해석한다. 다만 BEAM-500K의 상승폭은 4.9점으로 100K보다 작다.

### Wiki 정리는 약한 모델에 도움이 된다

Continual Learning Bench의 `database_exploration` 40개 episode에서 측정한 평균 reward다.

| 모델 | 기억 없음 | 원시 로그 | 원시 로그 + Wiki | Wiki 효과 |
| --- | ---: | ---: | ---: | ---: |
| Opus 5.5 | 0.422 | 0.768 | 0.757 | -0.011 |
| GPT-6.1 Terra | 0.282 | 0.727 | 0.723 | -0.004 |
| GPT-6.1 Sol | 0.368 | 0.676 | 0.715 | +0.039 |
| GPT-6 Luna | 0.197 | 0.442 | 0.560 | +0.118 |
| Sonnet 5.5 | 0.350 | 0.407 | 0.634 | +0.227 |
| Haiku 5.5 | 0.216 | 0.293 | 0.427 | +0.134 |

GPT-6.1 Sol의 상승폭은 실행 간 편차 안에 있다. 한 과제에서는 schema 변경 뒤 가격 column이 세 개로 늘었다. Sonnet 5.5는 Wiki에 올바른 column이 기록되지 않아 추측으로 오답을 냈다. Opus 5.5는 로그에서 변경 이후 기록을 찾아 DB query 한 번으로 정답을 구했다.

## 제안하는 구조 — 로그 위에 캐시와 색인을 얹는다

매번 로그 전체를 검색하면 지연 시간이 늘어난다. 저자는 원본 로그를 유지한 채 파생 view를 계층으로 쌓자고 제안한다.

| 계층 | 역할 | 탐색 횟수 |
| --- | --- | --- |
| L0 Hot cache | 자주 쓰는 값. 근거 이벤트의 위치를 함께 저장하고, 모순되는 이벤트가 생기면 무효화한다 | 0 |
| L1 Index | 로그 위치를 가리키는 요약과 단서 | 1 |
| L2 Event log | 손실 없는 원본 | 그다음 단계 |

예를 들어 사용자의 거주지와 시간대는 L0에 두고 회의 예약 때 바로 쓴다. 이 구조의 구현과 성능은 이 글에서 검증하지 않았다.

## 해석할 때 주의할 점

- **이해관계** — 저자는 기억 시스템 평가 제품인 Hatchery를 글 끝에서 홍보한다. 수치는 저자 팀의 자체 실험값이다.
- **과제 편향** — 회상 위주의 과제가 많다. 저자도 [[AI/agent-memory/rlm-test-time-retrieval|후속 글]]에서 이 비판을 받아들여 학습 전이 과제를 추가로 실험했다.
- **Prompt 조정** — BEAM-100K의 20개 질문으로 BEAM-100K·500K·1M용 prompt를 조정했다.
- **“SOTA” 범위** — 소개문은 모든 주요 벤치마크에서 SOTA라고 하지만 LongMemEval V2에서는 AgentRunbook-C가 앞선다.
- **Wiki 효과의 차이** — [[AI/agent-memory/components-of-agent-memory|Anthropic 실험]]에서는 Wiki와 원문 검색을 함께 쓰면 53%에서 61%로 올랐다. 그 실험은 내부 문서 35만 건을 종합하는 과제였으므로 이 글의 SQL 과제 결과와 직접 비교할 수 없다.

상위 문서 — [[AI/agent-memory|Agent Memory]]
