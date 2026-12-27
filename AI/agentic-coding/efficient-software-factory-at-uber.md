# Uber 규모에서 소프트웨어 팩토리를 효율적으로 운영하기

## TLDR

- **출처:** Uber의 VP 겸 Distinguished Engineer인 Uday Kiran Medisetty가 쓴 [Running a Software Factory Efficiently at Uber Scale](https://www.uber.com/gb/en/blog/efficient-software-factory/), 2026-08-27. 수치는 대체로 2026년 2월~8월 중순 기준이다.
- **주제:** AI 코딩 비용을 여섯 항의 곱으로 분해하고, 항마다 측정·최적화해 사용량 증가와 단위 비용 절감을 함께 달성한 방법
- **핵심 결론:** Uber는 주간 활성 사용자가 7배, 주간 에이전트 요청이 9.4배로 늘어나는 동안 모델을 고정해 비교한 요청 1,000건당 비용을 정점 대비 약 34%, 세션당 비용을 52% 낮췄다. 저자는 단가 인하나 도구 하향에만 기대지 않고 가치 없는 토큰 소비를 없앤 결과라고 설명한다. 주요 수단은 실제 업무 벤치마크에 따른 모델 선택, 400K compaction과 Medium effort 기본값, 세션 유형별 cache TTL, MCP의 CLI화와 code-mode, context graph, 비용 가시화다. 장기적으로는 대화형 세션보다 전용 벤치마크를 갖춘 managed agent로 업무를 옮기는 편이 비용과 확장성 면에서 유리하다고 본다.
- **적용 조건:** 구체적인 절감 폭은 Uber 환경의 결과이며 코드베이스, 팀 규모, 에이전트 workflow에 따라 달라진다. 저자가 보편적으로 적용할 수 있다고 말하는 것은 실제 업무를 벤치마크하고 정확도와 비용을 함께 최적화하는 방법론이다. 가격과 vendor 지표는 공개 정보를 바탕으로 했다.
- **확인 범위:** 본문과 표, Figure 1~12를 모두 확인했다. 본문이 링크한 AI Engineer 2026 발표 영상은 확인하지 않았다. 원문 안에서 수치나 개수가 서로 맞지 않는 대목은 해당 위치에 표시했다.

## 도입: 사용량은 급증했지만 비용은 비교적 안정됐다

Uber는 소프트웨어 개발의 모든 단계에 AI 도구를 쓴다. pull request(PR)의 70% 이상이 로컬 또는 클라우드 에이전트가 기여한 것으로 집계된다. 엔지니어들은 개발 생명주기(SDLC) 전반에 걸쳐 3,600개가 넘는 agent skill을 만들었고, skill은 하루 3만 회 이상 실행된다.

Uber는 AI Engineer 2026 콘퍼런스에서 소프트웨어 팩토리의 [비전](https://youtu.be/17-YSUHo6Lk?si=EbqFAc2UwHX_3wSc)과 구성 요소를 발표했다. 이 비전이 진척되면서 사람이 아니라 자동화된 managed agent가 시작하는 세션의 비중이 커지고 있다. 이들은 사람의 검토나 escalation을 두고 다음 일을 맡는다.

- 코드 리뷰와 CI 실패 자가 복구
- 시각적 검증까지 포함한 E2E PR 완성
- on-call alert 분류와 접수된 버그 디버깅
- 여러 코드 유지보수 작업

2026년 2월부터 8월까지 엔지니어와 비엔지니어를 합친 전체 직원의 주간 활성 사용자는 7배, 주간 에이전트 요청은 9.4배로 늘었다. 저자는 전반적인 최적화 덕분에 총 AI 지출이 4월 이후 비교적 안정됐다고 말한다.

![2026년 2월~8월 중순 주간 활성 사용자, 에이전트 요청, 비용 추이](imgs/efficient-software-factory-at-uber-adoption-cost.webp)

*Figure 1. 가로축은 월이고 세로축에는 단위가 없다. 사용자는 도구 간 중복을 제거했다. 비용은 4월 중순까지 급증한 뒤 오르내리며, 6월 말 저점을 지나 7월 말 최고점에 이르렀다가 조금 내려온다.*

도입률, 업무 구성, 모델 업그레이드가 계속 함께 바뀌므로 총지출만으로는 최적화 효과를 분리할 수 없다. 모델의 동작도 업그레이드와 모델 계열마다 달라진다. 그래서 Uber는 2월부터 7월까지 모델 하나를 고정해 비교했다. 그 결과 모델 요청 1,000건당 비용은 정점보다 약 34%, 세션당 비용은 6월 정점보다 52% 낮아졌다.

![모델을 고정했을 때 요청 1,000건당 비용과 세션당 비용](imgs/efficient-software-factory-at-uber-unit-cost.webp)

*Figure 2. 왼쪽은 요청 1,000건당 비용, 오른쪽은 세션당 비용이며 세로축 단위는 없다. 세션당 비용 데이터는 5월 말부터 있다. 본문은 비교 기간을 2~7월로 적었지만 그래프의 가로축은 각각 3~8월, 5월 25일~8월이다. 요청당 비용은 6월 말 저점 이후 8월까지 다시 조금 올랐다.*

## 소프트웨어 팩토리와 비용 방정식

### 에이전트를 사용하는 네 계층

Uber는 AI 사용을 가장 특화된 것부터 가장 범용적인 것까지 네 계층으로 나눈다. 위 계층일수록 회사가 비용, 품질, 모델 선택을 더 많이 통제할 수 있다.

![에이전트 세션이 실행되는 네 계층](imgs/efficient-software-factory-at-uber-four-layers.webp)

*Figure 3의 내용을 아래 표로 옮겼다. Skill은 지속적으로 최적화되는 skill 안에서 실행되는지, Cloud는 Uber의 컴퓨팅에서 실행되는지를 뜻한다.*

| 계층 | 실행 방식 | 내용 | 비용 단위 | Skill | Cloud |
| --- | --- | --- | --- | --- | --- |
| Specialized agents | 에이전트 주도 + HITL, Uber cloud | 아래의 단계별 전용 에이전트 | 작업 결과별 | O | O |
| General agents | 대화형, Uber cloud | Cortana: 별도 설정 없이 어디서나 임의의 skill로 작업 실행 | cost / query | O | O |
| Sessions w/ skills | 대화형, 개인 노트북 | 3,600개 이상의 golden skill을 쓰는 작업 | cost / session | O | X |
| Raw sessions | 대화형, 개인 노트북 | Claude Code, Codex, OpenCode. 사용자가 prompt·context·steering을 제공하며 작업 경계가 없음 | cost / session | X | X |

Specialized agents는 SDLC 단계마다 입력과 산출물이 정해져 있다.

| 단계 | 에이전트 | 입력 → 산출물 | 비용 단위 |
| --- | --- | --- | --- |
| Code Gen | Minion | intent → PR | cost / merged PR |
| Validate | uReview | PR → code review | cost / review |
| Deploy | Agentic XP | XP done → readout | cost / XP readout |
| Observe | Conan AI | alert → AI RCA | cost / alert |
| Maintain | Fawkes | cron → maintenance | cost / cleanup |

작업 범위가 가장 좁으므로 실제 벤치마크를 만들고 Pareto-optimal 모델을 고를 수 있으며, 지출한 모든 비용이 작업 단위에 대응한다.

### 비용 방정식

어느 계층이든 에이전트 비용은 따로 측정하고 최적화할 수 있는 여섯 항의 곱으로 나뉜다(Figure 4).

```text
Total spend = Users × Sessions/User
            × Turns/Session × Requests/Turn × Tokens/Request
            × Price/Token
```

- **앞의 두 항(도입과 참여):** 사용자가 직접 쓰든 에이전트가 대신 처리하든 계속 늘리려는 항이다.
- **가운데 세 항(에이전트의 작업 궤적):** 엔지니어의 실제 요청에 더해 에이전트가 스스로 벌이는 일이다. Uber는 계획을 앞당기고, 불필요한 turn과 오류를 줄이고, 입력 토큰을 최적화하는 등 노력의 대부분을 여기에 쏟는다.
- **마지막 항(단가):** 줄일 대상이다.

## 측정 방법

Uber는 단기·장기 예측과 계획을 위해 다음 지표를 주간·월간으로 추적한다.

| 계층 | 지표 | 답하려는 질문 |
| --- | --- | --- |
| **Portfolio** | 귀속된 총비용, 귀속된 고유 사용자 수, 도구·에이전트별 비용·사용자·지출 비중 | 돈이 어디로 가고 어떤 도구에서 변화가 생겼는가 |
| **도구별 unit economics** | 사용자당 비용, 사용자당 요청 수, 요청 1,000건당 비용, 요청당 입력·출력·총 토큰, 100만 토큰당 비용, 세션 1,000개당 비용, 활성 세션 시간당 비용, prompt cache hit rate | 도구가 저렴해지는가, 사용량이 옮겨 갈 뿐인가 |
| **Model economics** | 모델별 비용과 비중, 요청 수와 비중, 요청 1,000건당 비용, 100만 토큰당 비용 | 토큰 단가가 같거나 다를 때 실제로 청구액을 바꾼 모델 출시는 무엇인가 |
| **Driver decomposition** | 비용 변화를 도입(사용자), 참여(사용자당 요청), 입력 작업량(요청당 입력 토큰), 출력 작업량(요청당 출력 토큰) 순으로 분해 | 설명되지 않는 잔차 없이, 수치가 정확히 왜 움직였는가 |
| **Managed agent 성과** | 결과 단위 비용(merged PR·review·alert·cleanup당), 품질 신호(revert rate, F1, MTTR), 처리량(반영한 diff, 게시한 review, 분류한 alert) | 전달한 가치 한 단위당 비용이 내려가는가, 모델을 옮겨도 품질이 유지되는가 |

## 최적화 수단

아래 수단 중 일부는 비용 방정식의 여러 항에 영향을 준다.

| 대상 | 수단 |
| --- | --- |
| Price / Token | 벤치마크 기반 Pareto-optimal 모델 선택, 모델 기본값 |
| Tokens / Request | 400K context 상한과 Medium reasoning effort 기본값, prompt caching, tool search와 CLI로 해석하는 MCP 호출, code-mode의 도구 호출 일괄 처리, gateway를 거치는 SaaS MCP |
| Requests / Turn | graph에 근거한 context, 지속적인 skill 최적화 |
| 가시성과 교육 | status line의 실시간 비용 표시, 지출 가시화와 tier, 세션 분석 dashboard |

## Price / Token 최적화

토큰 단가는 vendor가 정하지만 어떤 업무를 어떤 모델로 돌릴지는 Uber가 정한다. Uber는 managed agent마다 해당 업무에서 가장 Pareto 효율적인 모델을 고른다. 여기서 효율은 완료된 작업당 비용, 출력 품질, 모델의 안정성을 뜻한다.

### 벤치마크 기반 모델 선택

모든 managed agent에 같은 절차를 적용한다. 원문은 "네 단계"라고 하지만 실제로 나열한 항목은 세 개다.

1. 에이전트의 실제 업무로 벤치마크를 만든다.
2. frontier와 open-weight를 가리지 않고 모든 모델을 하나의 인터페이스로 제공하는 하네스에서 에이전트를 실행한다.
3. Pareto-optimal한 구성으로 옮기고, 이후에도 계속 옮긴다. frontier는 몇 주마다 바뀐다.

앞으로도 managed agent에서 집계한 정보를 이용해 여러 model routing 전략을 시험하고 배포할 계획이다.

모든 PR의 AI 코드 리뷰를 맡는 uReview가 그 사례다. Uber는 알려진 버그가 있는 실제 PR로 벤치마크를 만들고 난도를 easy, medium, hard로 나눴다. 이 버그를 기준으로 precision, recall, F1을 채점하고 리뷰당 비용, latency, timeout, noise도 측정한다. 모델을 바꾼 결과 F1은 오르고 PR당 비용은 크게 줄었다.

![uReview 벤치마크의 10개 구성별 리뷰당 비용과 F1](imgs/efficient-software-factory-at-uber-ureview-pareto.webp)

*Figure 5. 가로축은 리뷰당 비용(로그 스케일, 오른쪽일수록 저렴), 세로축은 사람 리뷰어 대비 F1이다. 파란색은 closed frontier, 보라색은 open-weight, 초록색은 운영 중인 모델이다. 검은 점선이 Pareto frontier이며, 그 왼쪽 아래의 구성보다 더 저렴하거나 더 나은 대안이 존재한다.*

| 구성 | 리뷰당 비용 | F1 |
| --- | --- | --- |
| Frontier Model A | $2.42 | 0.483 |
| Frontier Model B, 두 하네스 | $2.22 / $0.94 | 수치 표기 없음(그래프상 두 값이 비슷함) |
| Frontier Model C(현재 운영) | $0.47 | 0.50 |
| Open-Weight Model A | $0.28 | 0.48 |
| Open-Weight Model C | $0.06 | 0.31 |

같은 Frontier Model B도 하네스에 따라 비용이 $2.22와 $0.94로 갈린다. 표에는 그림에 수치가 적힌 구성만 옮겼다.

Uber는 대규모 monorepo의 실제 PR 수천 개로 만든 내부 Uber SWE Benchmark도 운영한다. 여러 작업 유형에서 frontier와 open-weight 모델을 실행해 SDLC 전반의 managed agent가 쓸 모델을 정하는 데 참고한다.

### 기본 모델 선택

대화형 인터페이스에서는 토큰 단가가 고정되어 있지만 토큰을 모델 사이에 어떻게 분배할지는 조절할 수 있다. 이를 좌우하는 기본값은 세션의 시작 모델과 subagent 모델이다.

둘 중 subagent 기본값의 효과가 가장 컸고 중요성도 계속 커지고 있다. 최신 모델의 multi-agent orchestration 능력이 좋아지면서 subagent를 띄우는 세션의 비율이 꾸준히 늘었기 때문이다. subagent는 입력이 명시된 잘 정의된 작업을 하므로 frontier급 추론이 필요 없는 경우가 많다. 그래서 Uber는 더 약하고 저렴한 모델을 기본으로 두되 수동 변경을 허용한다. 주 모델은 작업 분해와 평가를, subagent는 실행을 맡는다.

## Tokens / Request 최적화

매 turn마다 전체 대화 기록, 프로젝트 context, 도구 결과가 다시 전송된다. 따라서 요청당 payload를 줄이면 그 효과가 세션 내내 누적된다.

### 기본값

모든 대화형 하네스는 설치, 설정, 인증, 비용 표시를 관리하는 공통 wrapper를 쓴다. 그중 두 기본값이 요청당 토큰을 직접 줄인다.

- **1M context window 모델도 400k 토큰에서 자동 compaction:** 모델 성능과 cache burst·반복 입력 토큰 비용 사이의 균형점으로 정했다. 측정 결과 전사적으로 요청당 입력 토큰이 의미 있게 줄었다.
- **reasoning effort 기본값은 Medium:** 내부 reasoning token을 포함한 출력 토큰은 주요 모델에서 입력 토큰 단가의 몇 배로 청구된다. 이 기본값은 가장 비싼 토큰 범주의 지출을 직접 줄인다. 저자는 상당수 작업 유형에서 Medium이 비용과 품질의 균형을 잘 맞춘다고 말한다.

### Prompt caching 전략

앞선 context를 cache하면 매 turn 다시 보내는 대화 기록의 비용을 반복해서 전액 내지 않아도 된다. cache read는 표준 입력 단가의 0.1x지만, write는 5분 항목이 1.25x, 1시간 항목이 2x다. 그러므로 최적 TTL은 turn 사이의 간격에 달려 있다. 원문이 든 선택지는 Anthropic의 5분·1시간, OpenAI의 30분이다.

엔지니어는 대화형 세션을 5분 넘게 비워 두는 일이 잦다. 기본 5분 TTL에서는 그때마다 prefix cache가 만료되어 전체 단가로 context를 다시 구성해야 했다. Uber는 대화형 세션을 1시간 TTL로 바꾸고, 짧은 단일 작업만 수행하는 subagent는 5분 TTL을 유지했다.

![main thread와 subagent의 5분·1시간 TTL 비용 비교](imgs/efficient-software-factory-at-uber-cache-ttl.webp)

*Figure 6. 다섯 turn의 비용을 새 입력 토큰 하나의 단가에 대한 배수로 비교한다. 회색 점은 0.10x read, 숫자 상자는 write다.*

| 세션 | turn 간격 | 5분 TTL | 1시간 TTL | 결과 |
| --- | --- | --- | --- | --- |
| Main thread: diff 읽기, 회의, 느린 도구 대기 | 2분, 16분, 3분, 14분 | 3.95x | 2.40x | 1시간이 39% 저렴 |
| Subagent: 90초 안에 시작·작업·종료 | 15초, 20초, 20초, 30초 | 1.65x | 2.40x | 5분이 31% 저렴 |

Main thread에서는 두 간격이 5분을 넘어 5분 cache를 두 번 다시 만든다. Subagent에서는 5분에 가까운 간격이 없어 1시간 cache가 이득 없이 write 비용만 60% 높인다.

### MCP 도구를 shell로 실행하기

Uber의 모든 MCP 통신은 통합 gateway를 지난다. 이 단일 진입점은 내부와 외부 SaaS를 합친 1,000개 이상의 MCP 서버를 포괄하며 인증과 정책 적용을 중앙화한다.

문제는 표준 MCP가 실제 사용 여부와 무관하게 모든 도구의 schema를 세션에 바로 넣는다는 점이다. 도구를 100개 넘게 설치한 예에서는 첫 prompt에 약 50K~70K 토큰의 schema가 추가되고 매 turn 다시 전송됐다. Uber는 서로 보완하는 두 방식을 도입했다.

- **CLI tool resolution:** 모델이 MCP를 직접 연결하는 대신 shell 명령을 실행한다. CLI가 호출 시점에 gateway에서 도구를 찾아 실행하므로 Uber MCP schema가 세션 context에 들어가지 않는다. 내부 gateway의 1K+ MCP 도구가 모두 CLI 명령으로 제공된다.
- **Tool search:** 모델이 도구 catalog를 검색해 필요한 것만 불러온다. 도구 정의에 드는 토큰을 줄이고, 도구가 수천 개로 늘어도 큰 도구 집합에서 생기는 선택 정확도 저하를 막는다.

Figure 7은 서버를 각각 설치하면 약 50,000~70,000 토큰, tool search와 CLI(`aifx mcp call`)를 쓰면 거의 0에서 세션이 시작된다고 비교한다. 캡션은 "세 가지 방식"이라고 하지만 그림에는 두 방식만 있다. 또한 본문의 "1,000개 이상"은 서버를, 그림 제목의 "1,000+"는 도구를 센다.

### Code-mode

도구를 shell 명령으로 직접 호출할 수 있으면 모델은 여러 동작을 script 하나로 묶을 수 있다. 이 방식은 호출이 잦은 프로토콜에서 특히 유리하다. 표준 MCP에서는 동작마다 모델이 요청을 내고, 원시 응답을 context에 넣고, 결과를 순서대로 처리해야 한다. 예컨대 SQL query 하나에도 제출, 2~5회의 상태 polling, 결과 조회가 필요하다. Code-mode는 이 흐름을 Python loop로 자동화해 중간 polling을 모델의 context 밖에 둔다.

![MCP tool use와 code-mode의 호출 흐름 비교](imgs/efficient-software-factory-at-uber-code-mode.webp)

*Figure 8. 왼쪽 MCP tool use에서는 schema, run id, polling 응답, 전체 원시 결과(빨간 화살표)가 모두 context에 들어가 이후 turn마다 재전송된다. 모델 turn은 3~7회다. 오른쪽 code-mode에서는 모델이 script를 쓰고 쉬는 동안 `aifx mcp call`이 제출·polling·조회를 처리해 결과를 `/tmp/out.json`에 저장하고 요약만 돌려준다. 모델 turn은 1회이며 약 400토큰, packaged skill을 쓰면 약 300토큰이 든다.*

Uber는 같은 Claude Code 세션에서 동일한 SQL query 5개를 두 경로로 실행해 query당 토큰을 측정했다.

| Query | LLM tool-use | Code-mode | 절감 |
| --- | --- | --- | --- |
| `SELECT 1` (1 row) | 903 | 402 | 55% |
| `COUNT(*)` (1 row) | 954 | 403 | 58% |
| `GROUP BY LIMIT 20` (20 rows) | 1,600 | 457 | 71% |
| `SHOW COLUMNS` (175 rows) | 2,200 | 900 | 59% |
| `SELECT *` wide table (50 rows) | 1,431,594 | 900 | ~100% |

저자가 핵심으로 꼽는 것은 처음 세 행이다. 응답 크기 제한에 한참 못 미치는 작은 결과에서도 토큰이 50% 넘게 줄었다. 이 절감은 큰 데이터를 피해서가 아니라 schema 초기화, 여러 turn의 polling, 단계마다 되풀이되는 추론을 없앤 데서 나온다.

대량 작업에서는 모델 turn N회가 필요한 loop가 script 하나로 바뀌므로 절감이 누적되어 90%를 넘는다. Uber는 가장 많이 쓰는 MCP 서버용으로 code-mode skill을 25개 이상 미리 만들어 표준 workflow가 가장 비용 효율적인 경로를 기본으로 타게 했다.

### SaaS MCP

외부 소프트웨어는 내부 서버보다 관리하기 훨씬 어려웠다. Vendor는 고객별 용도를 예측할 수 없으므로 제품의 모든 기능을 노출하도록 MCP 서버를 설계한다. 한 workspace suite는 서버 하나에 도구 49개를 묶어 schema만 약 22K 토큰이고, messaging과 project tracking vendor는 각각 34개와 46개를 제공한다. 이런 서버를 두세 개만 불러와도 사용자가 prompt를 입력하기 전에 편집할 파일보다 큰 schema를 안게 된다.

Uber의 대응은 내부 MCP와 같다. SaaS MCP도 gateway로 연결하고, 어떤 agentic surface에서든 호출할 수 있는 CLI로 노출한다. 여기에 서버별로 흔한 workflow를 담은 전용 skill을 code-mode plugin에 추가한다.

Figure 9에서 context에 들어가는 것은 `aifx mcp call <server> <tool>` 명령 하나다. 인증·정책·metering을 맡는 gateway와 그 뒤의 workspace suite(49개), project tracker(46개), messaging(34개), issue tracker(28개), design(16개) 도구는 context에 들어가지 않는다.

## Requests / Turn 최적화

근거 정보가 없는 에이전트는 싸게 실패하지 않고 천천히 실패한다. 한 곳을 더 찾아보려고 점점 커지는 context를 반복해서 보내기 때문이다. 저자는 처음부터 풍부한 정보를 주는 것이 이 탐색 비용을 줄이는 가장 강력한 단일 수단이라고 말한다.

### Context engineering

Uber에는 수억 줄의 코드와 수천 개의 테이블이 있어 에이전트가 코드 생성보다 정보를 찾는 데 대부분의 turn을 쓴다. 그래서 Uber는 AI Context Graph를 만들었다.

- **규모:** node 2,400만 개, edge 8,000만 개, edge 유형 117개. 원문은 "86 nodes and 117 edge types"라고 적었는데, 앞의 총 node 수와 문맥상 86은 node 유형의 수로 보인다.
- **자료:** 서비스, 엔지니어링 팀, incident log, PR, 아키텍처 설계 문서, 배포, dataset, 과거 테이블 사용 query 등 30개 이상의 내부 시스템
- **접근:** 모든 에이전트가 자연어로 질의할 수 있다.

Figure 10은 같은 모델에 "Is there a way to hive query the Vehicle Lists in Forge?"라는 같은 질문을 던진 결과다.

| | Graph 사용 | Graph 미사용 |
| --- | --- | --- |
| 시간 | 38초 | 20분 09초 |
| 실행 | 도구 호출 4회, 오류 0, subagent 0 | 도구 호출 5회, 오류 3, subagent 2(가장 느린 것은 8분 20초) |
| 답변 | `dwh.lookup_product_vehicle_list`(사용자 53명, 실행 512회)를 지목하고, 대안 3개의 순위와 SQL 패턴 4개를 제시 | "Vehicle lists cannot be queried through QueryBuilder." |
| 판정 | 정답 | 오답 |
| 정확성·완전성·구체성·실행 가능성 점수 | 30/30 | 19/30 |

Graph를 쓴 에이전트는 과거 사용 기록에서 분석가 50여 명이 쓰는 테이블을 찾아냈다. Graph가 없는 에이전트는 그 테이블의 존재를 볼 수 없어 서비스 코드를 뒤진 끝에 query할 수 없는 dataset이라고 잘못 결론지었다. 그림 제목은 두 실행의 비용이 같았다고 표기하므로, 이 사례가 직접 보여 주는 차이는 시간과 정확도다.

## 가시성과 교육

이 영역의 수단은 엔지니어와 에이전트가 더 빨리 답에 수렴하도록 돕는 가시화와 feedback loop다.

### Status line

하네스의 status line은 사용자별 지출을 하네스별·전체 하네스 합계로 실시간 표시한다. Figure 11의 예시는 다음과 같다. 세션 분석기와 효율 가이드도 함께 제공된다.

```text
engineer@devbox:go-code (feature/statusline-pool ↑1) | Tokens:46k [██░░░░ 11%/400k]
Sonnet 4.6 (1M) | claude $1081 | pool $1225/$2000 | session $0.28 | effort high | https://t.uber.com/cctips
```

*이미지를 텍스트로 옮기면서 진행 막대의 길이를 줄였다.*

### 지출 가시화와 tier

Uber는 엄격한 상한을 두지 않으려고 실시간 지출 추적과 자동 알림을 구현했다.

- **Status line 실시간 표시:** 진행 중인 세션 비용이 터미널에 항상 보인다.
- **하네스 pool:** 도구별 예산 대신 모든 대화형 하네스가 tier 하나를 공유한다. Managed agent에는 별도 tier를 둔다.
- **Slack 알림:** 예상 지출의 50/80/100%에서 알려 엔지니어가 계획할 시간을 준다.
- **간편한 승인:** 관리자가 tier 상향을 승인하면 빠르게 반영된다.
- **비용 확인 skill과 팁:** 필요할 때 비용 내역을 보여 주는 dashboard skill과 status line의 실시간 조언을 제공한다.

엔지니어는 이를 보고 작업의 ROI를 스스로 판단하고, 회사는 비용 폭주를 완화한다.

### 세션 분석 dashboard

Status line은 총액만 보여 줄 뿐 비용의 원인이나 개선 방법을 알려 주지 않는다. 일반적인 가이드도 개인의 workflow를 평가하지는 못한다. 세션 분석 dashboard는 세션 산출물을 직접 검사해 이 간극을 메운다.

Runtime에 내장되어 설정이나 opt-in이 필요 없다. *cost dashboard* skill을 실행하면 로컬과 원격 cloud sandbox, 모든 하네스에 걸친 사용자의 세션 trace를 분석한다. 합계 하나를 내는 대신 16가지 anti-pattern을 찾아 각각의 비용 영향과 맞춤 해결책을 제시한다. 원문이 든 예는 다음과 같다.

- **부적절한 model routing:** Sonnet으로 충분한 단순 multi-turn 세션을 Opus로 실행한다.
- **Context window 비대화:** 40KB 응답 같은 큰 MCP payload가 context에 남아 이후 turn마다 다시 청구된다.
- **Cache 만료:** 오래 쉰 세션을 재개해 만료된 prefix를 전체 단가로 다시 만든다.
- **Prompt 초기화 부담:** 사용자 입력 전에 시스템 지침과 도구 정의 100,000토큰을 미리 불러온다.

Figure 12의 예시 화면은 433개 세션에 총 $4162.07(main $3393.69, subagent $768.37), 세션당 평균 $7.84를 쓴 사례다. Cache hit rate가 95%로 "Good"인데도 cache miss 비용이 $1097.82로 지출의 26%를 차지한다. Dashboard는 최적화 9건으로 $1213.87를 아낄 수 있다고 추정한다.

## 다음 계획

- **Managed agent 확대:** 새 에이전트마다 목표 성과 지표를 정하고, 평가 벤치마크를 만들고, Pareto-optimal 모델을 찾는 같은 절차를 따른다. SDLC 각 단계의 팩토리 성숙도를 높이는 것이 목표다.
- **Dynamic model routing:** 모델마다 능력 차이가 커서 좋은 routing은 포괄적인 평가에 달려 있다. 이를 위해 벤치마크를 더 다양한 언어, 저장소, 에이전트 유형으로 넓힌다.
- **Context graph 통합 심화:** 더 많은 자율 에이전트가 graph를 질의할 수 있게 한다.
- **실시간 개발자 안내:** Anti-pattern을 주기적으로 일괄 탐지하는 대신 trace를 계속 관찰해 개인화된 효율 개선안을 실시간으로 전달한다.
- **지속적인 skill 개선:** Skill 실행 중의 자잘한 불편(papercut)을 자동으로 기록하고, 모은 trace로 skill 수정안을 자동 생성하는 방법을 개발 중이다.

## 결론: 대화형 세션에서 managed agent로 옮긴다

저자는 늘어나는 AI 코딩 비용을 풀 수 있는 엔지니어링 문제로 본다. 낮은 단가나 도구 하향에만 의존하지 않고 가치가 없는 토큰 소비를 없앤 결과, 사용량을 7배로 늘리면서 모든 지표의 단위 비용을 낮추고 출력 품질을 유지하거나 개선했다고 말한다.

가장 중요한 전략 변화는 대화형 개발 workflow에서 완전한 managed agent로 옮기는 것이다. SDLC 업무를 관리 환경으로 옮기면 model routing, 실행 하네스, 운영 지출을 모두 통제할 수 있다. 저자는 전용 벤치마크와 Pareto 효율적인 모델을 갖춘 특화 에이전트들을 최적화하는 편이, 엔지니어 수천 명의 터미널 세션을 하나씩 최적화하는 것보다 본질적으로 더 비용 효율적이고 확장하기 쉽다고 결론짓는다.
