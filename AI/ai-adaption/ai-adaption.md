---
title: AI 도입 현황
source:
  - https://x.com/rubenhassid/status/2106765235906547772
  - https://x.com/kingwest0219/status/2106258695852376149
  - https://www.a16z.news/p/charts-of-the-week-winds-of-thematic
  - https://x.com/EpochAIResearch/status/2102510281176023529
tags:
  - ai
  - ai-adoption
  - ai-economics
---

# AI 도입 현황

> [!abstract] TL;DR
> - **출처**: [Ruben Hassid X 게시물][ruben](2026-10-04)과 인용된 [a16z X 게시물][a16z-x](2026-10-01), [RRT X 게시물][rrt](2026-10-03)과 원본인 [Mercor 블로그][mercor-blog]·[논문 PDF][mercor-pdf](2026-10-01)·[APEX-Accounting 소개][apex](2026-07-31), [a16z Charts of the Week][a16z-charts](2026-08-21), [Epoch AI X 게시물][epoch-x](2026-09-22)과 원본 리포트 [The plunging price of thought][epoch](2026-09-22). 2026-10-06 조회.
> - **주제**: 가계·기업의 AI 도입 속도, 전문 업무에서 AI와 사람의 성능·비용 격차, AI 가격 하락 속도.
> - **핵심 결론**:
>   - 유료 AI 구독 가구는 미국 가구의 2.2%(2026년 4월, PNC Research)로 아직 "2% 지점"이다. 다만 이는 *유료 구독* 기준이며, 자동차·인터넷·PC·스마트폰의 보급 지표와 정의가 달라 직접 비교하면 과소평가된다.
>   - Mercor 연구에서 CPA 12명(AI 미사용)은 평균 37%, Claude Opus 5는 20회 모두 100%를 받았고 비용은 49배 저렴했다. 단, 과제는 AI를 실패시키려고 만든 APEX-Accounting 과제를 단순화한 4개이며, 원본 APEX-Accounting에서는 최고 모델도 56.4%에 그친다.
>   - 기업 AI 사용은 상위 10% 기업에 쏠리고 있으며(토큰 출력 8.3배 격차), OpenRouter에서는 agent 토큰이 사람 토큰의 약 5배이고 그중 85% 이상이 cached prompt다.
>   - 같은 성능의 AI 비용은 2023년 이후 분기당 약 47%(연 13배) 하락해 전기·배터리·컴퓨트·DNA 시퀀싱보다 빠르다.
> - **적용 조건**: 모든 수치는 미국 데이터 또는 특정 플랫폼(OpenAI 기업 고객, OpenRouter, Similarweb) 표본 기준이다. Epoch 수치는 벤치마크 기준 Pareto frontier 가격이며 실제 사용자 청구액과 다르다. Mercor 결과는 "잘 정의된 중간 길이 결산 과제"에 한정된다. X 커뮤니티 노트가 인용한 Pew 설문(성인 약 49% 챗봇 사용)은 원문을 직접 확인하지 않았다.

## 보급 속도: 2%에서 50%까지

[Ruben Hassid][ruben]는 미국에서 각 기술이 보급률 2%에서 50%까지 가는 데 걸린 시간을 비교했다.

| 기술     | 기간        | 소요 시간 | 지표(차트 각주)                                               |
| -------- | ----------- | --------: | ------------------------------------------------------------- |
| 스마트폰 | 2006 → 2013 |    6.5년 | 2010년까지 모바일 가입자 중 비율, 2011년부터 성인 비율(Pew)  |
| 인터넷   | 1994 → 2001 |    7.5년 | 가구 비율(Census·NTIA), 1994–95는 온라인 서비스 가입자/인구 |
| 자동차   | 1910 → 1925 |     15년 | 등록 대수/가구 수, 이후 Our World in Data                     |
| 컴퓨터   | 1981 → 2000 |     19년 | 가구 비율(Census·NTIA), 1981 시작점은 판매량 기반 추정       |
| AI       | 2026 → ?    |    0년차 | **유료 AI 구독 가구 비율**(PNC via a16z)                      |

![기술별 미국 보급률 2%에서 50%까지 걸린 기간](imgs/ai-adaption-2-to-50-percent.webp)

