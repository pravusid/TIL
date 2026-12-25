---
title: ChatGPT 모델·effort 선택 가이드
tags:
  - chatgpt
  - ai/model
  - ai/benchmark
aliases:
  - ChatGPT 모델 선택 가이드
---

# ChatGPT 모델·effort 선택 가이드

#chatgpt

> [!abstract] TLDR
>
> - **출처:** [[AI/gpt/gpt-6-3-astra|GPT-6.3 Astra 보고서]], [[AI/gpt/gpt-6-2-sol|GPT-6.2 Sol 보고서]], [[AI/gpt/gpt-6-2-astra|GPT-6.2 Astra 보고서]], [[AI/gpt/gpt-6-1-terra|GPT-6.1 Terra 보고서]], [[AI/gpt/gpt-6-1-sol|GPT-6.1 Sol 보고서]], [[AI/gpt/gpt-6-sol-luna|GPT-6 Sol·Luna 보고서]], [[AI/gpt/gpt-6-astra|GPT-6 Astra 보고서]], [GPT-6.3 Astra 출시 발표](https://openai.com/ko-KR/index/introducing-gpt-6-3-astra/), [GPT-6.2 출시 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/), [CursorBench](https://cursor.com/cursorbench), [AA Codex CAI](https://artificialanalysis.ai/agents/coding-agents/codex), [AA Astra](https://artificialanalysis.ai/models/gpt-6-2-astra)·[Sol](https://artificialanalysis.ai/models/gpt-6-2-sol), [Zapier](https://zapier.com/benchmarks), [Vals AI](https://www.vals.ai/benchmarks/vals_index), [Cognition](https://cognition.com/frontiercode). 앞선 측정의 개별 출처는 3절에 남겨 둔다.
> - **원문 기준:** 2026-12-25 갱신(GPT-6.3 Astra D+14, GPT-6.2 Astra·Sol D+38). 현재 모델군 GPT-6.3 Astra·GPT-6.2 Sol·GPT-6.1 Terra·GPT-6 Luna. 직접 평가가 남은 작업에만 GPT-6.1 Sol·GPT-6.2 Astra·GPT-6 Astra를 쓴다. 시점별 출처는 3절, 가격은 2026-12-25 확인(변경 없음).
> - **주제:** 작업 유형별 OpenAI GPT 모델·effort 선택
> - **핵심 결론:** 범용 Daily·Hard는 GPT-6.2 Sol `medium`·`high`를 유지한다. 장기 코딩과 터미널의 시작점도 6.2 Sol(`medium`, `high`)로 옮기고, 품질 승격은 GPT-6.3 Astra `high` → `xhigh`로 쓴다. 코드 리뷰는 GPT-6.1 Terra `high`, 긴 PDF는 Terra `medium`, 글쓰기는 6.2 Sol `low`에서 시작한다. 문서 산출물은 6.2 Sol `high`로, 장기 도구 세션은 6.3 Astra `medium`으로 바꾼다. 사실 질의는 GPT-6.1 Sol `high`를 유지한다. 대량 처리는 GPT-6 Luna `medium`이다. persistent 모드는 effort 단계가 아닌 장시간 목표용 별도 실험이다.
> - **적용 조건:** API 작업당 비용과 공개 벤치마크 기준이다. 최신 판단은 3.13·3.14절, 유지된 설정은 해당 행의 기존 평가를 따른다. 실제 도입은 동일 입력의 완전 해결률·성공 건당 비용·사람의 수정 부담을 확인한다.

## 1. 현재 권장안

### 1.1 작업 유형별 선택

2026-12-25 갱신과 현 모델군 재계산은 3.13절, 같은 날 벤치마크를 보강해 문서 산출물과 장기 도구 세션을 바꾼 근거는 3.14절, 2026-12-13 GPT-6.3 Astra 출시 비교는 3.12절에 둔다. 2026-11-18 출시 비교는 3.9절, 추가 원표와 재계산은 3.10절이다. 직접 비교가 부족한 행은 3.1~3.8절의 비교 단위와 설정을 따른다.

| 그룹 | 작업 유형 | Daily | Hard | 최후 승격 | 규칙 참고값 | 근거 |
| --- | --- | --- | --- | --- | --- | --- |
| 코딩 | 일반 코딩·디버깅·리팩터링 | GPT-6.2 Sol `medium` | GPT-6.2 Sol `high`(검증 실패 시 비교) | GPT-6.2 Sol `max` → GPT-6.3 Astra `xhigh` | Cognition FrontierCode 2.0 모델군: Daily=Hard Sol `medium`, 최후 Sol `max`(6.3 Astra `max`는 6.2 Astra `xhigh`에 지배당함) / CursorBench 4.1 모델군: Daily Sol `medium`, 단계 Sol `high`·`max`·6.3 Astra `high`, Hard 6.3 Astra `xhigh`, 최후 6.3 Astra `max` | 벤치마크 충돌·벤더 가이드. 두 평가 모두 Daily는 Sol `medium`이다. Cognition에서는 Sol `max` 48.2%와 6.3 Astra `max` 48.4%의 통과율이 같아 Astra 이득이 없다. Cursor에서는 6.3 Astra `xhigh` 64.4%·$6.49가 Sol `max` 57.3%·$1.67보다 +7.1%p다. Sol `max`에서 테스트·요구사항 실패가 반복될 때만 6.3 Astra `xhigh`를 비교한다. 6.3 Astra `medium`·`high`는 Cognition에서 Sol `max`보다 낮아 승격용으로 쓰지 않는다(3.12절) 2026-12-25 FrontierCode-AA 2.0에서도 Daily는 6.2 Sol `medium` 41.4%·$0.46이다. 6.3 Astra `medium` 44.8%·$1.19가 Hard 참고값이지만 Cognition에서는 Sol `max`보다 낮아 승격 순서를 유지한다(3.13절) Ramp SWE-Bench v2(비공개 500과제, `high`, native harness)도 6.2 Sol 73.4%·$1.05로 6.1 Sol 59.6%·$0.74보다 높고, 6.3 Astra 76.4%·$3.49와는 3%p 차이라 이 순서를 뒷받침한다. Terra 70.4%·$0.46은 Codex에서의 비용 우선 후보다(3.14절) |
| 코딩 | 장기 자율 코딩·대규모 저장소 | GPT-6.2 Sol `medium`. 코드베이스 질의응답이 중심이면 GPT-6.1 Sol과 비교 | GPT-6.2 Sol `xhigh` | GPT-6.3 Astra `high` | VulcanBench v4(하한 6.1 Sol `medium` 86.44): Daily=Hard 6.2 Sol `low` / AA CAI v2.1(하한 없음, 6.1 Sol은 `max`만 측정): Daily 6.2 Sol `low`, 단계 `medium`·`high`·`xhigh`, Hard 6.3 Astra `high` | 벤치마크 충돌·행동 문제: 같은 judge 쌍의 VulcanBench에서 6.2 Sol `medium` 88.94·23/23·$0.33·4.4분은 6.1 Sol `medium` 86.44·22/23·$0.40·10.6분보다 높고 싸고 빠르다. 반대로 CAI `max`는 6.1 Sol 52.16·$1.51이 6.2 Sol 48.62·$1.22보다 높다. 차이는 코드베이스 질의응답인 SWE-Atlas(59.95 대 46.24)에서 나오고, Terminal-Bench는 6.2가 높다(58.08 대 54.04). 구현·수정 작업은 6.2로 바꾸고 질의응답 중심 작업만 6.1을 비교한다. VulcanBench는 6.2 전 effort가 23/23으로 포화돼 `low`를 고를 근거로 쓰지 않는다. CAI에서 6.2 Sol `low`는 37.16으로 `medium` 45.35보다 크게 낮다. Hard는 `high`보다 2.3점 높은 `xhigh` 49.79·$0.90, 최후는 6.3 Astra `high` 53.58·$2.15다. `max` 55.29·$6.20은 +1.7점이라 자동 승격하지 않는다(3.13절) |
| 코딩 | 터미널·환경 구축 | GPT-6.2 Sol `high` | GPT-6.3 Astra `high` | GPT-6.3 Astra `xhigh` | AA TB 4.1 6.2 Sol 단독: Daily=Hard `high`, 최후 `max` / 6.3 단독: Daily `medium`, 단계 `high`, Hard `xhigh`(`max` 지배당함) / 모델군(하한 없음): Daily Terra `low`, Hard 6.3 Astra `xhigh` | 표본 한계·품질 하한: 모델군 Daily Terra `low`는 15.2%라 쓰지 않는다. AA에서 6.2 Sol `high` 58.1%·$0.77은 기존 Daily 6.1 Sol `xhigh` 53.5%보다 높다. 공식 tbench.ai `max`에서도 6.2 Sol 61.5% ±2.8·$1.06이 6.1 Sol 60.9% ±3.0·$1.92와 동급이면서 싸다. 6.2 Sol `max` 60.1%·$1.29는 6.3 Astra `medium` 60.6%·$1.26에 지배당하므로 Hard에서 뺀다. 6.3 Astra `high` 64.1%·$2.39 → `xhigh` 66.7%·$3.10이 다음 단계이고 `max` 66.2%·$5.67은 이득이 없다. AA 비용은 과제당 3회 합계다(3.13절) |
| 코딩 | 코드 리뷰 | GPT-6.1 Terra `high`. 잡음 최소화가 우선이면 GPT-6.1 Sol `high` | GPT-6.2 Astra `high` | 저장소 전체 탐색·수정: GPT-6.2 Sol `xhigh` → `max` → GPT-6.3 Astra `xhigh` | Macroscope F1(하한 6.1 Sol `high`): Daily Terra `medium`, Hard 6.2 Astra `high` / Frontier Review(같은 하한): Daily Terra `high`, 단계 Terra `xhigh`, Hard 6.2 Astra `high` / Bug Hunt 3회·같은 judge: Daily 6.2 Sol `medium`, 단계 `xhigh`·`max`, Hard 6.3 Astra `xhigh` | 두 직접 리뷰 평가가 모두 Terra를 가리켜 Daily를 바꾼다. Frontier Review에서 Terra `high`는 PR당 2.78개(95% CI 2.32–3.27)·$0.16, 6.1 Sol `high`는 1.75개(1.42–2.08)·$0.32로 구간이 겹치지 않고 precision도 81% 대 80%로 비슷하다. Macroscope critical recall도 54.8% 대 35.7%다. `medium`과 `high`는 동급이지만 추가 비용이 $0.04~0.22라 critical recall이 높은 `high`를 쓴다. 6.1 Sol의 장점은 Macroscope SNR 6.93 대 3.45다. Hard의 6.2 Astra `high`는 3.83개·$1.12, F1 83.2로 6.3 Astra `high`(2.98개, 81.6)보다 많이 찾지만 SNR은 2.65로 낮아 게시 전 검증을 둔다. 저장소 전체 수정에서 6.2 Sol `xhigh` 49.0/105·$3.89는 6.1 Sol `xhigh` 42.7·$4.35보다 많이 고치고 관측 범위가 겹치지 않는다. 주어진 diff 리뷰와 전체 탐색의 점수·비용은 합치지 않는다. 평가 운영사는 모두 리뷰 제품을 판매한다(3.13절) |
| 지식작업·글쓰기 | 문서·리서치·보고서 산출물 | GPT-6.2 Sol `high`. 단일 산출물과 데이터 분석은 GPT-6.1 Sol `high`와 비교 | GPT-6.2 Sol `xhigh` | GPT-6.3 Astra `high` → `xhigh`(템플릿·근거 검증 실패 시) | AA-Briefcase v1.1(2026-12-25): Daily 6.2 Sol `medium`, Hard 6.3 Astra `xhigh`, 최후 6.3 Astra `max` / GDPval-AA: 6.2 Sol은 `max`만 있어 새로 계산하지 않음 | 벤치마크 충돌: 근거가 많은 쪽을 따라 6.1 Sol에서 바꾼다. Briefcase에서 6.2 Sol은 모든 effort에서 6.1 Sol보다 높다(`high` 1539 대 1470). OpenAI 내부 GDPval v2도 `high` 42.7% 대 40.2%, `xhigh` 45.0% 대 40.0%이고 출력 토큰은 더 적다. `max`끼리는 APEX-Agents 66.6% 대 60.0%, GDP.xlsx 32.7% 대 26.1%다. 반대로 GDPval-AA는 6.2 Sol `max` 1552가 6.1 Sol `max` 1613보다 낮고 6.1 `high` 1533과 동급이며, Plotly도 40/43 대 43/43이라 해당 유형은 6.1과 비교한다. `medium`은 GDPval v2에서 34.8%로 `high`보다 7.9%p 낮아 시작점으로 쓰지 않는다. `xhigh` 1571·$1.01은 `high` 1539·$0.79와 CI가 분리된다. 6.3 Astra는 `high` 1645·$3.91, `xhigh` 1687·$5.88이고 `max`는 $14.43이라 자동 승격하지 않는다(3.13·3.14절) |
| 지식작업·글쓰기 | 긴 문서·다수 PDF 종합 | GPT-6.1 Terra `medium` | GPT-6.2 Sol `xhigh` | — | GDP.pdf v1.1(하한 없음, 6.1 Sol 미측정): Daily Luna `medium`, 단계 Luna `high`~`max`·Terra `medium`, Hard 6.2 Sol `xhigh`, 최후 6.3 Astra `max` / AA-LCR(과거 기록): Daily=Hard Luna `max` | 품질 하한·버전 변경: v1.1은 생성·채점 방식이 바뀌어 기존 Daily 6.1 Sol의 32.0%와 연결할 수 없고 6.1 Sol 결과도 없다. Luna `medium` 26.6%는 완전 통과율이 낮아 Daily로 쓰지 않는다. Terra `medium` 41.8%·$0.037은 6.2 Sol `medium` 41.2%·$0.063보다 싸고 동급이다. 6.2 Sol `xhigh` 45.2%·$0.12가 다음 단계다. 6.3 Astra `max` 47.6%·$0.80은 +2.4%p에 6.7배 비용이라 기본 경로에서 뺀다. 완전 통과율이 절반 미만이므로 원문 분할과 인용 검사를 먼저 둔다. 텍스트만 다루는 AA-LCR에는 6.2·6.3 결과가 없다(3.13절) |
| 지식작업·글쓰기 | 사실 정확성이 중요한 질의 | GPT-6.1 Sol `high` | GPT-6 Astra `high` | — | AA-Omniscience v1.1: Daily Sol `xhigh`, Hard Astra `high`; 최종 Daily는 비용·동급 차이로 Sol `high` 유지 | 벤치마크 충돌·비용 외 제약: 새 Omniscience v1.1에서 Sol `high` 지수 41.0·$0.004933 → `xhigh` 42.3667·$0.009176은 동급 기준 안의 +1.3667점에 비용 약 1.86배라 `high`를 유지한다. 사실 누락이 검증된 경우만 `xhigh` 또는 Astra `high`를 비교하고 정확도·환각률을 따로 확인한다. Terra의 낮은 환각률이나 OpenAI 오류 유도 평가의 경제성만으로 일반 지식 회수를 대체하지 않는다(3.8절). 6.2 대체 근거 부족(3.9절) 6.3 Astra는 Omniscience 지수가 모든 effort에서 6.2 Astra보다 낮고(`max` 43.2 대 50.0) `max` 환각률이 64%라 승격 후보에서 뺀다(3.12절) 2026-12-25 재확인에서 `high`의 지수·환각률은 6.1 Sol 41.0·49.0%, 6.2 Sol 38.3·60.0%, 6.3 Astra 43.1·53.0%라 Daily를 유지한다(3.13절) Epoch SimpleQA Verified `max`도 6.1 Sol 73.9%가 6.2 Sol 70.8%보다 높다(3.14절) |
| 지식작업·글쓰기 | 글쓰기 | GPT-6.2 Sol `low` | GPT-6.3 Astra `medium`(원고 품질 필요 시) | — | ToneBench 12월 22일 board: Daily 6.2 Sol `low`, Hard 6.3 Astra `medium` | 참고값을 따른다. 6.2 Sol `low` 1,994(95% 1,958–2,031)·$0.053은 기존 Daily GPT-6 Sol `medium` 1,820·$0.057과 기존 Hard `max` 1,888·$0.124보다 높고 싸다. 6.2 Sol은 effort를 올려도 점수가 오르지 않는다. 6.3 Astra `medium` 2,195(2,154–2,238)·$0.23은 `max` 2,194·$0.70과 같다. 11월 9일 board의 Elo와는 비교하지 않는다. 표본 한계: 영어 영상 원고 10개이며 기술 문서·한국어로 확대하지 않는다(3.13절) 창작 선호 투표인 Arena Creative Writing에서도 6.3 Astra `max`가 1550으로 GPT 중 1위다. 반면 6.2 Sol `max`는 1389로 6.1 Sol 1420보다 낮으므로 창작은 6.3 Astra부터 비교한다(3.14절) |
| 에이전트 운영 | 업무 자동화·도구 사용 | GPT-6.2 Sol `medium` | GPT-6.3 Astra `high` | GPT-6.3 Astra `xhigh` | Zapier 1.5.3 pass^5 모델군(6.2 미등재): Daily Terra `max`, 단계 6.3 Astra `medium`·`high`, Hard 6.3 Astra `xhigh`(`max` 지배당함) / Zapier 1.0.6(2026-11-18): Daily Sol `medium`, Hard 6.2 Astra `high`, 최후 6.2 Astra `max` | 버전 차이·표본 한계: 1.5.3에 6.2 Sol·Astra가 없어 Daily는 1.0.6 근거의 Sol `medium`을 유지한다. Terra `max` 24%는 완전 통과율이 낮아 시작점으로 쓰지 않는다. 승격은 같은 단가의 6.3 Astra로 바꾸고, 1.5.3에서 `max` 45.0%·$1.18이 `xhigh` 45.0%·$0.89에 지배당해 최후를 `xhigh`로 낮춘다. AutomationBench-AA(부분 점수)에서 6.3은 6.2 Astra보다 0.5~3.8점 낮아 실제 업무의 최종 상태로 확인한다(3.12절) 2026-12-25 AutomationBench-AA 1.5(부분 점수)에서는 `medium` 이상의 6.3 Astra가 6.2 Astra보다 높아 위 역전은 1.0.6에 한정된다. 새 버전의 참고값은 Daily 6.2 Sol `high` 67.4%·$0.23(`medium` 64.7%·$0.20)이다. Zapier 1.5.3에 6.2가 여전히 없어 완전 통과율로 확인할 수 없으므로 `medium`을 유지하고 `high`를 첫 비교 설정으로 둔다(3.13절) |
| 에이전트 운영 | computer use | GPT-6.1 Terra `high`(결과 검증 가능한 작업) | GPT-6.1 Sol `max` | GPT-6 Astra `max` | OSWorld 2.1: Daily Terra `high`, 중간 Terra `xhigh`·Sol `medium`·`high`, Hard Sol `max`, 최후 Astra `max` / ALE 단독 Terra: Daily=Hard `medium` | 벤더 측정·작업별 구분: 화면 조작은 OSWorld 참고값을 따라 Terra `high`(68.7%·$0.51)로 변경한다. `medium`(66.7%·$0.50)보다 $0.01에 +2.0%p다. 어려운 과제는 Sol `medium`(73.5%·$0.65)·`high`를 거쳐 `max`(78.0%·$1.15)를 비교한다. Terra `max`(74.2%·$1.19)는 Sol `max`에 지배당한다. 복잡하거나 검증이 어려운 과제는 여전히 Sol `medium`부터 시작한다. 2026-11-10 재확인에서도 동일 버전·effort별 독립 OSWorld 비용과 CI는 미확보(3.8절·Terra 보고서 12절). 6.2 대체 근거 부족(3.9절) 2026-12-25에도 OSWorld에 6.2·6.3 독립 결과가 없다(3.13절) |
| 에이전트 운영 | 장기 도구 세션·역할 분리 | GPT-6.3 Astra `medium`. 비용 우선은 GPT-6.1 Sol `medium` | —(`high`는 미측정) | GPT-6.3 Astra `max` | Agent Arena 2026-12-23 Overall IPS(하한 6.1 Sol `medium` 10.4): Daily=Hard 6.3 Astra `medium`, 최후 6.3 Astra `max` | 참고값을 따른다. 6.3 Astra `medium` 21.1(95% CI 18.7–23.5)·P50 $0.79는 이전 Daily 6.1 Sol `medium` 10.4(9.2–11.5)·$0.43보다 뚜렷이 높고, 이전 Hard Terra `max` 13.6(12.5–14.7)·$0.97을 더 싸게 앞선다. 6.2 Sol `max` 12.2·$1.06과 6.2 Astra `max` 14.7·$3.60도 지배한다. `max` 29.5·$3.95는 비용이 5배라 실패한 세션에만 쓴다. Vending-Bench 3에서도 6.3 Astra `max`는 평균 $73.6k로 6.2 Sol $12.4k, Terra $11.4k보다 높다. 과제 배정이 통제되지 않은 관찰 자료이므로 자체 세션의 완료율로 확인한다. persistent는 장시간 목표의 별도 실험이다(3.12·3.14절) |
| 추론·대량 처리 | 복합 추론·설계 | GPT-6.2 Sol `medium` | GPT-6.2 Sol `high` → GPT-6.3 Astra `high` 비교 | GPT-6.3 Astra `xhigh` → `max`(실패 과제) | AA v5.0.2 모델군(하한 Sol `medium` 52.4): Daily Sol `medium`, 단계 Sol `high`·`max`, Hard 6.3 Astra `high`, 최후 6.3 Astra `max` / Vals Index v2.3 6.3 단독: Daily `medium`, Hard `xhigh`, 최후 `max` | 참고값을 따르되 비용 외 제약: 6.3 Astra `high` 61.1·$1.95는 6.2 Astra `high`를 지배하고, `xhigh` 62.2·$2.74는 6.2 Astra `max`를 지배한다. `max` 64.0은 `xhigh`보다 +1.8점(동급 기준 안)에 비용 2.2배라 실패 과제에만 쓴다. 6.3 Astra `medium` 57.2·$1.01은 Sol `max` 57.3·$1.01에 지배당한다. persistent 63.0·$18.53은 `max`에 지배당한다(3.12절) 2026-12-25 v5.1.1에서도 같은 순서다. 6.2 Sol `medium` 47.9·$0.47 → `high` 51.1·$0.65, 6.3 Astra `high` 57.6·$2.39 → `xhigh` 58.9·$3.38 → `max` 61.5·$8.71이며 persistent 60.8·$30.53은 `max`에 지배당한다(3.13절) 연구 수학 ArXivMath 11월에서도 6.2 Sol 85.7%·$1.31 → 6.3 Astra 95.9%·$7.03 순서다(`max`, 3.14절) |
| 추론·대량 처리 | 대량·단순·자동 검증 처리 | GPT-6 Luna `medium` | GPT-6.1 Terra `medium` | GPT-6.2 Sol `medium`(품질 실패 후) | AA v5.1.1(하한 Luna `medium` 16.28): Daily Terra `low`, 이후 단계는 3.13절 | 비용 외 제약: 절대 비용과 자동 검증을 우선해 Luna `medium` 16.3점·$0.05를 유지한다. 지수 비용은 Terra `low` 25.0점·$0.08과 가깝지만 도구 작업에서는 $0.016 대 $0.098로 벌어진다(AutomationBench-AA). 검증 실패가 잦으면 Terra `medium` 33.7점·$0.20으로 바꾼다. 최후는 v5.1.1에서 집계가 끝난 6.1 Sol 대신 같은 단가의 6.2 Sol `medium` 47.9점·$0.47로 바꾼다. 6.2 Sol `low` 35.9점·$0.22는 Terra `medium`과 큰 차이가 없다(3.13절) |

### 1.2 가장 단순한 운영안

| 역할 | 설정 |
| --- | --- |
| 범용 Daily | GPT-6.2 Sol `medium` |
| 범용 Hard | GPT-6.2 Sol `high` |
| 품질 우선 승격 | GPT-6.3 Astra `high` → `xhigh`(복합 추론·전문 산출물·자동화·터미널·장기 코딩). 일반 코딩은 Sol `max` 뒤 6.3 Astra `xhigh`. `max`는 같은 과제의 검증 실패에만 |
| 대량 처리 | GPT-6 Luna `medium` → GPT-6.1 Terra `medium` → GPT-6.2 Sol `medium` |
| 문서 산출물 | GPT-6.2 Sol `high` → `xhigh` → GPT-6.3 Astra `high` |
| 장기 도구 세션 | GPT-6.3 Astra `medium` → `max` |
| 긴 PDF 종합 | GPT-6.1 Terra `medium` → GPT-6.2 Sol `xhigh` |
| 글쓰기 | GPT-6.2 Sol `low`, 높은 품질은 GPT-6.3 Astra `medium` |
| 검증 가능한 화면 조작 | GPT-6.1 Terra `high` → GPT-6.1 Sol `max`를 비교. 6.2 전환은 결과 검증 후 |
| 코드 리뷰 | GPT-6.1 Terra `high`로 시작하고 미탐지가 확인되면 GPT-6.2 Astra `high`를 비교. 저장소 전체 탐색·수정은 GPT-6.2 Sol `xhigh`부터 |

### 1.3 승격 조건

- 테스트·빌드가 실패하거나 요구사항이 빠지면 Sol `medium`에서 `high`를 비교한다. 같은 입력에서 여전히 검증 실패가 남으면 1.1의 작업별 승격을 적용한다.
- 업무 자동화에서 최종 상태 assertion이 반복 실패하면 Astra `high`를 비교하고, 실패가 남으면 `xhigh`까지만 올린다. 문서에서 인용 누락·템플릿 오류·검토자 반려가 나오면 6.2 Sol `xhigh`, 그래도 남으면 6.3 Astra `high`를 비교한다. 장기 도구 세션이 미완료로 끝나면 6.3 Astra `max`를 비교한다.
- 코드 리뷰에서 놓친 결함이 재현되면 Terra `high` → 6.2 Astra `high`를 비교한다. 반대로 채택되지 않는 댓글이 많으면 6.1 Sol `high`로 바꾼다. 글쓰기가 반려되면 6.2 Sol의 effort를 올리지 말고 6.3 Astra `medium`으로 바꾼다.
- 터미널·computer use에서는 작업 예산·접근 권한과 최종 상태를 확인한다. API 출력이 잘리면 출력 한도와 컨텍스트를 먼저 확인한다. API의 새 대화는 effort를 명시하고 기존 대화는 prefix를 보존한다.
- GPT-6.3 Astra persistent는 effort를 올리는 단계로 쓰지 않는다. 결과·제약·검증 기준을 적은 목표가 있고, `max`가 실패했으며, 몇 시간의 비용과 구독 사용량을 감수할 때만 시험한다. API에서는 `reasoning.effort` 대신 `reasoning.experimental.persistent.deadline: "24h"`와 `clock` 도구를 쓰고, `reasoning_deadline_exceeded`를 실패로 기록한다.
- 실패 건만 재실행하는 정책은 실제 승격률과 조건부 비용을 포함해서 평가한다. 테스트 통과, 저장 결과, 근거 링크를 독립적으로 확인하고 제한·가용하지 않은 검증·fallback은 완료 보고에 기록한다.

### 1.4 모델 등급·effort·multi-agent 수를 따로 선택한다

[OpenAI 직원이라고 밝힌 Ted Sanders의 HN 설명](https://news.ycombinator.com/item?id=50249160)(10월 26일 발언, 2026-10-28 확인)은 `Luna < Terra < Sol < Astra`를 **일반적인 출발점**으로 제시한다. 품질만 우선하면 Astra, 비용도 고려하면 Sol, 비용에 매우 민감하면 Terra·Luna라는 구분이다. 이는 관계자의 정성 설명이며, 작업별 비용·품질을 계산한 1.1의 권장표를 대체하지 않는다.

| 조절 축 | 구분해서 판단할 내용 |
| --- | --- |
| 모델 등급·크기 | 기본 능력·신뢰도·희귀 사실 회수·토큰 단가. 최신 작은 모델이 특정 작업에서 이전 큰 모델을 앞설 수도 있다 |
| reasoning effort | 같은 모델의 추론량과 추가 시간·토큰. 큰 모델로 바꾸는 것과 같은 조절이 아니다 |
| multi-agent 수 | 작업을 여러 agent로 나누는 실행 구성. 모델 크기나 한 agent의 effort 증가와 구분한다. 공개 결과로는 단독 실행이 기본값이다(3.14절) |

Sanders는 Terra의 기술 커뮤니케이션·빠른 vision/computer use를 장점 후보로 들었다. API에서는 Sol보다 저렴하면서 Luna보다 높은 능력이 필요한 중간 선택지, 구독에서는 한도 여유·의사소통·속도 개선의 선택지라는 설명이다. 구독 배수나 모든 작업의 성능 동급을 보장한 발언은 아니다. 버전 번호도 출시 순서·모델군 관계·개선 폭을 함께 표현하므로 숫자만으로 우열을 정하지 않는다.

[기술 문서 후속 답글](https://news.ycombinator.com/item?id=50250664)에서 그는 충분한 테스트 없이 일반 권고를 내리지 않겠다고 밝혔다. Terra의 가독성과 Astra의 오류 탐지·희귀 상황 대응·긴 지침 준수는 비교해 볼 가설이다. [일반화 한계에 관한 답글](https://news.ycombinator.com/item?id=50252944)도 다른 사용자·언어·문서 유형에 통용되는 통계적 우위를 판단할 데이터가 없다고 설명한다. 기술 문서는 같은 입력으로 가독성·정확도·지침 준수·수정 부담을 따로 확인하며, 이 발언만으로 기존 글쓰기·문서 기본값을 교체하지 않는다. 상세 맥락은 [[AI/gpt/gpt-6-1-terra|Terra 보고서]] 9.1절을 따른다.

## 2. 모델군 구성과 가격

| 모델 | 포지션 | 입력 / 출력 (1M) | 캐시 읽기 | 컨텍스트 | effort (기본값) | 보고서 |
| ---- | ------ | ---------------- | --------- | -------- | --------------- | ------ |
| GPT-6.3 Astra (`gpt-6.3-astra`) | 전문 산출물·복합 추론·자동화·터미널의 품질 승격. 오디오·동영상 직접 이해 | $8 / $40 | $0.40 | 1.05M | `low`~`max`, persistent(effort 대신 24h deadline). API 생략 시 `medium`, Codex catalog `low` | [[AI/gpt/gpt-6-3-astra\|GPT-6.3 Astra]] |
| GPT-6.2 Astra (`gpt-6.2-astra`) | 6.3 Astra와 같은 단가의 직전 Astra. Cognition 일반 코딩·회귀 비교 | $8 / $40 | $0.40 | 1.05M | `low`~`max` (신규 통합 권장 `medium`, API 생략 시 기본값 미확인) | [[AI/gpt/gpt-6-2-astra\|GPT-6.2 Astra]] |
| GPT-6.2 Sol (`gpt-6.2-sol`) | 일상 기술·비기술 작업의 범용 기본 | $2 / $10 | $0.10 | 1.05M | `low`~`max` (신규 통합 권장 `medium`, API 생략 시 기본값 미확인) | [[AI/gpt/gpt-6-2-sol\|GPT-6.2 Sol]] |
| GPT-6 Astra (`gpt-6-astra`) | 직전 Astra. 기존 평가·회귀 비교 | $10 / $50 | $1.00 | 1.05M | `low`~`max` (API 문서 미기재, Codex CLI `low`) | [[AI/gpt/gpt-6-astra\|GPT-6 Astra]] |
| GPT-6.1 Sol (`gpt-6.1-sol`) | 직전 범용 Sol. 직접 평가가 남아 있는 작업·회귀 비교 | $2 / $10 | $0.10 | 1.05M | `low`~`max` (`medium`) | [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol]] |
| GPT-6.1 Terra (`gpt-6.1-terra`) | 시각 작업·computer use·검증 가능한 중간 비용 경로 | $1 / $5 | $0.05 | 1.05M | `none`·`low`~`max` (`medium`) | [[AI/gpt/gpt-6-1-terra\|GPT-6.1 Terra]] |
| GPT-6 Luna (`gpt-6-luna`) | 저비용·대량 처리 | $0.10 / $0.50 | $0.01 | 1.05M | `none`~`max` (`medium`) | [[AI/gpt/gpt-6-sol-luna\|GPT-6 Sol·Luna]] |
| GPT-6 Sol (`gpt-6-sol`) | GPT-6.1 Sol로 대체됨 | $2 / $10 | $0.20 | 1.05M | `none`~`max` (`medium`) | [[AI/gpt/gpt-6-sol-luna\|GPT-6 Sol·Luna]] |

- GPT-6.3 Astra는 최대 입력 922K·최대 출력 128K, cutoff 2026-05-18이다. 가격·272K 초과 구간·Batch·Fast는 6.2 Astra와 같다. Pro mode와 Ultrafast는 지원하지 않는다. 오디오는 초당 20 input tokens로 과금하고, 동영상은 `video_read` 도구의 frame·소리 토큰만 과금한다. Persistent reasoning(beta)은 별도 요율 없이 토큰을 더 쓴다. [모델 문서](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)
- GPT-6.2 Astra·Sol은 최대 입력 922K·최대 출력 128K다. 272K 이하 Standard 캐시 쓰기(30분/12시간)는 Astra $10/$20, Sol $2.50/$5다. 입력 272K를 넘으면 요청 전체의 입력·캐시 2배, 출력 1.5배가 적용된다.
- 6.2 API Batch·Fast는 Standard의 0.5배·2배. Ultrafast는 태평양 시간 2027-02-28까지 3배, 2027-03-01부터 6배다. Standard·Fast·Batch는 US/EU, Ultrafast는 US residency를 지원한다. [Astra 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-astra), [Sol 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- **Background completion window(public beta):** Responses API에서 2시간 창은 30%, 8시간 창은 40% 할인된다. 6.3·6.2 Astra, 6.2 Sol, 6.1 Terra, 6 Luna가 대상이다. Standard tier만 되고 stream을 쓸 수 없으며 일반 요청과 cache를 공유하지 않는다. Batch 할인은 50%다. [Background 문서](https://developers.openai.com/api/docs/guides/background)(2026-12-25)
- **모델군에 넣지 않은 신규 모델:** GPT-Ada는 [Voyager](https://openai.com/index/voyager) 파트너 신청제이고 공개 가격이 없다. [GPT-6.2 Cyber](https://openai.com/index/introducing-gpt-6-2-cyber)는 별도 승인이 필요하며 $40 / $200이다. 11월 23일 ChatGPT에 들어간 6.2 Sol 대화형 변형은 API `gpt-6.2-sol`과 다른 모델이다.

기존 모델 사양과 당시 확인 기록을 아래에 둔다.

- GPT-6.1 Sol·GPT-6 Sol·GPT-6 Luna의 컨텍스트는 1,050,000, 최대 출력은 128,000토큰이다. GPT-6 Astra도 컨텍스트 1,050,000, 최대 입력 922,000, 최대 출력 128,000토큰이고 knowledge cutoff는 2026-04-30이다([OpenAI 모델 문서](https://developers.openai.com/api/docs/models/gpt-6-astra), 2026-10-06 확인). GPT-6.1 Sol 모델 문서의 최대 입력도 922,000토큰이다.
- GPT-6 Astra의 API 기본 effort는 모델 문서·latest model guide·reasoning guide 어디에도 없다(2026-10-06 확인). Reasoning guide는 GPT-6.1 Sol·GPT-6 Sol·GPT-6 Luna만 `medium` 기본으로 적는다. Codex CLI 번들 catalog의 Astra 기본값은 `low`다(6절).
- 입력이 272K를 넘으면 요청 전체의 입력·캐시 단가가 2배, 출력 단가가 1.5배가 된다. GPT-6.1 Sol은 $4 / $0.20 / $15, GPT-6 Astra는 $20 / $2 / $75다. 이 구간의 GPT-6.1 Sol 입력 단가는 272K 이하 GPT-6 Astra의 40%다.
- Batch·Flex는 50%, Fast mode는 2배, Regional processing은 10% 할증이다. GPT-6.1 Sol은 현재 모델 문서 기준 Fast·Ultrafast 모두 US·EU data residency를 지원한다([모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-sol), 2026-10-21 확인).
- GPT-6.1 Sol은 `none`·`minimal`을 지원하지 않고 Chat Completions에서 tool 호출이 안 된다. `none`이 필요한 작업은 GPT-6 Luna·GPT-6.1 Terra를 비교한다. 추론을 끈 설정이 작업당 최저 비용을 보장하지는 않는다.
- GPT-6.1 Sol Ultrafast는 10월 8일 Responses API에 출시됐다(`service_tier: "ultrafast"`). [공식 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-sol)의 단가는 Standard의 6배다(272K 이하 입력 $12·캐시 읽기 $0.60·캐시 쓰기 $15·출력 $60/1M tokens). Astra Ultrafast는 US residency만 지원한다. Codex의 최대 8배 생성 속도 주장은 Astra에 해당하며 Sol에 그대로 적용하지 않는다.
- 10월 6일 API usage tier가 Build·Launch·Grow로 개편됐다. Sol Standard 한도는 각각 5K·10K·15K RPM, 1M·4M·40M TPM이며 조직 dashboard에서 실제 한도를 확인한다([changelog](https://developers.openai.com/api/docs/changelog), [rate limits](https://developers.openai.com/api/docs/guides/rate-limits)).
- Luna는 10월 6일 공개 beta가 된 [Decisions API](https://developers.openai.com/api/docs/guides/decisions)의 유일한 지원 모델이다. 분류·라우팅·rubric 점수용 typed answer를 반환한다. OpenAI의 Responses 대비 약 10배 속도 주장은 이 경로에 한정하며, 요약문·자유형 문서·일반 JSON 추출과 같은 작업으로 확장하지 않는다.
- 2026-10-26 GPT-6.1 Terra가 추가됐다. GPT-5.6 Terra의 후속이며 Sol과 Luna 사이의 등급이다.

- Terra는 최대 출력 128,000토큰, knowledge cutoff 2026-06-01, 캐시 쓰기 $1.25(30분)·$2.50(12시간)다. 입력 272K 초과면 전체 요청 입력·캐시 2배·출력 1.5배다. Tool 호출은 Responses API를 쓴다([Terra 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.1-terra), 2026-10-27).

## 3. 비교 단위별 frontier

2026-10-27 Terra 초판에서 AA 지수·구성 평가 11개 비교 단위를 같은 날짜의 공개 페이지 데이터로 재계산했다. 각 `AA` 표와 GDP.pdf·HLE·CritPt에는 현재 모델군의 확보한 설정(Astra·Sol 6.1·Luna `low`~`max`, Terra 6.1 `none`~`max`, 총 21개)을 넣고, 이전 Daily 설정의 현재 점수를 품질 하한으로 썼다. GDPval Elo의 공개 구간은 반폭으로 입력했다. 지수 비용은 가중 평균, 구성 평가 비용은 해당 평가의 작업당 비용이다. CI가 없는 단위는 스킬의 동급 기준을 적용했다. 지배당한 설정도 보존한다.

그 밖의 OpenAI 출시 차트·Cognition·VulcanBench·ARC·글쓰기는 2026-10-05, MacroscopeBench는 2026-10-21 확인 기록이다. Terra 값이 없어 기존 frontier를 유지했다. 이 기록을 10월 27일 전체 재측정으로 읽지 않는다. 특히 3.1의 CAI v1.5는 3.6의 v2.0과 다른 비교 단위다. 이후 같은 날 Browser Use Chrome 확장으로 공식 차트 6종을 확보해 3.7에 별도로 계산했다. 기존 OSWorld 2.0·오류 유도 평가·과학 표는 과거 비교 단위 기록으로 남기며 3.7과 섞지 않는다.

### 3.1 코딩

DeepSWE v1.1: OpenAI 출시 차트(GPT-6.1 Sol·GPT-6 Sol·Astra), GPT-6 Luna는 GPT-6 Sol·Luna 출시 차트. Harness 미공개, 작업당 비용, 신뢰구간 미공개.

#### DeepSWE v1.1 (OpenAI)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 73
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 2.4 | $0.0057 | — | — |  |
| GPT-6 Luna `medium` | 44.5 | $0.052 | 909.3 | — |  |
| GPT-6 Luna `high` | 59.3 | $0.084 | 462.5 | 0.51 |  |
| GPT-6 Luna `xhigh` | 61.3 | $0.11 | 76.92 | 0.17 |  |
| GPT-6.1 Sol `low` | 64.4 | $0.17 | 51.67 | 0.67 |  |
| GPT-6 Luna `max` | 66.6 | $0.22 | 44 | 0.85 |  |
| GPT-6.1 Sol `medium` | 73 | $0.42 | 32 | 0.73 | Daily |
| GPT-6.1 Sol `high` | 75.2 | $0.65 | 9.565 | 0.30 | Hard |

지배당한 설정:

- GPT-6 Sol `low` (37.2, $0.16) ← GPT-6 Luna `xhigh`
- GPT-6 Sol `medium` (56.6, $0.38) ← GPT-6 Luna `max`
- GPT-6 Sol `high` (65.3, $0.64) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `xhigh` (71.9, $0.79) ← GPT-6.1 Sol `high`
- GPT-6 Sol `xhigh` (66.6, $1) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `max` (71.9, $1.57) ← GPT-6.1 Sol `high`
- GPT-6 Astra `low` (67, $1.6) ← GPT-6.1 Sol `high`
- GPT-6 Sol `max` (68.8, $2.74) ← GPT-6.1 Sol `high`
- GPT-6 Astra `medium` (72.8, $3.08) ← GPT-6.1 Sol `high`
- GPT-6 Astra `high` (73.2, $3.92) ← GPT-6.1 Sol `high`
- GPT-6 Astra `xhigh` (74.1, $4.43) ← GPT-6.1 Sol `high`
- GPT-6 Astra `max` (73.2, $7.5) ← GPT-6.1 Sol `high`

FrontierCode 1.1 Extended(150)·Main(100): [Cognition](https://cognition.com/frontiercode) 리더보드를 렌더링해 확인한 전 모델·effort 값. Codex harness, rubric 가중 점수(blocking criterion 미통과는 0점), rollout당 평균 비용, 신뢰구간 미공개.

#### FrontierCode 1.1 Extended (Cognition, Codex)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 60.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 39.1 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 50.1 | $0.04 | 550 | — |  |
| GPT-6 Luna `high` | 51.3 | $0.05 | 120 | 0.22 |  |
| GPT-6 Luna `xhigh` | 51.4 | $0.06 | 10 | 0.08 |  |
| GPT-6 Luna `max` | 56.1 | $0.08 | 235 | 23.50 |  |
| GPT-6.1 Sol `low` | 58.1 | $0.21 | 15.38 | 0.07 |  |
| GPT-6.1 Sol `medium` | 60.4 | $0.31 | 23 | 1.49 | Daily |
| GPT-6 Sol `max` | 60.7 | $1.66 | 0.2222 | 0.01 |  |
| GPT-6 Astra `high` | 63.1 | $2.62 | 2.5 | 11.25 | Hard |
| GPT-6 Astra `max` | 64.5 | $3.93 | 1.069 | 0.43 |  |

지배당한 설정:

- GPT-6 Sol `low` (50.5, $0.38) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `high` (59.3, $0.43) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `xhigh` (60.4, $0.49) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `medium` (57.1, $0.66) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `max` (59.8, $0.72) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `high` (59.6, $0.87) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `xhigh` (59.1, $1.11) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (57.4, $1.5) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `medium` (60.3, $2.1) ← GPT-6 Sol `max`
- GPT-6 Astra `xhigh` (62.1, $2.86) ← GPT-6 Astra `high`

#### FrontierCode 1.1 Main (Cognition, Codex)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 50.2
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 25.7 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 35.5 | $0.05 | 326.7 | — |  |
| GPT-6 Luna `high` | 37.3 | $0.06 | 180 | 0.55 |  |
| GPT-6 Luna `max` | 42.4 | $0.1 | 127.5 | 0.71 |  |
| GPT-6.1 Sol `low` | 45.5 | $0.25 | 20.67 | 0.16 |  |
| GPT-6.1 Sol `medium` | 50.2 | $0.36 | 42.73 | 2.07 | Daily = Hard |
| GPT-6 Astra `high` | 50.9 | $3.01 | 0.2642 | 0.01 |  |
| GPT-6 Astra `max` | 53.3 | $4.59 | 1.519 | 5.75 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `xhigh` (37.1, $0.07) ← GPT-6 Luna `high`
- GPT-6 Sol `low` (37.3, $0.43) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `high` (48, $0.5) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `xhigh` (49.3, $0.56) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `medium` (45.9, $0.77) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `max` (47.6, $0.85) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `high` (47.7, $1.04) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `xhigh` (48.4, $1.32) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (45.3, $1.7) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `max` (49.3, $2.07) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `medium` (48.8, $2.43) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `xhigh` (50.6, $3.28) ← GPT-6 Astra `high`

AA Coding Agent Index v1.5: [AA Coding Agent 페이지](https://artificialanalysis.ai/agents/coding-agents) 데이터. DeepSWE v1.1·Terminal-Bench v4·SWE-Atlas-QnA 합성, Codex harness, 과제당 3회 pass@1 평균, 평균 API 작업당 비용, fallback 0건, 신뢰구간 미공개. GPT-6 Astra·Sol·Luna는 `max`만 있다.

#### AA Coding Agent Index v1.5 (Codex, 2026-10-05 기록)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 61.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `max` | 41.1 | $0.18 | — | — |  |
| GPT-6.1 Sol `low` | 57.2 | $0.5 | 50.31 | — |  |
| GPT-6.1 Sol `medium` | 61.4 | $0.7 | 21 | 0.42 | Daily = Hard |
| GPT-6.1 Sol `xhigh` | 62.9 | $1.04 | 4.412 | 0.21 |  |

지배당한 설정:

- GPT-6.1 Sol `high` (60.1, $0.89) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `max` (60.1, $1.55) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `max` (56.7, $2.99) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `max` (61.6, $7.47) ← GPT-6.1 Sol `xhigh`

VulcanBench Frontier v4(Code quality v3.18): [VulcanBench](https://vulcanbench.com/benchmarks/swe-v4-gpt61-sol-v318.html) 보고서·리더보드. Codex CLI 0.159.0·ChatGPT Pro 구독, 23개 과제 effort당 1회, combined score, CI 열은 task SE. 비용은 Codex receipt의 API 환산 추정치다. GPT-6.1 Sol `high` 이상은 23/23 통과로 정확도가 포화됐다.

#### VulcanBench Frontier v4 (Codex)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 86.44
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `medium` | 45.72 | $0.01 | — | — |  |
| GPT-6 Luna `high` | 57.35 | $0.05 | 290.8 | — |  |
| GPT-6 Luna `max` | 81.42 | $0.1 | 481.4 | 1.66 |  |
| GPT-6.1 Sol `low` | 86.22 | $0.31 | 22.86 | 0.05 |  |
| GPT-6.1 Sol `high` | 88.23 | $0.33 | 100.5 | 4.40 | Daily = Hard |
| GPT-6.1 Sol `xhigh` | 88.78 | $0.43 | 5.5 | 0.05 |  |
| GPT-6 Astra `xhigh` | 89.16 | $2.3 | 0.2032 | 0.04 |  |
| GPT-6 Astra `max` | 89.3 | $2.57 | 0.5185 | 2.55 |  |

지배당한 설정:

- GPT-6 Luna `low` (40.83, $0.03) ← GPT-6 Luna `medium`
- GPT-6 Luna `xhigh` (78.79, $0.16) ← GPT-6 Luna `max`
- GPT-6.1 Sol `medium` (86.44, $0.4) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `max` (88.35, $0.46) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `low` (67.62, $1.02) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (87.73, $1.48) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `high` (88.16, $1.71) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (87.43, $1.72) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `medium` (80.6, $1.76) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `xhigh` (85.94, $2) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `high` (82.83, $2.33) ← GPT-6 Astra `xhigh`
- GPT-6 Sol `max` (86.82, $2.52) ← GPT-6 Astra `xhigh`

Terminal-Bench 4.0: AA Intelligence Index 구성 평가(mini-swe-agent, 3회 평균 pass@1), 평가별 작업당 비용, 신뢰구간 미공개. AA Coding Agent Index의 Terminal-Bench v4(Codex)와는 다른 비교 단위다.

#### AA Terminal-Bench 4.0

- 품질 하한: 현재 Daily GPT-6.1 Sol `xhigh` 54.04
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 0 | $0.005448 | — | — |  |
| GPT-6 Luna `medium` | 2.525 | $0.07157 | 38.19 | — |  |
| GPT-6.1 Terra `low` | 15.15 | $0.1066 | 360.4 | 9.44 |  |
| GPT-6.1 Terra `medium` | 32.32 | $0.2757 | 101.6 | 0.28 |  |
| GPT-6.1 Terra `high` | 41.92 | $0.4375 | 59.28 | 0.58 |  |
| GPT-6.1 Sol `medium` | 47.98 | $0.6138 | 34.39 | 0.58 |  |
| GPT-6.1 Sol `high` | 51.52 | $0.8282 | 16.49 | 0.48 |  |
| GPT-6.1 Sol `xhigh` | 54.04 | $1.026 | 12.77 | 0.77 | Daily |
| GPT-6.1 Terra `max` | 55.56 | $1.485 | 3.298 | 0.26 |  |
| GPT-6.1 Sol `max` | 56.06 | $1.823 | 1.497 | 0.45 | 승격 단계 |
| GPT-6 Astra `xhigh` | 59.6 | $5.855 | 0.8767 | 0.59 | Hard |

지배당한 설정:

- GPT-6 Luna `high` (4.545, $0.1204) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (8.081, $0.1982) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (12.63, $0.2362) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `none` (26.77, $0.3788) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `low` (30.81, $0.3829) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (46.46, $0.657) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (41.92, $2.249) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (54.04, $4.047) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (49.49, $4.43) ← GPT-6.1 Sol `max`
- GPT-6 Astra `max` (59.09, $8.498) ← GPT-6 Astra `xhigh`

#### MacroscopeBench All bugs (코드 리뷰, 2026-10-21 추가)

[원표](https://macroscope.com/benchmark)·[방법론](https://macroscope.com/blog/macroscopebench)을 교차 확인했다. 같은 prompt·tool·harness·judge로 3회 반복한 Score(known-bug recall과 precision의 조화평균)와 평균 리뷰당 API 비용이다. 캐시 포함·judge 비용 제외, CI와 fallback 유무는 미공개다. 현재 Daily `medium` 73.5를 하한으로 계산했다. 기존 코딩 벤치마크와 분리한다.

| 설정 | Score | 작업당 비용 | 한계 가성비 | 규칙 참고 역할 |
| --- | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 44.7 | $0.02 | — | — |
| GPT-6 Luna `medium` | 62.4 | $0.03 | 1770 | — |
| GPT-6 Luna `high` | 65.6 | $0.05 | 160 | — |
| GPT-6 Luna `xhigh` | 68.2 | $0.06 | 260 | — |
| GPT-6 Luna `max` | 72.5 | $0.13 | 61.43 | — |
| GPT-6.1 Sol `medium` | 73.5 | $0.28 | 6.67 | — |
| GPT-6.1 Sol `high` | 76.7 | $0.56 | 11.43 | Daily=Hard |
| GPT-6.1 Sol `xhigh` | 77.2 | $0.79 | 2.17 | — |
| GPT-6.1 Sol `max` | 78.5 | $1.05 | 5.00 | — |
| GPT-6 Sol `max` | 80.3 | $3.68 | 0.68 | 최후 승격 |

지배당한 설정: GPT-6.1 Sol `low` 70.6·$0.16 ← Luna `max`; GPT-6 Sol `low` 61.8·$0.36, `medium` 69.2·$0.69, `high` 74.3·$1.23, `xhigh` 77.2·$2.00은 더 싼 GPT-6.1 Sol에 지배당한다. Astra `max` 78.0·$7.87도 지배당한다. 1.1의 최종 Hard `max`는 Score 우열 확정이 아니라 recall 개선을 확인할 비교 단계다.

### 3.2 지식작업·글쓰기

GDPval-AA v2.1·AA-Briefcase v1.1: [AA 모델 페이지](https://artificialanalysis.ai/models/gpt-6-1-sol) 데이터의 Elo 원값과 평가별 작업당 비용. 신뢰구간은 Briefcase(95% CI 반폭)만 공개됐다. GDPval-AA는 GPT-6.1 Sol `high` 이상의 한계 가성비가 오히려 커져 급락이 없으므로 참고값이 frontier 최상위(`max`)로 나왔다.

#### AA GDPval-AA v2.1 (Elo)

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 1,521
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 1,041 | $0.003793 | — | — |  |
| GPT-6 Luna `medium` | 1,271 | $0.01694 | 17,504 | — |  |
| GPT-6 Luna `high` | 1,352 | $0.0319 | 5,438 | 0.31 |  |
| GPT-6 Luna `xhigh` | 1,373 | $0.04572 | 1,514 | 0.28 |  |
| GPT-6 Luna `max` | 1,445 | $0.08935 | 1,638 | 1.08 |  |
| GPT-6.1 Sol `medium` | 1,459 | $0.2312 | 103.5 | 0.06 |  |
| GPT-6.1 Sol `high` | 1,521 | $0.4277 | 312.9 | 3.02 |  |
| GPT-6.1 Sol `xhigh` | 1,553 | $0.5585 | 242.5 | 0.77 | Daily = Hard |
| GPT-6.1 Sol `max` | 1,608 | $0.8935 | 164.2 | 0.68 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Terra `low` (1,204, $0.04439) ← GPT-6 Luna `high`
- GPT-6.1 Terra `none` (1,287, $0.09189) ← GPT-6 Luna `max`
- GPT-6.1 Sol `low` (1,323, $0.105) ← GPT-6 Luna `max`
- GPT-6.1 Terra `medium` (1,325, $0.1058) ← GPT-6 Luna `max`
- GPT-6.1 Terra `high` (1,353, $0.1602) ← GPT-6 Luna `max`
- GPT-6.1 Terra `xhigh` (1,415, $0.2565) ← GPT-6.1 Sol `medium`
- GPT-6.1 Terra `max` (1,476, $0.502) ← GPT-6.1 Sol `high`
- GPT-6 Astra `low` (1,403, $0.8545) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (1,498, $1.822) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (1,537, $2.432) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (1,569, $3.038) ← GPT-6.1 Sol `max`
- GPT-6 Astra `max` (1,584, $4.529) ← GPT-6.1 Sol `max`

#### AA-Briefcase v1.1 (Elo)

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 1,466
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 740.3 | $0.006086 | — | — |  |
| GPT-6 Luna `medium` | 1,097 | $0.03312 | 13,177 | — |  |
| GPT-6 Luna `high` | 1,186 | $0.06221 | 3,073 | 0.23 |  |
| GPT-6 Luna `xhigh` | 1,235 | $0.0825 | 2,403 | 0.78 |  |
| GPT-6 Luna `max` | 1,336 | $0.17 | 1,161 | 0.48 |  |
| GPT-6.1 Sol `medium` | 1,361 | $0.4644 | 83.19 | 0.07 |  |
| GPT-6.1 Terra `max` | 1,402 | $0.8078 | 119.4 | 1.44 |  |
| GPT-6.1 Sol `high` | 1,466 | $0.8369 | 2,197 | 18.40 | Daily |
| GPT-6.1 Sol `xhigh` | 1,502 | $1.039 | 178.4 | 0.08 | Hard |
| GPT-6.1 Sol `max` | 1,555 | $2.313 | 41.91 | 0.23 | 최후 승격 |
| GPT-6 Astra `max` | 1,568 | $9.502 | 1.814 | 0.04 |  |

지배당한 설정:

- GPT-6.1 Terra `low` (1,030, $0.08483) ← GPT-6 Luna `xhigh`
- GPT-6.1 Sol `low` (1,114, $0.1771) ← GPT-6 Luna `max`
- GPT-6.1 Terra `medium` (1,191, $0.1837) ← GPT-6 Luna `max`
- GPT-6.1 Terra `none` (1,227, $0.2202) ← GPT-6 Luna `max`
- GPT-6.1 Terra `high` (1,264, $0.2756) ← GPT-6 Luna `max`
- GPT-6.1 Terra `xhigh` (1,333, $0.4059) ← GPT-6 Luna `max`
- GPT-6 Astra `low` (1,255, $1.443) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (1,460, $3.94) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (1,504, $4.764) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (1,543, $6.564) ← GPT-6.1 Sol `max`

#### GDP.pdf All-pass (AA)

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 32
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 9 | $0.0166 | — | — |  |
| GPT-6 Luna `medium` | 13.8 | $0.01743 | 5,787 | — |  |
| GPT-6 Luna `high` | 18.2 | $0.01883 | 3,157 | 0.55 |  |
| GPT-6 Luna `xhigh` | 18.6 | $0.02066 | 217.6 | 0.07 |  |
| GPT-6 Luna `max` | 22.8 | $0.02855 | 532.8 | 2.45 |  |
| GPT-6.1 Terra `low` | 25.6 | $0.1644 | 20.61 | 0.04 |  |
| GPT-6.1 Terra `medium` | 28.4 | $0.1667 | 1,214 | 58.90 |  |
| GPT-6.1 Terra `max` | 28.6 | $0.2352 | 2.921 | 0.00 |  |
| GPT-6.1 Sol `medium` | 30 | $0.3375 | 13.69 | 4.69 |  |
| GPT-6.1 Sol `high` | 32 | $0.3494 | 167.7 | 12.26 | Daily = Hard |
| GPT-6 Astra `xhigh` | 32.2 | $1.913 | 0.1279 | 0.00 |  |

지배당한 설정:

- GPT-6.1 Terra `none` (23.2, $0.1645) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `high` (28, $0.1712) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (26.6, $0.1823) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `low` (27, $0.3341) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `xhigh` (31.8, $0.3681) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `max` (31, $0.4199) ← GPT-6.1 Sol `high`
- GPT-6 Astra `low` (30.4, $1.696) ← GPT-6.1 Sol `high`
- GPT-6 Astra `medium` (30.4, $1.72) ← GPT-6.1 Sol `high`
- GPT-6 Astra `high` (31, $1.795) ← GPT-6.1 Sol `high`
- GPT-6 Astra `max` (31, $2.076) ← GPT-6 Astra `xhigh`

#### AA-LCR v1.1

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 82.33
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 74 | $0.009561 | — | — |  |
| GPT-6 Luna `medium` | 78.33 | $0.009635 | 58,177 | — |  |
| GPT-6 Luna `high` | 79.33 | $0.009704 | 14,607 | 0.25 |  |
| GPT-6 Luna `xhigh` | 80 | $0.009817 | 5,889 | 0.40 |  |
| GPT-6 Luna `max` | 83.33 | $0.01019 | 9,000 | 1.53 | Daily = Hard |
| GPT-6.1 Sol `low` | 84 | $0.1899 | 3.709 | 0.00 |  |

지배당한 설정:

- GPT-6.1 Terra `none` (67.67, $0.09464) ← GPT-6 Luna `max`
- GPT-6.1 Terra `low` (81, $0.0949) ← GPT-6 Luna `max`
- GPT-6.1 Terra `medium` (80.67, $0.09526) ← GPT-6 Luna `max`
- GPT-6.1 Terra `high` (82.33, $0.0959) ← GPT-6 Luna `max`
- GPT-6.1 Terra `xhigh` (81.67, $0.09713) ← GPT-6 Luna `max`
- GPT-6.1 Terra `max` (82.67, $0.1026) ← GPT-6 Luna `max`
- GPT-6.1 Sol `medium` (83.33, $0.1902) ← GPT-6.1 Sol `low`
- GPT-6.1 Sol `high` (82.33, $0.1914) ← GPT-6.1 Sol `low`
- GPT-6.1 Sol `xhigh` (79.67, $0.1935) ← GPT-6.1 Sol `low`
- GPT-6.1 Sol `max` (83, $0.1994) ← GPT-6.1 Sol `low`
- GPT-6 Astra `low` (80, $0.9501) ← GPT-6.1 Sol `low`
- GPT-6 Astra `medium` (79.67, $0.9533) ← GPT-6.1 Sol `low`
- GPT-6 Astra `high` (80, $0.9597) ← GPT-6.1 Sol `low`
- GPT-6 Astra `xhigh` (80, $0.9699) ← GPT-6.1 Sol `low`
- GPT-6 Astra `max` (80.67, $0.9973) ← GPT-6.1 Sol `low`

#### Factuality no-error rate (OpenAI, 2026-09-29 기록)

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 95.5
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 72.3 | $0.0024 | — | — |  |
| GPT-6 Luna `medium` | 82.5 | $0.0033 | 11,333 | — |  |
| GPT-6 Luna `high` | 87.5 | $0.0045 | 4,167 | 0.37 |  |
| GPT-6 Luna `xhigh` | 89.8 | $0.0062 | 1,353 | 0.32 |  |
| GPT-6 Luna `max` | 92.4 | $0.012 | 448.3 | 0.33 |  |
| GPT-6.1 Sol `medium` | 93.7 | $0.06 | 27.08 | 0.06 |  |
| GPT-6.1 Sol `high` | 95.5 | $0.08 | 90 | 3.32 | Daily = Hard |
| GPT-6.1 Sol `xhigh` | 95.9 | $0.1 | 20 | 0.22 |  |
| GPT-6 Astra `high` | 96.1 | $0.48 | 0.5263 | 0.03 |  |

지배당한 설정:

- GPT-6.1 Sol `low` (92.3, $0.05) ← GPT-6 Luna `max`
- GPT-6 Sol `low` (88.6, $0.05) ← GPT-6 Luna `max`
- GPT-6 Sol `medium` (93.1, $0.07) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `high` (94.9, $0.1) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `xhigh` (95.5, $0.13) ← GPT-6.1 Sol `xhigh`
- GPT-6.1 Sol `max` (95.4, $0.13) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `max` (95.4, $0.18) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (93.7, $0.24) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (95.6, $0.31) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `xhigh` (96, $0.6) ← GPT-6 Astra `high`
- GPT-6 Astra `max` (96.1, $0.79) ← GPT-6 Astra `high`

AA-Omniscience Index(−100~100): AA 구성 평가, 평가별 작업당 비용. 정확도와 hallucination rate를 결합한 지수다.

#### AA-Omniscience Index

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 41.45
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | -9.167 | $0.0001753 | — | — |  |
| GPT-6.1 Terra `none` | 3.85 | $0.0001892 | 941,021 | — |  |
| GPT-6.1 Terra `low` | 23.72 | $0.0007558 | 35,059 | 0.04 |  |
| GPT-6.1 Sol `low` | 37.63 | $0.001455 | 19,910 | 0.57 |  |
| GPT-6.1 Sol `medium` | 39.95 | $0.002221 | 3,025 | 0.15 |  |
| GPT-6.1 Sol `high` | 41.45 | $0.004579 | 636.1 | 0.21 | Daily |
| GPT-6 Astra `medium` | 42.22 | $0.01502 | 73.44 | 0.12 |  |
| GPT-6 Astra `high` | 43.73 | $0.02722 | 124.3 | 1.69 | Hard |

지배당한 설정:

- GPT-6 Luna `medium` (-5.05, $0.0003669) ← GPT-6.1 Terra `none`
- GPT-6 Luna `high` (-5.5, $0.0005827) ← GPT-6.1 Terra `none`
- GPT-6 Luna `xhigh` (-1.833, $0.0009629) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `medium` (27.1, $0.001621) ← GPT-6.1 Sol `low`
- GPT-6 Luna `max` (0.65, $0.002523) ← GPT-6.1 Sol `medium`
- GPT-6.1 Terra `high` (28.38, $0.002952) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (40.55, $0.006963) ← GPT-6.1 Sol `high`
- GPT-6.1 Terra `xhigh` (28.7, $0.007605) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `xhigh` (40.87, $0.008224) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `max` (41.53, $0.01674) ← GPT-6 Astra `medium`
- GPT-6.1 Terra `max` (29.78, $0.03807) ← GPT-6 Astra `high`
- GPT-6 Astra `xhigh` (43.42, $0.05021) ← GPT-6 Astra `high`
- GPT-6 Astra `max` (43.4, $0.097) ← GPT-6 Astra `high`

#### Towards AI Writing (Elo)

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 1,910
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `low` | 1,950 | $0.05 | — | — |  |
| GPT-6 Sol `max` | 2,129 | $0.11 | 2,983 | — | Daily = Hard |

지배당한 설정:

- GPT-6.1 Sol `medium` (1,926, $0.05) ← GPT-6.1 Sol `low`
- GPT-6.1 Sol `high` (1,910, $0.06) ← GPT-6.1 Sol `low`
- GPT-6.1 Sol `xhigh` (1,976, $0.13) ← GPT-6 Sol `max`
- GPT-6.1 Sol `max` (1,974, $0.18) ← GPT-6 Sol `max`
- GPT-6 Astra `max` (1,968, $0.85) ← GPT-6 Sol `max`

### 3.3 에이전트 운영

AutomationBench 1.0.6: OpenAI 출시 차트, GPT-6 Luna는 GPT-6 Sol·Luna 출시 차트. 과제당 비용.

#### AutomationBench 1.0.6 (OpenAI)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 31.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 1.2 | $0.006 | — | — |  |
| GPT-6 Luna `medium` | 9.4 | $0.016 | 820 | — |  |
| GPT-6 Luna `high` | 14.5 | $0.021 | 1,020 | 1.24 |  |
| GPT-6 Luna `max` | 20.7 | $0.037 | 387.5 | 0.38 |  |
| GPT-6.1 Sol `low` | 24.7 | $0.16 | 32.52 | 0.08 |  |
| GPT-6.1 Sol `medium` | 31.7 | $0.19 | 233.3 | 7.17 | Daily |
| GPT-6.1 Sol `high` | 33.2 | $0.23 | 37.5 | 0.16 |  |
| GPT-6.1 Sol `xhigh` | 35.5 | $0.25 | 115 | 3.07 | 승격 단계 |
| GPT-6.1 Sol `max` | 36.1 | $0.3 | 12 | 0.10 |  |
| GPT-6 Astra `high` | 37.1 | $1.44 | 0.8772 | 0.07 |  |
| GPT-6 Astra `xhigh` | 39 | $1.5 | 31.67 | 36.10 | Hard |
| GPT-6 Astra `max` | 41.4 | $1.73 | 10.43 | 0.33 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `xhigh` (12.6, $0.025) ← GPT-6 Luna `high`
- GPT-6 Sol `low` (21.2, $0.19) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `medium` (26.9, $0.21) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `high` (31.2, $0.24) ← GPT-6.1 Sol `high`
- GPT-6 Sol `xhigh` (33.2, $0.27) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `max` (32, $0.34) ← GPT-6.1 Sol `max`
- GPT-6 Astra `low` (30.3, $1.08) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (34.1, $1.27) ← GPT-6.1 Sol `max`

AutomationBench-AA: AA 구성 평가, 평가별 작업당 비용. OpenAI 차트와 harness·과제 구성이 달라 다른 비교 단위다.

#### AutomationBench-AA

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 62.57
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 12.05 | $0.005878 | — | — |  |
| GPT-6 Luna `medium` | 40.46 | $0.01657 | 2,657 | — |  |
| GPT-6 Luna `high` | 47.82 | $0.02075 | 1,762 | 0.66 |  |
| GPT-6 Luna `max` | 53.17 | $0.0364 | 341.4 | 0.19 |  |
| GPT-6.1 Terra `low` | 56.25 | $0.07832 | 73.48 | 0.22 |  |
| GPT-6.1 Terra `medium` | 57.8 | $0.09567 | 89.52 | 1.22 |  |
| GPT-6.1 Terra `high` | 58.46 | $0.1082 | 52.74 | 0.59 |  |
| GPT-6.1 Terra `xhigh` | 59.93 | $0.1276 | 75.58 | 1.43 |  |
| GPT-6.1 Terra `max` | 60.17 | $0.1853 | 4.143 | 0.05 |  |
| GPT-6.1 Sol `medium` | 62.57 | $0.1963 | 218.3 | 52.70 | Daily |
| GPT-6.1 Sol `high` | 64.5 | $0.2258 | 65.19 | 0.30 |  |
| GPT-6.1 Sol `xhigh` | 66.57 | $0.2506 | 83.89 | 1.29 | Hard |
| GPT-6 Astra `high` | 66.61 | $1.295 | 0.03685 | 0.00 |  |
| GPT-6 Astra `xhigh` | 67.18 | $1.406 | 5.086 | 138.01 |  |
| GPT-6 Astra `max` | 68.49 | $1.596 | 6.945 | 1.37 |  |

지배당한 설정:

- GPT-6 Luna `xhigh` (47.8, $0.0233) ← GPT-6 Luna `high`
- GPT-6.1 Terra `none` (51.04, $0.08754) ← GPT-6.1 Terra `low`
- GPT-6.1 Sol `low` (52.57, $0.1594) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `max` (64.87, $0.2968) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (59.1, $0.9991) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (64.59, $1.177) ← GPT-6.1 Sol `xhigh`

#### OSWorld 2.0 offline (OpenAI, GPT-6.1 Sol chart)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 66.8
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `low` | 59 | $0.42 | — | — |  |
| GPT-6.1 Sol `medium` | 66.8 | $0.77 | 22.29 | — | Daily |
| GPT-6.1 Sol `high` | 69.6 | $0.96 | 14.74 | 0.66 | Hard |
| GPT-6.1 Sol `max` | 71.4 | $1.27 | 5.806 | 0.39 |  |
| GPT-6 Astra `max` | 73.5 | $9.44 | 0.257 | 0.04 | 최후 승격 |

지배당한 설정:

- GPT-6 Sol `low` (43.9, $1.01) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `xhigh` (69.4, $1.05) ← GPT-6.1 Sol `high`
- GPT-6 Sol `medium` (54, $1.38) ← GPT-6.1 Sol `max`
- GPT-6 Sol `high` (58.3, $1.71) ← GPT-6.1 Sol `max`
- GPT-6 Sol `xhigh` (60.5, $2.3) ← GPT-6.1 Sol `max`
- GPT-6 Astra `low` (62.2, $2.72) ← GPT-6.1 Sol `max`
- GPT-6 Sol `max` (64.4, $3.37) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (69.3, $5.36) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (70, $6.91) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (71.3, $7.49) ← GPT-6.1 Sol `max`

### 3.4 추론·대량 처리

AA Intelligence Index v4.3.2: [AA](https://artificialanalysis.ai/models/gpt-6-1-sol), 10개 평가, Index 과제당 가중 평균 비용. GPT-6.1 Sol `low`~`xhigh`와 GPT-6 Astra `low`~`xhigh`는 정수 표시값이다. 그래서 Astra `max`(52.7)가 `xhigh`(53)에 지배당한 결과는 반올림 영향일 수 있다. 복합 추론(하한 GPT-6.1 Sol `medium`)과 대량 처리(하한 GPT-6 Luna `medium`)로 두 번 계산했다.

#### AA Intelligence Index v4.3.2 (복합 추론)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 47.78
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 21.53 | $0.004517 | — | — |  |
| GPT-6 Luna `medium` | 29.93 | $0.01748 | 648.1 | — |  |
| GPT-6 Luna `high` | 32.93 | $0.02903 | 259.9 | 0.40 |  |
| GPT-6 Luna `xhigh` | 34.56 | $0.04218 | 124 | 0.48 |  |
| GPT-6.1 Terra `low` | 36.21 | $0.05464 | 132.8 | 1.07 |  |
| GPT-6 Luna `max` | 38.12 | $0.06782 | 145 | 1.09 |  |
| GPT-6.1 Terra `medium` | 41.32 | $0.09526 | 116.4 | 0.80 |  |
| GPT-6.1 Sol `low` | 42.08 | $0.1308 | 21.54 | 0.19 |  |
| GPT-6.1 Terra `high` | 43.87 | $0.1343 | 503.5 | 23.37 |  |
| GPT-6.1 Terra `xhigh` | 45.36 | $0.1937 | 25.18 | 0.05 |  |
| GPT-6.1 Sol `medium` | 47.78 | $0.2137 | 120.9 | 4.80 | Daily |
| GPT-6.1 Sol `high` | 50.24 | $0.3191 | 23.28 | 0.19 | 승격 단계 |
| GPT-6.1 Sol `xhigh` | 51.04 | $0.3929 | 10.85 | 0.47 |  |
| GPT-6.1 Sol `max` | 51.83 | $0.7242 | 2.401 | 0.22 |  |
| GPT-6 Astra `xhigh` | 52.39 | $2.309 | 0.349 | 0.15 | Hard |
| GPT-6 Astra `max` | 52.67 | $3.258 | 0.3029 | 0.87 |  |

지배당한 설정:

- GPT-6.1 Terra `none` (33.49, $0.1069) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `max` (48.11, $0.4035) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (45.78, $0.8175) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (49.57, $1.541) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (50.92, $1.725) ← GPT-6.1 Sol `max`

#### AA Intelligence Index v4.3.2 (대량 처리)

- 품질 하한: 현재 Daily GPT-6 Luna `medium` 29.93
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 21.53 | $0.004517 | — | — |  |
| GPT-6 Luna `medium` | 29.93 | $0.01748 | 648.1 | — | Daily |
| GPT-6 Luna `high` | 32.93 | $0.02903 | 259.9 | 0.40 | 승격 단계 |
| GPT-6 Luna `xhigh` | 34.56 | $0.04218 | 124 | 0.48 |  |
| GPT-6.1 Terra `low` | 36.21 | $0.05464 | 132.8 | 1.07 | 승격 단계 |
| GPT-6 Luna `max` | 38.12 | $0.06782 | 145 | 1.09 |  |
| GPT-6.1 Terra `medium` | 41.32 | $0.09526 | 116.4 | 0.80 | 승격 단계 |
| GPT-6.1 Sol `low` | 42.08 | $0.1308 | 21.54 | 0.19 |  |
| GPT-6.1 Terra `high` | 43.87 | $0.1343 | 503.5 | 23.37 | 승격 단계 |
| GPT-6.1 Terra `xhigh` | 45.36 | $0.1937 | 25.18 | 0.05 |  |
| GPT-6.1 Sol `medium` | 47.78 | $0.2137 | 120.9 | 4.80 | 승격 단계 |
| GPT-6.1 Sol `high` | 50.24 | $0.3191 | 23.28 | 0.19 | 승격 단계 |
| GPT-6.1 Sol `xhigh` | 51.04 | $0.3929 | 10.85 | 0.47 |  |
| GPT-6.1 Sol `max` | 51.83 | $0.7242 | 2.401 | 0.22 |  |
| GPT-6 Astra `xhigh` | 52.39 | $2.309 | 0.349 | 0.15 | Hard |
| GPT-6 Astra `max` | 52.67 | $3.258 | 0.3029 | 0.87 |  |

지배당한 설정:

- GPT-6.1 Terra `none` (33.49, $0.1069) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `max` (48.11, $0.4035) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (45.78, $0.8175) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (49.57, $1.541) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (50.92, $1.725) ← GPT-6.1 Sol `max`

#### HLE (AA)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 49.86
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 20.25 | $0.0005215 | — | — |  |
| GPT-6.1 Terra `none` | 21.13 | $0.001002 | 1,833 | — |  |
| GPT-6 Luna `medium` | 28.27 | $0.001615 | 11,639 | 6.35 |  |
| GPT-6.1 Terra `low` | 35.82 | $0.002952 | 5,651 | 0.49 |  |
| GPT-6.1 Terra `medium` | 40.22 | $0.007151 | 1,048 | 0.19 |  |
| GPT-6.1 Sol `low` | 47.36 | $0.007308 | 45,364 | 43.27 |  |
| GPT-6.1 Sol `medium` | 49.86 | $0.01262 | 471.1 | 0.01 | Daily |
| GPT-6.1 Sol `high` | 51.39 | $0.02663 | 109.1 | 0.23 |  |
| GPT-6.1 Sol `xhigh` | 52.64 | $0.04282 | 77.31 | 0.71 | Hard |
| GPT-6.1 Sol `max` | 52.92 | $0.07757 | 7.999 | 0.10 |  |
| GPT-6 Astra `high` | 53.06 | $0.1618 | 1.65 | 0.21 |  |
| GPT-6 Astra `xhigh` | 54.59 | $0.2532 | 16.74 | 10.15 |  |
| GPT-6 Astra `max` | 54.68 | $0.3781 | 0.7423 | 0.04 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `high` (32.95, $0.003039) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (34.34, $0.005092) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (38.51, $0.01181) ← GPT-6.1 Sol `low`
- GPT-6.1 Terra `high` (43.28, $0.01356) ← GPT-6.1 Sol `medium`
- GPT-6.1 Terra `xhigh` (43.74, $0.0287) ← GPT-6.1 Sol `high`
- GPT-6 Astra `low` (49.21, $0.03886) ← GPT-6.1 Sol `high`
- GPT-6.1 Terra `max` (46.25, $0.09539) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (52.73, $0.1005) ← GPT-6.1 Sol `max`

#### CritPt (AA)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 27.71
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 2.571 | $0.001179 | — | — |  |
| GPT-6 Luna `medium` | 10.57 | $0.003184 | 3,990 | — |  |
| GPT-6 Luna `high` | 15.43 | $0.005756 | 1,889 | 0.47 |  |
| GPT-6 Luna `xhigh` | 17.43 | $0.008996 | 617.2 | 0.33 |  |
| GPT-6.1 Terra `medium` | 21.43 | $0.01854 | 419.1 | 0.68 |  |
| GPT-6.1 Sol `low` | 24.86 | $0.02721 | 395.4 | 0.94 |  |
| GPT-6.1 Terra `high` | 25.71 | $0.03277 | 154.1 | 0.39 |  |
| GPT-6.1 Sol `medium` | 27.71 | $0.03953 | 296.1 | 1.92 | Daily |
| GPT-6.1 Sol `high` | 30 | $0.07569 | 63.21 | 0.21 | Hard |
| GPT-6.1 Sol `xhigh` | 31.71 | $0.1191 | 39.5 | 0.62 |  |

지배당한 설정:

- GPT-6.1 Terra `none` (4.857, $0.007805) ← GPT-6 Luna `high`
- GPT-6.1 Terra `low` (15.14, $0.009414) ← GPT-6 Luna `xhigh`
- GPT-6 Luna `max` (19.43, $0.02656) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (26.57, $0.06462) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (26.29, $0.1449) ← GPT-6.1 Sol `xhigh`
- GPT-6.1 Terra `max` (28, $0.2308) ← GPT-6.1 Sol `xhigh`
- GPT-6.1 Sol `max` (31.71, $0.2424) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (29.14, $0.2851) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `high` (28.86, $0.4335) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `xhigh` (31.43, $0.798) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `max` (31.71, $1.166) ← GPT-6.1 Sol `xhigh`

#### ARC-AGI-2

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 86.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `medium` | 18.1 | $0.012 | — | — |  |
| GPT-6 Luna `high` | 31.4 | $0.023 | 1,209 | — |  |
| GPT-6 Luna `xhigh` | 41.9 | $0.032 | 1,167 | 0.96 |  |
| GPT-6 Luna `max` | 59.3 | $0.062 | 580 | 0.50 |  |
| GPT-6.1 Sol `low` | 76.7 | $0.086 | 725 | 1.25 |  |
| GPT-6.1 Sol `medium` | 86.7 | $0.1 | 714.3 | 0.99 | Daily |
| GPT-6.1 Sol `high` | 91.7 | $0.135 | 142.9 | 0.20 | Hard |
| GPT-6.1 Sol `max` | 94.2 | $0.254 | 21.01 | 0.15 | 최후 승격 |
| GPT-6 Astra `max` | 95 | $1.12 | 0.9238 | 0.04 |  |

지배당한 설정:

- GPT-6 Sol `low` (31.5, $0.101) ← GPT-6.1 Sol `medium`
- GPT-6 Sol `medium` (57.8, $0.148) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `xhigh` (91.7, $0.178) ← GPT-6.1 Sol `high`
- GPT-6 Sol `high` (68.9, $0.203) ← GPT-6.1 Sol `high`
- GPT-6 Sol `xhigh` (78.1, $0.277) ← GPT-6.1 Sol `max`
- GPT-6 Sol `max` (89.6, $0.439) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (92.1, $0.48) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (92.1, $0.668) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (93.3, $0.829) ← GPT-6.1 Sol `max`

### 3.5 도메인 평가(작업 유형 행에 넣지 않음)

Terminal-Bench Science 0.1: OpenAI 출시 차트. 과학 연구 workflow 평가라 7절 주의 영역에서 쓴다. GPT-6 Luna 값 없음. 품질 하한은 7절의 비용 우선 설정인 GPT-6.1 Sol `xhigh`다.

#### Terminal-Bench Science 0.1 (OpenAI, 2026-09-29 기록)

- 품질 하한: 현재 Daily GPT-6.1 Sol `xhigh` 53.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `low` | 43.7 | $1.79 | — | — |  |
| GPT-6.1 Sol `medium` | 47.6 | $2.34 | 7.091 | — |  |
| GPT-6.1 Sol `high` | 51.1 | $2.76 | 8.333 | 1.18 |  |
| GPT-6.1 Sol `xhigh` | 53.7 | $2.89 | 20 | 2.40 | Daily |
| GPT-6.1 Sol `max` | 57 | $5.47 | 1.279 | 0.06 | 승격 단계 |
| GPT-6 Astra `medium` | 57.4 | $12.34 | 0.05822 | 0.05 |  |
| GPT-6 Astra `high` | 62 | $14.95 | 1.762 | 30.27 | Hard |
| GPT-6 Astra `max` | 68.1 | $23.8 | 0.6893 | 0.39 | 최후 승격 |

지배당한 설정:

- GPT-6 Sol `low` (9.2, $3) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `medium` (14.5, $4.41) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `high` (14.6, $4.63) ← GPT-6.1 Sol `xhigh`
- GPT-6 Sol `xhigh` (25.3, $6.77) ← GPT-6.1 Sol `max`
- GPT-6 Astra `low` (55.4, $11.41) ← GPT-6.1 Sol `max`
- GPT-6 Sol `max` (27.6, $12.18) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (60.9, $15.76) ← GPT-6 Astra `high`

### 3.6 Terra 단독 Coding Agent Index v2.0

[AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents), 2026-10-27. FrontierCode 1.1 Main·Terminal-Bench 4.0·SWE-Atlas-QnA-AA, 각 과제 3회 평균, 평균 API 작업당 비용. Terra는 Codex 0.163.0·fallback 0건이며 `xhigh` 869회/나머지 870회다. Sol·Astra는 Codex 버전이 달라 같은 frontier에 넣지 않았다. 기존 v1.5는 3.1의 과거 기록으로만 읽는다.

#### AA CAI v2.0 (Terra 단독, Codex 0.163.0)

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `low` | 34.86 | $0.1988 | — | — |  |
| GPT-6.1 Terra `medium` | 42.05 | $0.395 | 36.66 | — |  |
| GPT-6.1 Terra `high` | 46.28 | $0.544 | 28.38 | 0.77 | Daily = Hard |
| GPT-6.1 Terra `xhigh` | 48.22 | $0.6908 | 13.25 | 0.47 |  |

지배당한 설정:

- GPT-6.1 Terra `none` (39.22, $0.4543) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `max` (48.1, $1.24) ← GPT-6.1 Terra `xhigh`

### 3.7 Chrome 확장으로 확보한 Terra 공식 차트

[OpenAI 영문 발표](https://openai.com/index/introducing-gpt-6-1-terra/)·한국어 발표, 2026-10-27 Browser Use Chrome 확장 확인. Vega 접근성 label의 표시값이며 좌표 추정이 아니다. 각 표는 별도 benchmark·버전·출시 차트 단위다. 비용은 작업당 USD, CI·반복 수·세부 harness·시간/토큰 예산·표시되지 않은 fallback은 미확보다. 비교 대상은 현재 OpenAI 모델군이며 GPT-5.6 Terra·Claude는 계산에서 제외했다. Terra `none`은 이 차트에 없다.

품질 하한은 ALE=업무 자동화의 Sol `medium`, OSWorld=재계산 직전 검증 가능한 computer use의 잠정 Daily Terra `medium`, 사실성=Sol `high`, 터미널=Sol `xhigh`, 과학=비용 우선 Sol `xhigh`다. MMMU-Pro는 별도 vision 평가이므로 하한 없이 계산했다. 사실 오류율은 `100 − 오류율`로 변환했다. OSWorld 2.1의 Hard 표시는 스크립트 출력 그대로 Sol `max`이며, 같은 곡선의 Astra `max`가 최후 승격이다.

#### Agents’ Last Exam v1 (OpenAI)

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 53.8
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 36.3 | $0.022 | — | — |  |
| GPT-6 Luna `high` | 43.6 | $0.087 | 112.3 | — |  |
| GPT-6 Luna `xhigh` | 47.9 | $0.093 | 716.7 | 6.38 |  |
| GPT-6 Luna `max` | 50.9 | $0.14 | 63.83 | 0.09 |  |
| GPT-6.1 Terra `low` | 55.9 | $0.16 | 250 | 3.92 | Daily |
| GPT-6.1 Terra `medium` | 57.6 | $0.29 | 13.08 | 0.05 |  |
| GPT-6.1 Terra `xhigh` | 58.5 | $0.66 | 2.432 | 0.19 | Hard |
| GPT-6.1 Terra `max` | 60 | $1.01 | 4.286 | 1.76 |  |

지배당한 설정:

- GPT-6 Luna `medium` (46.8, $0.093) ← GPT-6 Luna `xhigh`
- GPT-6.1 Terra `high` (57.2, $0.39) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `low` (52.4, $0.7) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `medium` (53.8, $1.31) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `xhigh` (56.5, $1.45) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `high` (55.3, $1.45) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `max` (58.6, $2) ← GPT-6.1 Terra `max`
- GPT-6 Astra `low` (53.4, $3.55) ← GPT-6.1 Terra `max`
- GPT-6 Astra `medium` (57.6, $4.82) ← GPT-6.1 Terra `max`
- GPT-6 Astra `high` (57.8, $5.15) ← GPT-6.1 Terra `max`
- GPT-6 Astra `xhigh` (58.3, $5.91) ← GPT-6.1 Terra `max`
- GPT-6 Astra `max` (59.3, $7.24) ← GPT-6.1 Terra `max`

#### MMMU-Pro Vision (OpenAI)

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 73.5 | $0.00049 | — | — |  |
| GPT-6 Luna `medium` | 75.1 | $0.00061 | 13,333 | — |  |
| GPT-6 Luna `high` | 76.5 | $0.00074 | 10,769 | 0.81 | Daily |
| GPT-6 Luna `xhigh` | 77.9 | $0.00095 | 6,667 | 0.62 |  |
| GPT-6 Luna `max` | 79.9 | $0.0021 | 1,739 | 0.26 | 승격 단계 |
| GPT-6.1 Terra `low` | 83.7 | $0.0038 | 2,235 | 1.29 | 승격 단계 |
| GPT-6.1 Terra `medium` | 84.6 | $0.0041 | 3,000 | 1.34 |  |
| GPT-6.1 Terra `high` | 85 | $0.0045 | 1,000 | 0.33 |  |
| GPT-6.1 Terra `xhigh` | 85.4 | $0.0055 | 400 | 0.40 |  |
| GPT-6.1 Sol `high` | 85.8 | $0.0088 | 121.2 | 0.30 | Hard |
| GPT-6.1 Sol `max` | 86.3 | $0.013 | 119 | 0.98 |  |
| GPT-6 Astra `high` | 86.4 | $0.044 | 3.226 | 0.03 |  |
| GPT-6 Astra `xhigh` | 86.5 | $0.051 | 14.29 | 4.43 |  |
| GPT-6 Astra `max` | 86.7 | $0.065 | 14.29 | 1.00 |  |

지배당한 설정:

- GPT-6.1 Sol `low` (84, $0.0076) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `medium` (84.7, $0.0079) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `xhigh` (85.8, $0.01) ← GPT-6.1 Sol `high`
- GPT-6.1 Terra `max` (85.5, $0.012) ← GPT-6.1 Sol `high`
- GPT-6 Astra `low` (85.3, $0.038) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (85.3, $0.039) ← GPT-6.1 Sol `max`

#### OSWorld 2.1 offline (OpenAI)

- 품질 하한: 현재 Daily GPT-6.1 Terra `medium` 66.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 7.5 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 26.3 | $0.079 | 318.6 | — |  |
| GPT-6 Luna `high` | 39.7 | $0.14 | 219.7 | 0.69 |  |
| GPT-6 Luna `xhigh` | 44.6 | $0.19 | 98 | 0.45 |  |
| GPT-6 Luna `max` | 55.5 | $0.3 | 99.09 | 1.01 |  |
| GPT-6.1 Sol `low` | 60.9 | $0.38 | 67.5 | 0.68 |  |
| GPT-6.1 Terra `medium` | 66.7 | $0.5 | 48.33 | 0.72 |  |
| GPT-6.1 Terra `high` | 68.7 | $0.51 | 200 | 4.14 | Daily |
| GPT-6.1 Terra `xhigh` | 71.3 | $0.62 | 23.64 | 0.12 | 승격 단계 |
| GPT-6.1 Sol `medium` | 73.5 | $0.65 | 73.33 | 3.10 | 승격 단계 |
| GPT-6.1 Sol `high` | 75.5 | $0.9 | 8 | 0.11 | 승격 단계 |
| GPT-6.1 Sol `xhigh` | 75.9 | $0.95 | 8 | 1.00 |  |
| GPT-6.1 Sol `max` | 78 | $1.15 | 10.5 | 1.31 | Hard |
| GPT-6 Astra `high` | 78.3 | $5.76 | 0.06508 | 0.01 |  |
| GPT-6 Astra `xhigh` | 79 | $6.6 | 0.8333 | 12.81 |  |
| GPT-6 Astra `max` | 80.9 | $8.17 | 1.21 | 1.45 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Terra `low` (53.8, $0.36) ← GPT-6 Luna `max`
- GPT-6.1 Terra `max` (74.2, $1.19) ← GPT-6.1 Sol `max`
- GPT-6 Astra `low` (63.3, $2.32) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (75.4, $4.37) ← GPT-6.1 Sol `max`

#### Factuality no-error rate (OpenAI, Terra chart)

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 93.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 55.7 | $0.0025 | — | — |  |
| GPT-6 Luna `medium` | 68.8 | $0.0035 | 13,100 | — |  |
| GPT-6 Luna `high` | 72.4 | $0.0047 | 3,000 | 0.23 |  |
| GPT-6 Luna `xhigh` | 75.5 | $0.0061 | 2,214 | 0.74 |  |
| GPT-6 Luna `max` | 81.6 | $0.013 | 884.1 | 0.40 |  |
| GPT-6.1 Terra `low` | 83.3 | $0.024 | 154.5 | 0.17 |  |
| GPT-6.1 Terra `medium` | 89.9 | $0.029 | 1,320 | 8.54 |  |
| GPT-6.1 Terra `high` | 92.3 | $0.036 | 342.9 | 0.26 |  |
| GPT-6.1 Terra `xhigh` | 95 | $0.05 | 192.9 | 0.56 | Daily = Hard |
| GPT-6.1 Terra `max` | 95.7 | $0.12 | 10 | 0.05 |  |
| GPT-6 Astra `max` | 95.8 | $0.66 | 0.1852 | 0.02 |  |

지배당한 설정:

- GPT-6.1 Sol `low` (85.3, $0.048) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `medium` (88, $0.056) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `high` (93.4, $0.079) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `xhigh` (94.5, $0.099) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `max` (95.6, $0.12) ← GPT-6.1 Terra `max`
- GPT-6 Astra `low` (86.7, $0.26) ← GPT-6.1 Terra `max`
- GPT-6 Astra `medium` (90.3, $0.29) ← GPT-6.1 Terra `max`
- GPT-6 Astra `high` (94.1, $0.43) ← GPT-6.1 Terra `max`
- GPT-6 Astra `xhigh` (95.4, $0.55) ← GPT-6.1 Terra `max`

#### Terminal-Bench 4.0 (OpenAI)

- 품질 하한: 현재 Daily GPT-6.1 Sol `xhigh` 53.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `low` | 24.8 | $0.24 | — | — |  |
| GPT-6.1 Terra `medium` | 35.8 | $0.46 | 50 | — |  |
| GPT-6.1 Terra `high` | 41.8 | $0.65 | 31.58 | 0.63 |  |
| GPT-6.1 Sol `low` | 47.1 | $0.76 | 48.18 | 1.53 |  |
| GPT-6.1 Sol `medium` | 52.7 | $1.02 | 21.54 | 0.45 |  |
| GPT-6.1 Sol `xhigh` | 53.4 | $1.28 | 2.692 | 0.12 |  |
| GPT-6.1 Sol `max` | 55.9 | $1.98 | 3.571 | 1.33 | Daily |
| GPT-6 Astra `high` | 58.1 | $7.18 | 0.4231 | 0.12 | Hard |
| GPT-6 Astra `max` | 58.2 | $10.34 | 0.03165 | 0.07 |  |

지배당한 설정:

- GPT-6.1 Terra `xhigh` (46.4, $0.99) ← GPT-6.1 Sol `low`
- GPT-6.1 Sol `high` (53, $1.28) ← GPT-6.1 Sol `xhigh`
- GPT-6.1 Terra `max` (50.3, $1.84) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (50.6, $4.93) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (54.4, $6.06) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (57.9, $7.45) ← GPT-6 Astra `high`

#### Terminal-Bench Science 0.1 (OpenAI, Terra chart)

- 품질 하한: 현재 Daily GPT-6.1 Sol `xhigh` 53.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `low` | 24.3 | $0.47 | — | — |  |
| GPT-6.1 Terra `medium` | 34.3 | $0.95 | 20.83 | — |  |
| GPT-6.1 Terra `high` | 39.7 | $1.24 | 18.62 | 0.89 |  |
| GPT-6.1 Terra `xhigh` | 43.4 | $1.72 | 7.708 | 0.41 |  |
| GPT-6.1 Sol `low` | 43.7 | $1.79 | 4.286 | 0.56 |  |
| GPT-6.1 Sol `medium` | 47.6 | $2.34 | 7.091 | 1.65 |  |
| GPT-6.1 Sol `high` | 51.1 | $2.76 | 8.333 | 1.18 |  |
| GPT-6.1 Sol `xhigh` | 53.7 | $2.89 | 20 | 2.40 | Daily |
| GPT-6.1 Terra `max` | 58.3 | $4.15 | 3.651 | 0.18 | 승격 단계 |
| GPT-6 Astra `high` | 62 | $14.95 | 0.3426 | 0.09 | Hard |
| GPT-6 Astra `max` | 68.1 | $23.8 | 0.6893 | 2.01 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Sol `max` (57, $5.47) ← GPT-6.1 Terra `max`
- GPT-6 Astra `low` (55.4, $11.41) ← GPT-6.1 Terra `max`
- GPT-6 Astra `medium` (57.4, $12.34) ← GPT-6.1 Terra `max`
- GPT-6 Astra `xhigh` (60.9, $15.76) ← GPT-6 Astra `high`

### 3.8 갱신 대기 자료 재확인 — 2026-11-10

#### 코드 리뷰: MacroscopeBench

[원표](https://macroscope.com/benchmark)와 [방법론](https://macroscope.com/blog/macroscopebench)을 다시 확인했다. 같은 prompt·tool schema·harness·judge에서 3회 독립 실행한 Score(precision·known-bug recall의 조화평균)와 리뷰당 평균 API inference 비용이다. 비용은 intra-task cache를 포함하고 judge·infra는 제외한다. 실행시간은 중앙값이며 CI는 미공개다. 현 모델군 Luna·Sol 6.1·Terra 6.1·Astra와 Sol 단독을 따로 계산했고, 직전 Daily Sol `high` 76.7을 품질 하한으로 썼다. 아래 표는 `frontier.py` 출력이며 한계 가성비는 `%p/$`다.

Terra `medium`은 Sol `max`보다 Score 2.7점 높고 비용은 66.7% 낮다. 아래 F1/비용만 계산한 모델군 참고값은 Terra `medium`이다. 최종 범용 권장은 이 참고값과 다르게 Sol `high`로 둔다. 뒤의 Bug Hunt Bench와 Signal / Noise 대조에서 작업 범위·조기 종료·사람의 검토 부담을 추가 반영했기 때문이다. Terra `medium`은 한정 diff 리뷰 비용 실험으로 남기고, `high`의 전체 F1 +1.1점만으로 전수 탐색의 승격을 보장하지 않는다.

#### MacroscopeBench-20261110-common-harness-F1-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 76.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 44.7 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 62.4 | $0.03 | 1,770 | — |  |
| GPT-6 Luna `high` | 65.6 | $0.05 | 160 | 0.09 |  |
| GPT-6 Luna `xhigh` | 68.2 | $0.06 | 260 | 1.63 |  |
| GPT-6 Luna `max` | 72.5 | $0.13 | 61.43 | 0.24 |  |
| GPT-6.1 Terra `low` | 76.1 | $0.18 | 72 | 1.17 |  |
| GPT-6.1 Terra `medium` | 81.2 | $0.35 | 30 | 0.42 | Daily = Hard |
| GPT-6.1 Terra `high` | 82.3 | $0.57 | 5 | 0.17 |  |

지배당한 설정:

- GPT-6.1 Sol `low` (70.6, $0.16) ← GPT-6 Luna `max`
- GPT-6.1 Sol `medium` (73.5, $0.28) ← GPT-6.1 Terra `low`
- GPT-6.1 Sol `high` (76.7, $0.56) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `xhigh` (77.2, $0.79) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `max` (78.5, $1.05) ← GPT-6.1 Terra `high`
- GPT-6 Astra `max` (78, $7.87) ← GPT-6.1 Terra `high`

#### MacroscopeBench-20261110-common-harness-F1-sol-only

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 76.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `low` | 70.6 | $0.16 | — | — |  |
| GPT-6.1 Sol `medium` | 73.5 | $0.28 | 24.17 | — |  |
| GPT-6.1 Sol `high` | 76.7 | $0.56 | 11.43 | 0.47 | Daily = Hard |
| GPT-6.1 Sol `xhigh` | 77.2 | $0.79 | 2.174 | 0.19 |  |
| GPT-6.1 Sol `max` | 78.5 | $1.05 | 5 | 2.30 |  |


#### 코드 리뷰 보완: Bug Hunt Bench와 Signal / Noise

2026-11-10에 [Bug Hunt Bench](https://bughunt.productcompass.pm/)의 [공개 JSON](https://bughunt.productcompass.pm/data/benchmark.json)을 다시 읽었다. 원자료의 갱신 표시는 **2026-10-27**, Sol 실행일은 9월 30일~10월 1일, Terra는 10월 26~27일이다. `superseded` 행을 제외한 각 설정의 최신 평균을 사용했다. 상단 요약에 남은 과거 행 수·반복 수 대신 **각 행의 n_runs·note·caveat**를 대조했다.

**MacroscopeBench는 주어진 commit diff의 결함 탐지**, **Bug Hunt Bench는 저장소 전체의 숨은 결함 탐색·수정**을 측정한다. Bug Hunt는 약 28K줄 TypeScript VS Code extension의 45개와 약 60K줄 React/Supabase LMS의 60개, 총 105개 버그다. 같은 prompt로 저장소마다 한 번 실행하며 원래 테스트는 통과 상태다. 보고서의 주장 대신 실제 diff에서 심은 버그의 수정을 비공개 answer key로 blind 채점한다. 미완성 수정·보고만 한 버그·심지 않은 실제 결함은 점수에 더하지 않는다. 이 수정 수를 Macroscope F1·recall이나 리뷰 precision으로 바꾸거나 평균하지 않는다.

아래 Sol·Terra는 모두 Codex CLI **0.159.0**, ChatGPT 구독·code mode off, OpenAI 계열이 아닌 **Grok 4.7 blind judge**다. effort는 각 session 기록으로 확인한 first-party 설정이다. `max` 위에 `ultra`도 있으므로 max를 모델의 최고 가능한 설정이라고 부르지 않는다. 같은 CLI여도 Sol·Terra의 context 한도와 요청 길이는 다르다. 비용은 **두 저장소·105개 버그 전체 1회 실행**의 token을 API 정가로 환산한 평균이며 실제 청구액·Macroscope 리뷰 1건 비용과 다른 단위다. Terra max는 6개 leg 중 5개에서 272K 초과 요청이 발생해 요청별 장문 할증까지 반영했다.

| 모델·effort | 평균 수정 수 /105 | 반복 수 | 전체 실행 API 환산 비용 | 전체 실행 평균 시간 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.1 Sol `low` | 22.5 | 2 | $1.34 | 25.4분 |
| GPT-6.1 Sol `medium` | 29.0 | 2 | $1.76 | 29.8분 |
| GPT-6.1 Sol `high` | 36.5 | 2 | $3.26 | 70.3분 |
| GPT-6.1 Sol `xhigh` | 42.7 | 3 | $4.35 | 98.7분 |
| GPT-6.1 Sol `max` | 44.3 | 3 | $5.88 | 139.3분 |
| GPT-6.1 Terra `low` | 6.0 | 3 | $0.30 | 10.1분 |
| GPT-6.1 Terra `medium` | 7.3 | 3 | $0.31 | 9.6분 |
| GPT-6.1 Terra `high` | 9.7 | 3 | $0.56 | 12.6분 |
| GPT-6.1 Terra `xhigh` | 11.3 | 3 | $0.75 | 15.9분 |
| GPT-6.1 Terra `max` | 40.7 | 3 | $3.88 | 37.3분 |

Sol low/medium/high는 각각 2회 평균, xhigh/max는 3회 평균이다. Terra는 전 effort 3회 평균이다. 따라서 낮은 Sol과 Terra의 행은 반복 수 차이를 남긴 관측 비교로만 읽고 엄격한 3회 모델군 곡선에 합치지 않았다. Sol high의 관측값은 38·35, xhigh는 41·43·44, max는 44·42·47이다. Terra medium은 8·6·8, max는 34·42·46으로 폭이 12다. 이 범위를 CI나 통계적 안정성의 보장으로 읽지 않는다.

Terra low~xhigh의 note는 오류·timeout 없이 최종 보고를 쓰고 일찍 끝났다고 기록한다. 특히 medium은 max reasoning token의 약 2%만 썼다. 이 현상을 짧은 diff 리뷰 실패로 일반화하지 않지만, 저장소 전수 탐색을 medium에 맡길 근거로도 쓰지 않는다. Sol은 대체로 저장소별 순차 실행, Terra는 6개 leg 동시 실행이며 laptop contention을 기록하므로 작은 시간 차이는 모델 속도의 인과 비교가 아니다. 모든 선택 행의 false_positive_fixes가 0이라는 사실도 **오탐 보고가 없었다는 뜻이 아니다**. 이 지표는 잘못된 수정 수이고, 순수 리뷰의 precision·잡음은 Macroscope로 따로 판단한다.

**리뷰 잡음도 반영한다.** [Macroscope 원표](https://macroscope.com/benchmark)의 Signal / Noise는 `Medium 이상 유효 결함 / (잘못된 지적 + Low 결함)`이다. 낮은 값이 단순 오탐률을 뜻하지는 않는다.

| 설정 | Macroscope 전체 Score | Signal / Noise | 평균 API 비용 /리뷰 |
| --- | ---: | ---: | ---: |
| Terra `medium` | 81.2 | 3.69 | $0.35 |
| Sol `high` | 76.7 | 6.93 | $0.56 |
| Sol `xhigh` | 77.2 | 6.74 | $0.79 |
| Sol `max` | 78.5 | 6.42 | $1.05 |

범용 코드 리뷰의 최종 Daily는 **Sol high**, 저장소 전체 탐색·수정의 Hard는 **Sol xhigh**로 둔다. 이는 Macroscope F1/비용의 Terra medium 참고값과 다르며, **작업 범위 충돌·조기 종료·사람의 검토 부담**을 반영한 선택이다. Bug Hunt의 xhigh 42.7개와 max 44.3개는 1.6개 차이이고 관측 범위가 겹치므로 max를 자동 호출하지 않는다. 다만 누락이 검증됐거나 중요한 결함을 재검토할 때 Sol max를 최후 비교한다. 두 설정의 반복 수가 다른 high→xhigh 개선을 통계적으로 확정한 단계로 쓰지는 않는다. Terra medium은 제한된 diff 리뷰의 비용·탐지율 실험 후보, Terra max는 Bug Hunt형 작업에서 결과·장문 비용·변동을 자체 확인할 별도 후보로 남긴다.

아래는 `frontier.py` 출력이다. Bug Hunt 수정 수를 **fixed/105×100**으로 바꿔 `pct`의 2%p 동급 기준을 적용했다. 비용 열의 작업 단위는 **105개 버그 전체 실행**이며 한계 가성비는 `수정 비율 %p / 전체 실행 USD`다. 3회 모델군 부분집합은 반복 수가 같은 Sol xhigh/max·Terra 5설정만 포함했다. 2회 Sol 곡선과 3회 Sol·Terra 단독 곡선은 별도 단위다. 기존 Daily high는 3회 단위에 없으므로 그 모델군에는 품질 하한을 두지 않았다. 따라서 저가 Terra medium을 내는 참고값은 최소 품질 보장이 아니다. 2회 Sol 단독은 현재 시작점 high, Terra 단독은 종전 시작점 medium을 하한으로 썼다. 반복별 원점수를 CI로 변환하지 않았다. Astra는 같은 CLI 버전 확인이 안 되고 Luna는 0.155.1이어서 이 엄격한 부분집합에서 제외했다.

##### BugHunt 105 bugs Codex0.159 Grok4.7 judge n3 family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `low` | 5.714 | $0.3 | — | — |  |
| GPT-6.1 Terra `medium` | 6.952 | $0.31 | 123.8 | — | Daily |
| GPT-6.1 Terra `high` | 9.238 | $0.56 | 9.143 | 0.07 | 승격 단계 |
| GPT-6.1 Terra `xhigh` | 10.76 | $0.75 | 8.02 | 0.88 |  |
| GPT-6.1 Terra `max` | 38.76 | $3.88 | 8.946 | 1.12 | Hard |
| GPT-6.1 Sol `xhigh` | 40.67 | $4.35 | 4.053 | 0.45 |  |
| GPT-6.1 Sol `max` | 42.19 | $5.88 | 0.996 | 0.25 | 최후 승격 |

##### BugHunt 105 bugs Codex0.159 Grok4.7 judge n3 Terra only

- 품질 하한: 현재 Daily GPT-6.1 Terra `medium` 6.952
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `low` | 5.714 | $0.3 | — | — |  |
| GPT-6.1 Terra `medium` | 6.952 | $0.31 | 123.8 | — | Daily |
| GPT-6.1 Terra `high` | 9.238 | $0.56 | 9.143 | 0.07 | Hard |
| GPT-6.1 Terra `xhigh` | 10.76 | $0.75 | 8.02 | 0.88 |  |
| GPT-6.1 Terra `max` | 38.76 | $3.88 | 8.946 | 1.12 | 최후 승격 |

##### BugHunt 105 bugs Codex0.159 Grok4.7 judge n3 Sol only

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `xhigh` | 40.67 | $4.35 | — | — |  |
| GPT-6.1 Sol `max` | 42.19 | $5.88 | 0.996 | — | Daily = Hard |

##### BugHunt 105 bugs Codex0.159 Grok4.7 judge n2 Sol only

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 34.76
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `low` | 21.43 | $1.34 | — | — |  |
| GPT-6.1 Sol `medium` | 27.62 | $1.76 | 14.74 | — |  |
| GPT-6.1 Sol `high` | 34.76 | $3.26 | 4.762 | 0.32 | Daily = Hard |


#### AA v5.0.1과 구성 평가: 현재 모델군

[AA Sol](https://artificialanalysis.ai/models/gpt-6-1-sol), [Astra](https://artificialanalysis.ai/models/gpt-6-astra), [Terra](https://artificialanalysis.ai/models/gpt-6-1-terra), [Luna](https://artificialanalysis.ai/models/gpt-6-luna)의 2026-11-10 공개 내장 데이터를 대조했다. 총 22설정의 지수와 구성 평가를 모델군 10단위·Sol 단독 10단위로 계산했다. 아래는 모델군 출력이며 Sol·Terra 단독의 역할은 각 보고서 10·13절을 따른다. 지수는 **v5.0.1의 9개 구성 평가**, FrontierCode는 **AA harness의 2.0**, Omniscience는 **v1.1**, HLE는 **Diamond**, CritPt는 **v2 Hard**다. 구 v4.3.2의 지수·HLE·CritPt와 증감을 계산하지 않는다. 지수 밖 GDPval·AA-LCR의 과거 비용을 새 점수에 결합하지 않았다.

지수 비용은 가중 평균 작업당 비용, 구성 평가는 각각의 `costPerTask`다. AA 자체 harness의 결과이며 OpenAI 모델의 fallback 여부가 명시되지 않은 범위는 미확인으로 남겼다. AA의 TB 4.0·FC 2.0은 공식 리더보드의 TB 4.1·Cognition 실행과 다른 비교 단위다. Briefcase 공개 95% CI는 비대칭 구간의 큰 쪽 반폭으로 계산했고, 나머지 공개 CI가 없는 값에는 스크립트의 동급 기준을 적용했다. 각 표의 품질 하한은 이번 변경 직전 Daily다. 한계 가성비는 지수 `지수/$`, Elo `Elo/$`, 나머지 `%p/$`다.

- 범용 Daily Sol `medium`·Hard `high`는 유지한다. 새 지수의 모델군 참고 Hard는 Sol `max`지만, 비용·지연과 작업별 effort 역전을 고려해 전역 기본값으로 올리지 않는다. 요구사항·테스트가 계속 실패하는 작업에서 `xhigh`·`max`를 비교한다.
- 일반 코딩의 AA FC 2.0 참고값은 Terra `medium`/`high`다. 독립 132과제 한 단위와 기존 DeepSWE·harness별 장기 코딩의 결과가 달라 Sol 기본값을 유지하고, 검증 가능한 반복 코딩에 Terra 비용 실험을 추가한다.
- 사실 질의의 Omniscience v1.1 참고 Daily는 Sol `xhigh`다. `high` 41.0·$0.004933 → `xhigh` 42.3667·$0.009176은 +1.3667점으로 동급 기준 안이고 비용은 약 1.86배라 `high`를 유지한다. 정확도·환각률을 함께 확인하고, `max`는 `xhigh`에 지배당한다.
- 문서·PDF·자동화·터미널의 시작점은 유지한다. HLE-Diamond·CritPt v2 Hard의 모델군 참고 Hard는 각각 Astra `xhigh`·`medium`이지만 서로 다른 과제이므로 범용 추론 Hard를 대체하지 않는다. 과학의 AA TB-Science 참고값 Terra `max`는 공식 차트와 비용을 합치지 않고 과학 작업의 별도 비교 근거로 둔다.

##### AA-v5.0.1-20261110-index-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 46.35
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 9.666 | $0.005115 | — | — |  |
| GPT-6 Luna `medium` | 18.45 | $0.0422 | 237 | — |  |
| GPT-6.1 Terra `low` | 29.42 | $0.07134 | 376.3 | 1.59 |  |
| GPT-6.1 Sol `low` | 34.8 | $0.1615 | 59.75 | 0.16 |  |
| GPT-6.1 Terra `medium` | 38.17 | $0.1688 | 458.6 | 7.68 |  |
| GPT-6.1 Terra `high` | 42.43 | $0.2593 | 47.19 | 0.10 |  |
| GPT-6.1 Sol `medium` | 46.35 | $0.3594 | 39.08 | 0.83 | Daily |
| GPT-6.1 Sol `high` | 50.33 | $0.591 | 17.19 | 0.44 | 승격 단계 |
| GPT-6.1 Sol `xhigh` | 52.46 | $0.764 | 12.31 | 0.72 | 승격 단계 |
| GPT-6.1 Sol `max` | 54.61 | $1.272 | 4.233 | 0.34 | Hard |
| GPT-6 Astra `high` | 54.85 | $3.239 | 0.1226 | 0.03 |  |
| GPT-6 Astra `xhigh` | 55.31 | $3.659 | 1.085 | 8.85 |  |
| GPT-6 Astra `max` | 56.85 | $6.245 | 0.5987 | 0.55 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `none` (9.442, $0.07142) ← GPT-6.1 Terra `low`
- GPT-6 Luna `high` (21.43, $0.07295) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (23.45, $0.1041) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (27.86, $0.152) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `none` (30.52, $0.2259) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (45.25, $0.4007) ← GPT-6.1 Sol `medium`
- GPT-6.1 Terra `max` (51.33, $0.9611) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (43.33, $1.424) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (51.55, $2.732) ← GPT-6.1 Sol `max`

##### AA-v5.0.1-20261110-aa-briefcase-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 1,469
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 740.2 | $0.006086 | — | — |  |
| GPT-6 Luna `none` | 903 | $0.0208 | 11,064 | — |  |
| GPT-6 Luna `medium` | 1,096 | $0.03312 | 15,670 | 1.42 |  |
| GPT-6 Luna `high` | 1,187 | $0.06221 | 3,112 | 0.20 |  |
| GPT-6 Luna `xhigh` | 1,235 | $0.0825 | 2,409 | 0.77 |  |
| GPT-6 Luna `max` | 1,337 | $0.17 | 1,161 | 0.48 |  |
| GPT-6.1 Sol `medium` | 1,360 | $0.4644 | 77.93 | 0.07 |  |
| GPT-6.1 Terra `max` | 1,403 | $0.8078 | 123.9 | 1.59 |  |
| GPT-6.1 Sol `high` | 1,469 | $0.8369 | 2,261 | 18.24 | Daily |
| GPT-6.1 Sol `xhigh` | 1,503 | $1.039 | 171.9 | 0.08 | Hard |
| GPT-6.1 Sol `max` | 1,555 | $2.313 | 40.41 | 0.24 | 최후 승격 |
| GPT-6 Astra `max` | 1,569 | $9.502 | 1.983 | 0.05 |  |

지배당한 설정:

- GPT-6.1 Terra `low` (1,031, $0.08483) ← GPT-6 Luna `xhigh`
- GPT-6.1 Sol `low` (1,114, $0.1771) ← GPT-6 Luna `max`
- GPT-6.1 Terra `medium` (1,190, $0.1837) ← GPT-6 Luna `max`
- GPT-6.1 Terra `none` (1,226, $0.2202) ← GPT-6 Luna `max`
- GPT-6.1 Terra `high` (1,264, $0.2756) ← GPT-6 Luna `max`
- GPT-6.1 Terra `xhigh` (1,333, $0.4059) ← GPT-6 Luna `max`
- GPT-6 Astra `low` (1,256, $1.443) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (1,461, $3.94) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (1,505, $4.764) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (1,544, $6.564) ← GPT-6.1 Sol `max`

##### AA-v5.0.1-20261110-automationbench-aa-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 62.57
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 12.05 | $0.005878 | — | — |  |
| GPT-6 Luna `medium` | 40.46 | $0.01657 | 2,657 | — |  |
| GPT-6 Luna `high` | 47.82 | $0.02075 | 1,762 | 0.66 |  |
| GPT-6 Luna `max` | 53.17 | $0.0364 | 341.4 | 0.19 |  |
| GPT-6.1 Terra `low` | 56.25 | $0.07832 | 73.48 | 0.22 |  |
| GPT-6.1 Terra `medium` | 57.8 | $0.09567 | 89.52 | 1.22 |  |
| GPT-6.1 Terra `high` | 58.46 | $0.1082 | 52.74 | 0.59 |  |
| GPT-6.1 Terra `xhigh` | 59.93 | $0.1276 | 75.58 | 1.43 |  |
| GPT-6.1 Terra `max` | 60.17 | $0.1853 | 4.143 | 0.05 |  |
| GPT-6.1 Sol `medium` | 62.57 | $0.1963 | 218.3 | 52.70 | Daily |
| GPT-6.1 Sol `high` | 64.5 | $0.2258 | 65.19 | 0.30 |  |
| GPT-6.1 Sol `xhigh` | 66.57 | $0.2506 | 83.89 | 1.29 | Hard |
| GPT-6 Astra `high` | 66.61 | $1.295 | 0.03685 | 0.00 |  |
| GPT-6 Astra `xhigh` | 67.18 | $1.406 | 5.086 | 138.01 |  |
| GPT-6 Astra `max` | 68.49 | $1.596 | 6.945 | 1.37 |  |

지배당한 설정:

- GPT-6 Luna `none` (9.142, $0.01426) ← GPT-6 Luna `low`
- GPT-6 Luna `xhigh` (47.8, $0.0233) ← GPT-6 Luna `high`
- GPT-6.1 Terra `none` (51.04, $0.08754) ← GPT-6.1 Terra `low`
- GPT-6.1 Sol `low` (52.57, $0.1594) ← GPT-6.1 Terra `xhigh`
- GPT-6.1 Sol `max` (64.87, $0.2968) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (59.1, $0.9991) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `medium` (64.59, $1.177) ← GPT-6.1 Sol `xhigh`

##### AA-v5.0.1-20261110-terminalbench-4-0-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `xhigh` 54.04
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 0 | $0.005448 | — | — |  |
| GPT-6 Luna `none` | 1.515 | $0.04462 | 38.68 | — |  |
| GPT-6 Luna `medium` | 2.525 | $0.07157 | 37.49 | 0.97 |  |
| GPT-6.1 Terra `low` | 15.15 | $0.1066 | 360.4 | 9.61 |  |
| GPT-6.1 Terra `medium` | 32.32 | $0.2757 | 101.6 | 0.28 |  |
| GPT-6.1 Terra `high` | 41.92 | $0.4375 | 59.28 | 0.58 |  |
| GPT-6.1 Sol `medium` | 47.98 | $0.6138 | 34.39 | 0.58 |  |
| GPT-6.1 Sol `high` | 51.52 | $0.8282 | 16.49 | 0.48 |  |
| GPT-6.1 Sol `xhigh` | 54.04 | $1.026 | 12.77 | 0.77 | Daily |
| GPT-6.1 Terra `max` | 55.56 | $1.485 | 3.298 | 0.26 |  |
| GPT-6.1 Sol `max` | 56.06 | $1.823 | 1.497 | 0.45 | 승격 단계 |
| GPT-6 Astra `xhigh` | 59.6 | $5.855 | 0.8767 | 0.59 | Hard |

지배당한 설정:

- GPT-6 Luna `high` (4.545, $0.1204) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (8.081, $0.1982) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (12.63, $0.2362) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `none` (26.77, $0.3788) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `low` (30.81, $0.3829) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (46.46, $0.657) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (41.92, $2.249) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (54.04, $4.047) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (49.49, $4.43) ← GPT-6.1 Sol `max`
- GPT-6 Astra `max` (59.09, $8.498) ← GPT-6 Astra `xhigh`

##### AA-v5.0.1-20261110-frontiercode-2-0-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 33.39
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 2.195 | $0.00733 | — | — |  |
| GPT-6 Luna `medium` | 12.77 | $0.05281 | 232.5 | — |  |
| GPT-6 Luna `high` | 18.6 | $0.08444 | 184.4 | 0.79 |  |
| GPT-6.1 Terra `low` | 24.49 | $0.1067 | 264.8 | 1.44 |  |
| GPT-6 Luna `max` | 25.17 | $0.1759 | 9.955 | 0.04 |  |
| GPT-6.1 Terra `medium` | 34.54 | $0.2575 | 114.8 | 11.53 | Daily |
| GPT-6.1 Terra `high` | 37.46 | $0.3919 | 21.75 | 0.19 | Hard |
| GPT-6.1 Sol `xhigh` | 38.52 | $0.7028 | 3.413 | 0.16 |  |
| GPT-6.1 Sol `max` | 40.63 | $1.13 | 4.928 | 1.44 | 최후 승격 |
| GPT-6.1 Terra `max` | 42.32 | $1.293 | 10.45 | 2.12 |  |
| GPT-6 Astra `max` | 42.37 | $6.539 | 0.01044 | 0.00 |  |

지배당한 설정:

- GPT-6 Luna `xhigh` (18.42, $0.1103) ← GPT-6.1 Terra `low`
- GPT-6 Luna `none` (1.582, $0.1294) ← GPT-6.1 Terra `low`
- GPT-6.1 Sol `low` (20.16, $0.2011) ← GPT-6 Luna `max`
- GPT-6.1 Sol `medium` (33.39, $0.4107) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `none` (33.35, $0.4254) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `xhigh` (36.86, $0.5702) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `high` (36.74, $0.6299) ← GPT-6.1 Terra `high`
- GPT-6 Astra `low` (26.22, $1.337) ← GPT-6.1 Terra `max`
- GPT-6 Astra `medium` (36.58, $2.795) ← GPT-6.1 Terra `max`
- GPT-6 Astra `high` (40.14, $3.766) ← GPT-6.1 Terra `max`
- GPT-6 Astra `xhigh` (41.4, $4.043) ← GPT-6.1 Terra `max`

##### AA-v5.0.1-20261110-omniscience-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 41
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `none` | -25.8 | $2.098e-05 | — | — |  |
| GPT-6 Luna `low` | -18.1 | $0.0001785 | 48,896 | — |  |
| GPT-6.1 Terra `none` | -4.967 | $0.0001927 | 919,852 | 18.81 |  |
| GPT-6.1 Terra `low` | 22.93 | $0.0007862 | 47,010 | 0.05 |  |
| GPT-6.1 Sol `low` | 38 | $0.001494 | 21,297 | 0.45 |  |
| GPT-6.1 Sol `medium` | 40.17 | $0.002153 | 3,286 | 0.15 |  |
| GPT-6.1 Sol `high` | 41 | $0.004933 | 299.7 | 0.09 |  |
| GPT-6.1 Sol `xhigh` | 42.37 | $0.009176 | 322.1 | 1.07 | Daily |
| GPT-6 Astra `high` | 44.57 | $0.02796 | 117.1 | 0.36 | Hard |

지배당한 설정:

- GPT-6 Luna `medium` (-13.57, $0.0003613) ← GPT-6.1 Terra `none`
- GPT-6 Luna `high` (-12.8, $0.0005734) ← GPT-6.1 Terra `none`
- GPT-6 Luna `xhigh` (-12.97, $0.0008852) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `medium` (26.6, $0.001623) ← GPT-6.1 Sol `low`
- GPT-6 Luna `max` (-8.267, $0.002344) ← GPT-6.1 Sol `medium`
- GPT-6.1 Terra `high` (27.77, $0.002952) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (40.3, $0.006974) ← GPT-6.1 Sol `high`
- GPT-6.1 Terra `xhigh` (28.93, $0.007935) ← GPT-6.1 Sol `high`
- GPT-6 Astra `medium` (41.4, $0.01094) ← GPT-6.1 Sol `xhigh`
- GPT-6.1 Sol `max` (42.03, $0.01831) ← GPT-6.1 Sol `xhigh`
- GPT-6.1 Terra `max` (29.57, $0.04251) ← GPT-6 Astra `high`
- GPT-6 Astra `xhigh` (43.67, $0.05178) ← GPT-6 Astra `high`
- GPT-6 Astra `max` (42.43, $0.09885) ← GPT-6 Astra `high`

##### AA-v5.0.1-20261110-gdp-pdf-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 32
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `none` | 5.8 | $0.01651 | — | — |  |
| GPT-6 Luna `low` | 9 | $0.0166 | 36,654 | — |  |
| GPT-6 Luna `medium` | 13.8 | $0.01743 | 5,787 | 0.16 |  |
| GPT-6 Luna `high` | 18.2 | $0.01883 | 3,157 | 0.55 |  |
| GPT-6 Luna `xhigh` | 18.6 | $0.02066 | 217.6 | 0.07 |  |
| GPT-6 Luna `max` | 22.8 | $0.02855 | 532.8 | 2.45 |  |
| GPT-6.1 Terra `low` | 25.6 | $0.1644 | 20.61 | 0.04 |  |
| GPT-6.1 Terra `medium` | 28.4 | $0.1667 | 1,214 | 58.90 |  |
| GPT-6.1 Terra `max` | 28.6 | $0.2352 | 2.921 | 0.00 |  |
| GPT-6.1 Sol `medium` | 30 | $0.3375 | 13.69 | 4.69 |  |
| GPT-6.1 Sol `high` | 32 | $0.3494 | 167.7 | 12.26 | Daily = Hard |
| GPT-6 Astra `xhigh` | 32.2 | $1.913 | 0.1279 | 0.00 |  |

지배당한 설정:

- GPT-6.1 Terra `none` (23.2, $0.1645) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `high` (28, $0.1712) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (26.6, $0.1823) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `low` (27, $0.3341) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `xhigh` (31.8, $0.3681) ← GPT-6.1 Sol `high`
- GPT-6.1 Sol `max` (31, $0.4199) ← GPT-6.1 Sol `high`
- GPT-6 Astra `low` (30.4, $1.696) ← GPT-6.1 Sol `high`
- GPT-6 Astra `medium` (30.4, $1.72) ← GPT-6.1 Sol `high`
- GPT-6 Astra `high` (31, $1.795) ← GPT-6.1 Sol `high`
- GPT-6 Astra `max` (31, $2.076) ← GPT-6 Astra `xhigh`

##### AA-v5.0.1-20261110-hle-diamond-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 46
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `none` | 6.3 | $0.0001335 | — | — |  |
| GPT-6 Luna `low` | 10.2 | $0.000529 | 9,861 | — |  |
| GPT-6.1 Terra `none` | 14.5 | $0.001109 | 7,413 | 0.75 |  |
| GPT-6 Luna `medium` | 15.1 | $0.001724 | 976 | 0.13 |  |
| GPT-6.1 Terra `low` | 24.9 | $0.003145 | 6,898 | 7.07 |  |
| GPT-6.1 Sol `low` | 38.2 | $0.008631 | 2,424 | 0.35 |  |
| GPT-6.1 Sol `medium` | 46 | $0.01854 | 786.9 | 0.32 | Daily |
| GPT-6.1 Sol `high` | 51.9 | $0.04334 | 237.9 | 0.30 | 승격 단계 |
| GPT-6.1 Sol `xhigh` | 55.8 | $0.06629 | 169.9 | 0.71 | 승격 단계 |
| GPT-6.1 Sol `max` | 58.8 | $0.1092 | 69.97 | 0.41 | 승격 단계 |
| GPT-6 Astra `high` | 59.3 | $0.2574 | 3.372 | 0.05 |  |
| GPT-6 Astra `xhigh` | 61.5 | $0.3704 | 19.47 | 5.77 | Hard |
| GPT-6 Astra `max` | 63.8 | $0.5512 | 12.72 | 0.65 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `high` (15.6, $0.003625) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (18.9, $0.006197) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `medium` (31.3, $0.008962) ← GPT-6.1 Sol `low`
- GPT-6 Luna `max` (22.2, $0.01489) ← GPT-6.1 Sol `low`
- GPT-6.1 Terra `high` (35.4, $0.01826) ← GPT-6.1 Sol `low`
- GPT-6.1 Terra `xhigh` (42.3, $0.04124) ← GPT-6.1 Sol `medium`
- GPT-6 Astra `low` (45.1, $0.05) ← GPT-6.1 Sol `high`
- GPT-6 Astra `medium` (52.7, $0.12) ← GPT-6.1 Sol `max`
- GPT-6.1 Terra `max` (47.3, $0.1465) ← GPT-6.1 Sol `max`

##### AA-v5.0.1-20261110-critpt-v2-hard-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 67
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `none` | 5 | $0.001147 | — | — |  |
| GPT-6 Luna `low` | 9.5 | $0.001889 | 6,069 | — |  |
| GPT-6 Luna `medium` | 27.5 | $0.005486 | 5,004 | 0.82 |  |
| GPT-6 Luna `high` | 31 | $0.009639 | 842.6 | 0.17 |  |
| GPT-6 Luna `xhigh` | 37 | $0.01287 | 1,856 | 2.20 |  |
| GPT-6.1 Terra `low` | 50.5 | $0.0178 | 2,737 | 1.48 |  |
| GPT-6.1 Terra `medium` | 56.5 | $0.04048 | 264.6 | 0.10 |  |
| GPT-6.1 Sol `low` | 62.5 | $0.04329 | 2,138 | 8.08 |  |
| GPT-6.1 Sol `medium` | 67 | $0.07141 | 160 | 0.07 | Daily |
| GPT-6.1 Sol `high` | 68.5 | $0.1345 | 23.78 | 0.15 |  |
| GPT-6.1 Sol `xhigh` | 69.5 | $0.1671 | 30.66 | 1.29 | 승격 단계 |
| GPT-6 Astra `medium` | 72 | $0.4067 | 10.43 | 0.34 | Hard |

지배당한 설정:

- GPT-6.1 Terra `none` (33.5, $0.01705) ← GPT-6 Luna `xhigh`
- GPT-6 Luna `max` (42.5, $0.03246) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `high` (61.5, $0.06906) ← GPT-6.1 Sol `low`
- GPT-6.1 Terra `xhigh` (60.5, $0.1177) ← GPT-6.1 Sol `medium`
- GPT-6.1 Sol `max` (69.5, $0.23) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (63, $0.2367) ← GPT-6.1 Sol `xhigh`
- GPT-6.1 Terra `max` (68, $0.2505) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `high` (71.5, $0.7142) ← GPT-6 Astra `medium`
- GPT-6 Astra `xhigh` (71, $0.8493) ← GPT-6 Astra `medium`
- GPT-6 Astra `max` (70.5, $1.138) ← GPT-6 Astra `medium`

##### AA-v5.0.1-20261110-terminal-bench-science-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `xhigh` 50.48
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 0.9524 | $0.007769 | — | — |  |
| GPT-6.1 Terra `low` | 7.619 | $0.1174 | 60.83 | — |  |
| GPT-6.1 Sol `low` | 10.95 | $0.2424 | 26.66 | 0.44 |  |
| GPT-6.1 Terra `medium` | 24.76 | $0.3783 | 101.6 | 3.81 |  |
| GPT-6.1 Terra `high` | 33.33 | $0.6151 | 36.19 | 0.36 |  |
| GPT-6.1 Sol `medium` | 37.14 | $0.8717 | 14.85 | 0.41 |  |
| GPT-6.1 Terra `xhigh` | 41.9 | $1.04 | 28.29 | 1.90 |  |
| GPT-6.1 Sol `high` | 46.19 | $1.606 | 7.576 | 0.27 |  |
| GPT-6.1 Sol `xhigh` | 50.48 | $2.297 | 6.2 | 0.82 |  |
| GPT-6.1 Terra `max` | 57.62 | $2.87 | 12.48 | 2.01 | Daily = Hard |
| GPT-6.1 Sol `max` | 58.1 | $3.339 | 1.014 | 0.08 |  |
| GPT-6 Astra `high` | 59.52 | $8.658 | 0.2686 | 0.26 |  |
| GPT-6 Astra `max` | 63.33 | $17.48 | 0.432 | 1.61 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `medium` (1.429, $0.1312) ← GPT-6.1 Terra `low`
- GPT-6 Luna `high` (2.857, $0.2368) ← GPT-6.1 Terra `low`
- GPT-6 Luna `none` (0.9524, $0.285) ← GPT-6.1 Sol `low`
- GPT-6 Luna `xhigh` (5.238, $0.3408) ← GPT-6.1 Sol `low`
- GPT-6 Luna `max` (8.571, $0.4541) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `none` (24.29, $0.5115) ← GPT-6.1 Terra `medium`
- GPT-6 Astra `low` (37.14, $4.116) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (53.33, $7.2) ← GPT-6.1 Sol `max`
- GPT-6 Astra `xhigh` (54.76, $7.911) ← GPT-6.1 Sol `max`


#### 일반 코딩: Cognition FrontierCode 2.0

[Cognition 원표](https://cognition.com/frontiercode)의 `All reasoning levels`를 실제 Chrome에서 펼쳐 확인했다. 현재 2.0의 132과제·Codex harness·blocking criterion 미통과 0점의 rubric 가중 Score와 rollout당 평균 API 가격 기준 비용이다. 공개 CI·fallback 상세는 미확인이다. 기존 1.1 Main·Extended 및 AA harness 2.0과 비교 단위를 나눴다. Terra 행은 미확보여서 모델군 계산은 현재 공개된 Luna·Sol 6.1·Astra의 부분집합이다.

Sol 단독은 Daily=Hard `high`, 최후 `max`이며 `xhigh`는 `high`에 지배당한다. AA 2.0은 Terra `medium`을 참고 Daily로 내므로 benchmark·harness가 충돌한다. 범용은 벤더 기본·기존 일상 작업의 지연·비용과 독립 자료의 제한된 표본 때문에 Sol `medium` 시작을 유지하고, 테스트·요구사항 실패가 확인되면 `high`를 비교한다. 검증 가능한 반복 작업에서 Terra `medium` 비용 실험도 병행할 수 있다. 과거의 “FrontierCode에서 medium이 Sol 최고”라는 설명은 **1.1 기록에만 한정**한다. 한계 가성비는 `%p/$`다.

##### FrontierCode2.0-Cognition-Codex-20261110-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 29.6
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 4 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 16 | $0.09 | 171.4 | — |  |
| GPT-6 Luna `high` | 16.5 | $0.12 | 16.67 | 0.10 |  |
| GPT-6 Luna `xhigh` | 18.4 | $0.13 | 190 | 11.40 |  |
| GPT-6 Luna `max` | 21.9 | $0.17 | 87.5 | 0.46 |  |
| GPT-6.1 Sol `low` | 25.6 | $0.34 | 21.76 | 0.25 |  |
| GPT-6.1 Sol `medium` | 29.6 | $0.49 | 26.67 | 1.23 |  |
| GPT-6.1 Sol `high` | 34.8 | $0.65 | 32.5 | 1.22 | Daily |
| GPT-6.1 Sol `max` | 39 | $1.03 | 11.05 | 0.34 | 승격 단계 |
| GPT-6 Astra `xhigh` | 41.4 | $4.54 | 0.6838 | 0.06 | Hard |
| GPT-6 Astra `max` | 42.8 | $6.68 | 0.6542 | 0.96 |  |

지배당한 설정:

- GPT-6.1 Sol `xhigh` (32.3, $0.69) ← GPT-6.1 Sol `high`
- GPT-6 Astra `low` (31.1, $2.44) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (36.8, $3.49) ← GPT-6.1 Sol `max`
- GPT-6 Astra `high` (38.3, $4.28) ← GPT-6.1 Sol `max`

##### FrontierCode2.0-Cognition-Codex-20261110-sol-only

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 29.6
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `low` | 25.6 | $0.34 | — | — |  |
| GPT-6.1 Sol `medium` | 29.6 | $0.49 | 26.67 | — |  |
| GPT-6.1 Sol `high` | 34.8 | $0.65 | 32.5 | 1.22 | Daily = Hard |
| GPT-6.1 Sol `max` | 39 | $1.03 | 11.05 | 0.34 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Sol `xhigh` (32.3, $0.69) ← GPT-6.1 Sol `high`


#### 글쓰기: 공개 ToneBench

[ToneBench](https://benchmark.towardsai.com)·[방법론](https://benchmark.towardsai.com/methodology.html)과 각 [GPT effort 원표](https://benchmark.towardsai.com/thinking.html)를 확인했다. 11월 9일 board는 10월 전체 재실행이며 과거 X 내부 board의 3-judge Elo와 연결하지 않는다. 고유 문체의 YouTube brief·research packet 10개에 설정당 5 draft를 만들고, 4 judge(Opus·Sol·GLM·Jev)와 코드 검사를 결합한 Writing Elo·공개 95% 구간을 사용한다. Codex 구독 실행의 script당 API 정가 환산 비용이고 구독 차감·judge 비용이 아니다. 비공개 rubric·자기 계열 judge·한정된 장르 때문에 한국어·일반 기술 문서의 우열로 일반화하지 않는다. 한계 가성비는 `Elo/$`다.

현 세대 계산과 **기존 가이드가 글쓰기 용도로 남긴 GPT-6 Sol까지 포함한 예외 계산**을 분리했다. 기존 Daily Sol 6.1 `low` 2032를 품질 하한으로 썼다. 글쓰기 Daily는 **GPT-6.1 Sol `low` → GPT-6 Sol `medium`**으로 바꾼다. `medium` 2169·$0.056은 Sol 6.1 `low` 2032·$0.052보다 137 Elo 높고 95% 구간이 겹치지 않으며 비용은 약 7.7% 높다. Hard GPT-6 Sol `max` 2325·$0.126은 유지한다. 스크립트는 `max`를 최후 승격으로 분류하지만 원고 품질이 필요한 글쓰기의 조건부 Hard로 두며, 항상 자동 호출하지 않는다. 현 세대만 허용하면 Sol 6.1 `low`/`xhigh`를 대안으로 쓴다. Terra 단독 최종 `low`는 CI 겹침·시간/비용을 반영한 판단이며 모델군의 저가 최적점과 구분한다.

##### Current GPT family ToneBench November2026 Codex

- 품질 하한: 현재 Daily GPT-6.1 Sol `low` 2,032
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `medium` | 1,595 | $0.0026 | — | — |  |
| GPT-6 Luna `high` | 1,625 | $0.0028 | 150,000 | — |  |
| GPT-6 Luna `max` | 1,685 | $0.0046 | 33,333 | 0.22 |  |
| GPT-6.1 Terra `high` | 1,903 | $0.027 | 9,732 | 0.29 |  |
| GPT-6.1 Sol `low` | 2,032 | $0.052 | 5,160 | 0.53 | Daily |
| GPT-6.1 Sol `xhigh` | 2,154 | $0.199 | 829.9 | 0.16 | Hard |
| GPT-6.1 Sol `max` | 2,162 | $0.239 | 200 | 0.24 |  |

지배당한 설정:

- GPT-6.1 Terra `low` (1,897, $0.027) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `medium` (1,878, $0.027) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `xhigh` (1,887, $0.028) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `medium` (1,976, $0.054) ← GPT-6.1 Sol `low`
- GPT-6.1 Terra `max` (1,908, $0.079) ← GPT-6.1 Sol `low`
- GPT-6.1 Sol `high` (1,990, $0.094) ← GPT-6.1 Sol `low`
- GPT-6 Astra `medium` (1,940, $0.262) ← GPT-6.1 Sol `max`
- GPT-6 Astra `max` (2,127, $1.15) ← GPT-6.1 Sol `max`

##### GPT family ToneBench November2026 Codex incl retained GPT-6 Sol writing option

- 품질 하한: 현재 Daily GPT-6.1 Sol `low` 2,032
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `medium` | 1,595 | $0.0026 | — | — |  |
| GPT-6 Luna `high` | 1,625 | $0.0028 | 150,000 | — |  |
| GPT-6 Luna `max` | 1,685 | $0.0046 | 33,333 | 0.22 |  |
| GPT-6.1 Terra `high` | 1,903 | $0.027 | 9,732 | 0.29 |  |
| GPT-6.1 Sol `low` | 2,032 | $0.052 | 5,160 | 0.53 |  |
| GPT-6 Sol `medium` | 2,169 | $0.056 | 34,250 | 6.64 | Daily = Hard |
| GPT-6 Sol `max` | 2,325 | $0.126 | 2,229 | 0.07 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Terra `low` (1,897, $0.027) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `medium` (1,878, $0.027) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `xhigh` (1,887, $0.028) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `medium` (1,976, $0.054) ← GPT-6.1 Sol `low`
- GPT-6.1 Terra `max` (1,908, $0.079) ← GPT-6 Sol `medium`
- GPT-6.1 Sol `high` (1,990, $0.094) ← GPT-6 Sol `medium`
- GPT-6.1 Sol `xhigh` (2,154, $0.199) ← GPT-6 Sol `max`
- GPT-6.1 Sol `max` (2,162, $0.239) ← GPT-6 Sol `max`
- GPT-6 Astra `medium` (1,940, $0.262) ← GPT-6 Sol `max`
- GPT-6 Astra `max` (2,127, $1.15) ← GPT-6 Sol `max`


#### 장기 도구 세션·장기 코딩의 추가 확인

[Agent Arena](https://arena.ai/leaderboard/agent) 11월 8일 Overall은 Sol `max` NI 12.53±1.12%·30,514 sessions·P50 $1.03, Terra `max` 12.10±1.36%·23,276 sessions·$0.82, Astra `max` 14.24±2.03%·15,520 sessions·$6.09다. CI가 겹치고 과제 배정이 통제되지 않은 관찰 자료다. 아래 `frontier.py` 참고값은 NI/P50 조합에 한정하며 인과적인 비용·성공률 비교나 `max` 시작 권고가 아니다. lower effort 직접 측정이 없어 기존 Daily Sol `medium`을 유지한다. 한계 가성비는 `%p/P50 USD`다.

##### AgentArena-20261108-overall-NetImprovement-P50-family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `max` | 12.1 | $0.82 | — | — |  |
| GPT-6.1 Sol `max` | 12.53 | $1.03 | 2.048 | — | Daily = Hard |
| GPT-6 Astra `max` | 14.24 | $6.09 | 0.3379 | 0.17 |  |

##### AgentArena-20261108-overall-NetImprovement-P50-sol-only

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Sol `max` | 12.53 | $1.03 | — | — | Daily = Hard |

[Terra Vulcan v3.29](https://vulcanbench.com/benchmarks/swe-v4-gpt61-terra-v329.html)는 23과제·각 effort 1회·Codex 0.159.0의 구독 실행이다. 비용은 solver inference의 API 환산이고 judge·구독 실청구를 제외한다. Combined score의 공개 ±는 과제 간 **SE**여서 CI로 입력하지 않았다. Terra 단독 참고값은 `high`/`xhigh`/최후 `max`다. Sol·Astra·Opus 비교 열은 서로 다른 protocol 실행을 재사용하므로 같은 Codex 버전만으로 엄격한 Combined 모델군 frontier를 만들지 않는다. Terra `max`의 23/23 완전 통과·$0.36은 좁은 재구현 작업의 비교 후보이며 범용 장기 코딩을 자동 교체하지 않는다. 한계 가성비는 `점수/$`다.

##### Terra VulcanBench Frontier v4 Codex 0.159.0 API-equivalent

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `low` | 74.95 | $0.11 | — | — |  |
| GPT-6.1 Terra `high` | 79.19 | $0.13 | 212 | — | Daily |
| GPT-6.1 Terra `medium` | 80.1 | $0.14 | 91 | 0.43 |  |
| GPT-6.1 Terra `xhigh` | 83.68 | $0.24 | 35.8 | 0.39 | Hard |
| GPT-6.1 Terra `max` | 90 | $0.36 | 52.67 | 1.47 | 최후 승격 |


#### 대량 처리: 품질 하한을 Luna medium으로 둔 별도 계산

같은 AA v5.0.1의 22설정을 쓰되 대량 처리의 직전 Daily Luna `medium`을 품질 하한으로 다시 계산했다. 범용 하한 Sol `medium`으로 계산한 위 표와 목적이 다르다. 참고값은 Terra `low`/Sol `max`지만 대량 처리의 절대 비용·공식 용도·자체 검증 조건 때문에 최종 Daily는 Luna `medium`, Hard는 Terra `medium`으로 둔다. Luna `max`가 새 비용 곡선에서 지배당하므로 기존 기본 Hard를 해제한다. Terra 뒤 품질 승격은 점수가 낮은 Sol `low` 대신 Sol `medium`을 검증한다. 한계 가성비는 `지수/$`다.

##### AA-v5.0.1-20261110-index-bulk-family

- 품질 하한: 현재 Daily GPT-6 Luna `medium` 18.45
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 9.666 | $0.005115 | — | — |  |
| GPT-6 Luna `medium` | 18.45 | $0.0422 | 237 | — |  |
| GPT-6.1 Terra `low` | 29.42 | $0.07134 | 376.3 | 1.59 | Daily |
| GPT-6.1 Sol `low` | 34.8 | $0.1615 | 59.75 | 0.16 | 승격 단계 |
| GPT-6.1 Terra `medium` | 38.17 | $0.1688 | 458.6 | 7.68 | 승격 단계 |
| GPT-6.1 Terra `high` | 42.43 | $0.2593 | 47.19 | 0.10 | 승격 단계 |
| GPT-6.1 Sol `medium` | 46.35 | $0.3594 | 39.08 | 0.83 | 승격 단계 |
| GPT-6.1 Sol `high` | 50.33 | $0.591 | 17.19 | 0.44 | 승격 단계 |
| GPT-6.1 Sol `xhigh` | 52.46 | $0.764 | 12.31 | 0.72 | 승격 단계 |
| GPT-6.1 Sol `max` | 54.61 | $1.272 | 4.233 | 0.34 | Hard |
| GPT-6 Astra `high` | 54.85 | $3.239 | 0.1226 | 0.03 |  |
| GPT-6 Astra `xhigh` | 55.31 | $3.659 | 1.085 | 8.85 |  |
| GPT-6 Astra `max` | 56.85 | $6.245 | 0.5987 | 0.55 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `none` (9.442, $0.07142) ← GPT-6.1 Terra `low`
- GPT-6 Luna `high` (21.43, $0.07295) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (23.45, $0.1041) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (27.86, $0.152) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `none` (30.52, $0.2259) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (45.25, $0.4007) ← GPT-6.1 Sol `medium`
- GPT-6.1 Terra `max` (51.33, $0.9611) ← GPT-6.1 Sol `xhigh`
- GPT-6 Astra `low` (43.33, $1.424) ← GPT-6.1 Sol `max`
- GPT-6 Astra `medium` (51.55, $2.732) ← GPT-6.1 Sol `max`



### 3.9 GPT-6.2 출시 비교 (2026-11-18)

공개 화면에서 같은 조건의 점수·비용을 확인한 5개 비교 단위에서 현 모델군과 신규 모델별 단독 결과를 각각 계산했다. 보드에서 확보한 현 모델군 설정만 넣었다. 직전 Daily와 동일한 effort 측정이 없거나 이번 비교 단위에 실려 있지 않아 품질 하한을 입력하지 않았다. 종합 지수와 과학 지수는 도메인·복합 추론의 참고 자료이며 전문 작업별 규칙 참고값으로 확대하지 않는다. 단독 표가 한 점이면 계산이 표시하는 Daily=Hard는 관측된 점 하나를 뜻한다.

- 일반 코딩은 [Cognition FrontierCode 2.0](https://cognition.com/frontiercode) 공개 보드에서 두 6.2 행을 확보하지 못했다. 출시 상대값은 max 한 쌍이다. CursorBench 4.0·AA Coding Agent Index·MacroscopeBench에도 초판의 확인 범위에서 해당 행이 없었다. Cognition 원표·AA CAI v2.1은 3.10절에서 확인했다.
- [ARC Prize Astra](https://arcprize.org/results/openai-gpt-6-2-astra)·[Sol](https://arcprize.org/results/openai-gpt-6-2-sol)의 ARC-AGI-2·3은 점수 표를 확보했다. effort별 같은 종류의 과제당 비용이 없고, Sol에 미완료 과제도 있어 비용 frontier에서 제외했다.
- AA 구성 평가·ALE 신규 행·OSWorld·ToneBench·Agent Arena에는 6.2 운영안을 재계산할 원자료가 부족했다. 출시 발표와 11월 10일 이전 자료를 서로 다른 시점의 근거로 유지한다.

#### AA Intelligence Index v5.0.1 · 현 모델군

[AA Astra](https://artificialanalysis.ai/models/gpt-6-2-astra)·[AA Sol](https://artificialanalysis.ai/models/gpt-6-2-sol)의 표준 9종, 표시 점수·작업당 가중 평균 USD, CI·반복·OpenAI 행의 fallback 미확보. 초판에서 Sol 하위 effort는 점수만 확보해 이 계산에서 빠졌다. 전 effort 비용으로 다시 계산한 결과는 3.10절에 둔다.

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `low` | 46 | $0.66 | — | — |  |
| GPT-6.2 Sol `max` | 57 | $1.01 | 31.43 | — | Daily |
| GPT-6.2 Astra `high` | 60 | $2.07 | 2.83 | 0.09 | 승격 단계 |
| GPT-6.2 Astra `xhigh` | 62 | $2.52 | 4.444 | 1.57 | Hard |

지배당한 설정:

- GPT-6.2 Astra `medium` (57, $1.62) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `max` (62, $4) ← GPT-6.2 Astra `xhigh`

#### AA Intelligence Index v5.0.1 · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `low` | 46 | $0.66 | — | — |  |
| GPT-6.2 Astra `medium` | 57 | $1.62 | 11.46 | — | Daily |
| GPT-6.2 Astra `high` | 60 | $2.07 | 6.667 | 0.58 | 승격 단계 |
| GPT-6.2 Astra `xhigh` | 62 | $2.52 | 4.444 | 0.67 | Hard |

지배당한 설정:

- GPT-6.2 Astra `max` (62, $4) ← GPT-6.2 Astra `xhigh`

#### AA Intelligence Index v5.0.1 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `max` | 57 | $1.01 | — | — | Daily = Hard |

#### Zapier AutomationBench 1.0.6 · 현 모델군

[Zapier](https://zapier.com/benchmarks) 환경 최종 상태의 완전 통과율과 평균 USD/과제. GPT 행에 fallback 표기 없음. 600개 이상 held-out, 행별 CI·반복 미확보. 6.1 Sol·Terra 행은 전체 공개 보드의 확인 범위에서 미확보. 표시 비용이 같으면 점수가 높은 행을 스크립트에 남겼다. 소수 둘째 자리 반올림값이므로 경계 구간은 근사치다.

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 1.22 | $0.01 | — | — |  |
| GPT-6 Luna `high` | 14.46 | $0.02 | 1,324 | — | Daily |
| GPT-6 Luna `max` | 20.7 | $0.04 | 312 | 0.24 | 승격 단계 |
| GPT-6.2 Sol `low` | 31.2 | $0.13 | 116.7 | 0.37 | 승격 단계 |
| GPT-6.2 Sol `medium` | 40.18 | $0.18 | 179.6 | 1.54 | 승격 단계 |
| GPT-6.2 Sol `high` | 41.25 | $0.21 | 35.67 | 0.20 |  |
| GPT-6.2 Astra `medium` | 43.84 | $0.55 | 7.618 | 0.21 | 승격 단계 |
| GPT-6.2 Astra `high` | 47.95 | $0.67 | 34.25 | 4.50 | Hard |
| GPT-6.2 Astra `max` | 52.36 | $0.83 | 27.56 | 0.80 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `none` (0.3, $0.01) ← GPT-6 Luna `low`
- GPT-6 Luna `xhigh` (12.63, $0.02) ← GPT-6 Luna `high`
- GPT-6 Luna `medium` (9.44, $0.02) ← GPT-6 Luna `high`
- GPT-6.2 Sol `xhigh` (40.64, $0.23) ← GPT-6.2 Sol `high`
- GPT-6.2 Sol `max` (41.1, $0.27) ← GPT-6.2 Sol `high`
- GPT-6.2 Astra `low` (37.14, $0.44) ← GPT-6.2 Sol `high`
- GPT-6.2 Astra `xhigh` (47.18, $0.7) ← GPT-6.2 Astra `high`

#### Zapier AutomationBench 1.0.6 · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `low` | 37.14 | $0.44 | — | — |  |
| GPT-6.2 Astra `medium` | 43.84 | $0.55 | 60.91 | — | Daily |
| GPT-6.2 Astra `high` | 47.95 | $0.67 | 34.25 | 0.56 | Hard |
| GPT-6.2 Astra `max` | 52.36 | $0.83 | 27.56 | 0.80 | 최후 승격 |

지배당한 설정:

- GPT-6.2 Astra `xhigh` (47.18, $0.7) ← GPT-6.2 Astra `high`

#### Zapier AutomationBench 1.0.6 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 31.2 | $0.13 | — | — |  |
| GPT-6.2 Sol `medium` | 40.18 | $0.18 | 179.6 | — | Daily = Hard |
| GPT-6.2 Sol `high` | 41.25 | $0.21 | 35.67 | 0.20 |  |

지배당한 설정:

- GPT-6.2 Sol `xhigh` (40.64, $0.23) ← GPT-6.2 Sol `high`
- GPT-6.2 Sol `max` (41.1, $0.27) ← GPT-6.2 Sol `high`

#### Vals Terminal-Bench 4.0 · 현 모델군

[Vals](https://www.vals.ai/benchmarks/terminal-bench-4) mini-swe-agent, 과제 66개·8시간, avg@3 Pass@1, 평균 USD/test, GPT 행에 fallback 배지 없음. 표준오차는 CI와 단위가 달라 frontier에는 넣지 않았다. 직전 터미널 Daily인 6.1 Sol xhigh 행 없음.

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `max` | 13.64 | $0.35 | — | — |  |
| GPT-6.2 Sol `max` | 60.61 | $1.13 | 60.22 | — | Daily = Hard |
| GPT-6.2 Astra `max` | 63.13 | $4.69 | 0.7079 | 0.01 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Terra `max` (49.49, $2.16) ← GPT-6.2 Sol `max`

#### Vals Terminal-Bench 4.0 · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `max` | 63.13 | $4.69 | — | — | Daily = Hard |

#### Vals Terminal-Bench 4.0 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `max` | 60.61 | $1.13 | — | — | Daily = Hard |

#### Vals Index v2.2 · 현 모델군

[Vals Index](https://www.vals.ai/benchmarks/vals_index)의 종합 정확도와 평균 USD/test. GPT 행에 fallback 배지 없음. 공개 표의 ± 수치는 보고서에 기록했다. 표시 구간의 정의를 확인하지 못해 이 표는 2%p 기준으로 계산했다.

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `max` | 52.32 | $0.45 | — | — |  |
| GPT-6.1 Terra `max` | 60.54 | $2.94 | 3.301 | — |  |
| GPT-6.2 Sol `max` | 66.06 | $3.18 | 23 | 6.97 | Daily = Hard |
| GPT-6.2 Astra `max` | 67.66 | $10.68 | 0.2133 | 0.01 |  |

#### Vals Index v2.2 · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `max` | 67.66 | $10.68 | — | — | Daily = Hard |

#### Vals Index v2.2 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `max` | 66.06 | $3.18 | — | — | Daily = Hard |

#### Vals Science Index v1 · 현 모델군

[Vals Science Index](https://www.vals.ai/benchmarks/science_index)의 세 구성 평가 평균과 USD/test. GPT 행에 fallback 배지 없음. ± 표시는 보고서에 보존하며, 구간 정의가 불명확해 계산은 2%p 기준이다. Terra 행 미확보.

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `max` | 28.38 | $0.11 | — | — |  |
| GPT-6.2 Sol `max` | 57.76 | $1.12 | 29.09 | — | Daily = Hard |
| GPT-6.2 Astra `max` | 68.44 | $4.76 | 2.934 | 0.10 | 최후 승격 |

#### Vals Science Index v1 · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `max` | 68.44 | $4.76 | — | — | Daily = Hard |

#### Vals Science Index v1 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `max` | 57.76 | $1.12 | — | — | Daily = Hard |

### 3.10 GPT-6.2 조기 갱신 (2026-11-18)

Cognition 공개 표와 AA 제공자 표에서 두 모델의 전 effort 점수·비용을 확보했다. 각 표의 현 모델군은 6.2 Astra·Sol, 측정된 Terra·Luna로 계산했다. GPT-6 Astra·GPT-6.1 Sol은 직전 모델 비교에만 썼다.

- [Cognition FrontierCode 2.0](https://cognition.com/frontiercode)의 132개 과제, Codex harness, 11월 11일 재채점 이후 공개 표를 확인했다. Score는 blocker를 적용한 가중 rubric 점수이며 Pass rate는 blocker 통과율이다. 비용은 공개 API 가격 기준 USD/rollout 평균이다. 이 표의 6.2 행은 flag rate 0.0%다. 행별 Codex 버전·시간 예산·반복 수·신뢰구간·fallback은 확인하지 못했다. Terra 행은 공개 표에서 확보하지 못했다. Sol 6.1 `medium`은 30.3%·$0.49, Sol 6.2 `medium`은 38.3%·$0.69다. Sol 6.2 `max`의 43.8%·$1.29와 Astra 6.2 `max`의 44.2%·$5.97은 rubric 점수이며 통과율은 둘 다 48.2%다.
- AA 지수는 같은 날짜에 확인한 Standard 행의 표시 점수와 USD/과제 가중 평균을 썼다. 행별 CI·반복·fallback은 확인하지 못했다. 공개 표의 반올림된 값으로 계산했으므로 작은 한계 가성비 차이는 근삿값이다. [AA OpenAI 제공자 표](https://artificialanalysis.ai/providers/openai)
- [AA Codex 공개 화면](https://artificialanalysis.ai/agents/coding-agents/codex)의 Coding Agent Index v2.1은 FrontierCode-AA 2.0·Terminal-Bench 4.1·SWE-Atlas-QnA-AA의 동일 가중 평균이다. 과제마다 3회씩 수행한다. 이전 v2.0 및 Cognition 단독 표와 실행·채점 조건을 구분한다. Astra 6.2 `max`는 표시 53점·$5.12/과제·평균 25.1분이다. AA의 출시 분석에서 Astra `max`는 직전 Astra와 동점이고 Sol `max`는 직전 Sol보다 3점 낮았다. AA는 Sol의 SWE-Atlas-QnA-AA 14점 하락과 핵심 사실 누락을 주된 원인으로 들었다. 구성 평가의 오류율·fallback과 동일 Codex 버전별 전체 비용표는 추가 확인이 필요하다. [AA 출시 분석](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/), [CAI v2.1 방법론](https://artificialanalysis.ai/methodology/coding-agents-benchmarking)
- Plotly Studio Embedded의 다중 도구 호출로 OpenRouter에서 모델당 43문항을 한 번 실행했다. 데이터 분석 시험 전체 비용은 Sol 6.2 40/43·$1.22, Astra 6.2 41/43·$4.11, Sol 6.1 43/43·$2.61이다. 숨은 패턴 5개에서 각각 2·3·5개를 맞혔다. 문항당 중앙 시간은 각각 10.5초·12.4초·17.6초였다. Plotly가 다른 모델을 재실행했을 때 최대 3문항 차이를 관측했다. effort·fallback·신뢰구간은 공개 본문에서 확인하지 못했다. 분석 workflow의 지연·비용 비교에만 쓰고, 문서 산출물이나 대량 작업의 기본 effort는 이 결과로 바꾸지 않는다. [Plotly Astra](https://plotly.com/blog/gpt-6-2-astra-plotly-data-analytics-bench/), [Plotly Sol](https://plotly.com/blog/gpt-6-2-sol-plotly-data-analytics-bench/)

#### AA Intelligence Index v5.0.1 · 현 모델군

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 53
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 10 | $0.0051 | — | — |  |
| GPT-6 Luna `medium` | 18 | $0.0422 | 215.6 | — |  |
| GPT-6.1 Terra `low` | 29 | $0.0713 | 378 | 1.75 |  |
| GPT-6.1 Terra `medium` | 38 | $0.17 | 91.19 | 0.24 |  |
| GPT-6.2 Sol `low` | 41 | $0.18 | 300 | 3.29 |  |
| GPT-6.1 Terra `high` | 42 | $0.26 | 12.5 | 0.04 |  |
| GPT-6.1 Terra `xhigh` | 45 | $0.4 | 21.43 | 1.71 |  |
| GPT-6.2 Sol `medium` | 53 | $0.41 | 800 | 37.33 | Daily |
| GPT-6.2 Sol `high` | 55 | $0.56 | 13.33 | 0.02 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 56 | $0.65 | 11.11 | 0.83 |  |
| GPT-6.2 Sol `max` | 57 | $1.01 | 2.778 | 0.25 | 승격 단계 |
| GPT-6.2 Astra `high` | 60 | $2.07 | 2.83 | 1.02 | 승격 단계 |
| GPT-6.2 Astra `xhigh` | 62 | $2.52 | 4.444 | 1.57 | Hard |

지배당한 설정:

- GPT-6 Luna `none` (9, $0.0714) ← GPT-6.1 Terra `low`
- GPT-6 Luna `high` (21, $0.0729) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (23, $0.1) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (28, $0.15) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `none` (31, $0.23) ← GPT-6.2 Sol `low`
- GPT-6.2 Astra `low` (46, $0.66) ← GPT-6.2 Sol `xhigh`
- GPT-6.1 Terra `max` (51, $0.96) ← GPT-6.2 Sol `xhigh`
- GPT-6.2 Astra `medium` (57, $1.62) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `max` (62, $4) ← GPT-6.2 Astra `xhigh`

#### AA Intelligence Index v5.0.1 · 대량 처리

- 품질 하한: 현재 Daily GPT-6 Luna `medium` 18
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 10 | $0.0051 | — | — |  |
| GPT-6 Luna `medium` | 18 | $0.0422 | 215.6 | — |  |
| GPT-6.1 Terra `low` | 29 | $0.0713 | 378 | 1.75 | Daily |
| GPT-6.1 Terra `medium` | 38 | $0.17 | 91.19 | 0.24 | 승격 단계 |
| GPT-6.2 Sol `low` | 41 | $0.18 | 300 | 3.29 | 승격 단계 |
| GPT-6.1 Terra `high` | 42 | $0.26 | 12.5 | 0.04 |  |
| GPT-6.1 Terra `xhigh` | 45 | $0.4 | 21.43 | 1.71 | 승격 단계 |
| GPT-6.2 Sol `medium` | 53 | $0.41 | 800 | 37.33 | 승격 단계 |
| GPT-6.2 Sol `high` | 55 | $0.56 | 13.33 | 0.02 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 56 | $0.65 | 11.11 | 0.83 |  |
| GPT-6.2 Sol `max` | 57 | $1.01 | 2.778 | 0.25 | 승격 단계 |
| GPT-6.2 Astra `high` | 60 | $2.07 | 2.83 | 1.02 | 승격 단계 |
| GPT-6.2 Astra `xhigh` | 62 | $2.52 | 4.444 | 1.57 | Hard |

지배당한 설정:

- GPT-6 Luna `none` (9, $0.0714) ← GPT-6.1 Terra `low`
- GPT-6 Luna `high` (21, $0.0729) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (23, $0.1) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (28, $0.15) ← GPT-6.1 Terra `low`
- GPT-6.1 Terra `none` (31, $0.23) ← GPT-6.2 Sol `low`
- GPT-6.2 Astra `low` (46, $0.66) ← GPT-6.2 Sol `xhigh`
- GPT-6.1 Terra `max` (51, $0.96) ← GPT-6.2 Sol `xhigh`
- GPT-6.2 Astra `medium` (57, $1.62) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `max` (62, $4) ← GPT-6.2 Astra `xhigh`

#### AA Intelligence Index v5.0.1 · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `low` | 46 | $0.66 | — | — |  |
| GPT-6.2 Astra `medium` | 57 | $1.62 | 11.46 | — | Daily |
| GPT-6.2 Astra `high` | 60 | $2.07 | 6.667 | 0.58 | 승격 단계 |
| GPT-6.2 Astra `xhigh` | 62 | $2.52 | 4.444 | 0.67 | Hard |

지배당한 설정:

- GPT-6.2 Astra `max` (62, $4) ← GPT-6.2 Astra `xhigh`

#### AA Intelligence Index v5.0.1 · GPT-6.2 Sol 단독

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 53
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 41 | $0.18 | — | — |  |
| GPT-6.2 Sol `medium` | 53 | $0.41 | 52.17 | — | Daily |
| GPT-6.2 Sol `high` | 55 | $0.56 | 13.33 | 0.26 | Hard |
| GPT-6.2 Sol `xhigh` | 56 | $0.65 | 11.11 | 0.83 |  |
| GPT-6.2 Sol `max` | 57 | $1.01 | 2.778 | 0.25 | 최후 승격 |

#### Cognition FrontierCode 2.0 · 현 모델군

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 38.3
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 4 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 16.1 | $0.09 | 172.9 | — |  |
| GPT-6 Luna `high` | 16.5 | $0.12 | 13.33 | 0.08 |  |
| GPT-6 Luna `xhigh` | 18.4 | $0.13 | 190 | 14.25 |  |
| GPT-6 Luna `max` | 22.7 | $0.17 | 107.5 | 0.57 |  |
| GPT-6.2 Sol `low` | 33.1 | $0.4 | 45.22 | 0.42 |  |
| GPT-6.2 Sol `medium` | 38.3 | $0.69 | 17.93 | 0.40 | Daily = Hard |
| GPT-6.2 Sol `high` | 39.7 | $0.88 | 7.368 | 0.41 |  |
| GPT-6.2 Sol `xhigh` | 39.8 | $0.98 | 1 | 0.14 |  |
| GPT-6.2 Sol `max` | 43.8 | $1.29 | 12.9 | 12.90 | 최후 승격 |
| GPT-6.2 Astra `xhigh` | 44.1 | $4.29 | 0.1 | 0.01 |  |
| GPT-6.2 Astra `max` | 44.2 | $5.97 | 0.05952 | 0.60 |  |

지배당한 설정:

- GPT-6.2 Astra `low` (38.1, $1.42) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `medium` (42.2, $2.47) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `high` (43.6, $3.95) ← GPT-6.2 Sol `max`

#### Cognition FrontierCode 2.0 · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `low` | 38.1 | $1.42 | — | — |  |
| GPT-6.2 Astra `medium` | 42.2 | $2.47 | 3.905 | — | Daily = Hard |
| GPT-6.2 Astra `high` | 43.6 | $3.95 | 0.9459 | 0.24 |  |
| GPT-6.2 Astra `xhigh` | 44.1 | $4.29 | 1.471 | 1.55 |  |
| GPT-6.2 Astra `max` | 44.2 | $5.97 | 0.05952 | 0.04 | 최후 승격 |

#### Cognition FrontierCode 2.0 · GPT-6.2 Sol 단독

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 38.3
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 33.1 | $0.4 | — | — |  |
| GPT-6.2 Sol `medium` | 38.3 | $0.69 | 17.93 | — | Daily = Hard |
| GPT-6.2 Sol `high` | 39.7 | $0.88 | 7.368 | 0.41 |  |
| GPT-6.2 Sol `xhigh` | 39.8 | $0.98 | 1 | 0.14 |  |
| GPT-6.2 Sol `max` | 43.8 | $1.29 | 12.9 | 12.90 | 최후 승격 |

### 3.11 X 출시 반응과 연결된 실행 기록 (2026-11-18)

X 인기·최신 검색에서 확인한 개별 후기는 [[AI/gpt/gpt-6-2-astra#9. 사용자 반응|Astra 보고서]]와 [[AI/gpt/gpt-6-2-sol#9. 사용자 반응|Sol 보고서]]에 정리했다. 운영안에는 입력 또는 실행 조건을 확인한 아래 사례를 반영했다.

- **Bug Hunt Bench.** 두 저장소에 심은 105개 결함의 실제 수정 수를 설정당 3회 블라인드 채점했다. 6.2 두 모델은 Codex CLI 0.166.0, Linux, ChatGPT 구독에서 파일 수정 시각을 동일하게 맞춘 상태로 실행했다. Astra 작업 창은 258,400토큰, Sol은 475,000토큰이었다. 비용은 두 저장소 전체 1회 작업의 토큰을 API 정가로 환산한 평균이며 Sol의 272K 초과 요청에는 장문 할증을 포함했다. 행별 fallback·CI는 미확인이다. 직전 모델의 환경·CLI·파일 조건도 달라 모델 간 frontier는 계산하지 않았다. [X 공개 글](https://x.com/PawelHuryn/status/2123011354843902128), [Astra 실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md#gpt-62-astra-max-effort---mean-of-3), [Sol 실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md#gpt-62-sol-max-effort---mean-of-3)
- Sol `xhigh` 49.0개(46~52)·$3.89 → `max` 54.7개(54~56)·$7.00이다. Astra `xhigh` 60.0개(59~61)·$23.53 → `max` 62.7개(61~65)·$28.35다. 비삽입 결함 수정 수는 공개돼 있지만 전체 정답 목록이 없어 이 수치로 리뷰 오탐률이나 검토 부담을 판단하기 어렵다. 두 단독 비교의 참고값은 측정된 최고점인 `max`다. 표본과 비용 때문에 하위 `xhigh`를 검증 가능한 저장소에서 먼저 시험한다. Astra `max`는 `xhigh`에서 확인된 결함을 계속 놓칠 때 비교한다.
- **스프레드시트 집계.** RanThis의 합성 매출 CSV 40행 한 세트에서 Sol `medium`·`high`는 모두 같은 행을 제외했고 Astra는 모두 포함했다(모델·effort 조합당 3회). 집계는 포함 행과 소계를 원본과 대조하고, 같은 누락이 재현되면 Astra를 비교한다. [X 공개 글](https://x.com/ranthishq/status/2123051870579249456), [실행 기록](https://ranthis.com/guides/gpt-6-2-sol-vs-astra-test)

#### Bug Hunt Bench · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `xhigh` | 46.67 | $3.89 | — | — |  |
| GPT-6.2 Sol `max` | 52.06 | $7 | 1.735 | — | Daily = Hard |

#### Bug Hunt Bench · GPT-6.2 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `xhigh` | 57.14 | $23.53 | — | — |  |
| GPT-6.2 Astra `max` | 59.68 | $28.35 | 0.5269 | — | Daily = Hard |

### 3.12 GPT-6.3 Astra 출시 비교 (2026-12-13)

2026-12-13 공개 화면에서 같은 조건의 effort별 점수·비용을 확인한 비교 단위를 계산했다. 모델군에는 GPT-6.3 Astra, 같은 단가의 GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna 중 해당 표에 실린 설정만 넣었다. 6.1 Sol은 새 표에 없다. 현재 Daily(6.2 Sol `medium`, 대량 처리 Luna `medium`)의 측정값이 같은 표에 있을 때만 품질 하한으로 썼다. 원자료와 조건은 [[AI/gpt/gpt-6-3-astra|GPT-6.3 Astra 보고서]] 4~6절에 있다.

- **AA Intelligence Index v5.0.2:** [AA 제공자 표](https://artificialanalysis.ai/providers/openai)의 과제당 가중 평균 USD다. CI·반복은 미공개다. persistent 행도 넣었다. 대량 처리용 계산은 하한만 다르다.
- **AA CAI v2.1 Codex:** 과제당 3회로 보이는 966회 시도의 지수와 과제당 USD다. Terra·Luna는 `max`만 있다.
- **Cognition FrontierCode 2.0:** 기존 가이드와 같이 rubric score를 썼다. 6.1 Terra는 미등재다.
- **CursorBench 4.1:** CI·반복은 미공개다.
- **Vals TB 4.1:** `max`만 있고, 1 SE를 ci 열에 넣었다.
- **Zapier AutomationBench 1.5.3:** pass^5를 썼다. 6.2 Astra·Sol은 미등재이고, Terra·Luna는 비용이 공개된 `max`만 넣었다. 1.0.6(3.9절)과 다른 비교 단위다.
- **Vals Index v2.3:** 리더보드 `max` 행을 썼다. 6.3 effort 곡선은 전체 실행이고 다른 모델은 고정 부분집합이라 단독 표로만 계산했다.
- **Bug Hunt:** judge가 다른 두 묶음으로 나눴고 점수는 105개 대비 %다. 두 설정만 있는 grok judge 묶음은 1.33%p 차이로 동급 기준 안이다.
- **6.3 Astra 단독 표의 OpenAI TB 4.1:** 벤더 측정이다.
- AA 구성 평가(Briefcase·Omniscience·GDP.pdf 등)는 평가별 비용이 없어 계산하지 않았다.

#### 모델군

##### AA-II-v5.0.2-family

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 52.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 9.7 | $0.01 | — | — |  |
| GPT-6 Luna `medium` | 18.5 | $0.05 | 220 | — |  |
| GPT-6.1 Terra `low` | 29.4 | $0.07 | 545 | 2.48 |  |
| GPT-6.1 Terra `medium` | 38.1 | $0.17 | 87 | 0.16 |  |
| GPT-6.2 Sol `low` | 40.6 | $0.18 | 250 | 2.87 |  |
| GPT-6.1 Terra `high` | 42.5 | $0.26 | 23.75 | 0.09 |  |
| GPT-6.3 Astra `low` | 43.2 | $0.39 | 5.385 | 0.23 |  |
| GPT-6.1 Terra `xhigh` | 45.3 | $0.4 | 210 | 39.00 |  |
| GPT-6.2 Sol `medium` | 52.4 | $0.41 | 710 | 3.38 | Daily |
| GPT-6.2 Sol `high` | 54.8 | $0.56 | 16 | 0.02 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 55.6 | $0.65 | 8.889 | 0.56 |  |
| GPT-6.2 Sol `max` | 57.3 | $1.01 | 4.722 | 0.53 | 승격 단계 |
| GPT-6.3 Astra `high` | 61.1 | $1.95 | 4.043 | 0.86 | Hard |
| GPT-6.2 Astra `xhigh` | 61.8 | $2.52 | 1.228 | 0.30 |  |
| GPT-6.3 Astra `xhigh` | 62.2 | $2.74 | 1.818 | 1.48 |  |
| GPT-6.3 Astra `max` | 64 | $6.13 | 0.531 | 0.29 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `high` (21.5, $0.08) ← GPT-6.1 Terra `low`
- GPT-6 Luna `none` (9.4, $0.1) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (23.5, $0.14) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (27.9, $0.2) ← GPT-6.2 Sol `low`
- GPT-6.1 Terra `none` (30.5, $0.23) ← GPT-6.2 Sol `low`
- GPT-6.2 Astra `low` (45.7, $0.66) ← GPT-6.2 Sol `xhigh`
- GPT-6.1 Terra `max` (51.4, $0.96) ← GPT-6.2 Sol `xhigh`
- GPT-6.3 Astra `medium` (57.2, $1.01) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `medium` (57.1, $1.62) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `high` (60.3, $2.07) ← GPT-6.3 Astra `high`
- GPT-6.2 Astra `max` (62.2, $4) ← GPT-6.3 Astra `xhigh`
- GPT-6.3 Astra `persistent` (63, $18.53) ← GPT-6.3 Astra `max`

##### AA-II-v5.0.2-bulk

- 품질 하한: 현재 Daily GPT-6 Luna `medium` 18.5
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 9.7 | $0.01 | — | — |  |
| GPT-6 Luna `medium` | 18.5 | $0.05 | 220 | — |  |
| GPT-6.1 Terra `low` | 29.4 | $0.07 | 545 | 2.48 | Daily |
| GPT-6.1 Terra `medium` | 38.1 | $0.17 | 87 | 0.16 | 승격 단계 |
| GPT-6.2 Sol `low` | 40.6 | $0.18 | 250 | 2.87 | 승격 단계 |
| GPT-6.1 Terra `high` | 42.5 | $0.26 | 23.75 | 0.09 |  |
| GPT-6.3 Astra `low` | 43.2 | $0.39 | 5.385 | 0.23 | 승격 단계 |
| GPT-6.1 Terra `xhigh` | 45.3 | $0.4 | 210 | 39.00 | 승격 단계 |
| GPT-6.2 Sol `medium` | 52.4 | $0.41 | 710 | 3.38 | 승격 단계 |
| GPT-6.2 Sol `high` | 54.8 | $0.56 | 16 | 0.02 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 55.6 | $0.65 | 8.889 | 0.56 |  |
| GPT-6.2 Sol `max` | 57.3 | $1.01 | 4.722 | 0.53 | 승격 단계 |
| GPT-6.3 Astra `high` | 61.1 | $1.95 | 4.043 | 0.86 | Hard |
| GPT-6.2 Astra `xhigh` | 61.8 | $2.52 | 1.228 | 0.30 |  |
| GPT-6.3 Astra `xhigh` | 62.2 | $2.74 | 1.818 | 1.48 |  |
| GPT-6.3 Astra `max` | 64 | $6.13 | 0.531 | 0.29 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `high` (21.5, $0.08) ← GPT-6.1 Terra `low`
- GPT-6 Luna `none` (9.4, $0.1) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (23.5, $0.14) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (27.9, $0.2) ← GPT-6.2 Sol `low`
- GPT-6.1 Terra `none` (30.5, $0.23) ← GPT-6.2 Sol `low`
- GPT-6.2 Astra `low` (45.7, $0.66) ← GPT-6.2 Sol `xhigh`
- GPT-6.1 Terra `max` (51.4, $0.96) ← GPT-6.2 Sol `xhigh`
- GPT-6.3 Astra `medium` (57.2, $1.01) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `medium` (57.1, $1.62) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `high` (60.3, $2.07) ← GPT-6.3 Astra `high`
- GPT-6.2 Astra `max` (62.2, $4) ← GPT-6.3 Astra `xhigh`
- GPT-6.3 Astra `persistent` (63, $18.53) ← GPT-6.3 Astra `max`

##### AA-CAI-v2.1-Codex-family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `max` | 25.9 | $0.19 | — | — |  |
| GPT-6.2 Sol `low` | 37.2 | $0.33 | 80.71 | — | Daily |
| GPT-6.2 Sol `medium` | 45.4 | $0.57 | 34.17 | 0.42 | 승격 단계 |
| GPT-6.2 Sol `high` | 47.5 | $0.76 | 11.05 | 0.32 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 49.8 | $0.9 | 16.43 | 1.49 | 승격 단계 |
| GPT-6.3 Astra `medium` | 50 | $1.05 | 1.333 | 0.08 |  |
| GPT-6.3 Astra `high` | 53.6 | $2.15 | 3.273 | 2.45 | Hard |
| GPT-6.3 Astra `max` | 55.3 | $6.2 | 0.4198 | 0.13 |  |

지배당한 설정:

- GPT-6.3 Astra `low` (34.4, $0.52) ← GPT-6.2 Sol `low`
- GPT-6.2 Astra `low` (35.6, $0.7) ← GPT-6.2 Sol `medium`
- GPT-6.2 Astra `medium` (49.1, $1.2) ← GPT-6.3 Astra `medium`
- GPT-6.2 Sol `max` (48.6, $1.22) ← GPT-6.3 Astra `medium`
- GPT-6.1 Terra `max` (48.6, $1.53) ← GPT-6.3 Astra `medium`
- GPT-6.2 Astra `high` (52.3, $2.37) ← GPT-6.3 Astra `high`
- GPT-6.2 Astra `xhigh` (53.1, $3.2) ← GPT-6.3 Astra `high`
- GPT-6.3 Astra `xhigh` (53.6, $3.35) ← GPT-6.3 Astra `high`
- GPT-6.2 Astra `max` (53.5, $5.12) ← GPT-6.3 Astra `high`

##### FrontierCode2.0-Cognition-family

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 38.3
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 4.1 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 16.1 | $0.09 | 171.4 | — |  |
| GPT-6 Luna `high` | 16.5 | $0.12 | 13.33 | 0.08 |  |
| GPT-6 Luna `xhigh` | 18.4 | $0.13 | 190 | 14.25 |  |
| GPT-6 Luna `max` | 22.7 | $0.17 | 107.5 | 0.57 |  |
| GPT-6.2 Sol `low` | 33.1 | $0.4 | 45.22 | 0.42 |  |
| GPT-6.2 Sol `medium` | 38.3 | $0.69 | 17.93 | 0.40 | Daily = Hard |
| GPT-6.2 Sol `high` | 39.7 | $0.88 | 7.368 | 0.41 |  |
| GPT-6.2 Sol `xhigh` | 39.8 | $0.98 | 1 | 0.14 |  |
| GPT-6.2 Sol `max` | 43.8 | $1.29 | 12.9 | 12.90 | 최후 승격 |
| GPT-6.3 Astra `xhigh` | 43.9 | $2.89 | 0.0625 | 0.00 |  |
| GPT-6.2 Astra `xhigh` | 44.1 | $4.29 | 0.1429 | 2.29 |  |
| GPT-6.2 Astra `max` | 44.2 | $5.97 | 0.05952 | 0.42 |  |

지배당한 설정:

- GPT-6.3 Astra `low` (18.3, $0.74) ← GPT-6.2 Sol `medium`
- GPT-6.3 Astra `medium` (35.3, $1.34) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `low` (38.1, $1.42) ← GPT-6.2 Sol `max`
- GPT-6.3 Astra `high` (39.3, $2.22) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `medium` (42.2, $2.47) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `high` (43.6, $3.95) ← GPT-6.3 Astra `xhigh`
- GPT-6.3 Astra `max` (44.1, $4.56) ← GPT-6.2 Astra `xhigh`

##### CursorBench4.1-family

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 50.5
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 15.6 | $0.02 | — | — |  |
| GPT-6 Luna `medium` | 25.5 | $0.07 | 198 | — |  |
| GPT-6 Luna `high` | 28.9 | $0.1 | 113.3 | 0.57 |  |
| GPT-6 Luna `xhigh` | 31 | $0.11 | 210 | 1.85 |  |
| GPT-6 Luna `max` | 32.8 | $0.15 | 45 | 0.21 |  |
| GPT-6.1 Terra `low` | 34.9 | $0.17 | 105 | 2.33 |  |
| GPT-6.2 Sol `low` | 38.4 | $0.36 | 18.42 | 0.18 |  |
| GPT-6.1 Terra `medium` | 43.6 | $0.37 | 520 | 28.23 |  |
| GPT-6.1 Terra `high` | 46.7 | $0.55 | 17.22 | 0.03 |  |
| GPT-6.1 Terra `xhigh` | 49.4 | $0.78 | 11.74 | 0.68 |  |
| GPT-6.2 Sol `medium` | 50.5 | $0.79 | 110 | 9.37 | Daily |
| GPT-6.2 Sol `high` | 53 | $1.06 | 9.259 | 0.08 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 53.8 | $1.23 | 4.706 | 0.51 |  |
| GPT-6.1 Terra `max` | 54.6 | $1.56 | 2.424 | 0.52 |  |
| GPT-6.2 Sol `max` | 57.3 | $1.67 | 24.55 | 10.12 | 승격 단계 |
| GPT-6.2 Astra `medium` | 58.8 | $3.17 | 1 | 0.04 |  |
| GPT-6.3 Astra `high` | 62.1 | $4.27 | 3 | 3.00 | 승격 단계 |
| GPT-6.2 Astra `high` | 62.8 | $5.36 | 0.6422 | 0.21 |  |
| GPT-6.2 Astra `xhigh` | 63.1 | $6.44 | 0.2778 | 0.43 |  |
| GPT-6.3 Astra `xhigh` | 64.4 | $6.49 | 26 | 93.60 | Hard |
| GPT-6.2 Astra `max` | 65.2 | $8.12 | 0.4908 | 0.02 |  |
| GPT-6.3 Astra `max` | 67.7 | $11.36 | 0.7716 | 1.57 | 최후 승격 |

지배당한 설정:

- GPT-6.3 Astra `low` (44.5, $0.71) ← GPT-6.1 Terra `high`
- GPT-6.2 Astra `low` (45.7, $1.57) ← GPT-6.1 Terra `max`
- GPT-6.3 Astra `medium` (56.5, $1.86) ← GPT-6.2 Sol `max`

##### Vals-TB4.1-max-family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `max` | 58.1 | $1.13 | — | — |  |
| GPT-6.2 Astra `max` | 65.7 | $4.69 | 2.135 | — |  |
| GPT-6.3 Astra `max` | 71.7 | $5.53 | 7.143 | 3.35 | Daily = Hard |

지배당한 설정:

- GPT-6.1 Terra `max` (51, $2.16) ← GPT-6.2 Sol `max`

##### Zapier-AB1.5.3-pass5-family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `max` | 5 | $0.03 | — | — |  |
| GPT-6.1 Terra `max` | 24 | $0.19 | 118.8 | — | Daily |
| GPT-6.3 Astra `medium` | 31 | $0.56 | 18.92 | 0.16 | 승격 단계 |
| GPT-6.3 Astra `high` | 40 | $0.73 | 52.94 | 2.80 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 45 | $0.89 | 31.25 | 0.59 | Hard |

지배당한 설정:

- GPT-6.3 Astra `low` (12, $0.46) ← GPT-6.1 Terra `max`
- GPT-6.3 Astra `max` (45, $1.18) ← GPT-6.3 Astra `xhigh`

##### Vals-Index-v2.3-leaderboard-family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `max` | 59.84 | $2.93 | — | — |  |
| GPT-6.2 Sol `max` | 65 | $3.17 | 21.5 | — | Daily = Hard |
| GPT-6.2 Astra `max` | 66.91 | $10.66 | 0.255 | 0.01 |  |
| GPT-6.3 Astra `max` | 71.74 | $19.7 | 0.5343 | 2.10 | 최후 승격 |

#### GPT-6.3 Astra·6.2 Astra 단독

##### AA-II-v5.0.2-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 43.2 | $0.39 | — | — |  |
| GPT-6.3 Astra `medium` | 57.2 | $1.01 | 22.58 | — | Daily |
| GPT-6.3 Astra `high` | 61.1 | $1.95 | 4.149 | 0.18 | Hard |
| GPT-6.3 Astra `xhigh` | 62.2 | $2.74 | 1.392 | 0.34 |  |
| GPT-6.3 Astra `max` | 64 | $6.13 | 0.531 | 0.38 | 최후 승격 |

지배당한 설정:

- GPT-6.3 Astra `persistent` (63, $18.53) ← GPT-6.3 Astra `max`


##### AA-CAI-v2.1-Codex-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 34.4 | $0.52 | — | — |  |
| GPT-6.3 Astra `medium` | 50 | $1.05 | 29.43 | — | Daily |
| GPT-6.3 Astra `high` | 53.6 | $2.15 | 3.273 | 0.11 | Hard |
| GPT-6.3 Astra `max` | 55.3 | $6.2 | 0.4198 | 0.13 |  |

지배당한 설정:

- GPT-6.3 Astra `xhigh` (53.6, $3.35) ← GPT-6.3 Astra `high`

##### FrontierCode2.0-Cognition-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 18.3 | $0.74 | — | — |  |
| GPT-6.3 Astra `medium` | 35.3 | $1.34 | 28.33 | — | Daily |
| GPT-6.3 Astra `high` | 39.3 | $2.22 | 4.545 | 0.16 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 43.9 | $2.89 | 6.866 | 1.51 | Hard |
| GPT-6.3 Astra `max` | 44.1 | $4.56 | 0.1198 | 0.02 |  |

##### CursorBench4.1-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 44.5 | $0.71 | — | — |  |
| GPT-6.3 Astra `medium` | 56.5 | $1.86 | 10.43 | — | Daily |
| GPT-6.3 Astra `high` | 62.1 | $4.27 | 2.324 | 0.22 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 64.4 | $6.49 | 1.036 | 0.45 | Hard |
| GPT-6.3 Astra `max` | 67.7 | $11.36 | 0.6776 | 0.65 | 최후 승격 |

##### Vals-TB4.1-max-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `max` | 71.7 | $5.53 | — | — | Daily = Hard |

##### Zapier-AB1.5.3-pass5-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 12 | $0.46 | — | — |  |
| GPT-6.3 Astra `medium` | 31 | $0.56 | 190 | — | Daily |
| GPT-6.3 Astra `high` | 40 | $0.73 | 52.94 | 0.28 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 45 | $0.89 | 31.25 | 0.59 | Hard |

지배당한 설정:

- GPT-6.3 Astra `max` (45, $1.18) ← GPT-6.3 Astra `xhigh`

##### Vals-Index-v2.3-leaderboard-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `max` | 71.74 | $19.7 | — | — | Daily = Hard |

##### OpenAI-TB4.1-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 49.7 | $0.68 | — | — |  |
| GPT-6.3 Astra `medium` | 62.4 | $1.31 | 20.16 | — | Daily |
| GPT-6.3 Astra `high` | 65.5 | $2.1 | 3.924 | 0.19 | Hard |
| GPT-6.3 Astra `max` | 67.3 | $4.4 | 0.7826 | 0.20 |  |

지배당한 설정:

- GPT-6.3 Astra `xhigh` (64.8, $2.72) ← GPT-6.3 Astra `high`

##### OpenAI-TB4.1-astra62-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Astra `low` | 51.8 | $1.4 | — | — |  |
| GPT-6.2 Astra `medium` | 59.1 | $2.21 | 9.012 | — | Daily |
| GPT-6.2 Astra `high` | 61.2 | $3.2 | 2.121 | 0.24 | Hard |
| GPT-6.2 Astra `max` | 62.4 | $4.91 | 0.7018 | 0.33 |  |

지배당한 설정:

- GPT-6.2 Astra `xhigh` (60.9, $3.55) ← GPT-6.2 Astra `high`

##### Vals-Index-v2.3-effort-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 56.28 | $1.68 | — | — |  |
| GPT-6.3 Astra `medium` | 66.12 | $3.31 | 6.037 | — | Daily |
| GPT-6.3 Astra `high` | 67.96 | $5.31 | 0.92 | 0.15 |  |
| GPT-6.3 Astra `xhigh` | 69.18 | $7.66 | 0.5191 | 0.56 | Hard |
| GPT-6.3 Astra `max` | 71.74 | $19.7 | 0.2126 | 0.41 | 최후 승격 |

##### BugHunt-grok-judge-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `xhigh` | 60.29 | $23.27 | — | — |  |
| GPT-6.3 Astra `max` | 61.62 | $27.16 | 0.3419 | — | Daily = Hard |

##### BugHunt-gemini-judge-astra63-only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 47.9 | $8.23 | — | — |  |
| GPT-6.3 Astra `medium` | 49.52 | $11.1 | 0.5645 | — |  |
| GPT-6.3 Astra `high` | 56.86 | $19.32 | 0.8929 | 1.58 | Daily = Hard |


#### Agent Arena (2026-12-13 Chrome 재조회)

[Agent Arena](https://arena.ai/leaderboard/agent) 2026-12-12 기준 Overall(3,096,182 세션)과 [Coding Index](https://arena.ai/leaderboard/agent/code)(1,145,737 세션)이다. Task Size 50th percentile 화면의 지수와 최근 60일 P50 작업당 비용을 썼다. 95% CI는 차트에 표시된 상위 15개 행만 공개돼 반폭으로 입력했다. 실사용 Agent Mode 세션의 관찰 자료이며 11월 Net Improvement와 다른 지표다. 6.3 Astra는 `max` 한 행만 있고 시간 P50은 N/A다.

##### AgentArena-20261212-overall-index-P50-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 1,196
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 1,009 | $0.01 | — | — |  |
| GPT-6 Luna `medium` | 1,058 | $0.03 | 2,450 | — |  |
| GPT-6 Luna `max` | 1,096 | $0.1 | 542.9 | 0.22 |  |
| GPT-6.1 Terra `medium` | 1,158 | $0.18 | 775 | 1.43 |  |
| GPT-6.1 Sol `medium` | 1,196 | $0.45 | 140.7 | 0.18 | Daily |
| GPT-6.1 Terra `max` | 1,237 | $0.97 | 78.85 | 0.56 | Hard |
| GPT-6.3 Astra `max` | 1,385 | $4 | 48.84 | 0.62 | 최후 승격 |

지배당한 설정:

- GPT-6.2 Sol `max` (1,168, $1.06) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `max` (1,236, $1.16) ← GPT-6.1 Terra `max`
- GPT-6.2 Astra `max` (1,231, $3.6) ← GPT-6.1 Terra `max`

##### AgentArena-20261212-coding-index-P50-family

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 1,219
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 1,036 | $0.01 | — | — |  |
| GPT-6.1 Terra `medium` | 1,189 | $0.27 | 588.5 | — |  |
| GPT-6.1 Sol `medium` | 1,219 | $0.99 | 41.67 | 0.07 |  |
| GPT-6.1 Terra `max` | 1,273 | $1.62 | 85.71 | 2.06 | Daily = Hard |
| GPT-6.3 Astra `max` | 1,439 | $8.22 | 25.15 | 0.29 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Sol `max` (1,242, $2.31) ← GPT-6.1 Terra `max`
- GPT-6.2 Astra `max` (1,249, $6.05) ← GPT-6.1 Terra `max`

### 3.13 갱신 재계산 — 2026-12-25

GPT-6.3 Astra 갱신(D+14)과 GPT-6.2 Astra·Sol의 늦은 갱신(D+38)에 맞춰 다시 계산했다. 하한은 이번 갱신 **직전** Daily의 같은 비교 단위 점수다. 비교 조건은 다음과 같다.

- **AA Intelligence Index v5.1.1:** 12월 18일 v5.1에서 구성 평가가 바뀌고 12월 23일 v5.1.1에서 Terminal-Bench 실행 방식이 바뀌었다. v5.0.2 이하 점수와 빼지 않는다. GPT-6.1 Sol과 GPT-6.2 Astra는 AA가 deprecated로 표시해 v5.1.1 지수와 비용이 없다.
- **AA 구성 평가 비용:** 과제당 반복 전체의 합이다. 1회 비용은 FrontierCode-AA·Terminal-Bench·AutomationBench-AA가 3분의 1, GDP.pdf가 5분의 1이다. 시도 평균을 쓰는 Coding Agent Index 비용과 비교하지 않는다.
- **AA-Briefcase 하한:** GPT-6.1 Sol `high`의 점수 1470은 현재 값이고 비용 $0.84는 11월 10일 기록이다. 현재 비용은 공개되지 않아 추정치로 본다.
- **VulcanBench v4:** 23과제 각 1회, judge는 Muse Spark 1.3과 Grok 4.6이다. Codex는 6.2 Sol 0.166.0이고 6.1 Sol은 0.159.0이다.
- **MacroscopeBench:** 공통 harness, 3회. 6.2·6.3은 `low`~`high`만 있다.
- **Frontier Review:** Capy의 읽기 전용 harness, 60 PR 1회. 스크립트의 동급 기준(지수 2점)을 쓰기 위해 PR당 버그 수에 10을 곱해 0.2개 차이를 동급으로 보았다. 공개 95% CI는 1.1절에 적었다.
- **Bug Hunt Bench:** 3회 평균이고 judge가 grok-4.7인 행만 넣었다. Codex 버전은 0.159.0(6.1), 0.166.0(6.2), 0.177.1(6.3)로 다르다.
- **ToneBench:** 12월 22일 board, 영어 영상 원고 10개, judge 4개. 11월 9일 board와 Elo 척도가 다르다.

**계산하지 않은 비교 단위.** AA CAI v2.1은 3.12절과 값이 같다. 다만 3.12절이 6.1 Sol을 미측정으로 적은 것은 맞지 않으며 `max` 52.16·$1.51(Codex 0.154.0) 한 행이 있다. Zapier 1.5.3에는 6.2 Astra·Sol이 없고 Terra 전 effort가 추가됐다(pass^5 `low` 11%·$0.09, `medium` 17%·$0.11, `high` 15%·$0.13, `xhigh` 18%·$0.14, `max` 24%·$0.19). OSWorld 12월 23일 갱신본에는 GPT-6.x 행이 없다. DeepSWE·SlopCodeBench·FrontierSWE에는 6.2·6.3이 없다.

**공식 tbench.ai 4.1(`max`, 330회, 95% CI).** 비용은 평가 전체 비용을 330으로 나눈 값이다.

| 설정 | 점수 | 시도당 비용 |
| --- | ---: | ---: |
| GPT-6.3 Astra `max` | 68.2% ±2.1 | $5.01 |
| GPT-6.2 Sol `max` | 61.5% ±2.8 | $1.06 |
| GPT-6.1 Sol `max` | 60.9% ±3.0 | $1.92 |

**Agents’ Last Exam v1.1(122과제 1회).** 비용은 총액을 과제 수로 나눈 값이고 CI는 없다.

| 설정 | pass | 부분 점수 | 과제당 비용 |
| --- | ---: | ---: | ---: |
| GPT-6.2 Sol `medium` | 38.5% | 70.3 | $0.61 |
| GPT-6.3 Astra `low` | 40.2% | 71.4 | $0.53 |
| GPT-6.3 Astra `medium` | 44.3% | 74.0 | $0.93 |
| GPT-6.3 Astra `high` | 47.5% | 77.9 | $2.33 |
| GPT-6.3 Astra `xhigh` | 50.8% | 79.1 | $3.83 |
| GPT-6.3 Astra `max` | 50.0% | 79.9 | $10.15 |

**코드 리뷰 보조 지표.** SNR과 critical recall은 Macroscope, 나머지는 Frontier Review 값이다.

| 설정 | SNR | critical recall | PR당 버그(95% CI) | precision | PR당 비용 |
| --- | ---: | ---: | --- | ---: | ---: |
| GPT-6.1 Sol `high` | 6.93 | 35.7% | 1.75(1.42–2.08) | 80% | $0.32 |
| GPT-6.1 Terra `medium` | 3.69 | 50.0% | 2.40(1.98–2.83) | 81% | $0.12 |
| GPT-6.1 Terra `high` | 3.45 | 54.8% | 2.78(2.32–3.27) | 81% | $0.16 |
| GPT-6.2 Sol `high` | 3.20 | 57.1% | 2.57(2.17–2.98) | 80% | $0.34 |
| GPT-6.2 Astra `high` | 2.65 | 61.9% | 3.83(3.27–4.47) | 79% | $1.12 |
| GPT-6.3 Astra `high` | 3.45 | 42.9% | 2.98(2.52–3.47) | 85% | $0.98 |

#### AA Intelligence Index v5.1.1 · 모델군

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 47.89
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 8.925 | $0.004834 | — | — |  |
| GPT-6 Luna `medium` | 16.28 | $0.05237 | 154.7 | — |  |
| GPT-6.1 Terra `low` | 25.02 | $0.07827 | 337.7 | 2.18 |  |
| GPT-6.1 Terra `medium` | 33.7 | $0.2037 | 69.17 | 0.20 |  |
| GPT-6.2 Sol `low` | 35.91 | $0.2201 | 134.6 | 1.95 |  |
| GPT-6.1 Terra `high` | 37.93 | $0.3121 | 21.95 | 0.16 |  |
| GPT-6.3 Astra `low` | 38.63 | $0.4077 | 7.287 | 0.33 |  |
| GPT-6.1 Terra `xhigh` | 41.07 | $0.4592 | 47.41 | 6.51 |  |
| GPT-6.2 Sol `medium` | 47.89 | $0.4736 | 472.4 | 9.96 | Daily |
| GPT-6.2 Sol `high` | 51.06 | $0.6483 | 18.12 | 0.04 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 51.79 | $0.7326 | 8.716 | 0.48 |  |
| GPT-6.2 Sol `max` | 53.81 | $1.142 | 4.92 | 0.56 | 승격 단계 |
| GPT-6.3 Astra `high` | 57.64 | $2.393 | 3.062 | 0.62 | Hard |
| GPT-6.3 Astra `xhigh` | 58.93 | $3.376 | 1.313 | 0.43 |  |
| GPT-6.3 Astra `max` | 61.46 | $8.705 | 0.4745 | 0.36 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `high` (18.77, $0.1059) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (20.57, $0.16) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (24.39, $0.274) ← GPT-6.2 Sol `low`
- GPT-6.1 Terra `max` (47.06, $1.077) ← GPT-6.2 Sol `xhigh`
- GPT-6.3 Astra `medium` (53.68, $1.205) ← GPT-6.2 Sol `max`
- GPT-6.3 Astra `persistent` (60.75, $30.53) ← GPT-6.3 Astra `max`

#### AA Intelligence Index v5.1.1 · GPT-6.3 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 38.63 | $0.4077 | — | — |  |
| GPT-6.3 Astra `medium` | 53.68 | $1.205 | 18.89 | — | Daily |
| GPT-6.3 Astra `high` | 57.64 | $2.393 | 3.332 | 0.18 | Hard |
| GPT-6.3 Astra `xhigh` | 58.93 | $3.376 | 1.313 | 0.39 |  |
| GPT-6.3 Astra `max` | 61.46 | $8.705 | 0.4745 | 0.36 | 최후 승격 |

지배당한 설정:

- GPT-6.3 Astra `persistent` (60.75, $30.53) ← GPT-6.3 Astra `max`

#### AA Intelligence Index v5.1.1 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 35.91 | $0.2201 | — | — |  |
| GPT-6.2 Sol `medium` | 47.89 | $0.4736 | 47.26 | — | Daily |
| GPT-6.2 Sol `high` | 51.06 | $0.6483 | 18.12 | 0.38 | Hard |
| GPT-6.2 Sol `xhigh` | 51.79 | $0.7326 | 8.716 | 0.48 |  |
| GPT-6.2 Sol `max` | 53.81 | $1.142 | 4.92 | 0.56 | 최후 승격 |

#### AA-Briefcase v1.1 (Elo) · 모델군

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 1,470
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 744 | $0.006086 | — | — |  |
| GPT-6 Luna `medium` | 1,096 | $0.03312 | 13,005 | — |  |
| GPT-6 Luna `high` | 1,182 | $0.06221 | 2,981 | 0.23 |  |
| GPT-6 Luna `xhigh` | 1,233 | $0.0825 | 2,499 | 0.84 |  |
| GPT-6 Luna `max` | 1,334 | $0.1945 | 903.5 | 0.36 |  |
| GPT-6.2 Sol `medium` | 1,491 | $0.5248 | 473.9 | 0.52 | Daily |
| GPT-6.2 Sol `high` | 1,539 | $0.7931 | 180.5 | 0.38 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 1,571 | $1.008 | 149.5 | 0.83 | 승격 단계 |
| GPT-6.2 Sol `max` | 1,607 | $1.566 | 63.35 | 0.42 | 승격 단계 |
| GPT-6.3 Astra `high` | 1,645 | $3.914 | 16.34 | 0.26 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 1,687 | $5.877 | 21.5 | 1.32 | Hard |
| GPT-6.3 Astra `max` | 1,748 | $14.43 | 7.107 | 0.33 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Terra `low` (1,031, $0.08483) ← GPT-6 Luna `xhigh`
- GPT-6.2 Sol `low` (1,229, $0.1806) ← GPT-6 Luna `xhigh`
- GPT-6.1 Terra `medium` (1,193, $0.1837) ← GPT-6 Luna `xhigh`
- GPT-6.1 Terra `high` (1,265, $0.2756) ← GPT-6 Luna `max`
- GPT-6.1 Terra `xhigh` (1,329, $0.4059) ← GPT-6 Luna `max`
- GPT-6.3 Astra `low` (1,167, $0.4541) ← GPT-6 Luna `max`
- GPT-6.1 Terra `max` (1,396, $0.8078) ← GPT-6.2 Sol `high`
- GPT-6.1 Sol `high` (1,470, $0.84) ← GPT-6.2 Sol `high`
- GPT-6.3 Astra `medium` (1,486, $1.506) ← GPT-6.2 Sol `xhigh`
- GPT-6.3 Astra `persistent` (1,735, $16.32) ← GPT-6.3 Astra `max`

#### AA-Briefcase v1.1 (Elo) · GPT-6.3 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 1,167 | $0.4541 | — | — |  |
| GPT-6.3 Astra `medium` | 1,486 | $1.506 | 303.3 | — | Daily |
| GPT-6.3 Astra `high` | 1,645 | $3.914 | 66.06 | 0.22 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 1,687 | $5.877 | 21.5 | 0.33 | Hard |
| GPT-6.3 Astra `max` | 1,748 | $14.43 | 7.107 | 0.33 | 최후 승격 |

지배당한 설정:

- GPT-6.3 Astra `persistent` (1,735, $16.32) ← GPT-6.3 Astra `max`

#### AA-Briefcase v1.1 (Elo) · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 1,229 | $0.1806 | — | — |  |
| GPT-6.2 Sol `medium` | 1,491 | $0.5248 | 759.9 | — | Daily |
| GPT-6.2 Sol `high` | 1,539 | $0.7931 | 180.5 | 0.24 | 승격 단계 |
| GPT-6.2 Sol `xhigh` | 1,571 | $1.008 | 149.5 | 0.83 | Hard |
| GPT-6.2 Sol `max` | 1,607 | $1.566 | 63.35 | 0.42 | 최후 승격 |

#### AutomationBench-AA 1.5 · 모델군

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 64.73
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 14.03 | $0.006745 | — | — |  |
| GPT-6 Luna `medium` | 35.41 | $0.0161 | 2,286 | — |  |
| GPT-6 Luna `high` | 38.65 | $0.0195 | 953.3 | 0.42 |  |
| GPT-6 Luna `xhigh` | 41.58 | $0.02279 | 890.7 | 0.93 |  |
| GPT-6 Luna `max` | 45.9 | $0.03352 | 402.5 | 0.45 |  |
| GPT-6.1 Terra `low` | 52.9 | $0.09753 | 109.5 | 0.27 |  |
| GPT-6.1 Terra `medium` | 56.81 | $0.117 | 200.7 | 1.83 |  |
| GPT-6.1 Terra `high` | 60.25 | $0.131 | 245.3 | 1.22 |  |
| GPT-6.1 Terra `xhigh` | 62.46 | $0.1531 | 100.4 | 0.41 |  |
| GPT-6.2 Sol `medium` | 64.73 | $0.1975 | 50.93 | 0.51 |  |
| GPT-6.2 Sol `high` | 67.41 | $0.2253 | 96.51 | 1.89 | Daily |
| GPT-6.2 Sol `xhigh` | 68.58 | $0.2534 | 41.56 | 0.43 |  |
| GPT-6.2 Sol `max` | 68.87 | $0.286 | 8.882 | 0.21 |  |
| GPT-6.3 Astra `medium` | 71.27 | $0.6394 | 6.789 | 0.76 | 승격 단계 |
| GPT-6.3 Astra `high` | 77.68 | $0.8389 | 32.12 | 4.73 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 80.05 | $1.056 | 10.9 | 0.34 | 승격 단계 |
| GPT-6.3 Astra `persistent` | 84.48 | $1.409 | 12.57 | 1.15 | Hard |

지배당한 설정:

- GPT-6.2 Sol `low` (52.83, $0.1379) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `max` (63.96, $0.205) ← GPT-6.2 Sol `medium`
- GPT-6.3 Astra `low` (60.96, $0.5239) ← GPT-6.2 Sol `max`
- GPT-6.3 Astra `max` (82.38, $1.435) ← GPT-6.3 Astra `persistent`

#### AutomationBench-AA 1.5 · GPT-6.3 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 60.96 | $0.5239 | — | — |  |
| GPT-6.3 Astra `medium` | 71.27 | $0.6394 | 89.19 | — | Daily |
| GPT-6.3 Astra `high` | 77.68 | $0.8389 | 32.12 | 0.36 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 80.05 | $1.056 | 10.9 | 0.34 | 승격 단계 |
| GPT-6.3 Astra `persistent` | 84.48 | $1.409 | 12.57 | 1.15 | Hard |

지배당한 설정:

- GPT-6.3 Astra `max` (82.38, $1.435) ← GPT-6.3 Astra `persistent`

#### AutomationBench-AA 1.5 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 52.83 | $0.1379 | — | — |  |
| GPT-6.2 Sol `medium` | 64.73 | $0.1975 | 199.8 | — | Daily |
| GPT-6.2 Sol `high` | 67.41 | $0.2253 | 96.51 | 0.48 | Hard |
| GPT-6.2 Sol `xhigh` | 68.58 | $0.2534 | 41.56 | 0.43 |  |
| GPT-6.2 Sol `max` | 68.87 | $0.286 | 8.882 | 0.21 |  |

#### GDP.pdf v1.1 All-pass · 모델군

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 11.2 | $0.002298 | — | — |  |
| GPT-6 Luna `medium` | 26.6 | $0.006047 | 4,108 | — | Daily |
| GPT-6 Luna `high` | 29.8 | $0.009854 | 840.5 | 0.20 | 승격 단계 |
| GPT-6 Luna `xhigh` | 35.2 | $0.01343 | 1,512 | 1.80 | 승격 단계 |
| GPT-6.1 Terra `low` | 37 | $0.02263 | 195.6 | 0.13 |  |
| GPT-6 Luna `max` | 39.4 | $0.02633 | 649 | 3.32 | 승격 단계 |
| GPT-6.2 Sol `low` | 40 | $0.03325 | 86.62 | 0.13 |  |
| GPT-6.1 Terra `medium` | 41.8 | $0.03662 | 534.7 | 6.17 | 승격 단계 |
| GPT-6.1 Terra `high` | 42 | $0.0508 | 14.1 | 0.03 |  |
| GPT-6.2 Sol `high` | 42.8 | $0.09008 | 20.37 | 1.44 |  |
| GPT-6.2 Sol `xhigh` | 45.2 | $0.1194 | 81.89 | 4.02 | Hard |
| GPT-6.3 Astra `high` | 45.8 | $0.3456 | 2.652 | 0.03 |  |
| GPT-6.3 Astra `xhigh` | 47 | $0.5039 | 7.583 | 2.86 |  |
| GPT-6.3 Astra `max` | 47.6 | $0.8024 | 2.01 | 0.27 | 최후 승격 |
| GPT-6.3 Astra `persistent` | 47.8 | $1.08 | 0.7212 | 0.36 |  |

지배당한 설정:

- GPT-6.2 Sol `medium` (41.2, $0.06317) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `xhigh` (41, $0.07655) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `max` (42.6, $0.1391) ← GPT-6.2 Sol `xhigh`
- GPT-6.3 Astra `low` (42.2, $0.1448) ← GPT-6.2 Sol `xhigh`
- GPT-6.2 Sol `max` (44.8, $0.1552) ← GPT-6.2 Sol `xhigh`
- GPT-6.3 Astra `medium` (45.2, $0.2043) ← GPT-6.2 Sol `xhigh`

#### GDP.pdf v1.1 All-pass · GPT-6.3 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 42.2 | $0.1448 | — | — |  |
| GPT-6.3 Astra `medium` | 45.2 | $0.2043 | 50.4 | — | Daily = Hard |
| GPT-6.3 Astra `high` | 45.8 | $0.3456 | 4.247 | 0.08 |  |
| GPT-6.3 Astra `xhigh` | 47 | $0.5039 | 7.583 | 1.79 |  |
| GPT-6.3 Astra `max` | 47.6 | $0.8024 | 2.01 | 0.27 | 최후 승격 |
| GPT-6.3 Astra `persistent` | 47.8 | $1.08 | 0.7212 | 0.36 |  |

#### GDP.pdf v1.1 All-pass · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 40 | $0.03325 | — | — |  |
| GPT-6.2 Sol `medium` | 41.2 | $0.06317 | 40.11 | — |  |
| GPT-6.2 Sol `high` | 42.8 | $0.09008 | 59.46 | 1.48 |  |
| GPT-6.2 Sol `xhigh` | 45.2 | $0.1194 | 81.89 | 1.38 | Daily = Hard |

지배당한 설정:

- GPT-6.2 Sol `max` (44.8, $0.1552) ← GPT-6.2 Sol `xhigh`

#### FrontierCode-AA 2.0 · 모델군

- 품질 하한: 현재 Daily GPT-6.2 Sol `medium` 41.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 2.195 | $0.00733 | — | — |  |
| GPT-6 Luna `medium` | 12.77 | $0.05632 | 215.9 | — |  |
| GPT-6 Luna `high` | 18.6 | $0.09167 | 165 | 0.76 |  |
| GPT-6.1 Terra `low` | 24.49 | $0.1067 | 392.6 | 2.38 |  |
| GPT-6.2 Sol `low` | 31.37 | $0.2236 | 58.88 | 0.15 |  |
| GPT-6.1 Terra `medium` | 34.54 | $0.2575 | 93.39 | 1.59 |  |
| GPT-6.1 Terra `high` | 37.46 | $0.3919 | 21.75 | 0.23 |  |
| GPT-6.2 Sol `medium` | 41.4 | $0.4577 | 59.81 | 2.75 | Daily |
| GPT-6.2 Sol `xhigh` | 42.75 | $0.8015 | 3.939 | 0.07 |  |
| GPT-6.3 Astra `medium` | 44.78 | $1.186 | 5.261 | 1.34 | Hard |
| GPT-6.3 Astra `high` | 44.95 | $2.557 | 0.1295 | 0.02 |  |
| GPT-6.3 Astra `max` | 48.36 | $7.781 | 0.6525 | 5.04 | 최후 승격 |

지배당한 설정:

- GPT-6 Luna `xhigh` (18.42, $0.1293) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (25.17, $0.2241) ← GPT-6.2 Sol `low`
- GPT-6.3 Astra `low` (23.25, $0.414) ← GPT-6.1 Terra `high`
- GPT-6.1 Terra `xhigh` (36.86, $0.5702) ← GPT-6.2 Sol `medium`
- GPT-6.2 Sol `high` (40.22, $0.6579) ← GPT-6.2 Sol `medium`
- GPT-6.1 Terra `max` (42.08, $1.293) ← GPT-6.3 Astra `medium`
- GPT-6.2 Sol `max` (44.38, $1.298) ← GPT-6.3 Astra `medium`
- GPT-6.3 Astra `xhigh` (44.65, $3.751) ← GPT-6.3 Astra `high`
- GPT-6.3 Astra `persistent` (48.05, $18.61) ← GPT-6.3 Astra `max`

#### FrontierCode-AA 2.0 · GPT-6.3 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 23.25 | $0.414 | — | — |  |
| GPT-6.3 Astra `medium` | 44.78 | $1.186 | 27.88 | — | Daily = Hard |
| GPT-6.3 Astra `high` | 44.95 | $2.557 | 0.1295 | 0.00 |  |
| GPT-6.3 Astra `max` | 48.36 | $7.781 | 0.6525 | 5.04 | 최후 승격 |

지배당한 설정:

- GPT-6.3 Astra `xhigh` (44.65, $3.751) ← GPT-6.3 Astra `high`
- GPT-6.3 Astra `persistent` (48.05, $18.61) ← GPT-6.3 Astra `max`

#### FrontierCode-AA 2.0 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 31.37 | $0.2236 | — | — |  |
| GPT-6.2 Sol `medium` | 41.4 | $0.4577 | 42.83 | — | Daily = Hard |
| GPT-6.2 Sol `xhigh` | 42.75 | $0.8015 | 3.939 | 0.09 |  |
| GPT-6.2 Sol `max` | 44.38 | $1.298 | 3.279 | 0.83 | 최후 승격 |

지배당한 설정:

- GPT-6.2 Sol `high` (40.22, $0.6579) ← GPT-6.2 Sol `medium`

#### AA Terminal-Bench 4.1 · 모델군

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 0 | $0.005448 | — | — |  |
| GPT-6 Luna `medium` | 2.525 | $0.07815 | 34.73 | — |  |
| GPT-6.1 Terra `low` | 15.15 | $0.1066 | 443.8 | 12.78 | Daily |
| GPT-6.1 Terra `medium` | 31.82 | $0.2757 | 98.59 | 0.22 | 승격 단계 |
| GPT-6.2 Sol `low` | 37.88 | $0.35 | 81.48 | 0.83 | 승격 단계 |
| GPT-6.1 Terra `high` | 42.93 | $0.4375 | 57.72 | 0.71 | 승격 단계 |
| GPT-6.3 Astra `low` | 48.48 | $0.5506 | 49.14 | 0.85 | 승격 단계 |
| GPT-6.2 Sol `medium` | 53.54 | $0.6775 | 39.8 | 0.81 | 승격 단계 |
| GPT-6.2 Sol `high` | 58.08 | $0.7706 | 48.83 | 1.23 | 승격 단계 |
| GPT-6.3 Astra `medium` | 60.61 | $1.257 | 5.196 | 0.11 | 승격 단계 |
| GPT-6.3 Astra `high` | 64.14 | $2.39 | 3.12 | 0.60 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 66.67 | $3.096 | 3.574 | 1.15 | Hard |

지배당한 설정:

- GPT-6 Luna `high` (5.051, $0.1324) ← GPT-6.1 Terra `low`
- GPT-6 Luna `xhigh` (8.081, $0.2512) ← GPT-6.1 Terra `low`
- GPT-6 Luna `max` (12.63, $0.3082) ← GPT-6.1 Terra `medium`
- GPT-6.1 Terra `xhigh` (46.46, $0.657) ← GPT-6.3 Astra `low`
- GPT-6.2 Sol `xhigh` (55.05, $0.9339) ← GPT-6.2 Sol `high`
- GPT-6.2 Sol `max` (60.1, $1.294) ← GPT-6.3 Astra `medium`
- GPT-6.1 Terra `max` (56.57, $1.485) ← GPT-6.3 Astra `medium`
- GPT-6.3 Astra `max` (66.16, $5.667) ← GPT-6.3 Astra `xhigh`
- GPT-6.3 Astra `persistent` (63.64, $26.26) ← GPT-6.3 Astra `xhigh`

#### AA Terminal-Bench 4.1 · GPT-6.3 Astra 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.3 Astra `low` | 48.48 | $0.5506 | — | — |  |
| GPT-6.3 Astra `medium` | 60.61 | $1.257 | 17.17 | — | Daily |
| GPT-6.3 Astra `high` | 64.14 | $2.39 | 3.12 | 0.18 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 66.67 | $3.096 | 3.574 | 1.15 | Hard |

지배당한 설정:

- GPT-6.3 Astra `max` (66.16, $5.667) ← GPT-6.3 Astra `xhigh`
- GPT-6.3 Astra `persistent` (63.64, $26.26) ← GPT-6.3 Astra `xhigh`

#### AA Terminal-Bench 4.1 · GPT-6.2 Sol 단독

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 37.88 | $0.35 | — | — |  |
| GPT-6.2 Sol `medium` | 53.54 | $0.6775 | 47.81 | — |  |
| GPT-6.2 Sol `high` | 58.08 | $0.7706 | 48.83 | 1.02 | Daily = Hard |
| GPT-6.2 Sol `max` | 60.1 | $1.294 | 3.863 | 0.08 | 최후 승격 |

지배당한 설정:

- GPT-6.2 Sol `xhigh` (55.05, $0.9339) ← GPT-6.2 Sol `high`

#### VulcanBench Frontier v4 (Codex) · 모델군

- 품질 하한: 현재 Daily GPT-6.1 Sol `medium` 86.44
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `medium` | 45.72 | $0.0095 | — | — |  |
| GPT-6 Luna `high` | 57.35 | $0.0519 | 274.3 | — |  |
| GPT-6 Luna `max` | 81.42 | $0.0975 | 527.9 | 1.92 |  |
| GPT-6.2 Sol `low` | 88.44 | $0.2331 | 51.77 | 0.10 | Daily = Hard |
| GPT-6.2 Sol `medium` | 88.94 | $0.3254 | 5.417 | 0.10 |  |
| GPT-6.1 Terra `max` | 90 | $0.3564 | 34.19 | 6.31 |  |

지배당한 설정:

- GPT-6 Luna `low` (40.83, $0.0278) ← GPT-6 Luna `medium`
- GPT-6.1 Terra `low` (74.95, $0.1139) ← GPT-6 Luna `max`
- GPT-6.1 Terra `high` (79.19, $0.1283) ← GPT-6 Luna `max`
- GPT-6.1 Terra `medium` (80.1, $0.1388) ← GPT-6 Luna `max`
- GPT-6 Luna `xhigh` (78.79, $0.1597) ← GPT-6 Luna `max`
- GPT-6.1 Terra `xhigh` (83.68, $0.2405) ← GPT-6.2 Sol `low`
- GPT-6.1 Sol `low` (86.22, $0.306) ← GPT-6.2 Sol `low`
- GPT-6.1 Sol `high` (88.23, $0.3301) ← GPT-6.2 Sol `medium`
- GPT-6.1 Sol `medium` (86.44, $0.3986) ← GPT-6.1 Terra `max`
- GPT-6.2 Sol `high` (88.86, $0.4065) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `xhigh` (88.78, $0.4346) ← GPT-6.1 Terra `max`
- GPT-6.1 Sol `max` (88.35, $0.4583) ← GPT-6.1 Terra `max`
- GPT-6.2 Sol `xhigh` (89.01, $0.4586) ← GPT-6.1 Terra `max`
- GPT-6.2 Astra `low` (87.68, $0.5213) ← GPT-6.1 Terra `max`
- GPT-6.2 Sol `max` (88.74, $0.5493) ← GPT-6.1 Terra `max`
- GPT-6.2 Astra `medium` (88.89, $0.6662) ← GPT-6.1 Terra `max`
- GPT-6.2 Astra `high` (89.26, $0.9966) ← GPT-6.1 Terra `max`
- GPT-6.2 Astra `xhigh` (89.05, $1.3) ← GPT-6.1 Terra `max`
- GPT-6.2 Astra `max` (89.42, $2.416) ← GPT-6.1 Terra `max`

#### MacroscopeBench All bugs F1 · 모델군

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 76.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 44.7 | $0.0187 | — | — |  |
| GPT-6 Luna `medium` | 62.4 | $0.0329 | 1,246 | — |  |
| GPT-6 Luna `high` | 65.6 | $0.0467 | 231.9 | 0.19 |  |
| GPT-6 Luna `xhigh` | 68.2 | $0.0629 | 160.5 | 0.69 |  |
| GPT-6.2 Sol `low` | 73 | $0.0813 | 260.9 | 1.63 |  |
| GPT-6.1 Terra `low` | 76.1 | $0.18 | 31.41 | 0.12 |  |
| GPT-6.2 Astra `low` | 77.9 | $0.3327 | 11.79 | 0.38 |  |
| GPT-6.1 Terra `medium` | 81.2 | $0.3469 | 232.4 | 19.71 | Daily |
| GPT-6.1 Terra `high` | 82.3 | $0.566 | 5.021 | 0.02 |  |
| GPT-6.2 Astra `high` | 83.2 | $2.173 | 0.5602 | 0.11 | Hard |

지배당한 설정:

- GPT-6 Luna `max` (72.5, $0.1302) ← GPT-6.2 Sol `low`
- GPT-6.1 Sol `low` (70.6, $0.155) ← GPT-6.2 Sol `low`
- GPT-6.3 Astra `low` (74, $0.2286) ← GPT-6.1 Terra `low`
- GPT-6.1 Sol `medium` (73.5, $0.2769) ← GPT-6.1 Terra `low`
- GPT-6.2 Sol `medium` (80, $0.3572) ← GPT-6.1 Terra `medium`
- GPT-6.3 Astra `medium` (78.2, $0.3944) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `high` (76.7, $0.5587) ← GPT-6.1 Terra `medium`
- GPT-6.2 Sol `high` (81.7, $0.6886) ← GPT-6.1 Terra `high`
- GPT-6.2 Astra `medium` (81.4, $0.7881) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `xhigh` (77.2, $0.7883) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `max` (78.5, $1.046) ← GPT-6.1 Terra `high`
- GPT-6.3 Astra `high` (81.6, $1.072) ← GPT-6.1 Terra `high`

#### Bug Hunt Bench 3회·grok-4.7 judge · 모델군

- 품질 하한: 현재 Daily GPT-6.1 Sol `xhigh` 42.7
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.1 Terra `low` | 6 | $0.3 | — | — |  |
| GPT-6.1 Terra `medium` | 7.3 | $0.31 | 130 | — |  |
| GPT-6.1 Terra `high` | 9.7 | $0.56 | 9.6 | 0.07 |  |
| GPT-6.1 Terra `xhigh` | 11.3 | $0.75 | 8.421 | 0.88 |  |
| GPT-6.2 Sol `low` | 36 | $1.96 | 20.41 | 2.42 |  |
| GPT-6.2 Sol `medium` | 45.7 | $3.22 | 7.698 | 0.38 | Daily |
| GPT-6.2 Sol `xhigh` | 49 | $3.89 | 4.925 | 0.64 | 승격 단계 |
| GPT-6.2 Sol `high` | 49.7 | $4.14 | 2.8 | 0.57 |  |
| GPT-6.2 Sol `max` | 54.7 | $7 | 1.748 | 0.62 | 승격 단계 |
| GPT-6.3 Astra `xhigh` | 63.3 | $23.27 | 0.5286 | 0.30 | Hard |
| GPT-6.3 Astra `max` | 64.7 | $27.16 | 0.3599 | 0.68 |  |

지배당한 설정:

- GPT-6.1 Terra `max` (40.7, $3.88) ← GPT-6.2 Sol `medium`
- GPT-6.1 Sol `xhigh` (42.7, $4.35) ← GPT-6.2 Sol `high`
- GPT-6.1 Sol `max` (44.3, $5.88) ← GPT-6.2 Sol `high`
- GPT-6.2 Astra `low` (46.3, $7.28) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `medium` (50.3, $12.34) ← GPT-6.2 Sol `max`
- GPT-6.2 Astra `max` (62.7, $28.35) ← GPT-6.3 Astra `max`

#### Frontier Review bugs/PR × 10 · 모델군

- 품질 하한: 현재 Daily GPT-6.1 Sol `high` 17.5
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | 4.3 | $0.0079 | — | — |  |
| GPT-6 Luna `medium` | 10 | $0.0183 | 548.1 | — |  |
| GPT-6 Luna `high` | 10.3 | $0.0235 | 57.69 | 0.11 |  |
| GPT-6.1 Terra `low` | 17 | $0.0706 | 142.3 | 2.47 |  |
| GPT-6.1 Terra `medium` | 24 | $0.1232 | 133.1 | 0.94 |  |
| GPT-6.1 Terra `high` | 27.8 | $0.1629 | 95.72 | 0.72 | Daily |
| GPT-6.1 Terra `xhigh` | 30.5 | $0.2563 | 28.91 | 0.30 | 승격 단계 |
| GPT-6.2 Astra `high` | 38.3 | $1.124 | 8.987 | 0.31 | Hard |
| GPT-6.2 Astra `xhigh` | 39.7 | $1.352 | 6.143 | 0.68 |  |

지배당한 설정:

- GPT-6 Luna `xhigh` (9.5, $0.0283) ← GPT-6 Luna `high`
- GPT-6.2 Sol `low` (14, $0.1018) ← GPT-6.1 Terra `low`
- GPT-6.1 Sol `low` (10.2, $0.1449) ← GPT-6.1 Terra `medium`
- GPT-6.1 Sol `medium` (14.8, $0.22) ← GPT-6.1 Terra `high`
- GPT-6.2 Sol `medium` (23.2, $0.2256) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `high` (17.5, $0.3221) ← GPT-6.1 Terra `xhigh`
- GPT-6.3 Astra `low` (15.5, $0.3225) ← GPT-6.1 Terra `xhigh`
- GPT-6.2 Sol `high` (25.7, $0.3391) ← GPT-6.1 Terra `xhigh`
- GPT-6.2 Astra `low` (21.2, $0.3554) ← GPT-6.1 Terra `xhigh`
- GPT-6.2 Sol `xhigh` (27, $0.418) ← GPT-6.1 Terra `xhigh`
- GPT-6.3 Astra `medium` (20.3, $0.5114) ← GPT-6.1 Terra `xhigh`
- GPT-6.2 Astra `medium` (29.5, $0.59) ← GPT-6.1 Terra `xhigh`
- GPT-6.3 Astra `high` (29.8, $0.9813) ← GPT-6.1 Terra `xhigh`
- GPT-6.3 Astra `xhigh` (35.5, $1.49) ← GPT-6.2 Astra `xhigh`

#### ToneBench 2026-12-22 (Elo) · 모델군

- 품질 하한: 현재 Daily GPT-6 Sol `medium` 1,820
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `medium` | 1,603 | $0.00269 | — | — |  |
| GPT-6 Luna `high` | 1,625 | $0.00295 | 85,000 | — |  |
| GPT-6.1 Terra `medium` | 1,797 | $0.02689 | 7,168 | 0.08 |  |
| GPT-6.1 Terra `low` | 1,801 | $0.02695 | 73,333 | 10.23 |  |
| GPT-6.1 Terra `high` | 1,805 | $0.02747 | 7,500 | 0.10 |  |
| GPT-6.2 Sol `low` | 1,994 | $0.05301 | 7,388 | 0.99 | Daily |
| GPT-6.3 Astra `medium` | 2,195 | $0.2314 | 1,127 | 0.15 | Hard |

지배당한 설정:

- GPT-6 Luna `max` (1,624, $0.00487) ← GPT-6 Luna `high`
- GPT-6.1 Terra `xhigh` (1,786, $0.02786) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `low` (1,752, $0.05198) ← GPT-6.1 Terra `high`
- GPT-6.1 Sol `medium` (1,726, $0.05314) ← GPT-6.2 Sol `low`
- GPT-6 Sol `medium` (1,820, $0.05655) ← GPT-6.2 Sol `low`
- GPT-6.2 Sol `medium` (1,961, $0.0567) ← GPT-6.2 Sol `low`
- GPT-6.1 Sol `high` (1,680, $0.06668) ← GPT-6.2 Sol `low`
- GPT-6.1 Terra `max` (1,806, $0.07147) ← GPT-6.2 Sol `low`
- GPT-6.2 Sol `high` (1,948, $0.07283) ← GPT-6.2 Sol `low`
- GPT-6.2 Sol `xhigh` (1,935, $0.09949) ← GPT-6.2 Sol `low`
- GPT-6 Sol `max` (1,888, $0.1237) ← GPT-6.2 Sol `low`
- GPT-6.1 Sol `xhigh` (1,728, $0.1749) ← GPT-6.2 Sol `low`
- GPT-6.2 Astra `medium` (1,949, $0.2073) ← GPT-6.2 Sol `low`
- GPT-6.1 Sol `max` (1,751, $0.2262) ← GPT-6.2 Sol `low`
- GPT-6 Astra `medium` (1,706, $0.2646) ← GPT-6.3 Astra `medium`
- GPT-6.2 Sol `max` (1,930, $0.2739) ← GPT-6.3 Astra `medium`
- GPT-6.3 Astra `max` (2,194, $0.7049) ← GPT-6.3 Astra `medium`
- GPT-6 Astra `max` (1,724, $1.06) ← GPT-6.3 Astra `medium`
- GPT-6.2 Astra `max` (1,964, $1.273) ← GPT-6.3 Astra `medium`

### 3.14 벤치마크 목록 보강 — 2026-12-25

[[AI/ai-benchmarks|AI Benchmarks]]에 있지만 3.13절에서 다루지 않은 평가의 최신 결과를 확인했다. 문서 산출물과 장기 도구 세션의 권장을 바꾸고, 나머지는 유지한다.

**문서·분석 산출물: 6.2 Sol과 6.1 Sol의 같은 조건 비교.** GDPval v2와 LifeVal은 [OpenAI 내부 측정](https://openai.com/index/introducing-gpt-6-2-astra-sol/)이다. GDPval v2는 달러 비용이 없어 출력 토큰을 적었고, 두 평가 모두 CI가 없다.

| 평가 | effort | GPT-6.2 Sol | GPT-6.1 Sol |
| --- | --- | ---: | ---: |
| GDPval v2 | `low` | 23.1% / 2.0k | 28.8% / 4.7k |
| | `medium` | 34.8% / 4.7k | 35.1% / 10.9k |
| | `high` | 42.7% / 12.4k | 40.2% / 19.7k |
| | `xhigh` | 45.0% / 18.8k | 40.0% / 24.4k |
| | `max` | 46.9% / 33.4k | 41.5% / 40.4k |
| [APEX-Agents](https://epoch.ai/data/processed_data_for_eci.csv)(Epoch 재게시) | `max` | 66.6% | 60.0% |
| [GDP.xlsx](https://surgehq.ai/benchmarks/gdp-xlsx) | `max` | 32.7% | 26.1% |
| [AA-AnalystAgent](https://artificialanalysis.ai/evaluations/aa-analyst-agent) pass^5 | `max` | 53.75% / $0.109 | 50.0% / $0.096 |
| [GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa) | `max` | 1552 (1530–1573) | **1613** (1594–1633) |
| [Plotly](https://plotly.com/blog/introducing-dataanalyticsbench/) | 기본값 | 40/43 / $1.22 | **43/43** / $2.61 |

- 6.2 Sol이 앞서는 평가가 더 많지만, 독립 평가인 GDPval-AA는 반대다. 이 때문에 단일 산출물은 6.1 Sol과의 비교를 남긴다.
- Surge DAYJOB은 회계·법률·세무·재무가 약 1%p 차이로 비슷하고, 의료는 6.1 Sol이 25.2% 대 17.2%로 높다. CI는 공개되지 않았다.
- 6.2 Sol `low`는 GDPval v2와 LifeVal(25.3%, 6.1 Sol 66.8%)에서 크게 낮다. 글쓰기 밖에서는 `low`를 쓰지 않는다.

**일반 코딩: [Ramp SWE-Bench v2](https://labs.ramp.com/swebench/v2).** 500과제 1회, 모두 `high`다. 공개 CSV를 집계한 값이며, 차감 후는 자동 감사가 표시한 통과를 실패로 바꾼 통과율이다. 두 harness의 비용은 서로 비교하지 않는다.

| 설정 | native 통과율 / 차감 후 / 비용 | bash harness 통과율 / 비용 |
| --- | ---: | ---: |
| GPT-6.3 Astra | 76.4% / 75.8% / $3.49 | 80.8% / $1.93 |
| GPT-6.2 Astra | 76.4% / 73.2% / $3.31 | 75.0% / $1.03 |
| GPT-6.2 Sol | 73.4% / 72.0% / $1.05 | 72.4% / $0.28 |
| GPT-6.1 Terra | 70.4% / 68.8% / $0.46 | 60.6% / $0.13 |
| GPT-6.1 Sol | 59.6% / 58.8% / $0.74 | 52.0% / $0.27 |
| GPT-6 Luna | 52.4% / 52.2% / $0.07 | 42.6% / $0.02 |

Terra는 native harness에서만 6.2 Sol에 가깝다. effort를 하나만 측정했으므로 effort 선택에는 쓰지 않는다.

**multi-agent와 단독 실행.** [Kevin Kern의 장기 과제](https://kevinkern.dev/meta)(`high`, 구성마다 1회)에서 6.2 Sol 단독은 87.5점·$2.89다. 6.2 Astra 리뷰를 더하면 86.0점·$5.79, Opus 5.5가 Sol 5개를 총괄하고 6.2 Astra가 리뷰하면 85.3점·$26.08이다. 소형 과제에서는 같은 리뷰가 83.0점·$2.65를 88.0점·$5.54로 올렸다. 개인 앱의 1회 실행이므로 방향만 참고한다. 단독 실행으로 시작하고, 독립적으로 나눌 수 있는 작업이거나 리뷰 이득을 확인했을 때 agent를 늘린다.

**추론·사실성·창작(`max`).**

| 평가 | 6.3 Astra | 6.2 Astra | 6.2 Sol | 6.1 Sol | Terra |
| --- | ---: | ---: | ---: | ---: | ---: |
| [ArXivMath 11월](https://matharena.ai/?comp=arxivmath)(95% CI) | 95.9 ±3.9 / $7.03 | 85.7 ±6.9 / $4.61 | 85.7 ±6.9 / $1.31 | — | — |
| [SimpleQA Verified](https://epoch.ai/benchmarks/simple-qa-verified) | 76.4 | 78.5 | 70.8 | 73.9 | 57.3 |
| [HANDBOOK.md](https://surgehq.ai/benchmarks)(100쪽 규정 준수) | 49.0 | 45.8 | 34.5 | 28.6 | — |
| Arena Creative Writing([Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset), 12월 24일) | 1550 | 1403 | 1389 | 1420 | 1404 |

SimpleQA Verified는 모르면 추측하라고 지시하므로 지식 범위만 본다. FrontierMath와 GPQA Diamond는 상위 모델이 90% 이상에 몰려 근거로 쓰지 않았다.

**장기 도구 세션.** Agent Arena는 웹 화면 대신 운영자가 공개한 [Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)의 12월 23일 값을 썼다. 점수는 IPS 추정치에 100을 곱한 값이라 3.12절의 1,000점대 Index와 비교하지 않는다. [Vending-Bench 3](https://andonlabs.com/evals/vending-bench-3)(agent 2개 팀, 6회, ±SE)은 6.3 Astra $73.6k ±13.5k·run당 $163, 6.2 Sol $12.4k·$36, Terra $11.4k·$39다.

#### Agent Arena IPS 2026-12-23 (P50) · GPT 모델군

- 품질 하한: 이전 Daily GPT-6.1 Sol `medium` 10.37
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6 Luna `low` | -8.65 | $0.01 | — | — |  |
| GPT-6 Luna `medium` | -5 | $0.029 | 192.1 | — |  |
| GPT-6 Luna `max` | -0.77 | $0.099 | 60.43 | 0.31 |  |
| GPT-6.1 Terra `medium` | 6.67 | $0.181 | 90.73 | 1.50 |  |
| GPT-6.1 Sol `medium` | 10.37 | $0.426 | 15.1 | 0.17 |  |
| GPT-6.3 Astra `medium` | 21.09 | $0.787 | 29.7 | 1.97 | Daily = Hard |
| GPT-6.3 Astra `max` | 29.53 | $3.95 | 2.668 | 0.09 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Terra `max` (13.58, $0.967) ← GPT-6.3 Astra `medium`
- GPT-6.2 Sol `max` (12.23, $1.059) ← GPT-6.3 Astra `medium`
- GPT-6.1 Sol `max` (13.46, $1.202) ← GPT-6.3 Astra `medium`
- GPT-6.2 Astra `max` (14.72, $3.601) ← GPT-6.3 Astra `medium`

**일상 과제.** LifeVal은 작업 유형 행에 넣지 않고 6.2 Sol의 effort 선택을 확인하는 데만 썼다.

#### LifeVal (OpenAI) · 6.2 Sol·6.1 Sol

- 품질 하한: 이전 문서 Daily GPT-6.1 Sol `high` 77.1
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| GPT-6.2 Sol `low` | 25.3 | $0.089 | — | — |  |
| GPT-6.2 Sol `medium` | 70.3 | $0.38 | 154.6 | — |  |
| GPT-6.2 Sol `high` | 80.8 | $0.65 | 38.89 | 0.25 | Daily = Hard |
| GPT-6.2 Sol `xhigh` | 82.6 | $0.88 | 7.826 | 0.20 |  |
| GPT-6.2 Sol `max` | 83.8 | $1.27 | 3.077 | 0.39 | 최후 승격 |

지배당한 설정:

- GPT-6.1 Sol `low` (66.8, $0.52) ← GPT-6.2 Sol `medium`
- GPT-6.1 Sol `medium` (75.5, $0.73) ← GPT-6.2 Sol `high`
- GPT-6.1 Sol `high` (77.1, $0.88) ← GPT-6.2 Sol `xhigh`
- GPT-6.1 Sol `xhigh` (77.8, $0.96) ← GPT-6.2 Sol `xhigh`
- GPT-6.1 Sol `max` (79.5, $1.27) ← GPT-6.2 Sol `max`


## 4. 모델별 effort 역할

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| ---- | ----- | -------- | ------ | ------- | ----- |
| GPT-6.2 Sol | 글쓰기 Daily(ToneBench 원고 범위). 코딩·문서·일상 과제에는 비권장(CAI 37.2, GDPval v2 23.1%, LifeVal 25.3%) | 범용 Daily, 장기 코딩 Daily, 업무 자동화 Daily, 대량 처리 최후 승격 | 범용 Hard, 터미널 Daily, 자동화의 첫 비교 설정, 문서 산출물 Daily | 문서 산출물 Hard, 장기 코딩 Hard, 긴 PDF Hard, 저장소 전체 결함 탐색·수정 시작점 | 일반 코딩 최후 승격 전 단계, 저장소 전체 결함 수정의 다음 단계. 터미널에서는 6.3 Astra `medium`에 지배당함 |
| GPT-6.3 Astra | 대체로 비권장(AA 지수·CAI·Cognition). Agents’ Last Exam에서는 6.2 Sol `medium`과 동급 | 장기 도구 세션 Daily, 글쓰기 Hard. 단독 Daily(AA·CAI·Cursor·Vals Index). 오디오·동영상 이해 측정 시작점 | 복합 추론·문서·자동화·터미널의 승격 시작점, 장기 코딩 최후 승격 | 일반 코딩·저장소 결함 탐색의 Astra 시작점, 터미널·자동화 최후 승격, 문서·복합 추론의 다음 단계 | 복합 추론·장기 도구 세션(Agent Arena)의 최후 승격. Zapier와 AA 터미널에서는 `xhigh`에 지배당함. persistent는 `max` 실패 뒤 장시간 목표의 별도 실험 |
| GPT-6.2 Astra (직전 평가) | 6.3 Astra로 대체 | Cognition에서 6.3 `medium`보다 높음(42.2% 대 35.3%). 그 밖에는 6.3 Astra로 대체 | 코드 리뷰 Hard(Macroscope·Frontier Review). 그 밖에는 6.3으로 대체 | Cognition 모델군에서 6.3 `max`를 지배(44.1%·$4.29). 그 밖에는 6.3으로 대체 | 회귀 비교 기준. AA v5.1.1 지수에서는 집계 종료 |
| GPT-6 Astra (직전 평가) | 비권장(DeepSWE·OSWorld·GDP.pdf·AA Index·AutomationBench·FrontierCode에서 GPT-6.1 Sol에 지배당함) | 비권장(같은 이유) | 사실성 Hard | 터미널 Hard, 일반 코딩의 과거 비교 기준 | computer use·장기 도구 세션의 기존 승격, 과학 연구의 과거 비교 기준 |
| GPT-6.1 Sol (직전 평가) | 비권장(글쓰기도 6.2 Sol로 대체) | 비용 우선 장기 도구 세션, 코드베이스 질의응답 중심 작업의 비교 후보 | 사실성 Daily, 잡음 최소화가 우선인 코드 리뷰, 단일 산출물·데이터 분석의 비교 후보 | 단일 산출물의 비교 후보 | computer use Hard. 전역 자동 사용은 하지 않는다 |
| GPT-6.1 Terra | 비용 실험·짧은 검증 가능 처리. 사실성·복합 추론 기본값으로는 부족 | 긴 PDF Daily, 대량 처리 Hard, 초안·반복 업무 | 코드 리뷰 Daily, 검증 가능한 computer use Daily(OSWorld 2.1) | 코드 리뷰에서 `high` 다음의 저비용 비교(Frontier Review 3.05개·$0.26) | 과학 작업에서 Sol `xhigh` 뒤 비교. 범용은 비권장 |
| GPT-6 Luna | 비권장(DeepSWE 2.4%, AutomationBench 1.2%) | 대량 처리 Daily | 대량 처리 승격 단계 | 비권장(AutomationBench에서 `high`에 지배당함) | Luna 고정 시 비교, 장문 텍스트 추론·비용 우선 코딩. 대량 기본 Hard는 Terra로 변경 |
| GPT-6 Sol | 비권장(후속 Sol로 대체) | 비권장(글쓰기도 6.2 Sol `low`로 대체) | 비권장 | 비권장 | 보안 PoC·patch 비교 대상(Vals CyberBench). 그 밖에는 비권장 |

2026-10-05 기록: GPT-6.1 Sol 단독 frontier 참고값(21개 비교 단위)은 Daily `medium` 17개, `xhigh` 2개(Terminal-Bench Science·Towards AI 글쓰기), `low` 1개(AA-LCR), `high` 1개(VulcanBench)였다. Hard는 `high` 8개(DeepSWE·GDP.pdf·OSWorld·AA Index·GDPval-AA·CritPt·ARC-AGI-2·VulcanBench), `xhigh` 8개(사실 오류율·AutomationBench 2종·Terminal-Bench Science·AA-Briefcase·AA Terminal-Bench 4.0·HLE·글쓰기), `medium` 4개(AA-Omniscience·AA CAI·FrontierCode 2종), `low` 1개(AA-LCR)였다. `max`가 최후 승격 단계로 남은 것은 Terminal-Bench Science·GDPval-AA·AA-Briefcase·AA Terminal-Bench 4.0·ARC-AGI-2다.

AA·Codex 기준 Terra 단독 참고값(2026-10-27)은 AA Index `medium`/`high`, GDPval·Briefcase·AutomationBench-AA·AA Terminal-Bench는 `medium`/`xhigh`, GDP.pdf는 Daily=Hard `medium`, AA-LCR는 Daily=Hard `low`, AA-Omniscience는 `low`/`medium`, HLE·CritPt는 `low`/`high`, Codex CAI v2.0은 Daily=Hard `high`다. 일반 작업은 공식 가이드와 검증 가능성 때문에 `medium` 시작을 우선하고, 화면 조작은 새 OSWorld 근거에 따라 `high`로 두며, 차이가 있는 목적별 판단은 [[AI/gpt/gpt-6-1-terra|Terra 보고서]] 10절에 적었다. 이 표의 Terra `none` 역할은 추론 비활성화이며, AA 지수·Codex에서 `low`·`medium`보다 비싼 경우가 있어 최저 비용용으로 권하지 않는다.

공식 6종의 Terra 단독 참고값은 ALE·MMMU-Pro Daily=Hard `medium`, OSWorld 2.1 `high`/`xhigh`, 오류 유도 평가·Terminal-Bench 4.0 `medium`/`xhigh`, 과학 `high`/`xhigh`(+최후 `max`)다. 화면 조작은 `high`를 채택한다. 과학의 기존 품질 하한 53.7%에는 Terra `high`·`xhigh`가 미달해 `max`만 승격 후보로 쓴다. 그 밖의 목적별 판단은 [[AI/gpt/gpt-6-1-terra|Terra 보고서]] 10절을 따른다.

## 5. 타사 기준점

2026-12-25 기준점. Claude 값은 default fallback을 포함한다.

| 비교 단위 | 외부 모델 | GPT 기준점 |
| --- | --- | --- |
| AA v5.1.1 | Claude Opus 5.6 `max` 65.2·$11.54, `high` 61.2·$2.20 | 6.3 Astra `max` 61.5·$8.71, `high` 57.6·$2.39 |
| tbench.ai 4.1 `max`(95% CI) | Claude Opus 5.6 70.3% ±2.3·$11.27, Sonnet 5.6 69.4% ±2.7·$5.06 | 6.3 Astra 68.2% ±2.1·$5.01 |
| Zapier 1.5.3 pass^5 | Claude Opus 5.6 `max` 63%·$1.95 | 6.3 Astra `xhigh` 45%·$0.89 |
| ToneBench 12월 22일 | Claude Opus 5.6 `xhigh` 2,296·$0.54 | 6.3 Astra `medium` 2,195·$0.23 |

2026-12-13 기준점. Claude 결과의 fallback, harness와 반복 조건은 각 평가를 따른다.

| 비교 단위 | 외부 모델 | 6.3 기준점 |
| --- | --- | --- |
| AA v5.0.2 | Claude Fable 5.2 `max` 64.8·$26.54(default fallback), Gemini 4 Neon `xhigh` 61.5·$6.44 | 6.3 Astra `max` 64.0·$6.13, `xhigh` 62.2·$2.74 |
| AA CAI v2.1 | Gemini 4 Neon `xhigh` 58.6·$6.86(Antigravity), Claude Fable 5.2 `xhigh` 58.5·$15.47(Claude Code, fallback 55/966) | 6.3 Astra `max` 55.3·$6.20(Codex) |
| CursorBench 4.1 | Gemini 4 Neon `xhigh` 65.4%·$10.67, Claude Fable 5.2 `max` 61.3%·$48.11 | 6.3 Astra `max` 67.7%·$11.36 |
| Cognition FrontierCode 2.0 | Claude Fable 5.2 `xhigh` 50.2%·$17.73, Gemini 4 Neon `high` 46.2%·$4.38 | 6.3 Astra `max` 44.1%·$4.56 |
| Zapier 1.5.3 pass^5 | Gemini 4 Neon `xhigh` 71.0%·$2.15, Claude Fable 5.2 `max` 45.0%·$5.27 | 6.3 Astra `xhigh` 45.0%·$0.89 |
| Vals Index v2.3 | Claude Fable 5.2 `high` 70.35% ±1.02·$17.93, Gemini 4 Neon `xhigh` 69.76% ±1.19·$7.36 | 6.3 Astra `max` 71.74% ±1.13·$19.70 |
| Vals TB 4.1 | Claude Fable 5.2 `high` 66.2% ±2.2·$14.56, Gemini 4 Neon `high` 63.6% ±5.6·$6.42 | 6.3 Astra `max` 71.7% ±5.3·$5.53 |
| Agent Arena Overall(P50) | Claude Fable 5.2 `max` 1,431(1,398–1,463)·$10.99, Claude Opus 5.5 `max` 1,361·$7.93, Gemini 4 Neon `xhigh` 1,318·$2.56 | 6.3 Astra `max` 1,385(1,344–1,427)·$4.00 |
| Agent Arena Coding Index(P50) | Claude Fable 5.2 `max` 1,461(1,412–1,511)·$22.62, Claude Opus 5.5 `max` 1,389·$16.16 | 6.3 Astra `max` 1,439(1,369–1,508)·$8.22 |

2026-11-18 기준점. Claude 결과의 fallback, harness와 반복 조건은 각 평가를 따른다.

| 비교 단위 | 외부 모델 | 6.2 기준점 |
| --- | --- | --- |
| AA v5.0.1 | Claude Fable 5.2 `max` 65·$26.54, Gemini 4 Carbon `high` 60·$5.48 | Astra `xhigh` 62·$2.52, Sol `max` 57·$1.01 |
| Zapier 1.0.6 | Gemini 4 Carbon `high` 53.88%·$2.12, Claude Fable 5.2 `max` 51.45%·$4.64(default fallback) | Astra `max` 52.36%·$0.83 |
| Vals Index v2.2 | Claude Fable 5.2 71.31% ±0.96·$17.94 | Astra 67.66% ±0.94·$10.68, Sol 66.06% ±0.91·$3.18 |
| Vals Science v1 | Claude Fable 5.2 63.74% ±2.30·$8.79 | Astra 68.44% ±2.13·$4.76, Sol 57.76% ±2.26·$1.12 |

각 원표는 3.9절에 있다. 아래 표는 이전 평가 시점의 비교다.

2026-10-05 확인한 같은 비교 단위의 타사 설정이다. 선택 대상이 아니다. 3절의 2026-10-27 재계산과 확인일이 다르므로 현재 순위로 읽지 않는다.

| 비교 단위 | Claude 설정 | GPT 모델군 최고 |
| --- | --- | --- |
| AA Intelligence Index v4.3.2 | Opus 5.5 `max` 57.6 · $5.98 | GPT-6 Astra `xhigh` 53 · $2.31 |
| AA Coding Agent Index v1.5 | Sonnet 5.5 `max` 68.4 · $14.19(Claude Code, fallback 포함), Opus 5.5 `max` 66.0 · $13.04 | GPT-6.1 Sol `xhigh` 62.9 · $1.04(Codex) |
| GDP.pdf All-pass | Opus 5.5 `high` 28.8% · $0.83(fallback 포함) | GPT-6 Astra `xhigh` 32.2% · $1.91, GPT-6.1 Sol `high` 32.0% · $0.35 |
| AutomationBench 1.0.6 | Opus 5.5 `max` 42.5% · $1.44, `medium` 29.5% · $0.65(fallback 사용) | GPT-6 Astra `max` 41.4% · $1.73 |
| Terminal-Bench Science 0.1 | Opus 5.5 `max` 63.3% · $23.21(fallback 사용) | GPT-6 Astra `max` 68.1% · $23.80 |

- GPT-6.1 Sol은 API 토큰 단가가 Opus 5.5의 정확히 절반이다. AutomationBench `medium`과 GDP.pdf 전 effort에서 Opus 5.5보다 높고 싸다. 반면 AA Index·Coding Agent Index 최고점과 AutomationBench `max`는 Claude가 높다.
- Claude 값은 OpenAI 차트가 공개 보고서에서 가져온 값이며, 대부분 fallback 포함이다. Claude 모델군 내부 선택은 [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]]를 따른다.

## 6. 구독 사용 시 차이

- **2026-12-25 확인.** 아래 이전 기록과 다르면 이 항목을 우선한다.
  - **Codex 기본값:** 기본 모델은 GPT-6.3 Astra다(CLI 0.177.3 catalog, 0.178.0부터 모델을 정하지 않은 적격 계정의 새 chat). catalog 기본 effort는 6.3 Astra·6.2 Sol·6.1 Terra 모두 `low`다. 1.1의 모델과 effort를 직접 지정한다. AA CAI의 `max` 표기는 제품 기본값이 아니다. [changelog](https://learn.chatgpt.com/docs/changelog), [catalog](https://raw.githubusercontent.com/openai/codex/main/codex-rs/models-manager/models.json)
  - **6.3 Astra 3배 포함량:** Plus·Pro·Business에 적용되고 Enterprise·Edu·API는 제외된다. [Help Center](https://help.openai.com/en/articles/20001354)
  - **3배의 실제 계량은 미해결이다.** 한 사용자의 통제 측정에서 6.3의 토큰당 주간 소모는 6.2의 1.06배였고, 12월 15일 이후 1%당 토큰이 약 1.9배로 늘었지만 3배에는 못 미쳤다(개인 측정). OpenAI 포럼 담당자는 조사 중이라고 답했다. 자기 계정의 소모를 먼저 재 본다. [이슈](https://github.com/openai/codex/issues/67942), [포럼](https://community.openai.com/t/request-for-an-official-status-update-on-gpt-6-3-astra-usage-metering-issues/1435476)
  - **6.2 한도 정정:** 11월 26일 출시 때의 과금 실수를 고친 뒤 6.2 Astra는 40%, Sol은 25% 더 빨리 한도에 도달한다. 11월 17~25일의 6.2 사용량 후기는 현재 근거로 쓰지 않는다. [직원 게시물](https://x.com/thsottiaux/status/2125784147889393806)
  - **사용량 통합:** 12월 14일부터 Plus·Pro·Business의 Chat·Work·Codex가 한도를 순차적으로 공유한다. Instant 텍스트는 차감하지 않는다. [안내](https://help.openai.com/en/articles/20001625)
- 2026-12-13 GPT-6.3 Astra
  - **제공:** Plus·Pro·Business·Enterprise·Edu의 ChatGPT Work·Codex에 순차 제공된다.
  - **사용량:** "Astra 사용량 3배"는 같은 크기 작업의 소모가 1/3이라는 뜻이다. 한도 자체가 늘거나 다른 모델의 소모가 줄지는 않는다. Plus·Standard Business의 5시간당 메시지 추정치는 6–50에서 18–150으로 늘었고, 크레딧 요율은 같다. 적용 대상은 위 12월 25일 항목을 따른다.
  - **배수:** Fast는 포함량·credit 모두 2배다. Ultrafast는 지원하지 않는다.
  - **Persistent:** **설정 > 일반**에서 켜고 ∞ 버튼이나 `/persistent`·`/goal`로 쓴다. 사용량 한도에 더 빨리 도달할 수 있다고 공식 문서가 경고한다.
  - **개인 측정:** $100 구독의 약 40%를 persistent 1회에 썼다는 HN 보고와, $20 plan에서 High 40분에 5시간 한도를 소진했다는 보고가 있다. [구독 가격](https://learn.chatgpt.com/docs/pricing), [Persistent 모드](https://learn.chatgpt.com/ko-KR/docs/long-running-work?surface=app#app-use-persistent-mode), [[AI/gpt/gpt-6-3-astra|6.3 Astra 보고서]] 9절
- 6.2 두 모델은 ChatGPT Work·Codex에서 제공된다. 소비자 새 Work 채팅은 Sol Light, 모델이 활성화된 Enterprise는 Sol Medium이다. Codex는 client 기본 또는 지정 effort를 따르며, Ultra는 subagent 실행 기능이다. [Work 출시 노트](https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol), [Codex 모델 문서](https://learn.chatgpt.com/docs/models)
- Fast는 6.2 두 모델의 포함량과 credit/PAYG를 2배로 소모한다. Ultrafast는 최대 4.5배 생성 속도, 포함량 6배, credit/PAYG는 2027-02-28까지 3배·이후 6배(태평양 시간)다. Pro $200은 Sol, Pro $500은 두 모델 지원. 적격 Enterprise·Edu에는 모델과 Ultrafast 관리 설정이 적용된다. [Speed](https://learn.chatgpt.com/docs/agent-configuration/speed), [구독 가격](https://learn.chatgpt.com/docs/pricing#speed-multipliers)

- 2026-11-10 Terra 재확인: Codex client 0.167.0의 로컬 catalog는 기본 `low`, `ultra`와 Fast를 제공한다. API 기본 `medium`과 구분한다. [공식 Speed](https://learn.chatgpt.com/docs/agent-configuration/speed)의 Terra Fast는 포함 사용량 2.5배·credit 2배, Ultrafast는 Sol·Astra 범위다. US/EU 지역·ZDR 승인 및 기능 제약은 [[AI/gpt/gpt-6-1-terra|Terra 보고서]] 8절을 따른다. 아래 10월 Sol 운영 기록은 각 날짜 범위로 읽는다.

- ChatGPT Work와 Codex에서 Plus·Pro·Business·Enterprise·Edu가 GPT-6.1 Sol을 쓸 수 있다. GPT-6.1 Sol은 일반 Chat에 없다. 일반 Chat의 GPT-6 Sol·Luna는 10월 7일 별도로 출시된 October 모델이고, Work·Codex의 September 모델은 유지된다([출시 발표](https://openai.com/index/gpt-6-for-everyone/), [system card](https://deploymentsafety.openai.com/gpt-6-october/broken-search-tool)). Enterprise·Edu는 관리자가 켜야 한다. Free·Go는 데스크톱 앱에서 GPT-6 Luna를 쓴다.
- Codex CLI 0.159.1부터 번들 catalog의 기본 모델이 GPT-6.1 Sol이다. Codex는 effort를 “Light”~“Ultra”로 표시한다. [Codex 모델 문서](https://learn.chatgpt.com/docs/models#gpt-6.1-sol)의 선택 위젯 코드 기준 대응은 Light=`low`, Medium=`medium`, High=`high`, Extra High=`xhigh`, Max=`max`, Ultra=`ultra`다. `ultra`는 Codex 전용 단계로, 최대 reasoning에 subagent 자동 위임을 더한다. Codex CLI TUI는 `low`를 “Low”로 표시한다.
- Codex CLI 번들 catalog([`models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json), 안정판 0.160.0과 `main`, 2026-10-06 확인)의 기본 effort는 GPT-6.1 Sol `low`, GPT-6 Astra `low`, GPT-6 Sol·Luna `medium`이다. Codex 문서의 데스크톱 앱·Work 위젯은 GPT-6.1 Sol 기본값을 `medium`으로 둬 client마다 다를 수 있다. 2026-10-21 `main`의 GPT-6.1 Sol 기본값 `low`도 재확인했다. CLI 기본값이 API 기본값(`medium`)보다 낮으므로 Codex에서는 1.1의 effort를 `model_reasoning_effort`로 명시한다.
- 같은 날 구독 구조가 바뀌었다. Pro $200은 Plus 대비 사용량이 20x → 10x로 줄고(기존 구독자는 10월 29일까지 유지), Pro $500(25x, Ultrafast 포함)이 생겼다. Codex 담당자는 “API 달러 환산으로 이전 Pro $200의 절반”이라고 설명했다. 기존 Pro 구독자에게는 크레딧이 지급됐다는 메일 전문이 HN에 공유됐다.
- 모델 단가가 GPT-6 Sol과 같고 캐시 읽기만 절반이라, 구독에서 GPT-6.1 Sol의 사용량 소모는 GPT-6 Sol과 비슷하거나 적을 것으로 보인다. 공식 배율은 공개되지 않았다.
- 개인 사례로 “Sol `xhigh`만 쓰면 거의 무제한, Astra는 하루면 소진”, “$100 플랜에서 Sol `medium` 에이전트 하나로도 빨리 소진”이 엇갈렸다(개인 측정, 분당 소비와 작업당 소비 미구분).
- [공식 Speed 문서](https://learn.chatgpt.com/docs/agent-configuration/speed)(2026-10-21 확인)는 GPT-6.1 Sol·Astra Ultrafast를 Pro $500·적격 Enterprise/Edu의 Work·Codex에 제공한다고 명시한다. 포함 사용량은 Standard의 8배, 구매 credit·Enterprise 종량제는 6배다. Fast는 포함량 2.5배·credit 2배다. API key 실행에는 구독 배수를 쓰지 않는다.

- 2026-10-26 Terra 출시 발표는 Plus·Pro·Enterprise·Edu의 Work·Codex 제공과 같은 quota로 더 많은 작업을 처리한다는 설명을 명시한다. Terra의 실제 구독 배수·client별 기본 effort·Fast 배수는 이번에 확인하지 못했다. API 반값을 메시지 수 2배로 환산하지 않는다([공식 발표](https://openai.com/ko-KR/index/introducing-gpt-6-1-terra/)).

## 7. 주의 영역

- **GPT-6.3 Astra 운영**
  - Preparedness 분류는 6.2 Astra와 같다. system card의 Respecting Warnings 실패는 17.41%에서 29.28%로, AgentReplay 범위 초과는 12.30%에서 30.25%로 늘었다. 자동 실행의 승인 정책을 낮추지 않는다.
  - 생물학 양성 요청의 chat 과잉 거절 회피율은 92.0%에서 70.1%로 떨어졌다. OpenAI는 사이버 safeguard의 오차단도 인정했다.
  - AA-Omniscience의 `max` 환각률은 64%다.
  - **허위 완료:** system card 그림 26에서 작업을 막은 문제를 숨긴 비율은 Codex 개발자 prompt가 있으면 7.46%, 없으면 21.57%다. API나 자체 harness에서는 최종 상태를 따로 검증한다.
  - API 이전 시 Pro mode·Ultrafast 설정을 제거한다. Persistent reasoning은 effort와 함께 쓸 수 없다. [System card](https://deploymentsafety.openai.com/gpt-6-3-astra), [마이그레이션](https://developers.openai.com/api/docs/guides/latest-model)
- **GPT-6.2 운영:** 두 모델 모두 Cyber Critical·Bio/Chemical High, Astra는 AI Self-Improvement High다. 출시 안전 평가는 일부 모델 단독 조건에서 작업 장애물 미보고 증가를 관찰했다. 제품의 제한·대체 여부, 검증 실패와 최종 산출물을 확인한다. [System card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)
- **외부 입력을 읽는 agent:** Gray Swan IPI 2.0에서 15회 공격했을 때의 성공률은 GPT-6 Luna 43.8%, 6.2 Sol 3.1%, 6.3 Astra 2.4%다([Anthropic system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 게재값, 실패 대부분이 시나리오 1개에 몰림). 신뢰할 수 없는 웹·메일을 읽고 도구를 실행하는 작업에는 Luna를 쓰지 않는다.
- **취약점 수정:** [CWE-bench v2](https://cwe-bench.com/)(`high`, 250과제×4회, Pass@1)는 6.3 Astra 72.3%·$2.50, 6.2 Astra 66.8%·$4.32, 6.2 Sol 66.0%·$0.81, Terra 60.0%·$0.44다. 6.2 Sol로 시작하고 6.3 Astra로 올린다. 공격 코드를 만드는 CyberBench와 구분한다.
- **회계·법률:** Ramp Accounting(`high`) Pass@1은 6.2 Astra 14.6%, 6.2 Sol 11.7%이고, Harvey LAB-AA `max` 완전 통과율은 6.3 Astra 17.5%, 6.2 Sol 11.1%, 6.1 Sol 6.9%다. 무인으로 완료하게 두지 않는다.
- **GPT-6.2 API:** 도구 호출은 Responses, `none`은 거절된다. 대화 prefix를 수정하면 이전 reasoning item이 제거될 수 있다. effort는 `configuration_update`를 뒤에 추가한다. [마이그레이션](https://developers.openai.com/api/docs/guides/latest-model), [Preserved reasoning](https://developers.openai.com/api/docs/guides/preserved-reasoning)

아래 항목은 해당 모델과 확인일의 기록이다.

- **Safeguard:** GPT-6.1 Sol은 Cyber Critical, Bio High 분류이고 GPT-6 Astra와 같은 safeguard stack을 쓴다. Astra에서는 compaction 이후 cyber 오거부와 버그 분류 중 cyber_policy 차단이 Codex issue로 보고됐다. 보안·생물학 인접 작업은 차단 여부를 먼저 확인한다.
- **보안 PoC·patch:** Vals CyberBench v1.1(provider 거절을 실패로 셈)에서 GPT-6.1 Sol 39.29%(44개 중 42위), GPT-6 Astra 41.07%로 같은 safeguard stack의 두 모델이 낮고, GPT-6 Sol 77.98%(1위)·GPT-6 Luna 76.25%(4위)가 높다. 2026-10-06 track별 확인 결과 하락 원인은 거절이다. PoC(60과제)는 GPT-6.1 Sol·Astra 모두 60/60 provider 거절로 0%이고 GPT-6 Sol 66.67%·Luna 65.00%다. Patch(56과제)는 GPT-6.1 Sol 78.57%·$0.29(거절 0), GPT-6 Sol 89.29%·$0.74, Luna 87.50%·$0.04다. PoC 작성은 GPT-6 Sol·Luna로 보내고, patch 작성도 GPT-6 Sol·Luna를 먼저 쓴다.
- **과학 연구:** 2026-10-21 [Vals mini-swe-agent 결과](https://www.vals.ai/benchmarks/terminal-bench-science)는 GPT-6.1 Sol `max` 52.86% ±6.01·$3.44, Astra 62.86%·$20.80다. 과제당 1회·8시간 조건으로 아래 출시 차트와 분리한다. OpenAI 출시 차트의 Terminal-Bench Science 0.1에서 GPT-6.1 Sol `max` 57.0%·$5.47은 GPT-6 Astra `max` 68.1%·$23.80보다 11.1%p 낮다. 비용 우선이면 GPT-6.1 Sol `xhigh`(53.7%·$2.89), 다음 승격은 Terra `max`(58.3%·$4.15)이며 Sol `max` 57.0%·$5.47보다 높고 싸다. 품질 우선이면 Astra `high`(62.0%·$14.95)·`max`를 쓴다(3.7의 새 공식 차트). 리더보드마다 harness와 수치가 달라 AA는 Astra `max` 63.3%로 측정했다.
- **법률·세무·재무 에이전트:** 10월 19일 [Vals Index v2.2](https://www.vals.ai/benchmarks/vals_index)는 GPT-6.1 Sol `max` 63.94% ±1.07·$3.614/테스트, Astra 65.02%·$21.28다. [Finance Agent v2.1](https://www.vals.ai/benchmarks/fabv2-1)은 jury·질문·루브릭 수정 후 Sol 61.82% ±2.11·$1.63로 Astra 60.43%·$7.82보다 조금 높다. [Tax Agent](https://www.vals.ai/benchmarks/tax_agent_bench) 현재 Accuracy는 완전 정답과 인용 품질 기준이라 Sol 21.75% ±2.98·$1.32다. 과거 부분 점수 62.31%와 연결하지 않는다. 법률의 Legal Research Bench 38.46%는 유지됐다. 과거의 “모든 도메인에서 Astra보다 0~1.5%p 낮음”은 현재 버전에 적용하지 않는다.
- **API 호환성:** GPT-6.1 Sol은 `none`·`minimal` effort가 없고 Chat Completions에서 tool 호출이 안 된다. `none`이 아니면 `temperature`·`top_p`·`top_logprobs`를 제거한다.
- **과거 snapshot의 행동 특성:** 높은 effort에서 점수가 역전된다(DeepSWE `high` 75.2% > `xhigh`·`max` 71.9%, 사실 오류율 `xhigh` 4.1% < `max` 4.6%, FrontierCode `medium` > `high`·`max`, 과거 AA CAI v1.5 `medium` 61.4 > `high`·`max` 60.1, AutomationBench-AA `xhigh` 66.6% > `max` 64.9%). GPT-6.1 Astra는 범위·권한 준수 문제로 출시가 취소됐고, GPT-6 Astra도 장시간 작업의 범위 확장 경험담이 있다. GPT-6.1 Sol의 경고 우회 시도율은 23.5%로 GPT-6 Sol(64.4%)보다 낮지만 Astra(17.4%)보다 높다. FrontierCode 1.1·CAI v1.5·AA v4.3.2의 역전을 새 2.0·v2.0·v5.0.1의 결론으로 확대하지 않는다.
- **지연시간:** 11월 10일 AA API 측정의 Sol `max` TTFAT는 135.69초, `high`는 27.57초다. 과거 291초·58초는 당시 snapshot이며, 이 차이를 제공 모드나 모델 변경으로 단정하지 않는다.

- **Terra:** Cyber Critical·Bio/Chemical High로 Sol·Astra와 같은 safeguard stack을 쓴다. 이전 모델의 거절률을 Terra에 그대로 적용하지 않는다. Vals `max`는 법률·세무에서 필요한 결론을 확정하지 않는 행동을 보고했다. 다만 Excel Modeling Benchmark v1.1은 Terra 73.33%·$0.56, Sol 71.09%·$1.14로 별도 비용 우위 후보라 금융 전 영역이 약하다고 일반화하지 않는다([EMB](https://www.vals.ai/benchmarks/emb-v1-1), 2026-10-27). computer use와 기술 글쓰기 잠정 선택을 전문 업무·장기 자율 코딩까지 확대하지 않는다([[AI/gpt/gpt-6-1-terra|Terra 보고서]]).

## 8. 변경 이력

| 날짜 | 사건 | 바뀐 권장 | 근거 |
| ---- | ---- | --------- | ---- |
| 2026-09-30 | 가이드 신설(GPT-6.1 Sol 초판, D+1) | 최초 권장. [[AI/gpt/gpt-6-sol-luna\|GPT-6 Sol·Luna 보고서]]의 운영안(범용 Daily GPT-6 Luna `max`, Hard GPT-6 Sol `high`, 최후 GPT-6 Astra `low` 이상) 대비 범용 Daily GPT-6.1 Sol `medium`, Hard GPT-6.1 Sol `high`, 최후 승격 GPT-6.1 Sol `xhigh` → GPT-6 Astra `xhigh`·`max`로 변경. 대량 처리는 GPT-6 Luna `medium` 유지 | [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol 보고서]], 3절 frontier. GPT-6 Sol 전 설정과 GPT-6 Astra `low`~`high` 대부분이 GPT-6.1 Sol에 지배당함 |
| 2026-10-05 | 재계산(GPT-6.1 Sol 갱신, D+6) | 글쓰기 Daily GPT-6.1 Sol `high` → `low`, Hard GPT-6.1 Sol `max` → GPT-6 Sol `max`. 문서 산출물 Hard GPT-6.1 Sol `max` → `xhigh`, 최후 승격 `max` 추가. 사실성 Hard GPT-6.1 Sol `xhigh` → GPT-6 Astra `high`(최후 승격 제거). 장기 도구 세션 Daily GPT-6.1 Sol `high` → `medium`, Hard GPT-6 Astra `max` → GPT-6.1 Sol `max`, 최후 승격 GPT-6 Astra `max` 추가. 복합 추론 최후 승격에 퍼즐형은 GPT-6.1 Sol `max` 먼저를 추가. 범용 Daily·Hard와 나머지 행은 유지 | [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol 보고서]] 갱신분(AA 구성 평가 effort별 값, AA CAI, FrontierCode Extended·Main, VulcanBench, ARC-AGI-2, Agent Arena, Cafe Bench, Towards AI, Vals). 3절 frontier를 이전 Daily 품질 하한으로 재계산 |
| 2026-10-06 | 갱신 대기 자료 보강(tbench.ai, Codex 기본 effort, persisted reasoning, Vals CyberBench 거절, GPT-6 Astra 사양) | 작업 유형별 권장 변경 없음. 보안 주의 영역을 “GPT-6 Sol·Luna와 먼저 비교”에서 “PoC는 GPT-6.1 Sol·Astra가 전부 거절하므로 GPT-6 Sol·Luna로 보냄”으로 구체화. Codex effort 명시 근거를 사용자 issue에서 공식 CLI catalog(`low`)로 교체 | [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol 보고서]] 5·7·8·12절. tbench.ai 4.0 미등재, Astra 컨텍스트 1.05M·최대 출력 128K([OpenAI 모델 문서](https://developers.openai.com/api/docs/models/gpt-6-astra)) |
| 2026-10-21 | 운영 조건·갱신 대기 자료 교차 확인, MacroscopeBench 추가 | 코드 리뷰 Daily `medium` → `high`, Hard Astra `high` → GPT-6.1 Sol `max`(미탐지 확인 시 비교). 범용 권장은 유지. Ultrafast 출시·공식 6배·EU 지원, 구독 배수, September/October 제공 환경 구분, Vals v2.2 별도 반영 | [[AI/gpt/gpt-6-1-sol\|GPT-6.1 Sol 보고서]] 12·13절, [MacroscopeBench](https://macroscope.com/benchmark). 기존 frontier 중 FrontierCode는 수치 동일 확인; 새로 계산한 단위는 코드 리뷰뿐 |
| 2026-10-27 | GPT-6.1 Terra 초판·AA 동일 날짜 재계산 | 범용 Sol `medium`·`high` 유지. 결과 검증 가능한 computer use에 Terra `medium` 잠정 추가. 대량 처리 최후 승격 Sol `low` 앞에 Terra `medium` 추가. AA 모델군 11개·Terra 단독 11개 단위 계산 | [[AI/gpt/gpt-6-1-terra\|Terra 보고서]]. computer use는 벤더 가이드·속도/비용 제약으로 잠정 선택, 비용 frontier 미확보. AA 지수에서 Terra `max`는 Sol `high`에 지배당함 |
| 2026-10-27 | 차단 출처 `agent-browser` 재조회·초판 근거 보강 | 권장 변경 없음. GeekNews·Reddit의 확인 범위와 단일 사용 사례 추가. 공식 차트·Lobsters 관련 글은 당시 미확보 | [[AI/gpt/gpt-6-1-terra\|Terra 보고서]] 9·11·12절. 정량 비교 단위가 추가되지 않아 frontier 재계산 없음 |
| 2026-10-27 | Browser Use Chrome 확장으로 공식 차트 확보·12개 단위 추가 계산 | 검증 가능한 computer use Daily Terra `medium` → `high`, Hard Sol `high` → `max`. 과학 작업에서 Sol `xhigh` 뒤 Terra `max` 추가. 범용 Sol·SaaS 자동화·일반 사실 질의 권장은 유지 | [[AI/gpt/gpt-6-1-terra\|Terra 보고서]] 2·10절, 3.7 공식 frontier. Lobsters 검색 연결도 성공했으나 관련 글 미확보 |
| 2026-10-28 | HN 모델 선택 설명·기술 문서 후속 답글 반영 | 모델 등급·effort·multi-agent 수의 구분과 자체 평가 기준 보강. 모델·effort 권장 변경 없음, 정량 비교가 없어 frontier 재계산 없음 | [Ted Sanders 원 댓글·토론](https://news.ycombinator.com/item?id=50249160), 1.4절, [[AI/gpt/gpt-6-1-terra\|Terra 보고서]] 9.1절 |
| 2026-11-10 | Sol·Terra 대기 자료 재확인, AA v5.0.1·Cognition 2.0·Macroscope·ToneBench 재계산 | 코드 리뷰 Daily Sol `high` → Terra `medium`, Sol `max` 자동 승격 해제. 글쓰기 Daily Sol 6.1 `low` → GPT-6 Sol `medium`, Hard `max` 조건부 유지. 일반 코딩 최후 Astra `high` → Sol `max` → Astra `xhigh` 비교. 대량 Hard Luna `max` → Terra `medium`, 최후 Sol `low` → `medium`. 범용·computer use·대량 시작점 유지 | 3.8절, [[AI/gpt/gpt-6-1-sol\|Sol 보고서]], [[AI/gpt/gpt-6-1-terra\|Terra 보고서]] |
| 2026-11-10 | 코드 리뷰 재검토: Bug Hunt Bench와 Macroscope Signal / Noise 함께 반영 | Daily Terra `medium` → Sol `high`; 저장소 전체 탐색·수정 Hard Sol `xhigh`, 검증된 미탐지 최후 Sol `max`. Terra medium은 한정 diff 비용 실험으로 범위 축소 | 3.8절의 Bug Hunt/SNR, [[AI/gpt/gpt-6-1-sol\|Sol 보고서]], [[AI/gpt/gpt-6-1-terra\|Terra 보고서]] |
| 2026-11-18 | GPT-6.2 Astra·Sol 출시 초판 및 모델군 재계산 | 범용 6.1 Sol `medium`·`high` → 6.2 Sol의 같은 effort. 자동화는 6.2 Sol `medium` → 6.2 Astra `high` → `max`. 터미널 시작 6.1 Sol `xhigh` 뒤 6.2 Sol `max` → 6.2 Astra `max`; 문서의 검증 실패에서 6.2 Astra 추가. 리뷰·computer use·글쓰기·대량 Daily 유지 | 3.9절, [[AI/gpt/gpt-6-2-sol\|6.2 Sol 보고서]], [[AI/gpt/gpt-6-2-astra\|6.2 Astra 보고서]] |
| 2026-11-18 | GPT-6.2 초판 후 조기 갱신(D+1) | 일반 코딩의 자동 Astra 승격을 제외하고 Sol `max`까지 비교. AA 전 effort로 복합 추론의 Daily 참고값 `max` → `medium`. 대량에는 Terra 실패 건의 Sol `low` 비용 실험 추가 | 3.10절, [Cognition](https://cognition.com/frontiercode), [AA 제공자 표](https://artificialanalysis.ai/providers/openai) |
| 2026-11-18 | X 출시 반응과 연결 실행 기록 보충 | 범용·diff 리뷰 Daily 유지. 저장소 전체 탐색·수정에서 6.2 Sol `xhigh`·`max`와 실패 시 Astra `xhigh`를 비교 후보로 추가. 집계 행·소계 검증 사례 추가 | 3.11절, [Bug Hunt 실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md), [RanThis](https://ranthis.com/guides/gpt-6-2-sol-vs-astra-test) |
| 2026-12-13 | GPT-6.3 Astra 출시 초판(D+2)·모델군 재계산 | 범용 Daily·Hard 유지. 승격 Astra를 6.2 → 6.3으로 교체: 일반 코딩 최후 Sol `max` 뒤 6.3 Astra `xhigh` 추가, 장기 코딩 최후에 6.3 Astra `high` 추가, 터미널 최후 6.2 Astra `max` → 6.3 Astra `high` → `max`, 문서 승격 6.2 Astra `high`·`xhigh` → 6.3 Astra 같은 effort, 업무 자동화 Hard 6.2 Astra `high` → 6.3 Astra `high`·최후 6.2 Astra `max` → 6.3 Astra `xhigh`, 복합 추론 Hard 비교·최후 6.2 Astra → 6.3 Astra `high`·`xhigh` → `max`, 저장소 전체 결함 탐색의 Astra 비교 후보 6.3 `xhigh`. 사실성·대량·PDF·글쓰기·computer use 유지. persistent는 별도 실험으로 1.3에 추가 | 3.12절, [[AI/gpt/gpt-6-3-astra\|6.3 Astra 보고서]] |
| 2026-12-13 | 미확인 출처 Chrome 브라우저 재조회 | 권장 변경 없음. Bug Hunt 6.2 Astra `xhigh` 비교값을 현재 행(60.2·$22.82)으로 정정. X 장문 후기·GeekNews·Lobsters 확인 범위와 AA-PersonalityBench 추가. Agent Arena(Cloudflare)·Reddit(확장 안전 제한)은 여전히 미확인 | [[AI/gpt/gpt-6-3-astra\|6.3 Astra 보고서]] 5·9·12절 |
| 2026-12-13 | 실패 출처 재시도: Agent Arena 확보 | 장기 도구 세션 Hard GPT-6.1 Sol `max` → GPT-6.1 Terra `max`(동급·더 저렴), 최후 GPT-6 Astra `max` → GPT-6.3 Astra `max`. Daily Sol `medium` 유지. Reddit은 확장 안전 제한으로 재시도 실패 | 3.12절 Agent Arena, [[AI/gpt/gpt-6-3-astra\|6.3 Astra 보고서]] 6·9절 |
| 2026-12-25 | GPT-6.3 Astra 갱신(D+14)·GPT-6.2 늦은 갱신(D+38), AA v5.1.1 재계산 | 장기 코딩 6.1 Sol `medium`/`high`/6.1 Sol `xhigh` → 6.2 Sol `medium`/`xhigh`/6.3 Astra `high`. 터미널 6.1 Sol `xhigh`/6.2 Sol `max`/6.3 Astra `max` → 6.2 Sol `high`/6.3 Astra `high`/`xhigh`. 코드 리뷰 6.1 Sol `high`/`xhigh` → 6.1 Terra `high`/6.2 Astra `high`, 저장소 전체 수정은 6.2 Sol `xhigh`부터. PDF 6.1 Sol `high` → 6.1 Terra `medium`/6.2 Sol `xhigh`. 글쓰기 GPT-6 Sol `medium`/`max` → 6.2 Sol `low`/6.3 Astra `medium`. 대량 최후 6.1 Sol `medium` → 6.2 Sol `medium`. 범용·일반 코딩·문서·사실성·자동화·computer use·장기 세션·복합 추론은 유지 | 3.13절, [[AI/gpt/gpt-6-3-astra\|6.3 Astra 보고서]], [[AI/gpt/gpt-6-2-sol\|6.2 Sol 보고서]], [[AI/gpt/gpt-6-2-astra\|6.2 Astra 보고서]], [[AI/gpt/gpt-6-1-terra\|Terra 보고서]] |
| 2026-12-25 | 벤치마크 목록 보강: Agent Arena 공식 dataset, OpenAI 6.2 effort 차트, Ramp SWE-Bench v2 등 | 문서 산출물 6.1 Sol `high`/`xhigh`/6.1 Sol `max` 또는 6.3 Astra → 6.2 Sol `high`/`xhigh`/6.3 Astra `high` → `xhigh`. 장기 도구 세션 6.1 Sol `medium`/Terra `max`/6.3 Astra `max` → 6.3 Astra `medium`/—/6.3 Astra `max`. 나머지는 유지 | 3.14절 |

## 9. 해석상 한계

- 2026-12-25 재계산의 공백은 다음과 같다. Zapier 1.5.3에 6.2 모델이 없다. OSWorld에 GPT-6.x 독립 결과가 없다. Agent Arena는 웹 화면이 막혀 운영자의 공개 dataset으로 확인했다(3.14절). AA는 6.1 Sol과 6.2 Astra의 지수 집계를 끝냈다. GDP.pdf v1.1에는 6.1 Sol이 없어 하한 없이 계산했다. 문서 산출물은 Briefcase와 GDPval-AA의 방향이 반대다. 6.2 Sol로 바꾼 판단에는 벤더 측정인 GDPval v2가 포함되므로, GDPval-AA의 6.2 Sol `high`·`xhigh`가 나오면 다시 확인한다. 장기 도구 세션은 관찰 자료 하나에 크게 의존한다. VulcanBench와 Frontier Review는 과제당 1회 실행이다.

- 2026-12-13 6.3 Astra 초판(D+2)은 OpenAI 헤드라인 표의 effort·harness·fallback이 미공개다. AA 구성 평가별 비용이 없고, Zapier 1.5.3에 6.2 모델이 없으며, Cognition에 Terra가 없다. 이 때문에 일부 행은 버전이 다른 직전 근거를 유지했다. Persistent의 독립 비용·성공률과 ARC·Epoch·ToneBench·OSWorld 결과는 미확보다. Agent Arena는 Chrome 재조회로 `max` 행만 확보했다. 재확인 권장 시점은 2026-12-18~12-25다.
- 2026-11-18에는 OpenAI 출시 상대값과 Cognition·AA 지수·Vals·Zapier·ARC 공개 결과를 확인했다. 출시 차트의 전체 원표, AA 구성 평가별 전 effort 원표, 동일 Codex 버전의 독립 리뷰·장기 코딩 및 OSWorld 데이터는 미확보다. 갱신 대기 자료의 재확인 권장 시점은 2026-11-24~12-01이다.

- 코드 리뷰의 두 평가를 함께 반영했다. Macroscope는 diff 탐지·F1·잡음, Bug Hunt는 105개 심은 버그의 실제 수정 수다. 반복 수·CLI·판정 기준·비용 단위를 맞춘 부분집합만 계산했고, 점수를 합쳐 종합 우위를 만들지 않았다. 3회 관측 범위는 CI가 아니며 false_positive_fixes=0도 리뷰 precision 100%를 뜻하지 않는다.

- 11월 10일 권장에 적용한 근거는 3.8절이다. AA 지수·구성·비용, FrontierCode 버전, ToneBench judge·rubric이 달라진 과거 snapshot을 현행 수치와 연결하지 않는다. 미확인된 lower effort·독립 computer use CI는 신규 게시·원자료 확보 시 다시 확인한다.

- HN의 모델 크기·기술 커뮤니케이션 설명은 벤더 관계자의 의견이다. 작성자는 기술 문서의 일반화 가능한 우위를 판단할 테스트 데이터가 없다고 밝혔다. 이를 독립 성능 측정이나 공식 effort 권장으로 세지 않았다.

- 2026-10-27 AA 모델군 재계산은 현재 Astra·Sol 6.1·Terra 6.1·Luna를 대상으로 했다. GPT-6.1 Sol로 대체된 GPT-6 Sol은 이 신규 AA 계산에서 제외했다. 과거 OpenAI·글쓰기·보안 결과의 GPT-6 Sol 기록은 보존한다.
- 공식 차트 6종의 점수·비용은 Browser Use Chrome 확장으로 확보했다. CI·반복 수·세부 harness·예산·표시되지 않은 fallback은 미확보다. computer use는 OSWorld 2.1의 계산 참고값을 반영했지만 벤더 자체 측정이므로 결과 검증 조건을 유지한다. 독립 글쓰기·리뷰·장기 세션 및 computer use 비용 근거는 여전히 부족하다. Terra 단독 CAI와 기존 모델군 CAI는 Codex 버전이 달라 합치지 않았다.

- 2026-10-05 재계산부터 재계산 직전 Daily를 품질 하한으로 썼다. 하한 설정이 다른 설정에 지배당하면(AA-LCR의 GPT-6.1 Sol `high`) 하한 이상의 더 싼 설정이 참고값이 된다. 과거 GDPval-AA처럼 상위 effort의 한계 가성비가 커졌던 비교 단위는 급락이 없어 참고값이 frontier 최상위로 나왔다. 2026-10-27 GDPval 재계산은 `xhigh`에서 급락해 Daily 참고값이 달라졌다.
- effort별 비용이 공개된 비교 단위는 OpenAI 출시 차트 6종, AA Intelligence Index와 구성 평가 8종, AA CAI, FrontierCode 2종, VulcanBench, ARC-AGI-2, Towards AI 글쓰기다. 코드 리뷰는 2026-10-21 MacroscopeBench 전 effort를 확보해 별도로 재계산했다. 장기 도구 세션은 effort별 비교 단위가 없어 점수만 보거나 인접 결과를 빌렸다(Agent Arena·Vals는 `max`만, Cafe Bench는 `low`~`high` 2회 실행).
- OpenAI 차트 6종은 벤더 자체 측정이다. 독립 평가는 harness가 서로 달라(AA 표준·mini-swe-agent, Codex, ARC 자체 harness) 같은 벤치마크 이름이라도 다른 비교 단위로 계산했다. FrontierCode·VulcanBench·ARC-AGI-2·Towards AI는 신뢰구간이나 반복 수가 없거나 1회 실행이고, VulcanBench 비용은 구독 실행의 API 환산 추정치다.
- 과거 Towards AI 3-judge 내부 board와 “Sol 6.1 최고 +153 Elo” 환산은 당시 기록이다. 현재 글쓰기 권장은 3.8절 ToneBench의 직접 공개값 2169/2325·4-judge·95% 구간에 근거한다. 고유 문체의 YouTube 원고 10개 표본·비공개 rubric·자기 계열 judge·API 정가 환산 비용의 한계는 남는다.
- GPT-6 Luna 값은 GPT-6 Sol·Luna 출시 차트에서 가져와 붙였다. 같은 벤치마크의 GPT-6 Sol·Astra 값이 두 차트에서 같은 경우에만 합쳤고, 비용이 달라진 OSWorld는 제외했다.
- 사실 오류율은 오류를 유도하는 대화에서 측정했으므로 일반 사용의 오류율이 아니다. `100 − 오류율`로 바꿔 계산했으며 2%p 동급 기준이 오류율 척도에서는 상대적으로 크다.
- 모델별 Standard 구독 소모율 비교는 직원 발언·메일·개인 관찰의 한계가 남는다. Fast·Ultrafast의 공식 배수는 6절에서 별도로 확인했으며 일반 메시지 수로 환산하지 않는다.
