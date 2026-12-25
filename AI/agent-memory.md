# Agent Memory — 무엇을 기록하고 언제 다시 검증할까

## TLDR

- **출처** — Chasen의 [12월 14일 장문 해설](https://x.com/chasen_liao/status/2132405033723379929) → 이를 인용한 [12월 15일 본문](https://x.com/chasen_liao/status/2132664636352958535) → 저자가 직접 단 [연구·코드 목록](https://x.com/chasen_liao/status/2132734222838489462). 모두 2026년 게시물이며, 해설의 원전은 Anthropic의 [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)(2026-11-06)다. 원시 로그 검색은 Hatchery의 [1편](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory)(2026-12-02)과 [2편](https://hatchery.build/blog/generating-retrieval-algorithms-at-test-time)(2026-12-23)을 다룬다.
- **주제** — 개인 Agent가 이전 세션의 경험을 다음 작업에 활용하려면 언제 기록하고, 언제 갱신하고, 요약이 원문과 어긋나는 일을 어떻게 막아야 할까?
- **결론** — 지금 필요한 사실은 즉시 기록한다. 여러 세션을 돌아봐야 보이는 패턴은 나중에 정리한다. 요약에 출처와 시점을 남겨 원문으로 돌아갈 수 있게 한다. 강한 모델에서는 사전 정리 없이 원시 로그를 직접 검색하는 방식도 비교 대상에 넣는다.
- **적용 조건** — 반복 작업과 여러 문서에 걸친 판단이 많을수록 정리 비용을 회수하기 쉽다. 한 문서에서 값을 찾는 일이 대부분이면 원문 검색부터 평가한다.

## 하위 문서

세부 내용은 `AI/agent-memory/`에서 관리한다.

- [[AI/agent-memory/components-of-agent-memory|작업 중 기록과 사후 정리를 나누는 이유]] — Anthropic 연구 해설. 작업 중 남길 정보, Dreaming의 다섯 가지 용도, Wiki 생성 비용과 정답률
- [[AI/agent-memory/agent-memory-systems|시스템별 벤치마크와 구현 비교]] — 벡터 RAG 65% 주장의 한계, Mastra·Agent Zero·EverMemOS·AgentRunbook의 점수와 기억 구조
- [[AI/agent-memory/agent-memory-design-example|변경된 선호를 기억하는 설계 예시]] — 기간이 정해진 예외 규칙의 기록·갱신·검증, 운영 평가 지표
- [[AI/agent-memory/bitter-lesson-raw-logs|원시 이벤트 로그를 직접 검색하는 방식]] — 사전 추출 없이 SQL·FTS5로 조회한 벤치마크 결과, 모델별 Wiki 효과, 캐시·색인·로그 3계층 제안
- [[AI/agent-memory/rlm-test-time-retrieval|RLM으로 검색 알고리즘을 실행 시점에 만들기]] — 코드와 하위 모델로 context 밖에서 로그를 압축하는 구성, Frontier Memory 결과, 관찰된 검색 전략

## 관련 노트

- [[AI/ai-agent-building|Building AI Agent]]
- [[AI/LLM-wiki-okf|LLM Wiki와 OKF]]
