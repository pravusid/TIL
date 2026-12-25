# Agent Memory — 원시 이벤트 로그를 직접 검색하는 방식

## TLDR

- **출처** — Arjun Kumar(Hatchery)의 [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory)(2026-12-02) · [벤치마크 코드](https://github.com/clavia-labs/agent-memory-benchmarks)
- **주제** — 기억을 미리 추출·정리하지 않고 Agent가 이벤트 로그를 SQL과 전문 검색(FTS5)으로 조회하면 전용 기억 시스템을 대체할 수 있는가?
- **결론** — 저자의 실험에서 원시 로그 검색은 5개 벤치마크 대부분에서 전용 시스템과 같거나 더 높은 점수를 냈다. 사전 압축은 미래의 질문을 추측하다가 정보를 잃으므로, 압축을 질문 시점으로 미루자는 주장이다.
- **적용 조건** — SQL을 잘 작성하는 강한 모델일수록 유리하다. 약한 모델에는 Wiki 정리가 여전히 도움이 되고, 지연 시간이 중요한 서비스에는 캐시와 색인이 필요하다.

## 문제의식

저자는 기억을 잃는 영화 *Memento*의 주인공에 모델을 빗댄다. 모델은 훈련 시점에 지식이 고정되고 장기 기억을 만들지 못하므로, 세션을 넘어 맥락을 유지하려면 별도의 기억 시스템이 필요하다. 질문은 여기에 얼마나 많은 설계가 필요한가다.

Richard Sutton의 [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)은 탐색과 학습 같은 일반적인 방법이 사람의 도메인 지식으로 만든 시스템을 앞선다고 주장한다. 저자는 Agent 기억에서도 같은 결과를 얻었다고 말한다.

## 기억 시스템을 나누는 기준

저자는 기억을 “미래의 불확실성을 줄이는 과거의 정보”로 정의한다. 기억 시스템은 세 단계로 나뉜다.

- **Encoding** — 경험에서 정보를 추출해 저장한다. 미래의 질문을 모르는 상태에서 무엇을 남길지 정한다.
- **Consolidation** — 저장된 내용을 나중에 찾기 쉽게 다듬는다. 이때도 미래의 질문은 알 수 없다.
- **Retrieval** — 현재 질문에 필요한 정보를 context로 가져온다. 이 단계에서는 질문을 알고 있다.

저자는 제어 이론을 빌려 각 단계를 다시 둘로 나눈다. Closed-loop는 행동의 결과를 측정하고 오류를 줄이도록 다음 입력을 조정한다. Open-loop는 피드백 없이 정해진 명령과 모델대로 실행한다. 여기서 제어기는 harness나 Agent, 제어 대상은 기억 시스템이다.

### 단계별 방식

- **Encoding** — Open-loop 시스템은 사람이 정한 조건과 도메인 모델에 따라 저장한다. Closed-loop 시스템은 Agent가 tool 호출로 기억을 갱신하지만, turn 안에서 추론을 더 하므로 비용과 지연 시간이 일정하지 않다. Claude, Codex, Letta는 지연 시간이 중요한 작업 중에는 조금씩 갱신하고, 유휴 시간에 깊은 정리를 하는 혼합 방식을 쓴다.
- **Consolidation** — Letta의 sleep-time compute와 Anthropic의 Dreaming처럼 유휴 시간에 기존 기억과 과거 로그를 읽어 저장소를 다듬는다.
- **Retrieval** — Open-loop 시스템은 harness가 검색 결과나 요약을 넣어 준다. Closed-loop 시스템은 Agent가 충분한 정보를 얻을 때까지 스스로 다시 검색한다.

### 시스템 비교

| 시스템 | 저장 형태 | Encoding | Consolidation | Retrieval |
| --- | --- | --- | --- | --- |
| Compaction | 요약 | open-loop | 없음 | open-loop |
| Mastra | 날짜별 요약 | open-loop | open-loop | open-loop |
| Mem0 | 개별 사실의 vector | open-loop | 없음 | open-loop(`top_k`) |
| Supermemory | 사실과 시간 그래프 | open-loop | open-loop | open-loop |
| Codex | 요약과 원본 transcript | open-loop | open-loop | 혼합 |
| Letta / Claude | Git 파일 또는 Wiki | closed-loop | open-loop | closed-loop |
| 원시 로그 | 변경하지 않는 이벤트 로그 | 없음(추가만) | 없음 | closed-loop(FTS5 + SQL) |

- **Compaction** — Context window가 차면 오래된 turn을 목표와 관련된 요약으로 바꾸고 최근 대화만 남긴다. 저자는 이것도 encoding의 한 형태로 본다.
- **Supermemory** — 기본적으로 여러 turn을 묶어 비동기로 처리하고, 추출한 사실을 시간 그래프에 저장한다.
- **Mem0** — 새 turn마다 추출 모델이 개별 사실을 뽑아 vector로 저장하고, 질문과 가까운 `top_k`개를 context에 넣는다.
- **Codex** — 유휴 세션을 Markdown으로 요약해 원본 transcript와 연결한다. 사용자 정보와 세션 요약 색인을 담은 파일은 항상 불러오고, 세부 내용은 필요할 때 읽는다.
- **Letta** — Git으로 관리하는 파일을 shell 도구로 조회한다. `/system` 아래 파일을 고치면 system prompt도 바뀐다.
- **Closed-loop consolidation** — 저자는 기억 저장소의 변형을 여러 개 만들고 과거 시점에서 재생해, 오류가 가장 적은 것을 채택하는 방식을 예로 든다. 표의 시스템 중 이 방식을 쓰는 것은 없다.

## 실험 구성

원시 로그 방식은 모든 turn을 그대로 저장하고 Agent에 검색과 읽기 전용 SQL 도구만 준다. 사전 추출과 정리는 하지 않는다.

- **여러 세션을 다루는 과제** — `sessions_list`, `sessions_search`(FTS5), `sessions_read`(원문 구간 읽기), `sessions_query`(SQL)를 제공한다.
- **한 세션을 다루는 과제** — `describe`(이벤트 종류와 schema 확인), `search`(FTS5), `query`(SQL)를 제공한다.
- **Wiki를 더한 구성** — 과제가 끝날 때마다 Dreaming Agent가 이벤트 로그와 피드백을 읽고 Wiki를 갱신한다. 작업 Agent는 Wiki를 읽고, 나중에 다시 볼 이벤트에 메모를 붙일 수 있다.

Wiki 구성의 도구는 다음과 같다.

| 도구 | 사용자 | 역할 |
| --- | --- | --- |
| `wiki_list` | 둘 다 | 페이지 제목과 요약 목록 |
| `wiki_read` | 둘 다 | 페이지, 링크, 원본 이벤트 인용 읽기 |
| `wiki_search` | 둘 다 | FTS5로 페이지 검색 |
| `wiki_links` | 둘 다 | 나가는 링크와 역링크 탐색 |
| `wiki_note` | 작업 Agent | 이벤트에 Dreaming Agent가 볼 메모 붙이기 |
| `wiki_notes` | Dreaming Agent | 일정 구간의 메모 읽기 |
| `wiki_write` | Dreaming Agent | 링크와 이벤트 인용이 있는 페이지 작성·교체 |
| `wiki_set_index` | Dreaming Agent | context에 넣을 최상위 주제 목록 지정 |

모델 성능의 영향은 GPT-6 Luna, GPT-6.1 Terra, GPT-6.1 Sol로 비교했다. Continual Learning Bench에는 Anthropic 결과와 비교하려고 Haiku 5.5, Sonnet 5.5, Opus 5.5를 더했다.

벤치마크는 과거 정보를 그대로 찾는 회상(recall)과 배운 규칙을 새 상황에 적용하는 전이(transfer)로 나눈다.

| 벤치마크 | 이력 | 평가 대상 |
| --- | --- | --- |
| DolphinBench | 대화 약 50만 tokens, 과제 600개 | 회상과 선호 전이 |
| LongMemEval V1 | 여러 세션의 대화. S 약 11만 5천·M 약 150만 tokens, 각 500문제 | 사건 회상 |
| LongMemEval V2 | 웹·업무 작업 이력. Small 451문제 | 지식과 절차 회상 |
| BEAM | 긴 대화 100K~10M tokens | 장기 회상 |
| Continual Learning Bench | SQL 작업 40개 episode | 세션 간 전이 |

DolphinBench에서는 2023년에 스치듯 말한 “일찍 나오면 아직 Blue Bottle에 간다”를 바탕으로, 2026년에 “일찍 나왔으니 라테를 주문해 줘”라는 요청의 매장을 골라야 한다. Continual Learning Bench의 한 예에서 GPT-6.1 Terra는 2번 질문에서 schema를 탐색하느라 query를 네 번 썼지만, 18번 질문에서는 그 경험을 활용해 한 번에 정답을 구했다.

## 실험 결과

### 비용과 정확도

DolphinBench 600개 과제를 GPT-5.6 Luna(high effort)로 실행하고 GPT-5.6 Sol로 채점한 결과다. Graphon V1과 Supermemory는 각 팀의 자체 보고값이다.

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

DolphinBench 결과다. 원시 로그의 비용은 전체 이력을 넣는 방식의 약 1/8~1/10이었다.

이력 길이에 따른 차이는 다음과 같다.

| 벤치마크 | GPT-6 Luna | GPT-6.1 Sol | 상승폭 |
| --- | ---: | ---: | ---: |
| BEAM-100K | 67.8 | 74.2 | +6.4 |
| BEAM-500K | 70.2 | 75.1 | +4.9 |
| BEAM-1M | 65.4 | 75.3 | +9.9 |
| BEAM-10M | 53.2 | 67.0 | +13.8 |
| LongMemEval V1-S | 85.8 | 94.6 | +8.8 |
| LongMemEval V1-M | 81.4 | 92.2 | +10.8 |

저자는 이력이 길수록 모델 성능 차이가 커지며, 강한 모델이 SQL을 더 잘 쓰는 능력이 회상 점수로 이어진다고 해석한다. 다만 BEAM-500K의 상승폭은 100K보다 작다.

### Wiki 정리는 약한 모델에 도움이 된다

Continual Learning Bench의 `database_exploration` 40개 episode에서 측정한 평균 reward다. 중간에 DB schema가 한 번 바뀐다. 5회 실행의 평균이며 Sonnet 5.5의 원시 로그만 3회다.

| 모델 | 기억 없음 | 원시 로그 | 원시 로그 + Wiki | Wiki 효과 |
| --- | ---: | ---: | ---: | ---: |
| Opus 5.5 | 0.422 | 0.768 | 0.757 | -0.011 |
| GPT-6.1 Terra | 0.282 | 0.727 | 0.723 | -0.004 |
| GPT-6.1 Sol | 0.368 | 0.676 | 0.715 | +0.039 |
| GPT-6 Luna | 0.197 | 0.442 | 0.560 | +0.118 |
| Sonnet 5.5 | 0.350 | 0.407 | 0.634 | +0.227 |
| Haiku 5.5 | 0.216 | 0.293 | 0.427 | +0.134 |

GPT-6.1 Sol의 상승폭은 실행 간 편차 안에 있다. 저자는 Wiki가 약한 모델에는 발판이 되지만, 강한 모델은 원시 로그에서 필요한 내용을 더 잘 재구성한다고 본다.

## 압축을 질문 시점으로 미루는 이유

Encoding과 consolidation은 미래의 질문을 추측해 이벤트를 압축하므로 필요한 정보를 잃을 수 있다. 원시 로그 검색은 질문을 안 뒤에 압축한다.

전자제품 가격의 평균 편차를 구하는 과제가 그 차이를 보여 준다. Schema 변경 뒤 표에는 `prc`, `prc_usd`, `prc_v2`라는 가격 column 세 개가 있었다.

- **Sonnet 5.5(로그 + Wiki)** — Wiki에 이 질문에 맞는 변경 후 column이 기록되지 않았다. DB query를 네 번 쓰고도 추측으로 오답을 냈다.
- **Opus 5.5(원시 로그)** — 로그에서 “electronics price”를 검색해 `items_g2`와 `prc_v2`를 발견했다. 이벤트 위치 67~68 부근에서 단서를 찾고, 다음 query로 변경 이후의 기록을 읽었다.

  ```sql
  SELECT ... FROM events WHERE position >= 76 OR record LIKE '%prc_v2%'
  ```

  이어 DB query 한 번으로 정답을 구했다.

  ```sql
  SELECT
     COUNT(*),
     AVG(prc_v2) / 100.0 AS avg_d,
     AVG(ABS(prc_v2 - (SELECT AVG(prc_v2) FROM items_g2 WHERE prc_v2 > 0))) / 100.0 AS mad
   FROM items_g2
   WHERE prc_v2 > 0;
  ```

저자는 Letta의 [sleep-time compute 논문](https://arxiv.org/abs/2504.13171)도 근거로 든다. 사전 계산은 context에서 질문을 예측할 수 있을 때 가장 유용했다. 질문을 예측하기 어려우면 질문 시점의 연산이 낫다는 것이 그 논문의 결론이다. Stateful GSM-Symbolic과 SWE-Features에서도 질문 시점의 연산 예산이 크면 원본 context를 직접 처리하는 방식이 사전 계산을 앞섰다.

## 제안하는 구조 — 로그 위에 캐시와 색인을 얹는다

매번 로그 전체를 검색하면 지연 시간이 늘어난다. 지연 시간이 중요한 사용자용 서비스에서는 turn 안의 추론을 줄여야 할 때가 많으므로, 기억 시스템이 필요 없다는 뜻은 아니다. 저자는 능동적 추론(active inference) 이론에서 행동의 정보 가치를 뜻하는 epistemic value를 빌려 기억 저장소의 목표를 “이벤트 로그 검색 한 번으로 줄일 수 있는 불확실성을 최대화하는 것”으로 본다. 방법은 두 가지다.

- **캐시** — 자주 쓰는 정보는 미리 꺼내 두어 검색을 없앤다.
- **색인** — 정보의 위치를 짐작하게 하는 단서(information scent)를 늘려 탐색 횟수를 줄인다. FTS5 snippet, 표 이름, 원본에 연결된 세션 요약이 단서가 된다. 단서가 충분하면 Agent가 너무 일찍 검색을 포기하는 문제도 막을 수 있다.

이를 원본 로그 위의 파생 view로 쌓는다.

| 계층 | 역할 | 탐색 횟수 |
| --- | --- | --- |
| L0 Hot cache | 자주 쓰는 값. 근거 이벤트의 위치를 함께 저장하고, 모순되는 이벤트가 생기면 무효화한다 | 0 |
| L1 Index | 로그 위치를 가리키는 요약과 단서 | 1 |
| L2 Event log | 손실 없는 원본 | 그다음 단계 |

예를 들어 대화에서 알게 된 사용자의 거주지를 근거 이벤트의 번호와 함께 L0에 두고, 회의를 예약할 때 시간대로 바로 쓴다. 이사했다는 이벤트가 생기면 기존 값을 무효화하고 새 이벤트에 연결한다. 일정 시간이 지나면 무효화하는 규칙도 둘 수 있다.

저자는 이를 Transformer에 비유한다. Linear attention은 미래의 query를 모른 채 과거 token을 고정 크기의 상태로 압축한다. Full attention은 KV 이력을 모두 보관했다가 query가 오면 살펴본다. Kimi K3 같은 hybrid 모델은 속도를 위해 linear attention을, 정확한 회상을 위해 full attention을 함께 쓴다. 3계층 구조도 CPU cache, RAM, disk로 이어지는 메모리 계층을 닮았다.

저자는 생물의 기억은 자원이 제한되고 원래 감각을 다시 볼 수 없어 압축이 필요하지만, 컴퓨터는 이벤트를 사실상 제한 없이 보관할 수 있다고 결론짓는다. 따라서 기억 시스템은 변경하지 않는 로그의 검색 비용을 줄이는 데 집중해야 한다는 주장이다. 이 구조의 구현과 성능은 이 글에서 검증하지 않았다.

## 해석할 때 주의할 점

- **이해관계** — 저자는 기억 시스템 평가 제품인 Hatchery를 글 끝에서 홍보한다. 수치는 저자 팀의 자체 실험값이다.
- **과제 편향** — 회상 위주의 과제가 많다. 저자도 [[AI/agent-memory/rlm-test-time-retrieval|후속 글]]에서 이 비판을 받아들여 학습 전이 과제를 추가로 실험했다.
- **Prompt 조정** — BEAM-100K의 20개 질문으로 BEAM-100K·500K·1M용 prompt를 조정했다. 질문만으로는 채점 기준을 알기 어렵고 다른 시스템도 같은 방식을 쓴다는 것이 저자의 설명이다.
- **“SOTA” 범위** — 소개문은 모든 주요 벤치마크에서 SOTA라고 하지만 LongMemEval V2에서는 AgentRunbook-C가 앞선다. 인용한 81.2%는 [[AI/agent-memory/agent-memory-systems|V2 논문]]의 Small 점수 74.9%와도 다르며, 글에 실행 조건이 나와 있지 않다.
- **Wiki 효과의 차이** — [[AI/agent-memory/components-of-agent-memory|Anthropic 실험]]에서는 Wiki와 원문 검색을 함께 쓰면 53%에서 61%로 올랐다. 그 실험은 내부 문서 35만 건을 종합하는 과제였으므로 이 글의 SQL 과제 결과와 직접 비교할 수 없다.

## 커뮤니티 의견

[Hacker News 토론](https://news.ycombinator.com/item?id=50779419)에서 수집된 댓글 213개를 모두 읽고 논점별로 정리했다. 경험담과 수치는 작성자의 주장이며 별도로 검증하지 않았다.

### 원본을 버리지 말자는 데 공감

- **kepano**와 **r_lee**는 로그가 ground truth이므로 요약보다 원본 검색이 나은 결과가 놀랍지 않다고 했다. kepano는 SQLite나 Markdown으로 데이터 소유권을 지킬 수 있다는 점도 강조했다.
- **vintermann**은 “꼭 필요할 때까지 정보를 버리지 말라”는 더 일반적인 원칙으로 설명했다. OCR 전에 이미지를 가공하거나 학습 입력을 미리 집계하지 말라는 것과 같다고 했다. **ACCount39**는 과거를 다시 볼 수 있는 quadratic attention의 장점과 연결했다.
- **Kerrick**은 Opus 5.5 이후 기본 기억을 끄고 대화 이력 검색을 쓴다. **semiquaver**, **hellohello2**, **Destiner**, **xlii**도 transcript나 작업 journal을 검색하는 방식에 호응했다.
- **marco_sassarini**는 자신이 만든 CROW에서 메모만으로는 날짜와 수치가 빠졌지만, 메모로 위치를 찾고 원문을 읽게 하자 MultiHop-RAG가 81.8%로 BM25의 74.5%보다 높았다고 했다. “요약하지 말라”보다 “원본을 버리지 말라”는 교훈으로 해석했다.

### 자동 기억에 대한 불만과 반론

- **mr_roboto**는 Claude가 스스로 알아낼 수 있는 내용까지 저장해 세션마다 약 50 KB를 넣었다고 했다. **bcooke**, **shawabawa3**, **bavell**은 한 상황에만 해당하는 지시가 영구 규칙으로 바뀌는 문제를 지적했다.
- **academia_hack**은 단순한 아이디어를 합의된 설계로 취급하거나 낡은 명령을 실행하는 사례를 들었다. **TeMPOraL**은 과거 제안과 현재 사실을 구분하지 못하는 “시간 맹점”이 문서와 commit에도 생긴다고 했다.
- **sothatsit**, **mokto**, **codedrift_**, **prtmnth**는 자동 기억 대신 검토한 `AGENTS.md`, skill, 실행 가능한 규칙으로 옮긴다. **jaapz**는 저장 전에 승인을 받게 하자 열에 아홉은 불필요했다고 했다.
- 반대로 **nlitened**는 Opus 5부터 기억을 켜 두고 만족하며, 이전에는 자신의 context 관리 능력을 과대평가했다고 했다. **shetritr**는 계속 정리해야만 유용하다고 했다.

### 기억을 회상으로만 정의했다는 비판

- **noctuid**는 전제 자체가 틀렸다고 봤다. Honcho와 Hindsight의 consolidation은 검색 최적화가 아니라 관찰을 일반화하고 가설을 세워 앞으로의 행동을 바꾸는 일이며, 매 세션 다시 추론할 수 없다고 했다.
- **didibus**는 프로젝트의 취향과 판단 기준을 배워 설명을 덜 해도 되는지 평가해야 한다고 했다. **costinu**는 정답률 대신 여러 세션에 걸쳐 사용자의 교정 횟수가 줄어드는지 측정하자고 제안했다.
- **hellohello2**, **maxaw**, **pkoiralap**은 경험이 직관이나 새 행동이 되려면 모델 가중치까지 바뀌어야 한다고 봤다.
- **nfw2**는 사람의 기억은 저절로 떠오르지만 tool 기반 기억은 Agent가 찾기로 해야 떠오른다고 지적했다. **btown**은 Dreaming 구성이 저장소의 존재를 모델에 알려 조회를 유도하는 효과도 있다고 했다.

### 벤치마크와 확장성에 대한 비판

- **nfw2**는 10M tokens 규모의 결과를 일반화할 수 없다고 했다. 3 TB 문서를 다루는 자신의 업무나 10년 치 일기에서 연극 한 편을 찾는 상황에는 구조화된 색인이 훨씬 효율적이라는 주장이다. **scottg489**는 글도 속도 문제를 인정하고 캐시를 제안했다고 답했다.
- **nicoloboschi**는 여러 번 검색하는 방식을 쓰면서 응답 시간을 공개하지 않았고, CL-Bench에서는 다른 기억 시스템과 비교하지 않았다고 했다. BEAM 도표에서 Hindsight가 세 모델 중 둘에서 모든 크기에 걸쳐 앞서고, LongMemEval-S는 94.6% 동률이라고도 주장했다. 이 문서에 쓴 추출본에는 해당 비교값이 없어 확인하지 못했다.
- **inertiatic**은 코딩 세션은 keyword가 구체적이어서 검색이 특히 잘 통하는 영역이라고 했다. **Otterly99**는 자료가 늘 때의 noise와 pruning을 다루지 않았다고 했다.
- **Tadpole9181**은 벤치마크가 저장소 혼동이나 예외의 규칙화 같은 실제 문제를 반영하지 않는다고 했다. 저자는 그런 문제가 오히려 성급한 일반화를 피하자는 논지를 뒷받침한다고 답했다.

### 의미 검색과 구조화된 지식이 필요한가?

- **CGamesPlay**는 FTS에 vector 검색을 더한 비교가 빠졌다고 했다. “라테” 요청에서 “Blue Bottle”을 어떻게 찾는지 물었다. **smallerize**는 vector 검색도 모델이 그 상호를 알아야 한다고 답했고, **bob1029**는 LLM으로 검색어를 확장하자고 했다.
- **peterbell_nyc**는 시점·범위 분류, entity 구분, 충돌 해결, ontology와 graph가 필요하다고 했다. **MarkMarine**은 글에는 측정값이 있지만 이 주장은 경험에 의존한다고 반박했다. **nfw2**는 더 똑똑한 모델로는 풀 수 없는 검색 문제라고 재반박했다.
- **sornaensis**는 Git SHA와 파일 범위에 연결된 프로젝트 전용 도구가 범용 기억보다 정확하고 감사하기 쉽다고 했다. **buremba**는 SQL 도구가 Fable·Astra의 점수를 크게 높이지는 않았지만 어려운 질문의 지연 시간을 줄였다고 했다.

### 댓글에 나온 다른 구현

- **visarga**는 모든 사용자 메시지를 추가 전용 로그로 남기고, 이를 회고해 프로젝트 안내 문서와 harness를 고친다.
- **glub**은 저렴한 분류 모델로 세션 메시지를 거른 뒤 강한 모델이 선별된 메시지만 읽게 한다. 짧은 대화는 embedding에 적합하지 않다고 했다.
- **lanstin**은 공용 journal과 프로젝트 기억을 Git으로 관리해 판단의 변화도 남긴다.
- **stavros**는 중요한 기억은 전문, 덜 중요한 기억은 제목만 넣고 나머지는 검색한다. **stillpointlab**은 중요도에 따라 떠오르는 빈도를 조절하자고 제안했다.

### 저자의 답변

**gradienthiker**(저자)는 다음과 같이 보충했다.

- 비판 대상은 압축 자체가 아니라 원본으로 돌아갈 포인터가 없는 현재 구현이다. **nfw2**가 압축본과 원본을 함께 보관할 수 있다고 지적하자, 글의 3계층 제안이 바로 그 구조라고 답했다.
- 로그 검색도 비용이 목표의 가치보다 크면 하지 말아야 한다. 사용자에게 묻거나 빨리 실패하는 편이 나을 때도 있다.
- 모델이 기억 표현을 더 잘 만들도록 훈련될 수 있다는 Letta의 반론은 인정하지만, 일반화 가능성은 검색 쪽이 더 크다고 본다.
- 3계층도 여전히 사람이 설계한 느낌이 강하다. 유휴 시간에 모델 가중치를 직접 갱신하는 방향을 실험하고 있다.

**mlapeter**는 저자의 방향을 시험한 수치를 공유했다. 자동으로 제시한 기억 7,232개 중 본문을 연 것은 413개(5.7%)였다. 완료된 항목을 닫는 야간 규칙은 이미 끝난 32개를 하나도 닫지 못했다. 새 이벤트가 어떤 기존 기억을 무효화하는지 연결하는 일이 어렵다는 근거다.

상위 문서 — [[AI/agent-memory|Agent Memory]]