AI 수치는 a16z가 [State of Markets II](https://www.a16z.news/p/state-of-markets-ii)에서 공유한 PNC Research 내부 데이터(2026-07-13)다. a16z는 이를 "미국 가구의 98%는 아직 AI에 돈을 내지 않는다"고 요약했다. 2023년 1월 0%대에서 2026년 4월 2.2%로 증가했고, 2025년 이후 증가 기울기가 가팔라졌다.

![미국 가구 중 유료 AI 구독 비율, 2023년 1월–2026년 4월](imgs/ai-adaption-paid-ai-households.webp)

> [!warning] 지표 정의 차이
> 게시물에 붙은 X 커뮤니티 노트는 AI만 *유료 구독*으로 측정하고 다른 기술은 *보유·사용*으로 측정해 비교가 맞지 않는다고 지적했다. 노트는 Pew 설문 기준 미국 성인의 약 49%가 이미 AI 챗봇을 사용한다고 인용한다(이 문서에서는 Pew 원문을 확인하지 않았다). 즉 "사용" 기준으로는 이미 절반에 가깝고, "지불" 기준으로는 0년차다.

## 전문 업무 성능: Mercor 회계사 vs AI 연구

[RRT 게시물][rrt]은 "회계사 평균 정확도 37%, 최신 AI는 거의 100%, 회계사는 최대 3시간, AI는 10분"이라고 요약했다. 원본은 Mercor 연구원 Aden Barton의 [Human Baselines for Benchmarks: AI Now Outperforms Junior Accountants][mercor-blog]([논문 PDF][mercor-pdf], 2026-10)다.

### 연구 설계

- **참가자**: 미국 CPA 면허 보유자 12명. 회계 경력 평균 5.4년(중앙값 5.3, 범위 3.8–8.0년). staff 2명, senior 7명, manager 이상 3명. 11명이 public accounting 경험, 6명이 Big Four 출신. Mercor는 이들을 "junior accountants"로 부른다.
- **과제**: 자사 [APEX-Accounting][apex] 벤치마크 과제를 단순화한 월말 결산(month-end close) 시나리오 4개. 파일 위치를 설명하는 file map을 제공해 순수 탐색 시간을 줄였다.
  1. 비영리 단체의 공용 비용(급여세 등) 배분 후 프로그램별 예산 대비 실적 분석, $14,000 이상 초과 항목 원인 기술
  2. 호텔 예약 시스템과 장부의 12월 객실 매출·OTA 수수료 불일치 추적 및 수정 분개
  3. 행사장 12월 행사 매출의 예산 대비 차이 분석(행사 수, 행사당 평균 매출, F&B 최소 금액, 행사 유형 구성)
  4. 계열사 3곳의 리스(ASC 842) 스케줄 1개월 roll-forward와 QuickBooks 분개
- **채점**: 회계사가 작성한 13–22개 rubric 항목을 LLM judge로 채점. 과제당 2건씩 8건을 출제자가 수동 채점해 98% 일치를 확인했다. 예: 호텔 과제에서 주차 매출 $4,000이 객실 매출로 잘못 분류된 것을 찾아야 한다.
- **진행**: VM에서 과제당 3시간 제한, 3시간 분량 보수를 고정 지급하고 충족 항목당 보너스를 줬다. 4개 과제 중 2개는 Claude Cowork(Opus 5)와 함께, 2개는 단독으로 수행했다(순서·배정 무작위).
- **AI 단독**: 모델을 tool-using ReAct agent로 실행하고 250 step으로 제한했다. 파일 시스템·rubric·grader prompt는 사람 과제와 동일하다.

### 결과

| 항목                                | 회계사(AI 미사용) | Claude Opus 5 단독 |
| ----------------------------------- | ----------------: | -----------------: |
| 평균 정확도(rubric 충족 비율)       |              37% |   100%(20회 모두) |
| 소요 시간                           |   대부분 30–180분 |         10분 미만 |
| rubric 항목당 비용                  |           $10.35 |              $0.21 |

- 회계사 개인별 정확도는 0%부터 약 90%까지 분포했다. 대부분 3시간 제한 전에 제출해 시간이 주 제약은 아니었다.
- 출제자는 사전에 junior 30%, mid-level 55% 정도를 예상했다.
- 비용은 Opus 5 토큰을 캐시 할인 없는 정가로 계산한 상한값이고, 회계사는 BLS 미국 중앙값 임금 기준이다(실제 연구 지급액 아님).
- 사람이 잘 맞히는 항목(평균 통과율 60% 초과)만 보면 AI 단독이 사람 단독보다 약 34배 빠르다.

![회계사(AI 미사용)와 Claude Opus 5의 정확도·소요 시간 분포](imgs/ai-adaption-mercor-accuracy-vs-time.webp)

![rubric 항목당 비용: Claude Opus 5 $0.21, 회계사 $10.35](imgs/ai-adaption-mercor-cost-per-criterion.webp)

### 18개월 만의 역전

GPT-4o는 거의 0%였고, OpenAI o3가 2025년 봄 회계사 평균을 넘었으며, GPT-5는 약 69%, Opus 5 등 최근 frontier 모델은 100%에 가깝다. 저가·open-weight 모델(예: Qwen3.5-122B)은 아직 회계사 선 아래에 있다. Mercor는 "1년 반 전에 연구했다면 평균 참가자가 모델을 이겼을 것"이라고 정리했다.

![모델 출시일별 정확도와 회계사 평균 37%](imgs/ai-adaption-mercor-accuracy-by-release.webp)

### AI와 함께 일한 경우

연구는 원래 AI 증강(uplift)을 측정하려 했지만 AI 단독이 만점이어서 측정할 여지가 없었다.

- 회계사 + Claude는 AI 단독보다 약간 덜 정확하고, 과제당 약 15배 오래 걸렸다.
- 만점이 아닌 AI 보조 세션 4건 중 3건에서 Claude는 한때 정답을 냈지만 최종 제출에 반영되지 않았다. 2건은 Claude가 정답에서 다른 답으로 수정했고 참가자가 따랐으며, 1건은 참가자가 Claude의 초기 정답 조언을 뒤집었다.

### 해석과 한계

Mercor는 "오해를 우려해 공개하지 않는 것도 고려했다"며 회계사를 대체할 수 있다는 뜻이 아니라고 강조했다.

- **과제 특성**: 원래 모델을 실패시키려 만든 과제라, 서로 누적되는 찾기 어려운(그러나 현실적인) 함정이 많았다. 하나를 놓치면 점수가 크게 떨어진다. 결과적으로 꼼꼼함·전체 파일 탐색·지시 엄수처럼 모델이 가장 잘하는 능력을 시험했다.
  - 예: 12월 말 호텔 숙박 묶음이 1월 3일에 청구되어 12월 매출에서 빠짐. 회사 배경에 "매달 리스 재분류를 한다"고 적혀 있었지만 AI 없이 수행한 거의 모든 참가자가 이 단계를 건너뜀.
  - 출제자: "함정은 현실적이고, 결과를 만든 것은 조건과 채점이다."
- **환경 차이**: 동료·상급자에게 질문할 수 없고, 수개월~수년의 업무 맥락이 없으며, 참가자 전문 분야와 과제가 1:1로 맞지 않았다(예: 비영리 공용 비용 배분). 12명 중 7명은 과제가 현실적이라고 답했고, "매우 비현실적"이라고 답한 2명도 후속 확인에서 과제 자체가 아니라 환경(동료 부재)을 지적한 것이라고 밝혔다.
- **함의**: 모델 발전이 지금 멈춰도 회계 업무 생산성은 크게 오를 것이며, 회계사의 일은 고객 관계, 좋은 질문하기, 불확실하거나 규칙이 불명확한 상황 처리로 이동할 것으로 본다.
- **벤치마크에 대한 시사점**: 벤치마크 과제가 "사람과 AI 모두 할 수 있는 일"에서 "AI만 할 수 있는 일"로 이동하고 있다. 사람이 시속 60마일로 달리지 않지만 자동차가 그 속도로 사람을 옮겨 생산성을 높이는 것처럼, 이런 과제가 경제적으로 가장 가치 있을 수 있다. 다만 기존 임금 통계로 가치를 환산하기 어려우므로, 벤치마크 발표 시 사람 baseline으로 과제 구성을 측정해야 한다고 제안한다.

### 원본 벤치마크: APEX-Accounting

[APEX-Accounting][apex]은 Mercor가 Ramp와 함께 만든 회계 agent 벤치마크다(2026-07-31 발표, [기술 보고서](https://arxiv.org/abs/2607.27189)). 위 연구의 "거의 100%"와 달리 원본 벤치마크에서는 아직 절반 수준이다.

- **구성**: 가상 회사 10곳(world)의 월말 결산·bookkeeping 과제 160개. 각 world에는 계정, 기록, 회계 소프트웨어, 스프레드시트, PDF가 있다. 중앙값 11년 경력의 회계 전문가 40여 명(절반 이상 Big Four 출신)이 과제와 평균 13.7개 항목의 rubric을 작성했다. open-source AI judge가 전문가 채점과 97% 일치한다. 세금·감사·연결·다통화·외부 보고는 범위 밖이다.
- **결과**: 모든 모델을 과제당 8회 실행했다.
  - Mean criteria: Claude Fable 5 56.4%, Muse Spark 1.1 52.6%, GPT-5.6 Sol 51.5%. 최하위 Qwen 3.5 24.4%.
  - Pass@8(8회 중 1회 이상 완전 정답): Muse Spark 1.1 21.5%, Fable 5 20.1%.
  - 8회 모두 정답인 과제는 가장 일관된 모델도 2.6%뿐이다. 58%의 과제는 어떤 모델도 한 번도 완전히 풀지 못했다.
- **비용 민감도**: 과제당 예산 $1/$5/$10/$50로 실험했다. Fable 5는 $1에서 11.8%, $50에서 55.2%로 예산에 민감했고, Muse Spark 1.1은 적은 예산에서도 강하고 거의 늘지 않았다. $50 상한에서 Fable 5는 실행당 약 $32, Muse Spark 1.1은 약 $5를 썼지만 점수 차는 4%p 이내였다.
- **실패 원인**: 상위 3개 모델 실패의 약 70%가 정보 탐색이 아니라 추론 오류였다. 예: workflow 초반에 불일치를 찾고도 최종 분개에서 누락하거나 모순되게 처리한다.

![APEX-Accounting 리더보드](imgs/ai-adaption-apex-accounting-leaderboard.webp)

> [!note] 두 결과의 관계
> Mercor 연구는 APEX-Accounting 과제를 사람이 3시간 안에 풀 수 있게 단순화하고 file map을 제공한 4개 과제다. 따라서 "AI가 회계사를 이겼다"는 결과는 잘 정의된 중간 길이 과제에 한정되며, 실제 결산 workflow 전체를 일관되게 수행하는 능력은 원본 벤치마크 결과가 더 가깝다. Ramp의 별도 회계 벤치마크는 [[AI/benchmarks/ramp-accounting-bench-methodology|Ramp Accounting Bench 평가 방법론]]에 정리했다.

## 기업·agent 사용: a16z Charts of the Week

[a16z Charts of the Week: Winds of Thematic Change][a16z-charts](Moses Sternstein, 2026-08-21)의 마지막 섹션 "Agents Are Early, But They're Already Changing Things"는 AI 사용 분포와 agent 확산을 다룬다. 아래는 AI 도입과 관련된 부분만 정리했다.

### 파워 유저 쏠림

OpenAI 데이터(OAI Signals, "What Frontier Firms are doing differently", 2026-08-12)에 따르면 AI 수요는 늘지만 고르게 분포하지 않는다.

- 2025년 4월 대비 출력 토큰은 일반 기업(중위 10%)이 약 2배, 상위 10% 기업이 17.1배 늘어 격차가 8.3배다.
- Information(테크) 업종에서는 상위 10%가 32.5배로 격차가 11.7배다. Finance & Insurance는 6.7배, Professional·Scientific·Technical Services는 7.7배 격차다.

![상위 10% 기업과 일반 기업의 출력 토큰 증가 비교](imgs/ai-adaption-a16z-token-output-gap.webp)

- 파워 유저는 채팅을 넘어 고급 도구로 이동했다. 상위 10% 기업의 Plug-in 도입률은 일반 기업의 약 2배, Skills 도입률은 약 6배다. 그래도 OpenAI 내부 도입 수준에는 한참 못 미친다.

![기업 구간별 Plug-in·Skills 도입률](imgs/ai-adaption-a16z-plugins-skills.webp)

- Codex 도입 증가율은 테크보다 법률이 가장 높다. 법률 종사자의 Codex 도입은 2026년 2월 이후 108배 늘었다. Codex 자체의 확대 출시 영향이 얼마인지는 따져 봐야 한다고 a16z도 단서를 달았다.

![업종별 Codex 도입 증가](imgs/ai-adaption-a16z-codex-by-industry.webp)

### Agent가 토큰 소비를 바꾼다

- OpenRouter 기준 agent 토큰은 사람 토큰의 약 5배이며, 2월 이후 약 14배 늘어 7일 평균 7.3조 토큰에 도달했다. 2026-02-06에 agent 토큰이 사람 토큰을 처음 넘었다.

![OpenRouter의 agent·human·mixed 토큰 사용량](imgs/ai-adaption-a16z-agent-vs-human-tokens.webp)

- Agent 토큰의 85% 이상이 cached prompt이고, 토큰 사용량 상대 증가분도 거의 cached token에서 나온다. 사람은 "prompt–응답" 대화를 하지만 agent는 목표까지 반복한다. 초기 prompt에 정책·절차·코드 가이드라인 같은 무거운 pre-fill을 담고, 이후 증분으로 읽고 쓰며 cache를 키운다.
- Cached token은 pre-fill보다 훨씬 싸서 agent 경제성을 높이지만, 메모리를 많이 쓴다. a16z는 이것이 HBM 수요가 뜨거운 이유라고 본다. Prompt caching의 동작은 [[AI/agentic-coding/claude-api-prompt-caching|Claude API prompt caching]] 참고.

![Agent와 사람의 cached·uncached 토큰 구성](imgs/ai-adaption-a16z-cached-tokens.webp)

- Agent는 기존 자동화 도구 수요를 줄이고 있을 수 있다. Similarweb 기준 n8n·Zapier·Make는 최근 12주 동안 두 자릿수 트래픽 감소를 보였고, 2023년 출시된 "AI native agent builder" Gumloop만 성장했다. 다만 Zapier 등도 AI를 활용할 수 있어 단정하기 이르다.

![자동화 도구 사이트 트래픽 추이](imgs/ai-adaption-a16z-automation-traffic.webp)

### 그 밖의 섹션

- **테마 ETF**: 2020년 상위 테마는 클린 에너지·신흥국 테크·헬스케어였지만, 2026년에는 AI·원자력·우주·방산·인프라가 상위를 차지한다.
- **데이터센터 고용 효과**: 데이터센터를 짓는 주에서는 민간 비주거 건설 지출에서 데이터센터 비중이 크다(New Mexico·Wyoming 약 60%, Pennsylvania 약 30%, Texas 10%). Indeed 기준 데이터센터 임금 프리미엄은 시설 관리자 64%에서 전기 엔지니어 10%까지이며, Dallas Fed 보고서에는 콘크리트 작업자 시급이 $28–32에서 데이터센터 $45 + 일당 $150로 약 50% 높다는 사례가 있다. 데이터센터가 있는 카운티의 주택·고용 지표가 좋지만, a16z는 인과관계가 불명확하다고 덧붙였다.
- **차량 공유 요금**: 2024년 이후 Uber 평균·중앙 요금이 약 20% 올랐고 주로 플랫폼 수수료 증가 때문이다. 기그 노동 중에서는 social commerce가 30% 이상 늘어 가장 빨리 성장했다. AI가 운영 비용을 낮췄을 가능성도 언급했다. (AI 도입과 직접 관련이 적어 차트는 생략)

![데이터센터 건설이 주별 민간 비주거 건설 지출에서 차지하는 비중](imgs/ai-adaption-a16z-datacenter-construction.webp)

![데이터센터 직무별 임금 프리미엄](imgs/ai-adaption-a16z-datacenter-wage-premium.webp)

## AI 가격 하락 속도: Epoch AI

[Epoch AI 게시물][epoch-x]은 "AI는 역사상 어떤 변혁적 기술보다 빠르게 싸지고 있다. 같은 성능 기준 비용이 2023년 이후 분기당 약 47% 하락했다. DNA 시퀀싱보다 4배, 컴퓨트보다 6배, 리튬 배터리보다 18배, (1973년까지의) 전기보다 54배 빠르다"고 요약했다. 원본은 Luke Emberson·David Roodman의 리포트 [The plunging price of thought][epoch]다.

![AI와 다른 변혁적 기술의 상대 가격 하락 비교](imgs/ai-adaption-epoch-price-of-thought.webp)

### 핵심 결과

- **평균 하락률**: 5개 주요 벤치마크(FrontierMath Tier 1–3, OTIS Mock AIME, GPQA Diamond, Chess Puzzles, Mystery Game Puzzles)에서 같은 성능을 내는 최저 비용이 분기당 약 47%, 연 13배 하락했다. model-free 평균과 선호 모델(Box-Tidwell frontier) 결과가 모두 47.0%다.
- **분야별 차이**: 게임 퍼즐은 분기당 39–43%(연 7–10배)로 느리고, 수학은 50–52%(연 16–19배)로 빠르다. 보조 벤치마크 중 SWE-bench Verified는 27.5%, FrontierMath Tier 4 v2는 65.1%다.
- **SOTA 직후가 가장 빠름**: 어떤 성능 수준이 처음 SOTA로 등장한 시점에는 분기당 66%(연 75배) 하락하고, 2년 뒤에는 32%(연 4.7배)로 절반이 된다. SOTA 모델 제조사가 잠시 프리미엄을 받다가 경쟁으로 가격이 급락하는 구조로 해석한다.
- **사례**: OpenAI o3(2025-01-31)는 GPQA Diamond 75%(추측 보정 기준) 달성에 문항당 약 $0.30이 들었다. 18개월이 안 되어 GPT-5.6 Luna가 문항당 $0.0004로 같은 점수를 냈다. 725배 하락으로, 신차 가격이 $50,000에서 $69가 된 것과 같다.
- **장기 추세**: 2021–24년 특정 역량 기준 토큰당 가격이 연 10배 하락했다는 Appenzeller(a16z, 2024) 결과로 보아, GPT-3 API 전면 개방(2021-11-18) 이후 최소 이 속도로 하락해 왔다고 본다.
- **비교 대상**(인플레이션 보정): 전기 1892–1973, 컴퓨트 1940–2001, 리튬 배터리 1991–2024, DNA 시퀀싱 2001–22. 4·6·18·54배 비교 수치는 X 게시물에서 확인했고, 리포트 본문 추출본에서는 해당 비교 절을 찾지 못했다.

### 방법

- 기존 분석은 "일정 성능을 내는 모델의 *토큰당 가격*"을 봤지만, reasoning 모델은 작은 모델로 토큰을 많이 써서 성능을 내므로 *실제로 그 성능을 내는 데 든 비용*을 측정했다.
- CAISI 방법론을 따라 한 번의 고예산 실행 transcript에서 문항별 사용 토큰과 정답 여부를 보고, 더 낮은 예산 상한에서의 성능을 추정했다. 예산을 모델에 알려 줘도 낮은 reasoning effort로 실행한 것과 비슷한 비용–성능 곡선이 나왔다.
- 모든 시점에서 "가장 싸게 해당 성능을 내는 모델"로 이뤄진 Pareto frontier를 만들고 그 frontier의 이동 속도를 측정했다. 효율 중심 소형 모델과 낮은 effort 실행을 추가 수집했고, API가 없는 open-weight 모델은 직접 임대 하드웨어로 실행해 비용을 계산했다(API 가격과 30% 이내 차이로 검증).

### 한계

- **Benchmaxxing**: 벤치마크 맞춤 학습 가능성. 게임 종류를 비공개로 둔 Mystery Game Puzzles의 하락률(44.0%)이 평균보다 약간 낮아, 비판이 타당하지만 치명적이지는 않다고 본다.
- **벤치마크 ≠ 유용한 일**: 비용 수치는 LLM 추론 서비스의 시장 가치에 대한 불완전한 대리 지표다.
- **실사용자와 다름**: 과제마다 가장 싼 모델을 찾아 바꾸는 사용자를 가정하지만 실제 사용자는 그렇게 자주 바꾸지 않는다.
- **짧은 기간·평균 방식**: 데이터가 약 3년이고, 정확도 격자 구성 방식에 따라 결과가 42.9–58.0%로 달라진다.
- **"생각의 가격"의 모호함**: 전기 kWh처럼 균질한 상품이 아니라 계속 바뀌는 서비스 묶음의 가격 하락을 연쇄한 값이므로, 다른 기술과의 비교는 사과와 오렌지 비교에 가깝다.

[ruben]: https://x.com/rubenhassid/status/2106765235906547772
[a16z-x]: https://x.com/a16z/status/2105726958021885977
[rrt]: https://x.com/kingwest0219/status/2106258695852376149
[mercor-blog]: https://www.mercor.com/blog/human-baselines-for-benchmarks-ai-now-outperforms-junior-accountants/
[mercor-pdf]: https://cdn.sanity.io/files/h6s14f4z/production/4048fb3eece18a56006026d212d25312f7ffc29a.pdf
[apex]: https://www.mercor.com/blog/introducing-the-ai-productivity-index-for-accounting/
[a16z-charts]: https://www.a16z.news/p/charts-of-the-week-winds-of-thematic
[epoch-x]: https://x.com/EpochAIResearch/status/2102510281176023529
[epoch]: https://epoch.ai/publications/the-plunging-price-of-thought
