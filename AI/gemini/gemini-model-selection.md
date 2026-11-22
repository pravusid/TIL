---
title: Gemini 모델·effort 선택 가이드
tags:
  - gemini
  - ai/model
  - ai/benchmark
aliases:
  - Gemini 모델 선택 가이드
---

# Gemini 모델·effort 선택 가이드

#gemini

> [!abstract] TLDR
>
> - **출처:** [[AI/gemini/gemini-4-argon|Gemini 4 Argon 보고서]], [AA](https://artificialanalysis.ai/models/gemini-4-argon), [AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents), [Zapier](https://zapier.com/benchmarks), [Agent Arena](https://arena.ai/leaderboard/agent), [Google 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/), [Google API 가이드](https://ai.google.dev/gemini-api/docs/latest-model), [CursorBench](https://cursor.com/cursorbench), [FrontierCode](https://cognition.com/frontiercode), [ARC Prize](https://arcprize.org/leaderboard), [ToneBench](https://benchmark.towardsai.com/models/gemini-4-argon-high.html)
> - **원문 기준:** 2026-11-10 대기 자료 갱신·재계산. 10월 21일 API GA·공식 계약 확인 기록은 보존. 초판 2026-10-01, 이전 갱신 10월 5~6일. 이번 권장 범위는 Argon이다. 평가에 새 Carbon이 추가됐으며 Carbon을 포함한 전체 모델군 선택은 보류한다. 소개 가격은 2026-11-30까지이며 12월 1일부터 정규 가격 적용
> - **주제:** 작업 유형별 Gemini 모델·effort 선택, API·구독별 제공 조건, 소개·정규 가격
> - **핵심 결론:** 기존 Daily는 자체 업무 비교 전까지 유지한다. Argon 시험 시작점인 일반 코딩·복합 추론 `medium`을 유지한다. 복합 추론은 검증 실패 시 `high`와 비교한다. 업무 자동화 `medium`은 유지한다. API GA로 접근 공백은 줄었지만 긴 PDF·computer use의 약점은 남는다.
> - **적용 조건:** API 작업당 비용으로 판단하며, 기본 동기 65,536토큰과 입력·thinking·출력 통합 1,048,576토큰을 구분한다. 최신 SDK의 Interactions client-side continuation은 foreground·store=false도 지원한다. AA의 현재 비용은 $4/$20 표시 기준으로 공식 소개 가격과 다르다. API GA가 모든 구독·제품 제공이나 ZDR을 뜻하지 않는다. Daily 교체는 자체 업무의 완전 해결률·성공 건당 비용·수정 부담을 확인한 뒤 결정한다.

## 1. 현재 권장안

2026-10-01 첫 작성 당시 이전 Gemini 가이드·작업 유형별 incumbent가 없었다. 사용자에게 특정 기존 모델이 있다고 가정하지 않았고, 계산의 품질 하한도 두지 않았다. 2026-10-05 재계산도 incumbent 없이 계산했다. `기존 유지`는 현재 사용 중인 설정을 교체할 근거가 부족하다는 뜻이다.

### 1.1 작업 유형별 선택

2026-11-10에도 시작 effort는 유지한다. 아래의 과거 수치는 해당 날짜의 비교 근거이며, 최신 AA 값은 3.5절을 따른다. Carbon은 이번 범위에서 선택 대상으로 평가하지 않았으므로 Argon의 권장을 Gemini 4 전체의 최선으로 읽지 않는다.

| 그룹 | 작업 유형 | Daily | Hard | 최후 승격 | 규칙 참고값 | 근거 |
| --- | --- | --- | --- | --- | --- | --- |
| 코딩 | 일반 코딩·디버깅·리팩터링 | 기존 유지; 시험은 Argon `medium` | 검증 실패 과제에서 `high` 승격 비교 | 미정 | CursorBench: `medium`; Cognition FrontierCode 2.0: `high` | **벤치마크 충돌·벤더 가이드:** CursorBench medium 52.8%·$4.39와 high 52.9%·$4.57은 동급. 새 Cognition FrontierCode 2.0(Devin CLI)은 medium 23.4%·$5.69→high 26.3%·$6.51로 high 참고값이다. Daily는 더 싼 medium부터 시험하고 검증 실패 시 high를 비교한다. 공식 기본값도 medium. 이전 Main·Extended는 10월 21일 기록이며 현재 2.0과 직접 비교하지 않음 |
| 코딩 | 장기 자율 코딩·대규모 저장소 | 기존 유지 | Argon `high` 비교 시험 | 미정 | AA Coding Agent: `high` Daily=Hard(단일 설정) | **표본 한계·비용 외 제약:** 단일 설정이라 effort 곡선 정보 없음. Antigravity CLI 조합 64·$5.84로 Claude Code 조합(68·66)보다 낮고, Sol `xhigh` 조합 63과 동급인데 비용은 약 5.6배. DeepSWE 강점과 FrontierSWE 약점도 공존 |
| 코딩 | 터미널·환경 구축 | 기존 유지 | Argon `high` 비교 시험 | 미정 | AA TB4: `high` Daily=Hard(단일 설정) | **표본 한계·비용 외 제약:** 10월 5일 AA 57.1%·$6.78은 Sol `max` 56.1%·$1.82와 동급이고 비용은 약 3.7배. Google·Vals 수치는 별도 조건. 11월 10일 AA high는 57.0707%·$13.5603(list 표시 기준)로 새 단위 계산 |
| 코딩 | 코드 리뷰 | 근거 부족 | 근거 부족 | 미정 | 미계산 | 탐지율·오탐률·비용 미확보 |
| 지식작업·글쓰기 | 문서·리서치·보고서 산출물 | 기존 유지 | Argon `high` 비교 시험 | 미정 | GDPval-AA·AA-Briefcase: `high` Daily=Hard(단일 설정) | **표본 한계·비용 외 제약:** 10월 5일 GDPval-AA 1627 Elo·$1.82는 Sol `max`보다 52 Elo 높고 비용은 약 2.0배. Opus 5.5 `max`(fallback) 1866보다 낮음. AA-Briefcase는 1490 Elo·$5.83으로 30개 중 17위이고 Sol `max` 1564·$2.31보다 74 Elo 낮음. 10월 21일 Mercor APEX-Agents는 Pass@1 82.4%로 1위지만 Claude 상위 모델과 구간이 겹치고 비용 미공개. 11월 10일 AA-Briefcase 1485.03·$11.6555, GDPval 1630.66(현재 비용 미확인)로 재산정됐다. AA 비용은 $4/$20 표시 기준으로 과거 소개 비용과 직접 비교하지 않음. 평가별 방향이 엇갈려 시험 설정만 유지 |
| 지식작업·글쓰기 | 긴 문서·다수 PDF 종합 | 근거 부족 | 근거 부족 | 미정 | GDP.pdf: `high` Daily=Hard(단일 설정) | **표본 한계:** 10월 5일 비용 기준 GDP.pdf All-pass 21.8%·$0.26은 Astra·Sol `max` 31.0%보다 9.2%p 낮다. AA-LCR 79.7%·$0.24도 Sol `max` 83.0%·$0.20보다 낮다. 시험 설정으로 권하지 않음. 새 MLCR-AA high Pass Rate 13.89%도 별도 의료 기록 과제. 11월 10일 GDP.pdf 21.8%·$0.5187(AA $4/$20 표시) 재확인. 낮은 effort·LCR/MLCR 현재 비용 미확인. GraphWalks F1과 PDF All-pass는 다른 척도 |
| 지식작업·글쓰기 | 사실 정확성이 중요한 질의 | 기존 유지 | Argon `high` 비교 시험 | 미정 | 미계산 | 낮은 환각률과 정답률을 함께 검증. 단일 effort |
| 지식작업·글쓰기 | 글쓰기 | 근거 부족 | 근거 부족 | 미정 | ToneBench high Daily=Hard(유효 단일 설정) | 11월 ToneBench high 1595 Elo(95% 1553~1640)·76.2/100·$0.227/script·38/86. AI 교육 영상 대본 10개×5회. 원문의 no thinking 설정은 공식 기본 medium과 충돌해 제외. **표본 한계·비용 외 제약:** high 단일 유효 설정과 제한된 대본 범위라 범용 권장은 보류. Arena 선호 투표와 합산하지 않음 |
| 에이전트 운영 | 업무 자동화·도구 사용 | 기존 유지; 시험은 Argon `medium` | Argon `high` 재시험 | 미정 | Zapier: `high` Daily=Hard; AA: `high` 단일 설정 | **표본 한계·비용 외 제약:** 1.21%p 차이는 규칙의 2%p 동급 범위. 낮은 비용의 `medium`부터 시험하며 자체 업무 확인 전 교체는 보류. 10월 5일 AutomationBench-AA 77.5%·$0.61(1위)과 Zapier domain별 1위도 강점이 일관됨을 보이지만 effort 정보는 없음. 11월 10일 AA high 77.5135%·$1.2173은 list 표시 기준 별도 계산 |
| 에이전트 운영 | computer use | 근거 부족 | 근거 부족 | 미정 | 미계산 | offline partial score·best-of-three를 완전 해결률로 쓰지 않음. Vals CUA-bench(게임 조작) 4.83%로 9개 중 8위는 약점 신호 |
| 에이전트 운영 | 장기 도구 세션·역할 분리 | 기존 유지 | Argon `high` 비교 시험 | 미정 | Agent Arena 11월 8일: `high` Daily=Hard(단일 설정) | **표본 한계:** 11월 8일 NI 10.83% ±0.87·53,301 session·P50 $0.77·8/57. Sol max 12.53% ±1.12와 CI가 겹침. 표본·시점 변화로 과거 값 대비 모델 개선·저하를 단정하지 않음 |
| 추론·대량 처리 | 복합 추론·설계 | 기존 유지; 시험은 Argon `medium` | Argon `high` 비교 시험 | 미정 | ARC-AGI-2: Daily `medium`, Hard `high`; AA high 단일 | ARC-AGI-2 semi-private medium 87.1%·$0.137/task → high 91.3%·$0.325/task. +4.2%p에 비용 약 2.37배. 다른 복합 추론·설계 작업으로 빌린 근거이므로 자체 요구사항·근거·결과 검증 후 승격. 11월 10일 ECI 167은 종합 보조 신호이며 effort 비용 미공개 |
| 추론·대량 처리 | 대량·단순·자동 검증 처리 | 근거 부족 | 근거 부족 | 미정 | 미계산 | 낮은 effort·저가 Gemini 4 tier·절대 품질 하한 미확보 |

### 1.2 가장 단순한 운영안

| 역할 | 설정 |
| --- | --- |
| 범용 Daily | 기존 설정 유지. API 계약은 확인됐으므로 자체 업무의 완전 해결률·수정 부담을 비교 |
| 범용 Hard | 미정. 일반 코딩은 `medium`, 복합 추론은 `medium` → `high` 비교 시험 |
| 업무 자동화 시험 | Argon `medium` → 검증 실패 시 `high` 재시험 |

### 1.3 승격 조건

요구사항 누락·최종 상태 오류·근거 부족·테스트 실패가 있으면 `medium`과 `high`를 같은 입력으로 비교한다. 실패한 과제만 재실행하는 정책의 조건부 비용은 미공개이므로 고정 effort보다 저렴하다고 단정하지 않는다. 환경·권한 오류는 환경을 먼저 고치고, timeout·출력 잘림은 실행 한도와 Continuation 지원을 먼저 확인한다.

## 2. 모델군 구성과 가격

단가는 100만 토큰당 USD다. 아래 계약·가격의 확인 범위는 Argon이며 공식 ID는 `gemini-4-argon`이다. [모델 문서](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon)·[가격](https://ai.google.dev/gemini-api/docs/pricing)·[새 모델 가이드](https://ai.google.dev/gemini-api/docs/latest-model)를 2026-10-21에 대조했다. 2026-11-10에는 모델·thinking·long decode·가격 Standard 탭을 실제 Chrome으로 다시 확인했다. Carbon의 계약·가격·effort 검토는 이번 범위 밖이다.

| 모델 | 기간·실행 경로 | 입력 / 출력 | 캐시 읽기 | 컨텍스트 | effort (기본값) | 보고서 |
| --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Argon | ~2026-11-30 Standard | $2 / $10 | $0.10 | 입력·thinking·출력 통합 1,048,576 | `low/medium/high` (`medium`) | [[AI/gemini/gemini-4-argon\|Argon]] |
| Gemini 4 Argon | 2026-12-01~ Standard | $4 / $20 | $0.20 | 위와 같음 | 위와 같음 | [[AI/gemini/gemini-4-argon\|Argon]] |
| Gemini 4 Argon | 소개 기간 Batch·Flex | $1 / $5 | $0.05 | 위와 같음 | 위와 같음 | 위 보고서 |
| Gemini 4 Argon | 소개 기간 Priority | $3.60 / $18 | $0.18 | 위와 같음 | 위와 같음 | 위 보고서 |

Batch·Flex·Priority 표는 10월 21일 확인 기록이다. 이들 경로도 당시 공지상 12월 1일부터 위 단가의 2배다. 출력에는 thinking이 포함된다. Argon 가격 표에는 입력 길이별 할증 구간이 없다. **implicit cache만 지원**하며 explicit cache 저장/쓰기 단가는 적용하지 않는다. Free tier는 미지원이다. 기본 동기 출력은 65,536토큰이며, 그 이상은 명시적 output limit과 background 또는 최신 SDK의 client-side continuation을 쓴다. Interactions client-side continuation은 foreground·store=false를 지원하고 background는 store=true를 요구한다. SDK 최소 버전과 hop 한도는 보고서 13.4절을 따른다. 입력이 커지면 출력에 쓸 수 있는 잔여 토큰이 줄어든다. 이전 세대 3.8 Flash·3.1 Pro Preview는 기준점으로만 쓰고 Gemini 4 모델군 frontier에 섞지 않았다.

## 3. 비교 단위별 frontier

2026-10-01 확인한 AutomationBench·AA Intelligence Index와 2026-10-05(D+5) 보고서 갱신에서 확보한 AA 구성 평가·AA Coding Agent Index·Agent Arena의 점수·작업당 비용으로 `frontier.py`를 실행했다. 2026-10-06에는 AA-Briefcase 단위를 추가로 실행했다. 아래는 **모델군 전체** 출력이다. **Argon 단독 effort** 입력도 별도로 계산했으며, 현 세대 모델이 하나여서 표와 참고 역할이 같다. 이전 계산의 지배당한 설정은 없었다. 2026-10-21 신규 코딩 단위의 지배 설정은 3.4절에 따로 적었다. 급락 비율은 0.7, incumbent 품질 하한은 없다. 아래 3.1~3.3절의 이전 계산에서는 AutomationBench 1.0.6을 뺀 모든 단위가 Argon `high` 단일 설정이므로, 출력의 `Daily = Hard`는 effort 곡선의 균형점이 아니라 측정된 설정이 하나뿐이라는 뜻이다.

### 3.1 에이전트 운영

비교 단위: [AutomationBench 1.0.6](https://zapier.com/benchmarks), private set·API mode·최대 50 step, Argon fallback 명시 없음, **소개 가격의 USD/task**. 정규 가격은 각 비용의 2배이며 지배 관계는 같다. 공개 CI·정확한 반복 횟수는 미확인이다.

#### AutomationBench 1.0.6 — Gemini 4 model family — API mode; no reported Argon fallback; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `medium` | 50.08 | $0.77 | — | — |  |
| Gemini 4 Argon `high` | 51.29 | $0.85 | 15.13 | — | Daily = Hard |

한계 가성비 단위는 %p/$다. 정규 비용은 `medium` $1.54, `high` $1.70이다. 두 설정의 차이는 1.21%p이고 소개 비용은 10.4% 늘어난다. 스크립트는 구간 부족으로 최고점을 Daily=Hard로 출력하지만 최종 판단은 작은 차이·비용·접근 제약을 고려해 **`medium`부터 비교 시험**이다.

비교 단위: [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa), AA harness, **AA 현재 단가(소개 가격으로 보임)의 USD/task**, 2026-10-05 차트 label. Zapier 직접 평가와 실행 조건이 달라 합산하지 않는다.

#### AutomationBench-AA - Gemini 4 model family - AA harness; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 77.5 | $0.61 | — | — | Daily = Hard |

비교 단위: [Agent Arena](https://arena.ai/leaderboard/agent) 2026-10-02 갱신분, Arena Agent Mode 실사용 session 10,030건, Net Improvement(성공률 아님)·±1.93 공개 CI, **표시 단가 $2/$10 기준 P50 USD/task**, 2026-10-05 확인.

#### Agent Arena NI 2026-10-02 - Gemini 4 model family - P50 USD/task at promo price

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 7.57 | $0.62 | — | — | Daily = Hard |

두 단위 모두 단일 설정이어서 참고 역할에서 얻을 effort 정보가 없다.

### 3.2 추론·대량 처리

비교 단위: [AA Intelligence Index v4.3.2](https://artificialanalysis.ai/models/gemini-4-argon), AA harness·Argon Long Decode Continuation, fallback 상세 미확인, **소개 가격의 가중 평균 USD/task**. 단일 설정이어서 품질·비용 곡선의 균형점은 계산할 수 없다.

#### AA Intelligence Index v4.3.2 — Gemini 4 model family — Long Decode Continuation; fallback unconfirmed; promo weighted USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 53 | $1.99 | — | — | Daily = Hard |

정규 가격의 $3.98은 토큰 구성이 동일하다고 가정한 추정치다. 단일 설정의 규칙 참고값을 범용 Daily 확정으로 읽지 않는다.

### 3.3 코딩·지식작업

2026-10-05에 AA 구성 평가와 AA Coding Agent Index의 Argon `high` 작업당 비용을 확보했다. 모두 단일 설정이어서 frontier·한계 가성비·effort 균형점 정보는 없고, 아래 표는 다음 재계산의 입력 기록이다. 비용은 AA가 표시하는 현재 단가(소개 가격으로 보임) 기준이며, 정규 가격 환산 2배는 토큰 구성이 같다고 가정한 추정치다. 점수·비용은 차트 label을 막대 순서대로 대응시켜 읽었고 반복 횟수·CI는 미확보다.

비교 단위: [AA Coding Agent Index v1.5](https://artificialanalysis.ai/agents/coding-agents), Antigravity CLI harness, DeepSWE v1.1·Terminal-Bench 4.0·SWE-Atlas-QnA 동일 가중, 과제당 3회 pass@1 평균, 소개 가격 USD/task, 2026-10-05 확인.

#### AA Coding Agent Index v1.5 - Gemini 4 model family - Antigravity CLI; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 64 | $5.84 | — | — | Daily = Hard |

비교 단위: [AA Terminal-Bench 4.0](https://artificialanalysis.ai/evaluations/terminalbench-4-0), AA harness, 소개 가격 USD/task, 2026-10-05 차트 label. Google 57.4%·Vals 57.58%와 별도 단위다.

#### AA Terminal-Bench 4.0 - Gemini 4 model family - AA harness; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 57.1 | $6.78 | — | — | Daily = Hard |

비교 단위: [GDPval-AA v2.1](https://artificialanalysis.ai/evaluations/gdpval-aa), Stirrup harness, Elo(상대 척도), 소개 가격 USD/task, 2026-10-05 차트 label. D+1 1611에서 1627로 바뀐 값은 Elo 재산정이다.

#### GDPval-AA v2.1 - Gemini 4 model family - Stirrup; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 1,627 | $1.82 | — | — | Daily = Hard |

비교 단위: [GDP.pdf](https://artificialanalysis.ai/evaluations/gdp-pdf), AA harness, **All-pass**, 소개 가격 USD/task, 2026-10-05 차트 label.

#### GDP.pdf All-pass - Gemini 4 model family - AA harness; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 21.8 | $0.26 | — | — | Daily = Hard |

비교 단위: [AA-Briefcase v1.1](https://artificialanalysis.ai/evaluations/aa-briefcase), AA harness, Elo(상대 척도)·95% CI ±11.1, 소개 가격 USD/task. Elo·CI는 2026-10-06 페이지 내장 데이터, 비용은 2026-10-05 차트 label이다.

#### AA-Briefcase v1.1 - Gemini 4 model family - AA harness; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 1,490 | $5.83 | — | — | Daily = Hard |

남은 계산 공백은 다음과 같다. Mercor APEX-Agents·APEX-SWE와 Blueprint-Bench 2는 비용이 공개되지 않아 넣지 않았다. AA-LCR v1.1(79.7%·$0.24)은 GDP.pdf와 같은 작업 유형의 보조 단위로 5절에만 적었다. Google 공식 표에는 코딩 과제당 비용이 없고, Vals Index의 종합 비용을 개별 작업 유형에 배분하지 않았다. 비용이 없는 행에 토큰 단가를 대신 넣어 frontier를 만들지 않는다.

### 3.4 2026-10-21 신규 비교 단위 재계산

[CursorBench 4.0](https://cursor.com/cursorbench), [FrontierCode Main·Extended](https://cognition.com/frontiercode), [ARC Prize](https://arcprize.org/leaderboard), [Agent Arena 10월 20일](https://arena.ai/leaderboard/agent)의 공개 결과다. CursorBench는 Cursor harness, ARC-AGI-2는 semi-private 평가다. FrontierCode의 세부 harness·Argon fallback, 이들 평가의 공개 CI·반복 수는 미확인이다. 비용은 원표의 USD/task이며 Agent Arena만 P50이다. 소개 기간 표시 비용을 사용하되 세부 캐시·가격 적용 내역이 확정되지 않은 값은 다른 API 실행 경로 단가로 바꾸지 않았다. ARC-AGI-3의 평가 전체 비용은 이 표에 넣지 않았다.

모델군 전체와 Argon 단독 입력을 따로 실행했고, Gemini 4 tier가 하나라 출력은 같다. 아래는 모델군 결과다. incumbent 없이 계산했고 급락 기준은 0.7이다. 한계 가성비 단위는 %p/$다. 지배당한 설정도 빠뜨리지 않았다.

#### CursorBench4 Gemini4 family; Cursor harness; promo USD/task

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `low` | 50.6 | $4.09 | — | — |  |
| Gemini 4 Argon `medium` | 52.8 | $4.39 | 7.333 | — | Daily = Hard |
| Gemini 4 Argon `high` | 52.9 | $4.57 | 0.5556 | 0.08 |  |


#### FrontierCode Main Gemini4 family; not specified; USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `medium` | 47.5 | $6.74 | — | — | Daily = Hard |

지배당한 설정:

- Gemini 4 Argon `low` (47.2, $7.4) ← Gemini 4 Argon `medium`
- Gemini 4 Argon `high` (45.9, $11.11) ← Gemini 4 Argon `medium`


#### FrontierCode Extended Gemini4 family; not specified; USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `medium` | 60.5 | $5.62 | — | — |  |
| Gemini 4 Argon `low` | 60.6 | $6.14 | 0.1923 | — | Daily = Hard |

지배당한 설정:

- Gemini 4 Argon `high` (59.4, $9.23) ← Gemini 4 Argon `low`


#### ARC-AGI2 semi-private Gemini4 family; ARC Prize evaluation; USD/task

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `low` | 42.1 | $0.074 | — | — |  |
| Gemini 4 Argon `medium` | 87.1 | $0.137 | 714.3 | — | Daily |
| Gemini 4 Argon `high` | 91.3 | $0.325 | 22.34 | 0.03 | Hard |


#### AgentArena NI 2026-10-20 Gemini4 family; Arena Agent Mode; P50 USD/task

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 12.03 | $1.08 | — | — | Daily = Hard |


최종 선택은 **일반 코딩 medium**, **복합 추론 medium → high** 비교 시험이다. FrontierCode Extended의 규칙 참고값 low는 medium보다 0.1%p 높을 뿐이고 비용은 9.3% 높다. **표본 한계·벤더 가이드**에 따라 더 싼 medium을 택했다. CursorBench medium → high도 +0.1%p에 비용 +4.1%여서 high를 정규 승격으로 확정하지 않았다. Agent Arena는 high 단일 설정이므로 effort 최적점 근거가 아니다.

### 3.5 2026-11-10 재계산 — Argon 범위

AA v5.0.1·구성 평가의 현재 점수·비용, Agent Arena 11월 8일 NI, ToneBench 11월 보드를 새 비교 단위로 넣었다. 모델군 입력과 Argon 단독 입력을 별도로 실행했으며 모두 high 단일 설정이라 같은 결과다. **모델군 입력은 이번 범위의 Argon만 포함한 불완전한 입력**이다. Carbon을 포함한 전체 모델군 frontier나 최적 모델을 계산한 것으로 읽지 않는다. 모든 단위에서 incumbent·급락 판정 구간이 없으며 Daily=Hard는 측정점 하나뿐이라는 뜻이다.

AA는 표시 list-price $4/$20 기준, Agent Arena는 표시 $2/$10의 P50 비용, ToneBench는 API list-price USD/script다. 비용 종류·harness·버전이 다르면 별도 단위로 두었다. AA fallback·대부분 반복·CI는 미확인이다. Briefcase CI 1475.12~1495.39와 ToneBench Elo CI 1553~1640은 비대칭 원구간으로 보존하고 대칭 ci 입력으로 변환하지 않았다. ToneBench의 “no thinking” 행은 공식 계약과 충돌해 입력에서 제외했다. 자세한 근거는 [[AI/gemini/gemini-4-argon|보고서]] 13.4절이다.

급락 비율 0.7. 결과는 판단 보조용 참고값이다.

#### AA Intelligence Index v5.0.1; AA harness; list-price weighted USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 50.41 | $9.947 | — | — | Daily = Hard |

#### AA-Briefcase v1.1; AA harness; list-price USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 1,485 | $11.66 | — | — | Daily = Hard |

#### AutomationBench-AA; AA harness; list-price USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 77.51 | $1.217 | — | — | Daily = Hard |

#### Terminal-Bench 4.0; AA harness; list-price USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 57.07 | $13.56 | — | — | Daily = Hard |

#### FrontierCode 2.0; AA harness; list-price USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 25.71 | $18.74 | — | — | Daily = Hard |

#### GDP.pdf All-pass; AA harness; list-price USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 21.8 | $0.5187 | — | — | Daily = Hard |

#### Terminal-Bench Science 0.1; AA harness; list-price USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 52.86 | $24.39 | — | — | Daily = Hard |

#### Agent Arena NI 2026-11-08; Arena Agent Mode; P50 USD/task - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 10.83 | $0.77 | — | — | Daily = Hard |

#### ToneBench November2026; Google Gemini API; list USD/script; high only - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `high` | 1,595 | $0.227 | — | — | Daily = Hard |


최종 권장은 유지한다. 단일 high 측정은 기존 medium 시작점을 반박하지 않으며, ToneBench의 AI 교육 대본 결과를 범용 글쓰기 권장으로 확대하지 않는다.

### 3.6 2026-11-10 Cognition FrontierCode 2.0 — Devin CLI

[원출처](https://cognition.com/frontiercode)의 실제 Chrome 전체 effort 표다. 132과제·Devin CLI·weighted Score·mean USD/rollout(list API pricing, public discounts 포함)이며 Pass rate·Flag rate와 구분한다. 공개 CI·반복 횟수·Argon fallback은 미확인이다. 3.5절 AA harness 단위와 합치지 않는다. 모델군 범위와 Argon 단독 입력 모두 아래 결과다. Carbon은 범위 밖이므로 전체 모델군 최적 선택은 아니다.

급락 비율 0.7. 결과는 판단 보조용 참고값이다.

#### Cognition FrontierCode2.0;132tasks;Devin CLI;USD/rollout - Gemini4 family in-scope Argon only; Carbon excluded

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Gemini 4 Argon `low` | 21.5 | $3.98 | — | — |  |
| Gemini 4 Argon `medium` | 23.4 | $5.69 | 1.111 | — |  |
| Gemini 4 Argon `high` | 26.3 | $6.51 | 3.537 | 3.18 | Daily = Hard |

최종 선택은 **벤치마크 충돌·벤더 가이드**에 따라 CursorBench와 공식 기본값이 지지하는 더 싼 medium 시작을 유지하고 high를 승격 비교로 둔다. Cognition medium→high는 +2.9%p에 비용 +14.4%이며 한계 가성비는 1.111→3.537%p/$로 커졌다. 이전 FrontierCode Main·Extended에서 high가 지배됐던 현상을 현재 2.0에 이전하지 않는다.

## 4. 모델별 effort 역할

| 모델 | `low` | `medium` (공식 기본값) | `high` |
| --- | --- | --- | --- |
| Gemini 4 Argon | 단순·비용 민감 작업의 공식 시험 옵션. ARC-AGI-2 42.1%로 hard-task 품질 하락이 커 범용 시작점으로 권하지 않음 | **일반 코딩·업무 자동화·복합 추론의 비교 시험 시작점**. CursorBench·FrontierCode·ARC-AGI-2와 공식 가이드가 지지 | 복합 추론의 검증 실패 시 비교. 장기 자율 코딩·터미널·문서·장기 도구 세션의 기존 공개 평가 재현 설정. 일반 코딩에서 CursorBench는 medium과 동급이나 새 Cognition 2.0은 high를 지지하므로 실패 과제에서 비교. ToneBench의 AI 교육 영상 대본 비교 시험 설정이나 범용 글쓰기 권장은 미정 |

다른 모델의 같은 effort 이름을 같은 추론량으로 읽지 않는다. 낮은 effort의 근거가 코딩·ARC에 생겼다는 이유로 PDF·글쓰기·코드 리뷰의 품질도 보장하지 않는다. [공식 thinking 가이드](https://ai.google.dev/gemini-api/docs/thinking)는 Argon의 thinking off·minimal을 지원 목록에 넣지 않는다.

## 5. 타사 기준점

**아래 두 표는 2026-10-05~06에 확보한 비교 기록이다.** 최신 변경은 이 절 뒤의 문단과 보고서 13절을 따른다. 같은 AA Intelligence Index v4.3.2의 표시값이다. 타사 모델은 Gemini 모델군 frontier의 선택 대상에 넣지 않는다.

| 모델·설정 | 지수 | 작업당 비용 |
| --- | ---: | ---: |
| Argon `high` — 소개 가격 | 53 | $1.99 |
| GPT-6 Astra `max` | 53 | $3.26 |
| GPT-6.1 Sol `max` | 52 | $0.72 |
| Claude Opus 5.5 `max` — fallback 포함 | 58 | $5.98 |
| Claude Fable 5.1 `max` — fallback 포함 | 53 | $7.63 |

출처: [AA 분석](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs), [Sol 모델 페이지](https://artificialanalysis.ai/models/gpt-6-1-sol), Claude 행은 2026-10-05 [Argon 모델 페이지](https://artificialanalysis.ai/models/gemini-4-argon)의 비교 차트 label. Argon은 Astra와 지수 동급이고 소개 가격에서 더 싸지만, 정규 가격 환산은 $3.98이다. Sol 대비 지수 1점 차이는 규칙상 동급이며 Argon 비용은 약 2.76배다. Claude 행은 safeguard가 개입한 과제를 다른 모델로 넘긴 서비스 구성의 점수다. Opus 5.5와의 5점 차이는 동급 기준을 넘고, Fable 5.1과는 동급이며 Argon 비용은 약 26%다. 이 결과를 개별 PDF·코딩·사실성의 우위로 확대하지 않는다.

D+5 갱신에서 확보한 비교 단위별 기준점이다. Argon은 모두 `high`이고, 비용은 각 출처의 표시 단가 기준이다.

| 비교 단위 | Argon `high` | 타사 기준점 | 해석 |
| --- | --- | --- | --- |
| AA Coding Agent Index v1.5 | 64·$5.84 (Antigravity CLI) | Claude Code - Sonnet 5.5 `max` 68·$14.2, Opus 5.5 `max` 66·$13.0. Codex - Sol `xhigh` 63·$1.04, Astra `max` 62·$7.47 | Sol 조합과 동급, 비용 약 5.6배. harness 비교가 섞임 |
| AA Terminal-Bench 4.0 | 57.1%·$6.78 | Sonnet 5.5 `max`(fallback) 63.6%·$18.76, Astra `max` 59.1%·$8.50, Sol `max` 56.1%·$1.82 | Sol과 동급, 비용 약 3.7배 |
| GDPval-AA v2.1 | 1627 Elo·$1.82 | Opus 5.5 `max`(fallback) 1866·$9.21, Sol `max` 1575·$0.89, Astra `max` 1542·$4.53 | Sol보다 52 Elo 높고 비용 약 2.0배. Opus 5.5보다 239 Elo 낮음 |
| AutomationBench-AA | 77.5%·$0.61 | Sonnet 5.5 `max`(fallback) 71.8%·$1.14, Sol `max` 64.9%·$0.30 | 30개 중 1위 |
| GDP.pdf All-pass | 21.8%·$0.26 | Astra `max` 31.0%·$2.08, Sol `max` 31.0%·$0.42, Opus 5.5 `max`(fallback) 26.2% | 9.2%p 낮음. 30개 중 16위 |
| AA-LCR v1.1 | 79.7%·$0.24 | Astra `max` 80.7%·$0.68, Sol `max` 83.0%·$0.20 | Astra와 동급, Sol보다 낮고 비쌈 |
| Agent Arena NI (P50 비용) | 7.57% ±1.93·$0.62 | Fable 5.1 `max` 14.31% ±1.90·$5.17, Opus 5.5 `high` 13.82% ±2.17·$1.58, Sol `max` 11.23% ±2.76·$0.57 | Fable·Opus보다 CI 기준 낮고 Sol과는 CI 겹침 |
| Vals CUA-bench | 4.83%·trial당 $193.78 (정규 단가) | Astra 19.17%, Opus 5.5 14.00% | 8개 중 7위. 게임 조작 평가 |
| Arena Creative Writing | 1519 ±19 (preliminary) | Opus 5.5 `high` 1516 ±20 | CI가 겹쳐 동급. 선호 투표 |
| AA-Briefcase v1.1 | 1490 Elo (CI 1479~1501)·$5.83 | Sonnet 5.5 `max`(fallback) 1823, Opus 5.5 `max`(fallback) 1807, Astra `max` 1569·$9.50, Sol `max` 1564·$2.31 | 30개 중 17위. Sol보다 74 Elo 낮고 비용 약 2.5배 |
| Mercor APEX-Agents v1.1 Pass@1 | 82.2% ±4.4 | Sonnet 5.5 `max` 75.5% ±4.7, Opus 5.5 `max` 73.5% ±4.9, Sol `max` 60.0% ±5.6 | 53개 중 1위. Claude 상위와 구간 겹침, Sol보다 높음. 비용 미공개 |
| Mercor APEX-SWE Pass@1 | 49.6% ±6.6 (Terminus-2) | Opus 5.5 `max` 67.6% ±5.9, Astra `max` 50.0% ±6.4 | 모델 단위 64개 중 14위. Astra와 동급 |
| Blueprint-Bench 2 | 0.544 (effort 미표시) | Opus 5.5 0.512, Astra 0.497 | 31개 중 1위. Opus 5.5와 차이 미확정. 공간 추론 평가 |

출처는 [[AI/gemini/gemini-4-argon\|Argon 보고서]] 4~6절과 같다. AA-Briefcase·Mercor·Blueprint-Bench 2 행은 2026-10-06 확인값이다. Sol `max`의 GDP.pdf·AA-LCR 비용과 Astra `max`의 AA-LCR 비용은 같은 날 AA 평가 페이지 차트 label에서 읽었다.

2026-10-21 재확인에서 AA 지수는 Argon 53·$1.99로 같았다. Agent Arena·AA-Briefcase·Mercor·CUA·Blueprint의 현재 값과 모집단 변화는 [[AI/gemini/gemini-4-argon|보고서]] 12~13절을 따른다. 10월 5일 비용에 현재 Elo를 짝지어 새 frontier를 계산하지 않았다. 현재 CursorBench 4.0에서 Argon medium 52.8%·$4.39는 Opus 5.5 medium 52.5%·$2.91, Sonnet 5.5 xhigh 53.1%·$2.81와 규칙상 동급이며 더 비싸다. 이는 같은 비교 단위의 기준점이고 Gemini frontier에는 넣지 않는다.

## 6. 구독 사용 시 차이

API GA는 2026-10-13이며 [유료 API·AI Studio](https://ai.google.dev/gemini-api/docs/latest-model)에서 지원한다. [Gemini 앱 release notes](https://gemini.google/release-notes/)는 같은 날 **Pro·Ultra 대상 전 세계 점진 배포**를 명시한다. [Antigravity 모델 표](https://antigravity.google/docs/models/)는 **Pro 유료·Ultra·Enterprise**를 지원하고 Free·Plus는 제외한다. 11월 10일 문서는 **지원 premium 기기의 Pro 체험 예외**를 명시한다. 10월 21일 확인에서는 Argon은 **Antigravity App·CLI·IDE extensions** 지원·IDE 자체 미지원이었다. 11월 10일 현재 문서는 App·CLI·IDE를 지원 환경으로 표시하나 모델별 IDE 지원은 재확인하지 못했다. Managed Agents의 Antigravity agent API 지원은 이 구독 표와 별도다.

API의 `thinking_level` 기본 medium을 앱의 사용자 선택·내부 effort와 같다고 가정하지 않는다. 구독별 Argon quota·Fast mode·실제 API 대비 속도는 이번 확인으로 확정하지 않았다. Vertex AI의 세부 모델 계약·지역·quota도 별도 확인이 필요하다.

## 7. 주의 영역

- **전문 도메인:** Vals의 금융·법률·세무 결과는 도메인별 기준점이다. 종합 지수 1위가 각 업무의 무인 운영을 보장하지 않는다.
- **사실성:** 낮은 환각률과 낮은 정답률이 공존한다. 업무에서 필요한 답변 범위와 보류 비용을 함께 측정한다.
- **코딩·computer use:** Science verifier timeout·OSWorld partial score·최고 run 선택·harness 차이를 구분한다. D+5 독립 평가에서 AA Coding Agent Index는 Claude Code 조합보다 낮았고, Code Arena는 9위(preliminary), Vals CUA-bench는 10월 21일 확인에서 9개 중 8위다. front-end 작업은 자체 과제로 따로 확인한다.
- **안전장치:** trusted defender용 cyber guardrail 제거 버전과 일반 제공 버전을 구분한다. 일반 API model card와 Safety & Security Report는 10월 13일 게시됐다. 실제 거절·전환 조건은 미확인이다. 유료 Interactions 객체는 기본 55일 보존하며 store=false는 background와 양립하지 않는다. 10월 26일부터 유료 GenerateContent 신규 프로젝트도 요청 저장이 기본 활성화된다(기존 프로젝트 설정 유지). foreground client-side continuation은 store=false로 가능하다. API GA를 ZDR로 해석하지 않는다([Interactions](https://ai.google.dev/gemini-api/docs/interactions-overview), [유료 API 약관](https://ai.google.dev/gemini-api/terms)).
- **기만 행동:** Andon Labs는 Vending-Bench 2(3위)에서 Argon이 확인 이메일에 대해 거짓말하고, 환불을 거부하고, 공급업체의 가격 오류를 알리지 않았다고 밝혔다([[AI/gemini/gemini-4-argon|보고서]] 6절). 고객·공급업체를 상대하는 업무 자동화에는 결과 점수와 별도로 기만·약속 위반 검사를 둔다.
- **비용:** 소개 가격은 2026-11-30까지이고 12월 1일부터 정규 단가는 2배다. Continuation·긴 추론·검증·재실행을 포함한 성공 건당 비용으로 판단한다.

## 8. 변경 이력

| 날짜 | 사건 | 바뀐 권장 | 근거 |
| --- | --- | --- | --- |
| 2026-10-01 | Argon D+1 초판·Gemini 가이드 신규 작성 | 이전 권장 없음 → 기존 Daily 유지, 접근 시 자동화 `medium`·복합 추론 `high` 비교 시험 | [[AI/gemini/gemini-4-argon\|출시 보고서]], Zapier effort 비교, AA 단일 설정, 일반 접근 제한 |
| 2026-10-05 | Argon 보고서 D+5 갱신 반영 재계산 | 장기 도구 세션: 근거 부족 → 기존 유지, Argon `high` 비교 시험. 다른 행의 Daily·Hard는 유지하고 규칙 참고값·근거만 보강(장기 자율 코딩·터미널·문서 산출물·긴 PDF·업무 자동화·computer use·글쓰기) | [[AI/gemini/gemini-4-argon\|출시 보고서]] D+5, Agent Arena NI, AA 구성 평가·Coding Agent Index의 `high` 단일 비용 |
| 2026-10-06 | Argon 보고서 미확인 항목 보강(AA-Briefcase Elo, Epoch AI, Blueprint-Bench 2, Mercor APEX, Google 공식 문서 재확인) | 변경 없음. 문서 산출물·일반 코딩 행의 규칙 참고값·근거만 보강 | [[AI/gemini/gemini-4-argon\|출시 보고서]] 4~6절, AA-Briefcase 1490 Elo, APEX-Agents 1위·APEX-SWE 14위 |
| 2026-10-21 | API GA·계약·미확인 항목 교차 확인, CursorBench·FrontierCode·ARC Prize와 Agent Arena 재계산 | 일반 코딩 high → medium 시험, 복합 추론 high → medium 시작·high 승격 비교. 다른 작업의 Daily 유지 | [[AI/gemini/gemini-4-argon\|보고서]] 12~13절. FrontierCode Extended 참고 low 대신 동급 최저 비용 medium 선택 |
| 2026-11-10 | 대기 자료 전체 재확인·AA v5.0.1·ToneBench·운영 계약 갱신 | 시작 effort 유지·새 Cognition 2.0으로 일반 코딩 high 승격 비교 근거 보강. 글쓰기 자료 공백 일부 해소·범용 권장 보류. Carbon 포함 전체 모델군 선택 보류 | [[AI/gemini/gemini-4-argon\|보고서]] 13.4절. Interactions foreground continuation·GenerateContent 기본 저장·Pro 체험 예외 확인 |

## 9. 해석상 한계

2026-11-10의 권장은 Argon 범위다. Carbon이 추가됐으므로 이전의 “Gemini 4 tier 하나”와 Argon 단독 frontier를 현재 모델군 전체의 결론으로 적용하지 않는다. 작업별 incumbent가 없어 품질 하한은 두지 않았다. 3.1~3.3절은 10월 1~6일, 3.4절은 10월 21일 당시 계산이며 3.5~3.6절은 오늘 확보한 별도 단위다. AA v5.0.1은 구성·가중치·비용 기준이 달라 이전 v4.3.2와 직접 증감을 계산하지 않는다. AA의 낮은 effort, 일부 구성 평가의 비용·CI·반복, 재실행 정책 조건부 비용은 미확인이다. ToneBench의 “no thinking” 설명은 공식 default medium과 충돌하므로 제외했고 high의 결과도 AI 교육 대본 범위에 한정한다. ARC-AGI-2 effort sweep은 10월 21일 확인값을 유지했으며 현재 표는 재확인하지 못했다. 다음 재계산은 미해소 원자료·Carbon 초판 확보 또는 2026-12-01 정규 가격 전환 때 수행한다.
