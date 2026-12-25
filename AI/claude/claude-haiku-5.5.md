---
title: Claude Haiku 5.5 보고서
tags:
  - claude
  - ai/model
  - ai/benchmark
aliases:
  - Haiku 5.5 보고서
---

# Claude Haiku 5.5 보고서

#claude

> [!abstract] TLDR
>
> - **출처:** [Anthropic 발표](https://www.anthropic.com/claude-haiku-5-5), [System card](https://www.anthropic.com/claude-haiku-5-5-system-card), [모델 사양](https://platform.claude.com/docs/en/models/haiku-5-5/overview), [effort](https://platform.claude.com/docs/en/build-with-claude/effort), [AA](https://artificialanalysis.ai/models/claude-haiku-5-5), [CursorBench](https://cursor.com/cursorbench), [FrontierCode](https://cognition.com/frontiercode), [ARC Prize](https://arcprize.org/leaderboard), [Zapier](https://zapier.com/benchmarks/claude-haiku5_5-report), [Bug Hunt Bench](https://bughunt.productcompass.pm/data/benchmark.json), [VulcanBench](https://www.vulcanbench.com/benchmarks/swe-v4-haiku55-v324.html), [HN](https://news.ycombinator.com/item?id=49996437)
> - **원문 기준:** 2026-10-07 출시. 2026-10-21 초판(D+14, 권장 초판 시점 D+0~3보다 늦음). 2026-11-10 갱신(D+34, 권장 갱신 D+7~14보다 늦음). 기존 AA v4.3.2·FrontierCode v1.1 snapshot을 보존하고 AA v5.0.1·FrontierCode 2.0·CAI v2.0을 별도 확인. CursorBench 4.0, AutomationBench 1.0.6
> - **주제:** 저가 모델의 effort별 성능·비용, 좁은 코딩·대량 처리, 가격 구간과 호환성
> - **핵심 결론:** 자동 검증이 있는 분류·추출·요약은 `low`, 좁은 코딩·subagent는 `medium`부터 평가한다. 범용 Opus 대체 근거는 부족하다. 높은 effort는 VulcanBench의 제한된 과제에서 `xhigh`가 유리하지만 범용 승격 근거는 부족하다. 다단계 업무 자동화는 권장하지 않는다.
> - **적용 조건:** 공개 API 평가와 구독 실행의 API 환산 비용을 구분했다. 100K 초과 prompt는 해당 요청의 모든 토큰 단가가 5배이며, 자동 검증·실제 prompt 길이를 포함한 자체 평가가 필요하다. 출시 전·출시 초기 측정과 현재 게시값을 구분했다. 현재 AA 비용은 100K 초과 5배 tier를 반영하지 않은 표시 추정치여서 실제 장문 비용으로 쓰지 않는다.

## 결론

**Haiku 5.5는 Claude 모델군의 대량·단순·자동 검증 처리 시작점을 바꾸지만, 어려운 작업의 품질 하한까지 바꾸지는 않는다.**

- 현재 AA v5.0.1은 `low` 18.62·$0.04376 → `xhigh` 34.64·$0.24836 → `max` 36.48·$0.41101이다. 구성 평가가 바뀌어 초판 v4.3.2와 연결하지 않는다. 표시 비용의 100K 초과 tier 누락도 있어 같은 품질·실제 비용을 보장하는 교체 근거는 아니다.
- CursorBench에서는 Haiku `max` 48.4%·$1.12가 Sonnet `high` 47.8%·$1.20을 지배한다. 반대로 초판 FrontierCode v1.1에서는 Sonnet `high`가 Haiku `xhigh`·`max`보다 싸고 높다.
- 초판 FrontierCode v1.1에서 `medium`·`high`는 동급이었다. 현재 AA FrontierCode 2.0 단독 참고값도 Daily `medium`이며, 좁은 코딩 시작점은 유지한다. VulcanBench는 `xhigh` 22/23 완료·$0.84로 별도 장기 코딩 후보를 보강하지만 23과제·1회·구독 API 환산이다.
- Zapier는 `max`에서도 엄격한 전체 완료율 12.0%다. 생물학 classifier의 업무 오차단과 server-side fallback 부재가 큰 제한이다.
- 10월 21일 ARC-AGI-2는 `high` 30.7% → `xhigh` 61.3%로 크게 오르지만 Opus `medium` 87.5%에는 못 미친다. 이 특성을 일반 지식작업 전체로 확대하지 않는다.
- Haiku 4.5보다 tokenizer가 바뀌어 같은 입력 텍스트가 약 30% 더 많은 토큰이 된다. 낮은 단가만으로 기존 비용을 환산하지 않는다.

## 1. 기본 사양과 가격

[모델 문서](https://platform.claude.com/docs/en/models/haiku-5-5/overview)와 [migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)를 교차 확인했다(2026-10-21). 2026-11-10 모델 문서에서 기본 effort·일반 출력 한도·가격 tier가 유지됨을 재확인했다. Message Batches API는 `output-300k-2026-03-24` beta header로 최대 300K 출력을 별도 지원한다. 일반 Messages API 128K와 구분한다.

| 항목 | 사양 |
| --- | --- |
| 고정 API ID | `claude-haiku-5-5`(날짜 suffix·별도 alias 없음) |
| 제공 경로 | Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, Microsoft Foundry |
| 입력 → 출력 | text·image → text |
| 컨텍스트 / 일반 최대 출력 | 1M / 128K tokens |
| effort | `low`, `medium`, `high`, `xhigh`, `max`; API 기본값 `medium` |
| thinking | adaptive 기본. `low`~`high`에서만 disabled 가능 |

### 토큰 가격

USD / 1M tokens. Haiku 5.5는 **prompt 길이**가 100K를 넘으면 그 요청 전체에 상위 tier를 적용한다. 장기 세션의 일부 요청만 긴 경우에도 요청별로 계산한다.

| 항목 | Haiku 5.5 ≤100K | Haiku 5.5 >100K | Haiku 4.5 | Sonnet 5.5 현재 |
| --- | ---: | ---: | ---: | ---: |
| 입력 | $0.10 | $0.50 | $1.00 | $2.00 |
| 출력 | $0.50 | $2.50 | $5.00 | $10.00 |
| 캐시 읽기 | $0.01 | $0.05 | $0.10 | $0.10 |
| 캐시 쓰기 5분 | $0.125 | $0.625 | $1.25 | $2.50 |

Haiku 5.5의 1시간 캐시 쓰기는 $0.20 / $1.00이다. Anthropic의 평균 실행 비용 약 75% 감소는 이전 Haiku 요청 분포와 토큰 사용 변화를 포함한 벤더 주장이다. 각 작업의 절감률로 일반화하지 않는다. [발표](https://www.anthropic.com/claude-haiku-5-5), [현재 가격](https://platform.claude.com/docs/en/models/haiku-5-5/overview)

## 2. Anthropic 공식 벤치마크

출시 페이지의 대표값을 10월 7일자 [System card](https://www.anthropic.com/claude-haiku-5-5-system-card)와 교차 확인했다. GDPval·Briefcase는 AA 독립 측정, FrontierCode는 Cognition 측정이며 나머지는 Anthropic 측정이다. 정수·반올림 표를 아래 독립 effort sweep과 섞지 않는다.

| 평가 | Haiku 5.5 | Haiku 4.5 | GPT-6 Luna | Sonnet 5.5 기준점 |
| --- | ---: | ---: | ---: | ---: |
| GDPval-AA v2.1 Elo | 1,620 | 735 | 1,437 | 1,840 |
| AA-Briefcase v1.1 Elo | 1,578 | 614 | 1,336 | 1,824 |
| OSWorld 2.1 offline subset | 72.4% | 15.7% | 48.9% | 83.9% |
| HLE, no tools | 45.9% | 10.2% | — | 56.9% |
| Terminal-Bench 4.0 | 39.2% | 0.0% | 16.4% | 70.6% |
| FrontierCode v1.1 Main | 46.4% | — | 42.4% | 52.1% (`xhigh`) |

System card §8.4의 TB 4.0은 Haiku 66과제 × 10회, Claude Code `--bare`·`max`, no internet egress·필요 자원 사전 캐시다. Haiku 39.2%의 SE는 ±1.9%p이며 safeguard 12/660(1.8%)은 fallback 없이 실패했다. 비교 Sonnet은 `max`·5회 70.6±2.5%, Opus는 **`xhigh`**·5회 66.4±2.6%여서 같은 effort 비교가 아니다. 현재 공식 리더보드의 별도 측정과도 구분한다.

OSWorld는 offline subset이며 다른 보고서의 전체 partial·strict 결과와 비교하지 않는다. Elo는 동적 상대 척도다. [공식 발표](https://www.anthropic.com/claude-haiku-5-5), [System card §8.4·8.9.3](https://www.anthropic.com/claude-haiku-5-5-system-card)

### 비용 대비 성능 주장

Anthropic은 짧은 반복 작업과 큰 모델을 보조하는 좁은 작업을 주 용도로 제시한다. 복잡한 agentic coding에는 Sonnet·Opus를 권한다. 독립 코딩 결과도 평가에 따라 높은 effort의 비용 우위가 뒤집힌다(§5).

## 3. 공식 사례와 초기 테스터 평가

출시 페이지의 선별 파트너 사례다. Asana는 작업 완료 지연 감소, AlphaSense는 400개 문서 질의의 개선, Cognition은 Opus lead + Haiku sidekick 구성을 소개했다. 마지막 사례는 Haiku 단독 결과가 아니므로 단독 frontier에 넣지 않았다. 재현 자료·비용 명세가 없는 고객 평가는 경향 근거로만 쓴다. [사례 원문](https://www.anthropic.com/claude-haiku-5-5)

## 4. 종합 지수: effort별 성능과 비용

### 2026-10-21 snapshot: AA v4.3.2

AA Intelligence Index v4.3.2, 10개 평가의 가중 평균 과제당 비용이다. 2026-10-21 각 effort 페이지의 **정수 summary**를 읽었다. 소수점 차이와 CI는 미확보이고, 출력 토큰은 평가 전체 합계라 과제당 토큰으로 환산하지 않았다. Haiku에는 server-side fallback이 없지만 개별 평가의 거절 처리는 AA 방법론을 따른다.

| effort | Index(정수 표시) | 과제당 비용 | 출력 속도(tokens/s) |
| --- | ---: | ---: | ---: |
| [`low`](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | 29 | $0.02 | 171.3 |
| [`medium`](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | 34 | $0.05 | 177.8 |
| [`high`](https://artificialanalysis.ai/models/claude-haiku-5-5-high) | 38 | $0.08 | 179.4 |
| [`xhigh`](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | 41 | $0.12 | 192.7 |
| [`max`](https://artificialanalysis.ai/models/claude-haiku-5-5) | 43 | $0.21 | 236.0 |

Haiku 단독 규칙 참고값은 Daily `high`, Hard `xhigh`, 최후 `max`다. 정수 반올림은 2점 동급 경계와 한계 가성비를 바꿀 수 있어 좁은 차이를 과대 해석하지 않는다. 대량 처리의 실제 시작점은 검증 가능성과 공식 용도를 근거로 `low`로 정한다.

### 2026-11-10 갱신: AA v5.0.1

[각 effort 모델 페이지](https://artificialanalysis.ai/models/claude-haiku-5-5)의 공개 페이지 데이터에서 정밀 점수와 구성 평가별 비용을 확보했다. 새 지수는 AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 Hard, Terminal-Bench-Science 0.1의 9개 평가다. 구성·harness·예산이 다른 초판과 점수 증감을 비교하지 않는다. 아래 비용은 구성 평가의 가중 평균 작업당 API 추정 비용이다.

| effort | Index | 표시 작업당 비용 | 작업당 시간(분) |
| --- | ---: | ---: | ---: |
| [`low`](https://artificialanalysis.ai/models/claude-haiku-5-5-low) | 18.62 | $0.04376 | 2.1 |
| [`medium`](https://artificialanalysis.ai/models/claude-haiku-5-5-medium) | 24.60 | $0.09176 | 4.0 |
| [`high`](https://artificialanalysis.ai/models/claude-haiku-5-5-high) | 29.87 | $0.15856 | 6.5 |
| [`xhigh`](https://artificialanalysis.ai/models/claude-haiku-5-5-xhigh) | 34.64 | $0.24836 | 9.7 |
| [`max`](https://artificialanalysis.ai/models/claude-haiku-5-5) | 36.48 | $0.41101 | 14.8 |

AA는 **Haiku의 긴 입력 5배 단가를 아직 비용 수치에 반영하지 않았다고 명시**한다. 위 비용은 실제 장문 요청 비용이나 청구액이 아니다. fallback도 다른 Claude 페이지의 `Default Fallback` 표기와 같다고 확인하지 못해 새 모델군 frontier에는 합치지 않았다. 지수의 CI·실행 반복 수는 모델 데이터에서 확보하지 못했다. 정밀값으로 계산한 Haiku 단독 참고값은 Daily `medium`, Hard `xhigh`이고 `max`는 +1.85점으로 2점 동급 경계 미만이다. 대량 처리 `low`는 공식 용도·지연·검증 가능성으로 정한 운영안이며 이 참고값과 다르다.

## 5. 코딩 벤치마크

### CursorBench 4.0

Cursor production harness, 작업당 API 비용, fallback·CI 미공개. 아래는 2026-10-21 snapshot이며 2026-11-10 재확인한 Haiku 다섯 행의 점수·비용·토큰·Steps도 같았다. Fable 5.2의 별도 개선 prompt·harness는 이 곡선에 넣지 않았다.

| effort | Score | 비용 | 출력 토큰 | Steps |
| --- | ---: | ---: | ---: | ---: |
| `low` | 30.9% | $0.08 | 23,382 | 25 |
| `medium` | 36.9% | $0.17 | 42,659 | 39 |
| `high` | 42.3% | $0.32 | 77,057 | 59 |
| `xhigh` | 44.3% | $0.56 | 143,813 | 93 |
| `max` | 48.4% | $1.12 | 325,934 | 163 |

Haiku 단독 참고값은 Daily `medium`, Hard `xhigh`, 최후 `max`다. Haiku `max`가 Sonnet `high`를 지배하지만 Opus `medium`(52.5%)보다 4.1%p 낮다. [현재 표](https://cursor.com/cursorbench)

### FrontierCode v1.1

[전체 effort 표](https://cognition.com/frontiercode)를 브라우저에서 확인했다(2026-10-21). Score와 pass rate는 다른 지표이며 아래는 **Score**다. Main·Extended는 별도 과제 집합이다. 과제당 rollout 비용이고 CI는 미공개다.

| effort | Main Score / 비용 | Extended Score / 비용 |
| --- | --- | --- |
| `low` | 34.8% / $0.06 | 48.2% / $0.05 |
| `medium` | 41.6% / $0.13 | 55.0% / $0.10 |
| `high` | 41.9% / $0.26 | 55.9% / $0.20 |
| `xhigh` | 45.8% / $0.63 | 58.1% / $0.49 |
| `max` | 46.4% / $1.33 | 58.4% / $1.08 |

두 집합의 단독 참고값은 Daily `medium`, Hard `xhigh`다. `max`는 `xhigh`와 동급이다. Sonnet `high`(Main 49.4%·$0.42, Extended 61.5%·$0.35)가 Haiku `xhigh`·`max`를 지배하므로 모델군 안에서는 상위 모델로 옮길 근거가 있다. System card §8.3은 Claude를 Claude Code, GPT를 Codex로 실행했다고 명시한다.

### Bug Hunt Bench

개인 운영 벤치마크, 실제 저장소 2개의 심은 버그 105개 탐색·수정이며 코드 리뷰 정밀도를 재는 평가가 아니다. [공개 JSON](https://bughunt.productcompass.pm/data/benchmark.json)(10월 19일 갱신)을 확인했다. Haiku `xhigh`는 3회(16·19·20개) 평균 18.3개, 비용 $4.50·$4.30·$5.59다. `max` 22개·$6.92, `low` 11개·$1.61은 각각 1회여서 3회 평균 곡선에 합치지 않았다. 비용은 요청별 100K tier를 적용한 list estimate이며 청구서가 아니다.

### 2026-10-21 당시 미확보 코딩 벤치마크

확인한 Terminal-Bench 4.0 공식 표에는 Haiku 행이 없었다. AA Coding Agent Index의 차트는 일부 행만 표시돼 Haiku 측정 여부를 확정하지 못했다(2026-10-21). 미확보 결과를 낮은 성능으로 읽지 않는다.

### 2026-11-10 갱신: AA 코딩·CAI

현재 Cognition 리더보드는 10월 27일부터 **FrontierCode 2.0(132과제)**으로 바뀌었다. 초판 v1.1 표는 과거 기록이다. 아래는 별도 AA 모델 평가의 2.0 Score·Terminal-Bench 4.0 해결률이며 각각 표시 작업당 비용을 붙였다. AA의 100K 초과 가격 누락 조건을 적용한다. fallback·harness 세부·반복 수를 현재 모델 페이지에서 모두 확인하지 못해 공식 Cognition·System card·CAI 실행과 합치지 않는다. [Cognition 변경 이력](https://cognition.com/frontiercode), [AA 모델 평가](https://artificialanalysis.ai/models/claude-haiku-5-5)

| effort | AA FrontierCode 2.0 Score / 비용 | AA Terminal-Bench 4.0 해결률 / 비용 |
| --- | --- | --- |
| `low` | 8.04% / $0.03887 | 12.63% / $0.11856 |
| `medium` | 16.09% / $0.07621 | 15.15% / $0.19378 |
| `high` | 23.20% / $0.14045 | 21.72% / $0.33148 |
| `xhigh` | 29.93% / $0.25634 | 29.29% / $0.46029 |
| `max` | 34.93% / $0.46050 | 32.83% / $0.65188 |

단독 참고값은 AA FrontierCode Daily `medium`·Hard `xhigh`·최후 `max`, AA TB Daily=Hard `xhigh`·최후 `max`다. 독립 결과는 터미널 운영의 품질 공백을 일부 채우지만 상위 모델 우선 방침을 바꿀 근거는 부족하다. 공식 Terminal-Bench 사이트의 **4.0을 직접 선택한 표**와 4.1 표에는 Haiku 행이 없었다(2026-11-10). 이는 AA 결과 부재를 뜻하지 않는다. [공식 4.0 표](https://www.tbench.ai/?version=4.0)

[AA Coding Agent Index v2.0](https://artificialanalysis.ai/agents/coding-agents)의 기본 선택에서 숨겨진 Haiku `max` 행을 공개 페이지 데이터에서 확인했다. Index **37.35·작업당 $2.67388**, active agent time 약 70.9분이다. FrontierCode **v1.1** 47.37%, SWE-Atlas-QnA 33.87%, TB 4.0 30.81%를 동등 가중하며 각 과제 3회 평균이다. Claude Code 버전은 FC 2.1.296, QnA·TB 2.1.289로 다르다. TB 198회 중 **3회는 Opus 5 fallback**이 발생했다. 이는 Haiku API의 server-side fallback 지원을 뜻하지 않으며 Haiku 단독 성공률로 읽지 않는다. CAI 비용은 해당 CLI 실행의 API 비용 추정치이고, 위 AA Intelligence의 비용 곡선과 다르다. 가격 tier 반영 여부·CI·낮은 effort 곡선은 미확보다.

### 2026-11-10 갱신: VulcanBench Frontier v4

[Haiku 상세 보고서](https://www.vulcanbench.com/benchmarks/swe-v4-haiku55-v324.html)는 10월 8~11일 실행·12일 judging, Claude Code 2.1.293~2.1.296·Claude Max 구독, 23과제 × effort당 1회·과제당 3시간이다. combined score는 기능 50%, lint·complexity 8.5%, security 8.5%, Code quality 33%이며 v3.24의 두 모델 judge가 판정했다. ±값은 **과제 간 1 SE**로 95% CI나 반복 실행 불확실성이 아니다.

| effort | Combined / 1 SE | judged n | 완료 과제(전체 23) | CLI 표시 $/task |
| --- | --- | ---: | ---: | ---: |
| `low` | 84.42 ±1.97 | 23 | 13 | $1.04 |
| `medium` | 84.03 ±2.50 | 22 | 13 | $1.36 |
| `high` | 88.01 ±1.42 | 23 | 17 | $1.25 |
| `xhigh` | 91.83 ±0.39 | 22 | 22 | $0.84 |
| `max` | 92.16 ±0.37 | 21 | 22 | $1.54 |

`medium`·`xhigh`·`max`의 paddockcore는 classifier가 멈춰 실패했으며 combined 평균에서 제외됐다. `max` codeccore도 judge의 유효 응답 부재로 combined에서 빠졌지만 테스트는 통과했다. 따라서 combined 최고값을 23과제 완전 완료율로 읽지 않는다. refusal fallback은 켜져 있었으나 실제 전환은 0회였다.

비용은 **청구서가 아닌 구독 실행의 API list estimate**이며 judge 비용을 제외한다. 요청별 가격 tier를 반영한 CLI 표시값과 누적 토큰을 저가·고가 tier로 각각 가격 매긴 floor·ceiling을 함께 공개했다. `xhigh`는 $0.20~$0.98, `max`는 $0.33~$1.65가 그 범위다. Sonnet과의 비교는 CLI 버전·judge protocol이 달라 동일 모델군 frontier에 합치지 않았다. [비교 보고서](https://www.vulcanbench.com/benchmarks/swe-v4-haiku55-vs-frontier.html)

단독 combined 규칙은 frontier 두 점뿐이라 급락을 판정하지 못하고 `max`를 낸다. 최종 후보는 **`xhigh`**다. 두 설정의 완료 수가 22/23으로 같고 combined 차가 0.33이며, 완료율 기준 frontier는 `xhigh`가 `max`를 지배한다. 이 제한된 과제의 후보를 모든 장기 코딩의 기본값으로 확대하지 않는다.

### 2026-11-10 갱신: Bug Hunt Bench 반복

10월 27일 갱신된 [JSON](https://bughunt.productcompass.pm/data/benchmark.json)을 다시 확인했다. `max`는 이제 **2회(22·21개) 평균 21.5개·표시 평균 $5.83**이고 `high`도 2회(15·17개) 평균 16개·$3.56이다. 원비용 `max` $6.92·$4.72의 산술 평균 $5.82와 게시 집계 $5.83은 차이가 있어 게시 집계값을 그대로 표시했다. `medium` 12개·$2.66과 `low` 11개·$1.61은 여전히 1회, `xhigh`는 3회 평균 18.3개·$4.80이다. 모두 Claude Code 2.1.292의 105개 버그 탐색·수정·요청별 가격 tier list estimate다. 반복 수가 다른 점을 하나의 확정적 effort 곡선으로 합치지 않는다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### Computer use

System card §8.9.3은 OSWorld 2.1의 offline **82/108과제**, 1080p·최대 500 actions·`max`, 과제당 5회로 재평가했다. Haiku는 partial 72.4%·strict pass 37.1%, Sonnet 83.9%·48.8%, Opus 87.2%·53.2%다. partial 점수로 완전 완료율을 대신하지 않는다. 모델군 GUI 선택은 Opus를 유지하며 Haiku는 지연·비용을 포함해 자체 평가한다. effort별 비용 곡선은 차트만 있어 정확한 좌표 수치를 확보하지 못했다. [System card](https://www.anthropic.com/claude-haiku-5-5-system-card)

### 업무 자동화

[Zapier 보고서](https://zapier.com/benchmarks/claude-haiku5_5-report): AutomationBench 1.0.6, 657과제 × 5 effort, 2026-10-05 측정. 모든 assertion을 충족해야 완료이며 거절도 분모에 남는다.

| effort | 완료율 |
| --- | ---: |
| `low` | 6.1% (40/657) |
| `medium` | 8.5% (56/657) |
| `high` | 10.5% (69/657) |
| `xhigh` | 9.9% (65/657) |
| `max` | 12.0% (79/657) |

모든 거절은 biology로 분류됐고 `low` 13.2%, `max` 37.0%였다. fallback은 한 번도 호출되지 않았다. 비용은 Haiku 실제 단가가 아닌 reference rate로 계산돼 출처가 비공개 처리했으므로 frontier에 넣지 않았다. 출처도 향후 수정 배포 재평가를 예고한다.

### 추론·글쓰기·전문 업무

ARC Prize의 ARC-AGI-1 / 2 점수와 과제당 비용은 다음과 같다. 2026-10-21 리더보드 확인이며 CI는 미공개다.

| effort | ARC-AGI-1 | ARC-AGI-2 |
| --- | --- | --- |
| `low` | 50.3% / $0.005 | 2.8% / $0.008 |
| `medium` | 57.3% / $0.008 | 9.4% / $0.015 |
| `high` | 81.5% / $0.016 | 30.7% / $0.047 |
| `xhigh` | 87.5% / $0.030 | 61.3% / $0.085 |
| `max` | 89.0% / $0.051 | 미게시(N/A) |

ARC-AGI-1 단독 참고값은 Daily `high`, Hard `xhigh`; ARC-AGI-2는 Daily = Hard `xhigh`다. ARC-AGI-3 `max`는 Standard 0.5%·총 $388.11, Provider Adapter 2.8%·총 $437.14로 별도 실행 경로·평가 전체 비용이다. 위의 과제당 비용과 합치지 않는다. [ARC Prize](https://arcprize.org/leaderboard)

초판 시점에는 독립 글쓰기·법률·세무·재무의 Haiku effort별 결과가 미확보였다. 아래 갱신에서 확보한 AA 결과도 해당 업무의 무인 사용 근거로 확대하지 않는다.

### 2026-11-10 갱신: 지식작업·긴 문서·사실성

[AA effort별 페이지](https://artificialanalysis.ai/models/claude-haiku-5-5)의 원데이터를 확인했다. Briefcase v1.1은 combined Elo, GDP.pdf는 **All-pass**, AA-Omniscience v1.1은 정확도와 환각률, AA-LCR·MLCR-AA는 장문 평가다. 서로 다른 지표를 평균하지 않는다. 환각률 분모는 오답+부분 답변+미시도이며 정확도와 따로 본다. MLCR은 현행 데이터에 버전 번호가 드러나지 않아 예전 보고서의 점수와 연결하지 않는다.

| effort | Briefcase Elo / 표시 비용 | GDP.pdf All-pass / 표시 비용 | Omniscience 정확도 / 환각률 | AA-LCR / MLCR-AA |
| --- | --- | --- | --- | --- |
| `low` | 1,114.41 / $0.04721 | 11.2% / $0.01928 | 30.37% / 40.50% | 72.0% / 12.22% |
| `medium` | 1,367.13 / $0.13300 | 15.2% / $0.02057 | 31.73% / 40.38% | 77.33% / 16.11% |
| `high` | 1,441.38 / $0.22294 | 17.2% / $0.02257 | 31.83% / 38.92% | 77.33% / 15.0% |
| `xhigh` | 1,523.33 / $0.36581 | 18.2% / $0.02726 | 33.77% / 39.15% | 78.33% / 15.0% |
| `max` | 1,572.67 / $0.67486 | 20.8% / $0.05269 | 34.67% / 34.23% | 82.67% / 35.0% |

Briefcase `medium` 95% CI [1,358.10, 1,375.77], `xhigh` [1,513.68, 1,533.12], `max` [1,563.15, 1,582.54]다. 나머지 지표의 CI·반복 수는 현재 모델 데이터에서 확보하지 못했다. 위 비용에도 AA의 **100K 초과 tier 누락**이 적용된다. GDP.pdf의 20.8%를 장문 요약 전체의 성공률로 읽지 않는다. LCR·MLCR의 effort별 실제 비용과 현재 실행의 자세한 harness·반복 수는 미확보이며 긴 prompt의 실제 비용을 별도로 검증한다.

표시 비용으로 계산한 단독 참고값은 Briefcase Daily `medium`·Hard `xhigh`·최후 `max`, GDP.pdf `medium`·`high`·최후 `max`, Omniscience 정확도 `medium`·`xhigh`다. 사실 질의는 최고 정확도도 34.67%이므로 Haiku를 범용 기본값으로 승격하지 않는다. 공식 지식작업 시작점 `high`는 유지하되 `medium`도 실제 산출물로 함께 비교한다.

AutomationBench-AA는 Zapier 상세 보고서의 **strict 완료율과 다른 partial score**다. AA의 `low`~`max`는 22.91·28.59·33.73·35.95·35.41%, 표시 비용은 $0.01528·$0.01914·$0.02269·$0.02762·$0.04232다. 이 결과로 Zapier의 `max` strict 12.0%를 대체하지 않는다. Zapier 상세 보고서는 여전히 10월 5일 실행·실단가 비용 비공개·수정 배포 후 재평가 예정 상태였다(2026-11-10).

직접 리뷰 [MacroscopeBench](https://macroscope.com/benchmark)와 [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench)의 확인한 표에는 Haiku 5.5가 없었다. 모델 미등재와 낮은 점수를 구분한다. 다른 글쓰기·전문 업무의 충분한 sweep은 미확보다.

## 7. 공식 effort 가이드

| effort | 공식 권장 용도 |
| --- | --- |
| `low` | chat, 짧은 tool 작업, 단순 대량 처리 |
| `medium` | 기본값. agentic coding 포함 대부분의 작업 |
| `high` | 지식작업, 긴 agent 작업, 엄격한 지시 준수 |
| `xhigh`·`max` | 자체 평가로 이득을 확인한 경우. Sonnet과 성능·비용·속도 비교 |

`thinking: disabled`는 `high` 이하에서만 허용된다. 2026-11-10 문서는 adaptive 상태의 per-message effort 변경(beta)을 Claude API·Google Cloud의 managed 경로·Claude Platform on AWS에서 지원한다고 설명한다. `mid-conversation-output-config-2026-07-01` header가 필요하다. Haiku의 Amazon Bedrock 지원은 해당 표에 없으므로 일반화하지 않는다. [effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort)

## 8. Safeguard·호환성·운영상 변경

[Migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)는 `thinking: enabled`+`budget_tokens`를 adaptive로 바꾸고, sampling 파라미터·assistant prefill을 제거하며, thinking block을 생성 계정·대화에 맞춰 재전송하라고 명시한다. Haiku 4.5의 토큰 예산은 다시 계산한다. Haiku 5.5는 server-side fallback과 Priority Tier를 지원하지 않는다.

[Prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5)는 `low`에서 검색·검증 생략과 조기 종료, `xhigh`에서 thinking에만 답을 쓰고 가시 응답이 비는 현상, thinking off + JSON에서 필요한 tool 호출을 건너뛸 수 있음을 설명한다. 완료 판정에는 실제 테스트·출력 검증·빈 응답 확인이 필요하다.

## 9. 사용자 반응

2026-10-21, D+14 확인. [HN 출시 스레드](https://news.ycombinator.com/item?id=49996437)는 1,049점·489댓글이었다. 일부 사용자는 요약·compaction·좁은 subagent의 비용·속도를 긍정적으로 평가했고, 다른 사용자는 장기 agent prompt가 100K를 쉽게 넘어 가격 우위가 줄어든다고 지적했다. 통제된 비교가 아닌 사례다. [GeekNews](https://news.hada.io/topic?id=34958)는 브라우저에서 Forbidden이 반환돼 원문·댓글을 확인하지 못했다. X·Reddit·Lobsters의 대표 반응 분포도 확보하지 못해 일반화하지 않는다.

2026-11-10 재확인: HN 원문·댓글은 다시 읽었고 위 점수·댓글 수는 10월 21일 snapshot으로 남겼다. GeekNews는 실제 Chrome에서도 Forbidden, X 검색은 HTTP 403, Reddit은 humanity challenge, Lobsters는 Anubis Access Denied여서 현재 본문·댓글의 대표 분포를 확인하지 못했다. 접근 실패를 자료 미게시로 바꾸지 않는다.

## 10. 목적별 effort 운영안

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | 좁은 과제 `medium` | 테스트 실패·요구 누락이면 Sonnet `high` 비교 | FrontierCode `medium`·`high` 동급, 높은 effort는 Sonnet에 지배당함 |
| 장기 자율 코딩·대규모 저장소 | Opus·Sonnet 우선 | Haiku는 좁게 분리한 작업, Vulcan형 자체 평가 시 `xhigh` | Vulcan v4 22/23 완료·단일 실행; 일반 장기 업무로 확대하지 않음 |
| 터미널·환경 구축 | 상위 모델 우선 | Haiku 자체 평가 `xhigh`, 검증 실패 시 `max` 비교 | AA TB4.0 29.29%→32.83%, 표시 비용 tier 누락·별도 CAI fallback 주의 |
| 코드 리뷰 | 근거 부족 | 리뷰 전용 측정 필요 | Bug Hunt Bench는 인접 평가 |
| 문서·리서치·보고서 산출물 | `high` | `medium`과 자체 산출물 비교, 최종 품질은 Sonnet·Opus 비교 | 벤더 가이드 유지; AA Briefcase 단독 Daily `medium`은 실제 장문 비용·품질 보장 아님 |
| 긴 문서·다수 PDF 종합 | 상위 모델 우선 | Haiku는 `medium`·`high` 자체 평가, 100K tier 확인 | GDP.pdf All-pass 15.2%·17.2%, AA-LCR·MLCR와 다른 작업 |
| 사실 정확성이 중요한 질의 | 상위 모델 우선 | Haiku 사용 시 검색·출처 검증, `medium`부터 자체 평가 | AA-Omniscience 정확도 31.73%, 최고도 34.67%; effort 승격만으로 해결 안 됨 |
| 글쓰기 | 근거 부족 | 원고 자체 평가 | 독립 글쓰기 sweep 미확보 |
| 업무 자동화·도구 사용 | Sonnet 우선 | 거절·실제 model 기록 | Zapier `max` 12.0%, 오차단 |
| computer use | 자체 평가 `medium` | GUI 완료율·시간 비교 | 공식 `max` offline subset strict 37.1%, 노력별 정확한 비용 좌표 미확보 |
| 장기 도구 세션·역할 분리 | 좁은 subagent `medium` | 장기 orchestrator는 Opus·Sonnet | 공식 용도, 독립 장기 세션 미확보 |
| 복합 추론·설계 | 상위 모델 우선 | ARC형 검증 과제는 `xhigh` 비교 | ARC-AGI-2와 종합 지수의 품질 격차 |
| 대량·단순·자동 검증 처리 | `low` | 검증 실패분은 `medium`·`high` | 공식 용도·저가 frontier. 동일 품질 교체 주장 아님 |

### 운영 규칙

1. 과제의 정확도 하한과 자동 검증을 먼저 정한다. 낮은 effort의 실패율을 재실행 승격률로 임의 대체하지 않는다.
2. prompt 길이별 단가와 Haiku 5.5 tokenizer로 성공 건당 비용을 계산한다.
3. `max_tokens` 잘림·빈 출력·`refusal`을 완료로 처리하지 않는다.
4. Haiku 높은 effort와 Sonnet 낮은 effort를 같은 자체 표본으로 비교한다. 공개 벤치마크 사이의 비용 우위는 일관되지 않다.

## 11. 해석상 한계

- 초판이 D+14에 작성돼 출시 직후 관측을 그대로 재현하지 못했다. 확인일의 동적 게시값을 별도로 기록했다.
- System card 본문은 PDF를 내려받아 대조했다. 본문에 없는 effort별 차트 좌표·비용은 추정하지 않았다. System card도 모든 평가의 effort를 명시하지는 않는다고 밝힌다(§6.1, p.59).
- 초판 AA는 정수 summary였다. 11월 10일 v5.0.1 정밀 점수·구성 평가별 표시 비용을 추가 확보했지만 100K 초과 tier는 누락됐다. 현재 단독 계산은 표시 비용 조건부 참고값이며 모델군 비용 우위로 쓰지 않았다. 반복 수·일부 harness·fallback 조건은 여전히 미확보다.
- Bug Hunt Bench는 effort마다 반복 수가 다르며 list estimate다. Zapier 비용은 공개되지 않아 추정하지 않았다.
- ARC-AGI-1은 상위 모델에서 포화에 가까워 모델군 권장을 결정하는 주 근거로 쓰지 않았다.
- 공개 표의 하위 모델을 포함한 frontier가 API 가격 구간과 구독 사용량을 모두 설명하지는 않는다.

## 12. 갱신 대기 자료

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| [Haiku System card](https://www.anthropic.com/claude-haiku-5-5-system-card) 본문·effort별 공식 비용 | 전 작업 유형 | PDF 144쪽 재확보·TB §8.4 및 OSWorld §8.9.3 본문 재대조. 차트의 정확한 effort별 비용 표는 미확보 | 2026-11-10 |
| [AA 정밀 점수·구성 평가](https://artificialanalysis.ai/models/claude-haiku-5-5)·[CAI](https://artificialanalysis.ai/agents/coding-agents) | 종합·장기 코딩 | v5.0.1 전 effort 원데이터·표시 비용, CAI v2.0 `max` 확보. AA 가격 tier 누락·CAI CLI fallback을 분리. CAI 낮은 effort·CI·tier 집계 방식 미확보 | 2026-11-10 |
| [Terminal-Bench 4.0 공식 Haiku 행](https://www.tbench.ai/?version=4.0) | 터미널·환경 구축 | 실제 Chrome에서 4.0·4.1 표 선택·확인, 두 표 모두 Haiku 미등재. AA TB 결과와 별도 | 2026-11-10 |
| [Zapier 수정 배포 재평가·실단가 비용](https://zapier.com/benchmarks/claude-haiku5_5-report) | 업무 자동화 | 기존 Oct 5 실행·비용 비공개·재평가 예정 문구 유지. 새 재평가 결과 게시를 확인하지 못함 | 2026-11-10 |
| [Bug Hunt Bench `low`·`max` 반복](https://bughunt.productcompass.pm/data/benchmark.json) | 코드 리뷰 인접 | JSON updated Oct 27. `max` 2회·`high` 2회 추가 확인, `low`·`medium` 1회·`xhigh` 3회. 반복 수 별도 유지 | 2026-11-10 |
| 리뷰·긴 문서·사실성·글쓰기 독립 sweep | 해당 작업 유형 | AA Briefcase·GDP.pdf·LCR·MLCR·Omniscience effort 데이터 확보. Macroscope·Hemingway 확인 표에는 Haiku 미등재. 글쓰기·전문 업무 직접 sweep은 미확보 | 2026-11-10 |
| X·Reddit·Lobsters 커뮤니티 반응 | 실사용 | 실제 Chrome 재시도: X 403, Reddit humanity challenge, Lobsters Anubis Access Denied. 대표 분포 미확인 | 2026-11-10 |
| [VulcanBench Frontier v4](https://www.vulcanbench.com/benchmarks/swe-v4-haiku55-v324.html) 반복·실제 비용 | 장기 코딩 | v3.24 sweep 확보·단독 참고값 계산. 23과제당 1회, 추가 반복·실청구 비용 미확보 | 2026-11-10 |

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-10-21 | D+14 초판·모델군 재계산 | 대량 처리 시작점을 Haiku `low`로 변경. 범용 Opus 권장은 유지 | [[AI/claude/claude-model-selection\|Claude 모델·effort 선택 가이드]] |
| 2026-11-10 | D+34 대기 자료 재확인·AA v5.0.1·CAI v2.0·Vulcan v4 보강 | 대량 `low`·좁은 코딩 `medium`·지식작업 `high` 유지. 제한된 Vulcan형 작업의 `xhigh` 자체 평가 후보 추가. AA 비용 tier 누락으로 모델군 가격 우위 재판정 보류 | 본문 4~6절의 날짜별 원출처 |
| 2026-12-22 | Opus·Sonnet 5.6 출시(2026-12-21)·선택 가이드 재계산 | 대량 처리 Daily `low`는 유지한다. 검증 실패 시 승격은 Haiku `medium`·`high`에서 Sonnet 5.6 `low`로 바꿨다. AA Index v5.1 표시값은 Haiku `high` 26.3점·$0.84, Sonnet 5.6 `low` 45.9점·$0.56이며 fallback 표기는 다르다 | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.8절, [[AI/claude/claude-sonnet-5.6\|Sonnet 5.6 보고서]] |
| 2026-12-25 | AA v5.1.1·tbench.ai 재확인 | 대량 처리 `low`를 유지한다. AA 지수 비용은 `low` 17.2점·$0.18, `medium` 22.1점·$0.46, `high` 26.3점·$0.84, `max` 34.2점·$2.28이다. 점수가 같은 FrontierCode-AA `max`의 비용이 $0.46에서 $2.12로 늘어 100K 초과 단가가 반영된 것으로 보이지만 AA의 설명은 찾지 못했다. `medium`은 Sonnet 5.6 `low`(45.9점·$0.56)와 비용이 비슷하고 점수는 절반이므로 effort를 올리기보다 Sonnet으로 바꾼다. 공식 tbench.ai 4.1에는 `max` 40.0% ±3.6이 등재됐다 | [AA](https://artificialanalysis.ai/models/claude-haiku-5-5), [Terminal-Bench](https://www.tbench.ai/?version=4.1), [[AI/claude/claude-model-selection\|선택 가이드]] 3.10절 |

## 최종 평가

**Haiku 5.5는 검증 가능한 좁은 작업의 비용·속도 후보이며, 긴 작업과 높은 effort의 우위는 과제별로 다시 측정해야 한다.**

- Haiku 4.5 대비 공식 평가와 가격은 개선됐지만 tokenizer·100K 구간을 함께 반영한다.
- Sonnet·Opus 대비 낮은 품질 하한을 받아들일 수 있는 좁은 작업에서 시작한다.
- 기본 운영은 대량 처리 `low`, 좁은 코딩 `medium`, 지식작업 `high`를 유지한다. Vulcan형 검증 과제는 `xhigh`를 후보에 넣되 일반 장기 작업은 상위 모델을 우선한다.
- AA의 새 정밀 점수·독립 문서·사실성 결과는 자료 공백을 줄였다. 가격 tier 누락·낮은 완료율·harness별 fallback이 남아 범용 대체를 뒷받침하지는 않는다.
- biology 거절·fallback 부재·빈 응답·검증 생략이 무인 운영의 제약이다.

관련 문서: [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]], [[AI/claude/claude-sonnet-5.5|Claude Sonnet 5.5 보고서]], [[AI/claude/claude-opus-5.5|Claude Opus 5.5 보고서]]
