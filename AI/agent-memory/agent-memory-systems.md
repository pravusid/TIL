# Agent Memory — 시스템별 벤치마크와 구현 비교

## TLDR

- **출처** — Chasen의 [2026년 12월 15일 본문](https://x.com/chasen_liao/status/2132664636352958535)과 저자가 직접 단 [연구·코드 목록](https://x.com/chasen_liao/status/2132734222838489462). 시스템별 논문·저장소는 각 섹션에 링크한다.
- **주제** — Mastra Observational Memory, Agent Zero Memory, EverMemOS, AgentRunbook의 보고 점수와 기억 구조
- **결론** — 벡터 검색을 쓰는지보다 검색 결과를 어떤 근거로 채택하고 언제 폐기할지가 중요한 설계 문제다.
- **적용 조건** — 점수는 각 연구팀의 보고값이다. 모델·데이터셋·과제가 달라 시스템끼리 직접 비교할 수 없다.

## Chasen이 벡터 저장소를 다시 쓰지 않겠다고 한 이유

Chasen은 장문 해설에서 개인 Agent의 품질을 좌우하는 요소로 기억을 꼽았다. 다음 날에는 벡터 RAG가 약 65%에 그친다며 93~96%를 보고한 시스템들을 소개했다. 후속 답글의 자료를 읽으면 이 주장을 어디까지 적용할 수 있는지 보인다.

유사도 검색은 “이 질문과 비슷한 과거 대화는 무엇인가?”에 답한다. “그때 내린 결정이 아직 유효한가?”를 판단하려면 변경 순서와 적용 범위도 알아야 한다. 실제로 Agent Zero는 embedding 검색을 계속 쓴다. **검색 결과를 어떤 근거로 채택하고 언제 폐기할지**가 별도의 설계 문제다.

본문에는 65%의 데이터셋·모델·검색 조건이 없다. 아래 수치는 각 연구팀의 보고값이며, 65%에서 같은 조건으로 얼마나 개선됐는지 계산할 수 없다.

| 시스템 | LongMemEval | LoCoMo | 해석할 때 볼 조건 |
| --- | ---: | ---: | --- |
| Mastra Observational Memory | 94.87% | — | gpt-5-mini 기준. 같은 방식도 gpt-4o에서는 84.23% |
| Agent Zero Memory | 95.60% | 93.60% | 세 가지 기억을 병렬로 조회하고 근거를 통합 |
| EverMemOS | — | 93.05% | Chasen의 답글 수치. 확인한 EverOS README는 LoCoMo 94.61%, LongMemEval 94.00%를 별도로 보고한다. 93.05%의 실행 조건은 확인하지 못했다 |

## 구현마다 다른 선택

### Mastra는 대화가 쌓이는 동안 무엇을 남길지 결정한다

[연구 설명](https://mastra.ai/research/observational-memory) · [코드](https://github.com/mastra-ai/mastra)

Observer가 백그라운드에서 최근 메시지를 날짜와 중요도가 있는 관찰 기록으로 압축한다. 관찰 기록도 길어지면 Reflector가 중복을 합치고 오래된 내용을 정리한다. 주 Agent는 관찰 기록과 최근 대화를 함께 읽는다. 매 질문마다 검색 결과를 바꾸는 방식보다 context 앞부분이 안정적이라 캐시를 재사용하기 쉽다. 초기에 생략한 세부 사항을 나중에 복구할 경로가 있는지 살펴야 한다.

### Agent Zero는 사건 순서와 관계, 확정된 사실을 나눠 읽는다

[Agent Zero Memory 논문](https://arxiv.org/abs/2608.29606)

같은 이력을 사건 타임라인, 사람과 프로젝트를 연결하는 지식 그래프, 지속적으로 쓸 사실을 정리한 계층형 문서로 관리한다. 질문 자체로 답할 수 있으면 조회를 건너뛴다. 기억이 필요하면 세 경로에서 embedding과 어휘 검색을 병행한다. 각 항목은 출처·시각·근거 위치를 가지며, 답변에는 실제로 열어 본 근거만 인용하도록 제한한다.

### EverMemOS는 일시적인 계획과 오래가는 선호를 구분한다

[EverMemOS 논문](https://arxiv.org/abs/2601.02163) · [EverOS 저장소](https://github.com/EverMind-AI/EverOS)

대화를 사건 단위인 MemCell로 나눠 경험, 개별 사실, 유효 기간이 있는 예상 정보(Foresight)를 담는다. 관련 MemCell을 주제별 MemScene으로 묶어 사용자 프로필을 갱신한다. 예를 들어 “출장 중 이번 주에는 오후에만 통화 가능”에서 이번 주라는 조건을 버리면 일시적인 제약이 영구적인 선호로 굳어진다.

### AgentRunbook은 작업 이력을 파일로 직접 조사한다

[LongMemEval-V2 논문](https://arxiv.org/abs/2605.12493) · [코드와 평가 자료](https://github.com/xiaowu0162/LongMemEval-V2)

V2는 웹 환경에서 쌓은 경험을 평가한다. 질문 451개가 화면의 고정 정보, 변하는 상태, 작업 절차, 환경별 함정, 질문의 전제가 맞는지 판단하는 능력을 다룬다. 최대 작업 이력 500개, 1억 1,500만 tokens에서 답변에 필요한 근거를 추려야 한다.

- AgentRunbook-R은 원시 상태 관찰, 사건, 전략 메모를 나눠 검색한다.
- AgentRunbook-C는 작업 이력을 파일로 저장한다. coding agent가 격리된 환경에서 파일을 조사해 근거를 모은다.

같은 V2 실험에서 AgentRunbook-C는 평균 72.5%, 일반 coding agent는 69.3%, 가장 강한 RAG 기준선은 48.5%였다. 파일을 조사할 수 있는 일반 coding agent와의 차이는 3.2%p다. 앞 표의 LongMemEval과는 과제 자체가 달라 점수를 이어서 비교할 수 없다.

상위 문서 — [[AI/agent-memory|Agent Memory]]
