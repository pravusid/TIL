# Agent Memory — 시스템별 벤치마크와 구현 비교

## TLDR

- **출처** — Chasen의 [2026년 12월 15일 본문](https://x.com/chasen_liao/status/2132664636352958535)과 저자가 직접 단 [연구·코드 목록](https://x.com/chasen_liao/status/2132734222838489462). 시스템별 논문·저장소는 각 섹션에 링크하며, 수치와 구조는 해당 원문에서 확인했다.
- **주제** — Mastra Observational Memory, Agent Zero Memory, EverMemOS, AgentRunbook의 보고 점수와 기억 구조
- **결론** — 벡터 검색을 쓰는지보다 검색 결과를 어떤 근거로 채택하고 언제 폐기할지가 중요한 설계 문제다.
- **적용 조건** — 점수는 각 연구팀의 보고값이다. 모델·데이터셋·과제·채점 방식이 달라 시스템끼리 직접 비교할 수 없다.

## Chasen이 벡터 저장소를 다시 쓰지 않겠다고 한 이유

Chasen은 벡터 RAG가 기억 테스트에서 약 65%에 그치는 반면 Mastra(94.87%), Agent Zero(95.6%), EverMemOS(93%)는 95% 안팎까지 올라왔다고 썼다. 이 시스템들이 [[AI/agent-memory/components-of-agent-memory|Anthropic 글]]의 남은 문제인 기록 시점, 갱신 시점, 기억의 부패 방지를 푼다고 보고 세 가지 접근을 꼽았다.

- 백그라운드 Observer의 비동기 추출
- 시간 정보를 담은 그래프로 충돌 분리
- 원본 로그를 파일 시스템처럼 조회

### 65% 주장은 어디까지 적용할 수 있을까?

본문에는 65%의 데이터셋·모델·검색 조건이 없다. 링크된 자료를 보면 벡터 검색의 점수는 구성에 따라 크게 다르다.

- Mastra의 표에서 자사 RAG(`topK` 20, gpt-4o)는 LongMemEval 80.05%다. 같은 모델의 Observational Memory는 84.23%로 차이는 약 4점이다.
- Agent Zero는 embedding 검색을 계속 쓴다. 검색 경로를 embedding으로만 제한해도 94.00%였다.
- EverMemOS도 dense 검색과 BM25를 결합한다.

유사도 검색은 “이 질문과 비슷한 과거 대화는 무엇인가?”에 답한다. “그때 내린 결정이 아직 유효한가?”를 판단하려면 변경 순서와 적용 범위도 알아야 한다. **검색 결과를 어떤 근거로 채택하고 언제 폐기할지**가 별도의 설계 문제다.

### 보고 점수

| 시스템 | LongMemEval | LoCoMo | 해석할 때 볼 조건 |
| --- | ---: | ---: | --- |
| Mastra Observational Memory | 94.87% | — | gpt-5-mini 기준. 같은 방식도 gpt-4o에서는 84.23% |
| Agent Zero Memory | 95.60% | 93.60% | LongMemEval은 gpt-5.5, LoCoMo는 sonnet5 기준. 단일 실행 |
| EverMemOS 논문 | 83.00% | 93.05% | GPT-4.1-mini 기준. LoCoMo는 GPT-4o-mini에서 86.76% |
| EverOS README | 94.00% | 94.61% | 논문과 별도로 저장소가 보고한 값 |

Mastra의 종합 점수는 여섯 문제 유형의 정확도를 가중치 없이 평균한 값이다. 공개된 정답 수를 합치면 500문제 중 468개, 93.6%다. 문제 수 기준 정확도와 나란히 놓을 때는 이 차이를 감안해야 한다.

## 구현마다 다른 선택

### Mastra는 대화가 쌓이는 동안 무엇을 남길지 결정한다

[연구 설명](https://mastra.ai/research/observational-memory) · [코드](https://github.com/mastra-ai/mastra)

Context window는 앞쪽의 관찰 기록과 뒤쪽의 현재 대화로 나뉜다. 주 Agent는 기억을 직접 쓰거나 조회하지 않는다.

1. **Message history** — 가공하지 않은 최근 대화다.
2. **Observations** — 대화가 token 한도에 이르면 Observer가 날짜와 중요도가 붙은 관찰 기록으로 바꾸고 원래 메시지를 대체한다. 텍스트 대화는 3~6배 압축됐다. Tool 호출이 많은 작업은 5~40배 압축됐다고 하지만 저자의 경험에 따른 수치다.
3. **Reflections** — 관찰 기록도 한도를 넘으면 Reflector가 관련 항목을 합치고, 전체 패턴을 정리하고, 다른 내용으로 대체된 관찰을 제거한다.

- **시간 표현** — 관찰마다 최대 세 날짜를 둔다. 관찰한 날짜, 내용이 가리키는 날짜, “오늘부터 2일 뒤” 같은 상대 날짜다.
- **기록 형식** — 구조화된 객체가 아니라 2단계 목록 텍스트다. 🔴·🟡·🟢로 중요도를 표시해 Reflector에 전달한다. Observer는 현재 작업과 다음 응답 제안도 기록한다.
- **캐시** — Reflection 전까지 기록을 뒤에 추가하기만 하므로 prompt 앞부분이 안정적이다. 매 turn 검색 결과를 넣는 방식보다 prompt cache를 재사용하기 쉽다. LongMemEval의 평균 context는 약 3만 tokens였다.
- **Compaction과의 차이** — Compaction은 context가 넘치기 직전에 대화를 한꺼번에 요약한다. Observational Memory는 작은 단위로 자주 실행하며 사건, 결정, 변경을 기록한다.

LongMemEval S는 500문제마다 약 50개의 대화를 붙여 여러 세션의 기억을 평가한다. 전체 대화는 약 5,700만 tokens다. 결과는 다음과 같다. Observer와 Reflector는 모두 gemini-2.5-flash이고 답변 모델만 바꿨다.

| 구성 | 정확도 |
| --- | ---: |
| Observational Memory · gpt-5-mini | 94.87% |
| Observational Memory · gemini-3-pro-preview | 93.27% |
| Hindsight · gemini-3-pro-preview | 91.40% |
| Observational Memory · gemini-3-flash-preview | 89.20% |
| EmergenceMem Internal · gpt-4o | 86.00% |
| Observational Memory · gpt-4o | 84.23% |
| Oracle · gpt-4o | 82.40% |
| Mastra RAG · gpt-4o | 80.05% |
| Zep · gpt-4o | 71.20% |
| 전체 대화 투입 · gpt-4o | 60.20% |

문제 유형별 정확도는 다음과 같다.

| 유형 | 평가하는 능력 | gpt-4o | gemini-3-pro | gpt-5-mini |
| --- | --- | ---: | ---: | ---: |
| single-session-user | 사용자가 특정 대화에서 한 말 | 98.6% | 97.1% | 95.7% |
| single-session-assistant | Assistant가 한 말이나 만든 결과 | 82.1% | 96.4% | 94.6% |
| single-session-preference | 스치듯 말한 선호 | 73.3% | 90.0% | 100.0% |
| knowledge-update | 바뀐 정보 추적 | 85.9% | 94.9% | 96.2% |
| temporal-reasoning | 시간 관계와 최신 상태 판단 | 85.7% | 94.0% | 95.5% |
| multi-session | 여러 대화에 흩어진 정보 종합 | 79.7% | 87.2% | 87.2% |

Oracle은 정답이 있는 대화 1~3개만 준 구성이다. 저자도 2점 차이는 실행 편차 안에 있을 수 있다고 인정한다. 여러 대화를 종합하는 multi-session은 가장 어려운 유형으로, 최고점 87.2%가 Hindsight와 같다. Single-session-preference는 30문제뿐이어서 한 문제에 3.3점이 움직인다.

Mastra는 LoCoMo 결과를 일부러 공개하지 않았다. 단어가 겹치는 정도로 채점하는 F1이 부정확하고, LLM 채점 prompt에 표준이 없으며, 일부 유형을 빼고 발표하는 사례가 있다는 이유다. 채점 prompt만 바꿔도 점수가 약 10% 달라졌다고 한다.

저자는 이 구조가 이론에서 나온 것이 아니라, 2025년 10월부터 자신의 coding agent에 쓰면서 다듬은 결과라고 설명한다. 정식 구현도 이 기억 시스템을 쓰는 Agent로 만들었다.

설계에 적용할 때는 초기에 생략한 세부 사항을 나중에 복구할 경로가 있는지도 살펴야 한다.

### Agent Zero는 사건 순서와 관계, 확정된 사실을 나눠 읽는다

[Agent Zero Memory 논문](https://arxiv.org/abs/2608.29606)

| 기억 | 내용 | 주로 답하는 질문 |
| --- | --- | --- |
| Memory Events | 무슨 일이 언제 일어나고 어떻게 바뀌었는지 정리한 타임라인 | 시간, 변경된 사실 |
| Ontology Graph | 사람·팀·프로젝트와 사건의 관계 | 여러 세션에 흩어진 multi-hop |
| Hierarchical Documentary Memory | 프로필·선호·인물 등 계속 쓸 사실. 한 줄 초록, 개요, 전문의 세 단계 | 프로필, 선호 |

**기억을 만드는 과정**은 전처리·분류 → 색인 → 추출 → 연결 순이다. Documentary Memory는 LLM이 사실을 추출하지 않고 사용자가 정리한 메모를 정해진 규칙으로 옮긴다.

**답하는 과정**은 다음과 같다.

1. Intent gate가 기억이 필요한 질문인지 판단한다. 필요 없으면 조회를 건너뛴다.
2. Source router가 근거가 있을 만한 출처를 고른다.
3. 세 기억을 동시에 검색한다. 각 검색 Agent는 embedding과 어휘 검색을 함께 쓰고 기간·출처·화자 필터를 스스로 조절하며, 필요하면 원문을 연다.
4. 세 답을 통합해 인용과 신뢰도를 붙인다. 실제로 열어 본 근거만 인용할 수 있다.

기억은 신뢰도와 수명에 따라서도 나눈다.

- **Factual** — 대화와 파일에서 직접 읽은 사실이다. 원본이 바뀌면 다시 동기화한다.
- **Experiential** — 사용자가 일하는 방식에서 추론한 내용이다. 쓰면서 검증하고 다듬으며, 불분명하면 사용자에게 물을 수 있다.
- **Working** — 현재 대화와 작업 context다. 세션이 끝나면 유용한 부분만 영구 기억으로 올린다. 조직에서는 한 Agent가 배운 내용을 다른 Agent도 쓸 수 있다.

사실이 바뀌면 기존 기록을 덮어쓰지 않고 시각과 근거가 있는 새 기록을 추가한다. 최신 값과 과거 값을 모두 구분해 찾을 수 있다. “최신”이나 “특정 시점 이후”를 묻는 질문에는 관련도 재정렬을 생략해 시간 순서를 유지한다.

- **답변 모델의 영향** — LongMemEval에서 8개 모델의 점수는 92.20~95.60%였다. 질문당 비용은 deepseek-v4-pro의 $0.001768이 gpt-5.5의 $0.034788보다 약 20배 낮았다. LoCoMo에서는 81.10~93.57%로 차이가 더 컸다.
- **검색 경로의 영향** — gpt-5.6-sol에서 결합 검색은 95.20%, embedding만은 94.00%, `grep` 방식은 93.60%, 어휘 검색만은 93.40%였다. 저자는 검색 경로보다 구조화된 저장소와 근거를 읽는 방식이 품질을 좌우한다고 해석한다.
- **한계** — 세 기억과 intent gate를 하나씩 제거한 실험은 하지 않았다. 경쟁 시스템의 점수는 각자의 실험 환경에서 보고된 최고값이다.

### EverMemOS는 일시적인 계획과 오래가는 선호를 구분한다

[EverMemOS 논문](https://arxiv.org/abs/2601.02163) · [EverOS 저장소](https://github.com/EverMind-AI/EverOS)

1. **사건 기록** — 주제가 바뀌는 지점에서 대화를 나눠 MemCell을 만든다. MemCell은 3인칭으로 정리한 사건(Episode), 개별 사실(Atomic Facts), 유효 기간이 있는 예상 정보(Foresight), 시각과 원문 위치(Metadata)를 담는다.
2. **통합** — 새 MemCell을 가까운 주제의 MemScene에 합치거나 새 MemScene을 만든다. MemScene 요약으로 사용자 프로필을 갱신하면서 최신성을 반영하고 충돌을 추적한다.
3. **회상** — 관련 MemScene을 고르고 Episode를 재정렬한다. 현재 시각이 유효 기간에 속하는 Foresight만 남긴다. LLM이 근거가 부족하다고 판단하면 query를 고쳐 다시 검색한다.

논문은 일시적인 “독감”과 영구적인 “졸업”을 구분하는 예를 든다. 또 IPA를 좋아하는 사용자가 항생제를 복용 중이라면, 선호 기록만 조회하는 시스템은 술을 추천할 수 있지만 현재 상태를 함께 통합한 시스템은 무알코올 음료를 추천할 수 있다고 설명한다.

- **점수** — 같은 GPT-4.1-mini에서 LoCoMo는 Zep 85.22%, EverMemOS 93.05%였다. LongMemEval은 MemOS 77.80%, EverMemOS 83.00%였다.
- **프로필의 효과** — PersonaMem v2에서 Episode만 쓰면 43.93%, 프로필을 더하면 53.25%였다.
- **대화 분할** — 의미 단위 분할은 89.16~89.78%로, 고정 길이 분할(84.52~88.05%)과 실제 세션 경계(87.66%)보다 높았다. GPT-4.1-mini로 답한 결과다.
- **한계** — 기억을 만들고 찾는 데 LLM을 써서 지연 시간과 비용이 늘어난다. 유효 기간을 활용하는 Foresight는 기존 벤치마크로 평가할 수 없어 사례로만 제시했다.

### AgentRunbook은 작업 이력을 파일로 직접 조사한다

[LongMemEval-V2 논문](https://arxiv.org/abs/2605.12493) · [코드와 평가 자료](https://github.com/xiaowu0162/LongMemEval-V2)

V2는 “좋은 기억은 Agent를 특정 환경에 익숙한 동료로 만든다”는 관점에서 웹 환경의 경험을 평가한다. 질문 451개가 다섯 능력을 다룬다.

- **Static state recall** — 화면 배치와 기능처럼 고정된 정보
- **Dynamic state tracking** — 행동에 따라 환경이 바뀌는 방식
- **Workflow knowledge** — 작업 절차
- **Environment gotchas** — 해당 환경에서 반복되는 함정
- **Premise awareness** — 다른 환경에서는 맞지만 여기서는 틀린 전제를 알아차리는 능력

이력은 Small이 작업 100개·약 2,500만 tokens, Medium이 약 500개·1억 1,500만 tokens다. 기억 시스템이 근거를 모아 돌려주면 고정된 Qwen3.5-9B가 답한다. 실패한 작업에서만 답을 찾을 수 있는 질문도 많다.

사전 실험에서 작업 이력 없이 질문만 받은 모델은 최고 14.1%에 그쳤다. 반대로 정답이 있는 이력을 통째로 주어도 Qwen3.5-9B는 59.6%, GPT-5.4-mini는 65.3%였다. 근거 주변만 잘라 메모와 함께 주면 82.5%와 86.3%로 올랐고, 이력을 파일로 두고 Codex가 조사하면 89.7%였다. 저자들은 이 결과를 coding agent를 기억 관리자로 쓰는 근거로 삼았다. 사전 실험은 전제가 틀린 질문을 제외했으므로 아래 표와 직접 비교할 수 없다.

![AgentRunbook-R은 세 저장소를 검색하고, AgentRunbook-C는 파일로 저장한 이력을 coding agent가 조사한다](imgs/agent-memory-systems-agentrunbook.webp)

논문 Figure 5다. 왼쪽 R은 저장할 때 이력을 세 저장소로 가공한다. 질문이 오면 LLM이 저장소별 query를 만들고 결과를 하나의 context로 합친다. 오른쪽 C는 이력을 그대로 파일에 저장한다. 질문이 오면 요약 목록으로 후보를 고르고, `scripts/inspect_trajectory.py`로 필요한 구간을 확인한 뒤, 메모와 이력 구간을 `memory_module_output.json`에 적는다.

- **AgentRunbook-R** — RAG 방식이다. 원시 상태, 상태 변화 사건, 절차·힌트 메모를 별도로 저장하고 LLM이 저장소별 query를 만든다.
- **AgentRunbook-C** — 작업 이력을 파일로 저장하고 coding agent가 sandbox에서 조사한다. 일반 coding agent에 작업 절차 문서, 이력 목록(manifest), 탐색용 helper script를 더했다.

| 방식 | Small | Medium | 평균 | 질문당 지연 시간(Small / Medium) |
| --- | ---: | ---: | ---: | ---: |
| RAG(상태 조각 + 메모) | 51.0% | 45.9% | 48.5% | 0.2초 / 0.3초 |
| AgentRunbook-R | 58.6% | 57.0% | 57.8% | 26.9초 / 25.8초 |
| 일반 Codex | 69.9% | 68.7% | 69.3% | 177.2초 / 185.8초 |
| AgentRunbook-C | 74.9% | 70.1% | 72.5% | 108.3초 / 139.9초 |

- 파일을 조사하는 일반 Codex와 AgentRunbook-C의 평균 차이는 3.2점이다. 지연 시간은 AgentRunbook-C가 약 32% 짧다.
- 구성 요소를 빼 보면 작업 절차 문서가 꾸준히 중요했다. Manifest는 주로 효율을 높였고, helper script의 정확도 효과는 일정하지 않았다.
- Medium에서 일반 Codex는 질문당 원시 이력 탐색 명령을 평균 21.8회 실행했다. AgentRunbook-C는 1.2회로 줄이고, manifest와 helper를 이용한 조회를 18.0회 실행했다.
- 정확도가 중요하면 AgentRunbook-C, 응답 속도가 중요하면 AgentRunbook-R이 유리하다.

V2는 미리 수집한 웹 작업 이력만 다루며 실제 작업의 성공률은 측정하지 않는다. 앞의 LongMemEval과는 과제 자체가 달라 점수를 이어서 비교할 수 없다. [[AI/agent-memory/bitter-lesson-raw-logs|Hatchery 글]]은 AgentRunbook-C의 V2 Small 점수를 81.2%로 인용하는데, 이 논문의 74.9%와 다르다. 81.2%의 실행 조건은 Hatchery 글에 나와 있지 않다.

상위 문서 — [[AI/agent-memory|Agent Memory]]
