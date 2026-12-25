---
title: Claude Fable 5.2 보고서
tags:
  - claude
  - ai/model
  - ai/benchmark
aliases:
  - Fable 5.2 보고서
---

# Claude Fable 5.2 보고서

#claude

> [!abstract] TLDR
>
> - **출처:** [Anthropic 출시 발표](https://www.anthropic.com/claude-fable-and-mythos-5-2), [system card](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card), [API 문서](https://platform.claude.com/docs/en/models/fable-5-2/overview), [Artificial Analysis](https://artificialanalysis.ai/models/claude-fable-5-2), [CursorBench](https://cursor.com/cursorbench), [Vals](https://www.vals.ai/models/anthropic_claude-fable-5-2), [Zapier](https://zapier.com/benchmarks/claude-fable5_2-report), [ARC Prize](https://arcprize.org/results/anthropic-claude-fable-5-2), [HN](https://news.ycombinator.com/item?id=50429068), [Reddit](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/have_you_tried_fable_52/), [Mollick 리뷰](https://www.oneusefulthing.org/p/fable-52-and-jagged-agi), [Shumer 리뷰](https://somethingbig.ai/fable-5-2-review)
> - **원문 기준:** 2026년 11월 9일 출시, 11월 10일 초판(D+1)·같은 날 사용자 반응 브라우저 재확인. AA Intelligence Index v5.0.1, FrontierCode 2.0, CursorBench 4.0, Vals Index v2.2, AutomationBench 1.0.6. 2026-12-25 갱신(D+46, 권장 D+7~14보다 늦음)은 13절에 따로 둔다
> - **주제:** Fable 5.2의 공식·독립 평가, effort별 성능·비용, 모델군 내 승격 역할, API 전환과 초기 반응
> - **핵심 결론:** 범용 Daily는 Opus 5.5를 유지하고, 어려운 복합 추론·개방형 코딩은 Fable 5.2 `high`를 비교한다. `xhigh`는 장기 코딩에서 이득을 확인했을 때, `max`는 비용·시간을 허용하는 추론의 최후 승격으로 제한한다. 사실 질의에는 `low`도 유력하다.
> - **적용 조건:** Default fallback 포함 결과는 서비스 구성의 성능이다. 공식·AA·Cursor의 harness와 비용을 섞지 않으며, 단가 인하를 작업당 비용 인하로 해석하지 않는다. 일반 API는 30일 보관이 필요하고 ZDR에는 Anthropic의 명시적 승인이 필요하다.

## 결론

**Fable 5.2는 고난도 기술 작업의 승격 모델이며, 모든 업무를 옮길 범용 기본값은 아니다.**

- Anthropic도 대부분의 코딩·지식작업은 Opus 5.5에서 시작하라고 권한다.
- 공식 FrontierCode 2.0에서 `high` 45.3%·$6.72는 Opus `max` 45.5%·$12.82와 동급이며 비용은 47.6% 낮다. 다만 같은 공식 곡선의 Opus `xhigh` 43.4%와도 차이가 2%p 미만이므로 가장 싼 동급 설정까지 비교한다.
- 같은 평가의 `xhigh`는 49.1%로 높지만 `max`는 45.6%·$44.70으로 내려간다. AA의 별도 Stirrup 평가에서는 오히려 Fable `high`가 최고다.
- AA Index는 `high` 61.82·$9.08, `xhigh` 62.22·$14.83, `max` 64.56·$26.54다. `high` → `xhigh`의 +0.40점은 동급 범위이고 비용은 63.3% 늘어난다.
- AA-Omniscience v1.1은 `low`에서도 정확도 76.30%·환각률 56.40%로 기존 Daily Opus `xhigh`의 65.53%·64.99%보다 낫다. 환각률은 여전히 높아 근거 확인을 유지한다.
- AA-Briefcase Elo는 모든 Fable 설정이 더 싼 Opus·Sonnet 설정에 지배당한다. GDP.pdf도 `low`가 이 모델의 최고이며 effort를 올린 이득이 없다.
- preserved thinking의 전 계정 prefix check, 모델 간 thinking 호환성, computer use toolset, advisor 조합을 전환 전에 확인한다.

## 1. 기본 사양과 가격

| 항목 | Fable 5.2 |
| --- | --- |
| 출시·API ID | 2026-11-09 · `claude-fable-5-2` |
| 직전 모델·현 모델군 | Fable 5.1 → Fable 5.2. Opus 5.5·Sonnet 5.5·Haiku 5.5와 병행; Mythos 5.2는 같은 기반 모델의 검증 조직용 제품 |
| 입력·출력 | 텍스트·이미지 → 텍스트 |
| 컨텍스트·최대 출력 | 1M · 128K tokens |
| thinking·effort | Adaptive always on; `low`, `medium`, `high`, `xhigh`, `max` |
| 기본 effort | API `high`; Claude 앱·Claude Code `medium` |
| 지식 기준 | 2026년 6월 |
| 제공 경로 | Claude 앱·Claude Code·Claude API·AWS·Google Cloud·Microsoft Foundry. 플랫폼별 ID·Fast 제공 경로는 API 문서 확인 |

출처: [모델 개요](https://platform.claude.com/docs/en/models/fable-5-2/overview), [출시 발표](https://www.anthropic.com/claude-fable-and-mythos-5-2). Claude Code 2.1.321은 Fable alias의 기본 대상을 5.2로 바꿨다. 계정의 범용 기본 모델을 Fable로 바꿨다는 뜻은 아니다([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)).

### 토큰 가격

USD / 1M tokens. 2026-11-10 확인. Fable 5.1은 기존 보고서의 출시 가격이다.

| 항목 | Fable 5.1 | Fable 5.2 | Opus 5.5 |
| --- | ---: | ---: | ---: |
| 입력 | $10 | $8 | $4 |
| 출력 | $50 | $40 | $20 |
| 캐시 읽기 | $0.25 | $0.20 | $0.20 |
| 5분 캐시 쓰기 | $12.50 | $10 | $5 |
| 1시간 캐시 쓰기 | $20 | $16 | $8 |

Fable 5.2의 위 다섯 단가는 전작보다 각각 20% 낮다. Batch 입력·출력은 $4/$20, Fast는 $16/$80이다. Fast의 최대 2.5배는 토큰 생성 속도 주장이다. 공식 일반 출력 속도 개선 주장(5.1보다 최대 30%)도 완료 시간·구독 소비량 보장은 아니다. 입력 길이에 따른 별도 가격 구간은 위 사양에서 제시하지 않는다([가격·변경 문서](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)).

구독 출시 혜택은 9절에 별도 기록한다.

## 2. Anthropic 공식 벤치마크

출시 표의 선택 항목이다. 별도 표기 외 최고 effort이며, Claude는 safeguard 적용 결과다. CI가 없는 작은 차이는 동급으로 읽는다.

| 평가 | Fable 5.2 | Fable 5.1 | Opus 5.5 | GPT-6 Astra | Gemini 4 Carbon |
| --- | ---: | ---: | ---: | ---: | ---: |
| FrontierCode 2.0 | 49.1% (`xhigh`) | 32.4% (`xhigh`) | 45.5% | 42.8% | 41.1% (`medium`) |
| FrontierSWE v2 | 69.9% | 56.3% | 62.3% | 65.5% | 61.2% |
| AutomationBench | 51.4% | 31.4% | 42.5% | 41.4% | 53.9% |
| Terminal-Bench-Science 0.1 | 74.6% | 52.6% | 58.7% | 68.1% | 64.8% |
| AA-Briefcase v1.1 rubric | 66.1% | 61.5% | 61.2% | 52.0% | 61.8% |
| AA-Briefcase v1.1 Elo | 1,785 | 1,669 | 1,800 | 1,569 | 1,611 |
| Remote Labor Index | 41.3% (`high`) | 17.9% | 21.3% | 20.8% | — |
| HLE with tools | 74.2% | 65.6% | 67.7% | 57.2% | — |
| OSWorld 2.1 offline partial | 89.3% | 83.5% | 87.2% | 79.5% | 81.5% |
| Chartography no tools | 73.4% | 44.8% | 64.4% | 71.0% | 72.5% |
| RoboDojo Sim | 64.9% | 27.6% | 39.4% | 29.8% | — |

[출시 표](https://www.anthropic.com/claude-fable-and-mythos-5-2), [system card §8](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card). 기본은 5회 평균이지만 RLI는 기본 effort이며 FrontierSWE는 Proximal 평가다. AA-Briefcase의 rubric 우세와 Elo 동급은 서로 다른 지표다. 과거 OSWorld 2.1 값과도 offline subset을 확인하지 않고 비교하지 않는다. Mythos 전용 cyber·biology 수치는 Fable 성능으로 옮기지 않는다. 해당 수치는 공식 system card를 따른다.

### 비용 대비 성능 주장

공식 FrontierCode의 `high` 비용은 Opus `max` 대비 47.6% 낮다. 이 주장을 다른 benchmark로 옮기지 않는다. AA Index의 `max` 작업당 비용은 $26.54로 Opus `max` $10.04보다 약 2.64배다. 토큰 단가·생성 속도·작업당 비용을 각각 확인한다.

## 3. 공식 사례와 초기 테스터 평가

[출시 발표](https://www.anthropic.com/claude-fable-and-mythos-5-2)가 선별한 사전 협력 사례다. 독립 재현 결과로 세지 않는다.

- **코딩:** Anthropic은 production service의 Python → Rust 이행과 장기간 OS prototype 제작을 소개했다. 전자는 이전 snapshot, 후자는 약 1,000 subagent와 8일을 사용한 시스템 사례다. 일반 단일 agent 성공률이나 비용을 뜻하지 않는다.
- **지식 업무:** Oracle은 집계 SQL의 의미적 오류 방지, Box는 문서 간 모순 탐지, Jump Trading은 연구 역할 조정을 긍정적으로 평가했다. 공개 task별 비용·실패 표본은 없다.
- **의사소통:** 테스터는 의도 해석·불확실성 인정·읽기 쉬운 결과를 장점으로 들었다. 문체와 장기 작업 완료성은 API 문서의 중도 종료 주의와 함께 읽는다.

## 4. 종합 지수: effort별 성능과 비용

[AA Intelligence Index v5.0.1](https://artificialanalysis.ai/methodology/intelligence-benchmarking)은 AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 Hard, Terminal-Bench-Science 0.1의 9개 평가다. 이전 v4.3.2 점수와 연결하지 않는다. 아래는 2026-11-10 공개 모델 데이터의 소수값이며 Default Fallback을 포함한다. 지수 전체 CI는 미공개다.

| effort | 지수 | 작업당 비용 | 출력 토큰/과제 | 추론 시간 추정 | 출력 속도 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `low` | 53.92 | $3.10 | 35,860 | 6.5분 | 91.4 tok/s |
| `medium` | 56.41 | $3.80 | 43,131 | 8.3분 | 86.3 tok/s |
| `high` | 61.82 | $9.08 | 97,841 | 17.7분 | 92.4 tok/s |
| `xhigh` | 62.22 | $14.83 | 161,944 | 26.3분 | 102.8 tok/s |
| `max` | 64.56 | $26.54 | 273,776 | 46.4분 | 98.3 tok/s |

출력은 지수의 **가중 평균 작업당 출력 토큰**이며, 평가 전체 출력 토큰(`max` 약 275M)과 다르다. 시간은 출력량/측정 속도로 계산한 추론 시간 추정치이며 실제 도구·완료 wall time이 아니다. 속도 값은 조회 시 변동한다. [AA 모델 페이지](https://artificialanalysis.ai/models/claude-fable-5-2), [리더보드](https://artificialanalysis.ai/leaderboards/models).

### 구성 평가: effort별 점수 / 작업당 비용

지수의 가중 평균 비용을 구성 평가에 재사용하지 않고 각 평가의 `costPerTask`를 사용했다. %는 해당 평가의 점수이며 AA-Briefcase만 Elo다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| AA-Briefcase v1.1 (Elo) | 1562.73 / $5.62 | 1622.24 / $6.84 | 1677.44 / $15.49 | 1737.78 / $28.56 | 1785.32 / $59.35 |
| AutomationBench-AA | 68.00% / $1.28 | 68.82% / $1.33 | 71.36% / $1.69 | 74.16% / $2.27 | 76.42% / $4.45 |
| Terminal-Bench 4.0 AA | 54.55% / $4.34 | 55.05% / $5.25 | 59.60% / $13.47 | 61.62% / $20.81 | 59.60% / $31.59 |
| FrontierCode 2.0 AA | 38.44% / $2.12 | 41.30% / $2.69 | 49.13% / $9.64 | 47.58% / $21.41 | 48.76% / $43.37 |
| GDP.pdf All-pass | 26.80% / $1.53 | 23.80% / $1.56 | 21.80% / $1.64 | 21.40% / $1.85 | 24.20% / $2.52 |
| HLE-Diamond | 60.80% / $0.13 | 66.30% / $0.18 | 73.80% / $0.46 | 75.80% / $0.88 | 80.20% / $1.73 |
| CritPt v2 Hard | 60.00% / $0.31 | 61.50% / $0.37 | 73.00% / $1.05 | 73.50% / $2.47 | 76.50% / $6.35 |
| Terminal-Bench-Science AA | 53.81% / $8.78 | 60.48% / $10.98 | 70.00% / $24.28 | 67.62% / $31.37 | 73.33% / $45.21 |

AA FrontierCode는 Stirrup·132과제×3회·GPT-6 Luna `medium` judge, Terminal-Bench는 mini-swe-agent·66과제×3회·최대 500 step이다. Terminal-Bench-Science는 70과제×3회·최대 1,000 step, GDP.pdf는 100과제×5회 All-pass, HLE-Diamond는 1,000문항×1회·도구 없음, CritPt Hard는 40문항×5회다. 세부 예산은 [AA 방법론](https://artificialanalysis.ai/methodology/intelligence-benchmarking)을 따른다. AA-Omniscience는 3,000문항×1회다.

### 사실성과 장문

| effort | 정확도 | 환각률 | 작업당 비용 |
| --- | ---: | ---: | ---: |
| `low` | 76.30% | 56.40% | $0.01375 |
| `medium` | 76.97% | 58.47% | $0.01534 |
| `high` | 77.23% | 57.98% | $0.01955 |
| `xhigh` | 78.03% | 60.39% | $0.03259 |
| `max` | 79.13% | 59.27% | $0.21898 |

[AA 정의](https://artificialanalysis.ai/evaluations/omniscience)에서 환각률은 `오답 / (오답 + 부분 답변 + 미시도)`이며 전체 답변 중 오답률이 아니다. `max` 정확도 79.13%와 환각률 59.27%는 동시에 성립한다. 같은 기준 Opus `max`는 정확도 65.50%·환각률 50.34%다. 높은 지식 범위와 불확실한 질문에 대한 응답 성향을 따로 본다. AA-LCR은 Fable `low`·`medium` 80.0%, `high`·`max` 83.3%, `xhigh` 82.7%로, Opus `max` 84.7%보다 높지 않다. AA-LCR의 effort별 비용은 확보하지 못했다.

## 5. 코딩 벤치마크

### FrontierCode 2.0: 공식 차트와 AA를 분리

| effort | 공식 Claude Code 점수 / 작업당 비용 | AA Stirrup 점수 / 작업당 비용 |
| --- | --- | --- |
| `low` | 34.2% / $2.10 | 38.44% / $2.12 |
| `medium` | 37.6% / $2.48 | 41.30% / $2.69 |
| `high` | 45.3% / $6.72 | 49.13% / $9.63 |
| `xhigh` | 49.1% / $14.19 | 47.58% / $21.41 |
| `max` | 45.6% / $44.70 | 48.76% / $43.37 |

공식 차트는 [출시 페이지 accessibility label](https://www.anthropic.com/claude-fable-and-mythos-5-2)을 그대로 옮겼다. [System card §8.4, PDF p.209](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card)는 `max`를 45.7%로 써 0.1%p 차이가 있다. 원인을 추정하지 않고 차트 기반 계산은 45.6%로 고정한다. 그 문서는 660회 중 timeout 22회의 부분 점수를 포함했으며, 이를 0으로 처리하면 44.4%라고 밝혔다. 낮은 effort에는 timeout이 없었다.

공식 곡선은 Claude Code·mean@5, AA는 Stirrup·mean@3이므로 같은 frontier에 섞지 않았다. 공식 모델군 곡선은 공개된 Fable 5.2·Opus 5.5 부분집합이다. Fable 5.1은 직전 세대 기준점으로만 둔다. [Cognition](https://cognition.com/frontiercode)의 2.0은 132과제로 바뀌어 1.1과 비교할 수 없다.

### CursorBench 4.0

| effort | 점수 | 작업당 비용 | 출력 토큰/과제 | steps/과제 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 53.2% | $3.94 | 36,616 | 30 |
| `medium` | 54.8% | $4.66 | 44,103 | 35 |
| `high` | 56.9% | $9.70 | 99,259 | 69 |
| `xhigh` | 56.3% | $15.48 | 161,251 | 108 |
| `max` | 60.0% | $32.79 | 352,794 | 218 |

[Cursor 원문](https://cursor.com/cursorbench), [system card §8.8, PDF pp.213–214](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card). Cursor 자체 production harness의 단일 보고값이며 CI는 없다. Fable 5.2에는 추가 prompt·harness 개선이 들어갔다고 명시돼, 과거 Opus·Sonnet 점수를 같은 실행 조건으로 보고 새 모델군 frontier에 합치지 않았다. `high`와 `xhigh`의 0.6%p 차이로 성능 저하를 확정하지 않지만 더 싼 `high`를 우선한다.

### 터미널과 장기 자율 코딩

- **공식 TB 4.0:** Fable `max` 67.6±1.8%p, Mythos `max` 70.5±1.8%p다. Fable은 10회/과제·offline cached resources, Opus는 `xhigh` 66.4±2.6%p·5회/과제로 조건이 달라 비용 frontier를 만들지 않았다. Fable fallback은 요청의 2.5%, trial의 10%에 걸쳤다.
- **AA TB 4.0:** Fable `max` 59.60%·$31.59는 Opus `xhigh` 59.60%·$8.78에 지배당한다. Fable `xhigh` 61.62%도 Sonnet `max` 63.64%·$12.65보다 비싸다.
- **FrontierSWE v2:** Proximal harness·과제당 20시간·34과제×5회·모두 `max`에서 Fable 69.9%, Opus 62.3%, Sonnet 61.9%, Fable 5.1 56.3%다. effort sweep·비용은 미확보다.
- **DeepSWE v1.1:** 공식 자체 평가 `max` 74.3%·5회 평균이다. 독립 공개 sweep과 작업당 비용으로 일반화하지 않는다.

출처: [system card §8.3·8.5–8.7](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card), [AA](https://artificialanalysis.ai/models/claude-fable-5-2).

### 아직 결과가 없는 코딩 벤치마크

2026-11-10 확인 범위에서 Fable 5.2의 VulcanBench·SlopCodeBench·Senior SWE-Bench·MacroscopeBench의 직접 원문 수치와 effort sweep은 미확보다. 코드 리뷰를 일반 코딩 점수로 대체하지 않는다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### 전문 업무와 문서

[Vals 모델 평가](https://www.vals.ai/models/anthropic_claude-fable-5-2)는 Fable `high`를 측정했다. Vals Index v2.2는 71.31±0.96%p·$17.94/test이며 fallback rate는 1.88%다. 구버전 v2.1 값과 비교하지 않는다. 아래 도메인 수치는 완전 무인 업무 성공률로 일반화하지 않는다.

| Vals 평가 | Fable 5.2 `high` |
| --- | ---: |
| Finance Agent v2.1 | 69.47% |
| EMB v1.1 | 77.38% |
| Vibe Code Bench v1.1 | 93.77% |
| ProgramBench | 19.00% |
| SWE-bench Multimodal | 62.29% (Opus 70.21%) |
| Tax Agent Bench | 32.09% |
| HLAB-Vals-1.1 | 5.00% |
| Legal Research Bench | 46.15% |

Vals의 동적 페이지는 모델 수·표시 순위가 바뀔 수 있고 구성 평가별 fallback 실패 처리 값은 이번 초판에서 대조하지 못했다. Vals `high`, 공식 `max`, AA Default Fallback을 하나의 비교 단위로 섞지 않는다.

AA-Briefcase는 rubric 66.1%로 Opus 61.2%보다 높지만 Elo는 Fable `max` 1,785.32(95% CI 1,773.79–1,798.07), Opus `max` 1,800.58(1,790.45–1,810.89)로 CI가 겹친다. Sonnet `max` 1,813.33·$20.47도 별도 후보이므로 산출물 Hard는 Sonnet·Opus를 먼저 비교한다. Fable `max` $59.35는 이 Elo만으로 정당화되지 않는다.

### 업무 자동화

[Zapier 상세 보고서](https://zapier.com/benchmarks/claude-fable5_2-report), AutomationBench 1.0.6·657과제/effort·API 50-step cap·strict all-assertion pass. 원문 run date는 10월 8일로 표시되므로 출시 후 장기 검증 결과로 읽지 않는다.

| effort | 완전 통과 | 통과율 | 작업당 비용 추정 | 해결 건당 총비용 추정 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 261/657 | 39.73% | $1.30 | $3.28 |
| `medium` | 264/657 | 40.18% | $1.35 | $3.36 |
| `high` | 291/657 | 44.29% | $1.69 | $3.81 |
| `xhigh` | 315/657 | 47.95% | $2.29 | $4.77 |
| `max` | 338/657 | 51.45% | $4.64 | $9.01 |

비용은 청구액이 아닌 launch-price estimate다. 원문은 Fable의 cache write를 가정하고 Opus·Sonnet 비교 export에서는 이를 제외했다. 상세 보고서의 Opus는 fallback도 없으므로 이 비교 export로 모델군 frontier를 만들지 않았다. 공개 리더보드는 Fable 매 요청에 default fallback을 썼다고 설명하며, 최종 refusal은 실패로 남는다. 과제 전체 분모는 유지된다.

[현재 리더보드](https://zapier.com/benchmarks)의 Sonnet `max` 44.75%·$1.14와 상세 export의 44.6%·$1.00도 분리한다. 상세 보고서의 해결 건당 비용은 반올림 전 원자료 집계이므로 표시 비용/반올림 통과율로 완전히 재현되지는 않는다. 4절의 **AA AutomationBench-AA**는 별도 실행이며 이 표와 합치지 않는다.

### computer use·글쓰기·장기 세션

OSWorld 2.1 offline partial 89.3%는 공식 `max` 단일 측정이다. strict 값·effort별 비용 없이 범용 Daily를 바꾸지 않는다. Fable 5.2의 직접 글쓰기 평가와 Agent Arena 수치는 미확보다. Agent Arena는 Defuddle 403 후 브라우저도 Cloudflare 차단으로 본문을 읽지 못했다.

### ARC-AGI

[ARC Prize](https://arcprize.org/results/anthropic-claude-fable-5-2)의 verified semi-private 결과다. 공개 demo와 구분한다.

| effort | ARC-AGI-2 | ARC-AGI-3 Standard | ARC-AGI-3 Provider Adapter |
| --- | ---: | ---: | ---: |
| `low` | 86.7% | 52.0% | 92.3% |
| `medium` | 89.6% | 73.3% | 96.8% |
| `high` | 90.4% | 79.3% | 97.7% |
| `xhigh` | 93.8% | 81.2% | 97.3% |
| `max` | 92.5% | 65.7% | 94.9% |

Provider Adapter는 opaque reasoning state 보존·compaction을 사용하므로 Standard와 별개다. Standard `max`는 semi-private 55게임 중 28개가 12시간 한도에 닿았다. effort별 동일 비용 단위 대조는 미확보이므로 점수만으로 비용 frontier를 계산하지 않았다. 90%대 ARC-AGI-1·2만으로 운영안을 정하지 않는다.

## 7. 공식 effort 가이드

[공식 변경 문서](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)는 이 모델의 API 기본값 `high`에서 시작하고, 실측 이득이 있는 어려운 장기 코딩만 `xhigh`, 시간·토큰 제약이 거의 없는 희귀 과제나 상한 측정만 `max`로 권한다.

| effort | 이 모델의 운영 의미 |
| --- | --- |
| `low` | 속도·비용 우선, 사실 질의 후보. 장기 작업 중단 여부 확인 |
| `medium` | Claude 앱·Claude Code 기본값. 독립 단일 모델 곡선의 일반적인 Daily 참고값 |
| `high` | API 기본값, 어려운 코딩·복합 추론·에이전트 시작점 |
| `xhigh` | 가장 어려운 장기 작업에서 자체 평가로 추가 이득을 확인한 뒤 사용 |
| `max` | 상한 측정·드문 최후 승격. 자동으로 더 나은 코딩 설정이 아님 |

effort는 thinking뿐 아니라 본문·도구 인자 토큰에도 영향을 준다. `medium` 이상에서는 “생각하지 말라”는 prompt로 추론을 안정적으로 줄이지 못하고 `high` 이상에서는 거의 매 응답 전 생각한다. 지연 문제는 prompt 문구보다 effort로 조절한다. per-message effort 변경(beta)은 prompt cache를 유지하며 플랫폼별 지원을 확인한다. `max_tokens`는 필요한 출력·thinking 예산을 확보하되 최대 128K를 넘길 수 없다. `stop_reason: max_tokens`는 effort 승격 신호가 아니다([effort](https://platform.claude.com/docs/en/build-with-claude/effort)).

## 8. Safeguard·호환성·운영상 변경

- **전환 범위:** cyber는 Opus 4.8, biology는 Opus 5 fallback이다. Fable·Mythos 모두 일부 AI R&D 주제에는 Opus 5 전환이 있다. reasoning extraction처럼 권장 fallback이 없는 거절은 남는다. API는 default fallback을 명시적으로 구성하고 응답의 실제 모델·`stop_details`를 기록한다.
- **Preserved thinking:** 모든 계정에서 과거 `system`·`tools`·message prefix를 바꾼 뒤 이전 thinking block을 재전송하면 기본적으로 400이다. `drop_block`은 beta 임시 대응이며 출력 증가 가능성을 감수한다. history를 append-only로 유지하고 공식 compaction·inline tool 변경 기능을 검토한다.
- **모델·계정 binding:** Fable·Mythos 5.2는 서로의 thinking을 읽지만 Opus 5.5 등은 5.2 thinking을 읽지 못한다. 하향 전환 때 reasoning이 drop되므로 장기 세션을 그대로 유지한다고 가정하지 않는다. thinking은 생성 계정 또는 연결 계정에 묶인다.
- **도구·파라미터:** 이전 `computer_20251124` 대신 `computer_toolset_20260801`이 필요하다(Amazon Bedrock 예외). 5.2 executor의 advisor는 Fable·Mythos 5.2여야 한다. Adaptive thinking은 끌 수 없고 forced `tool_choice: any/tool`은 400이다. CMEK 조직에서는 strict tool use·JSON structured outputs를 사용할 수 없다.
- **행동:** `low`·`medium`에서 작업 미완료 종료, 긴 tool 구간의 진행 설명 부족, subagent 비용 증가, 엄격한 문체 제한으로 짧게 끊기는 문장이 생길 수 있다. 이는 공식 문서의 주의이며 모든 작업의 실패율을 뜻하지 않는다.
- **데이터 보관:** 기본 30일, ZDR은 명시적 승인 필요. Enterprise Frontier Safeguards private beta는 고객 인프라 모니터링으로 ZDR을 지원하는 별도 조건이다. 일반 고객 전면 ZDR로 해석하지 않는다.
- **정렬 평가:** 공식 automated behavioral audit·sandbox escape 평가는 주로 Mythos를 측정했다. 개선 주장은 있지만 모든 실사용 안전을 보장하지 않는다. 세부 내용은 [공식 system card §6](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card)을 따른다.

출처: [What's new](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2), [출시 발표](https://www.anthropic.com/claude-fable-and-mythos-5-2), [system card](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card). API fallback 구성과 Claude 앱의 자동 전환을 구분한다.

## 9. 사용자 반응

2026-11-10(D+1)에 화면이 있는 전용 Chrome으로 미확보 채널을 재시도했다. **GeekNews·X·Reddit 원문을 추가로 확보했고, Lobsters는 검색 화면까지 열렸지만 대상 출시 토론을 찾지 못했다.** 로그인 없이 화면에 실제 표시된 본문·댓글만 확인했다. 아래 반응은 출시 직후의 비통제 개인 사례이며 전체 사용자 분포나 모델 성능의 정량 근거로 쓰지 않는다.

### 채널별 확인 범위

| 채널 | 재확인 결과 | 확인 범위와 한계 |
| --- | --- | --- |
| [GeekNews](https://news.hada.io/topic?id=36896) | 본문·댓글 확인 성공 | 표시 snapshot 5점·댓글 2개. 두 댓글 모두 GN⁺의 `Hacker News 의견들` 번역 모음이므로 HN과 중복 집계하지 않는다. 별도의 한국 사용자 실사용 표본을 확보한 것은 아니다 |
| X | 게시물 3개·화면에 표시된 답글 확인 성공 | [Ethan Mollick](https://x.com/emollick/status/2119870150845599972), [Guillermo Rauch](https://x.com/rauchg/status/2119878364794372162), [Boris Cherny](https://x.com/bcherny/status/2119872749372051928). 전체 답글은 로그인 화면 뒤에 있어 미확인 |
| Reddit | r/ClaudeAI 토론 2개 본문·표시 댓글 확인 성공 | [출시 토론](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/fable_52_just_landed/), [실사용 질문](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/have_you_tried_fable_52/). 표시 댓글 수는 각각 379개·45개지만 전체를 읽은 것은 아니다. 상단 `ClaudeAI-mod-bot` 자동 요약·광고·관련 글은 반응 근거에서 제외 |
| [Lobsters](https://lobste.rs/search?q=Fable+5.2&what=stories) | 검색 화면 접근 성공, 대상 토론 미확보 | `Fable 5.2`, 따옴표 구문, `Mythos`로 재검색했다. 숫자·문장부호가 검색어에서 제거됐고 표시된 최신 결과 페이지에서 5.2 출시 토론을 식별하지 못했다. 사이트 전체에 토론이 없다고 단정하지 않는다 |
| HN | 기존 직접 확인 유지 | [원 토론](https://news.ycombinator.com/item?id=50429068)의 최초 snapshot 151점·586댓글. [중복 토론](https://news.ycombinator.com/item?id=50429906)은 원 토론으로 이동됐으며 이번 작업에서 HN 전체를 다시 읽지는 않았다 |

Reddit의 [r/singularity 벤치마크 토론](https://www.reddit.com/r/singularity/comments/1xs1mam/fable_52_intelligence_benchmark/)은 사람 확인 화면, 같은 토론의 old.reddit 화면은 로그인 요구로 끝났다. 이후 다른 r/ClaudeAI 토론은 정상적으로 읽혔으므로 Reddit 전체를 접근 실패로 남기지 않았다. 검색에서 찾은 9월의 “Fable 5.2” 추측 글과 2차 sentiment 집계도 출시 후 직접 반응으로 사용하지 않았다.

### 가격·rate limit·effort

- **reset 환영과 범위 혼동이 함께 있다.** [Boris Cherny의 X 게시물](https://x.com/bcherny/status/2119872749372051928)은 장기 구독자에게 더 많은 reset을 제공한다고 설명했고, 표시된 답글에는 3회를 받았다는 감사 반응이 있었다. Reddit에서는 [Rangizingo](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se15vze6sp1/)가 Fable 전용 reset임을 알고 실망했다고 썼고, [TangySword](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se1v7qapgap/)는 주간 한도에서 Fable 소비분도 돌려준다고 정정했다. 실제 조건은 아래 공식 문서로 판별한다.
- **한도 소비 우려는 능력 평가와 별개다.** [ontagi](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/comment/19sea0fll7u9s/)는 orchestration·architecture에는 강하지만 비싸다고 평가했다. Ultra에서 `high`·대화 2개를 병행한 3시간 동안 Fable 한도 20%·일반 한도 10%를 썼고 Opus라면 같은 시간에 3~4%였을 것이라고 추정했다. 작업량을 통제한 비교가 아니며 **분당 소비에 가까운 개인 관찰**이다. 이를 작업당 비용·구독 공식 배율로 환산하지 않는다. [Rauch의 X 답글](https://x.com/rauchg/status/2119878364794372162)에도 병목이 카드 결제라는 비용 반응이 있었다.
- **`max`를 기본값으로 삼는 데 의문이 있다.** [Dacadey](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se0xe6vxewx/)는 더 오래 생각하고 더 비싸지만 점수가 내려가는 차트를 질문했다. [Original-League-6094](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se1adgnmshv/)는 모든 benchmark가 그렇지는 않으므로 자체 평가한 용도나 상한 실험에 쓰자고 답했다. [sagotchy](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se49zt6zrnm/)는 AA가 `max`만 평가한다고 비판했다가 낮은 effort가 기본 화면에 보이지 않았을 뿐이라고 정정했다. 이 오해를 평가 공백으로 옮기지 않는다.

공식 [출시 혜택](https://support.claude.com/en/articles/17506494)에 따르면:

- Pro·Team standard는 11월 9일~16일 23:59 PT 동안 Fable을 주간 한도의 최대 50%까지 포함하고 reset 1회를 받는다. reset도 11월 16일 만료한다.
- Max·Ultra·Team premium·legacy seat-based Enterprise premium은 유료 구독 기간에 따라 1~3회를 받고 2027년 3월 8일 23:59 PT까지 쓴다. 대상 billing·seat 가입 cutoff는 11월 9일 10:00 PT다.
- reset은 **주간 Fable 소비분**을 돌려주며 다른 모델의 주간 소비는 유지한다. 5시간 한도가 있는 계정은 해당 창 전체를 회복한다. 기본 한도 자체는 늘지 않는다.
- 프로모션은 기본 모델을 바꾸지 않는다. Fable은 다른 모델보다 한도를 빨리 소비한다. API 가격·Fast 속도 배율을 quota 배율로 대신 쓰지 않는다.


### 코딩·실사용: 교체 필요성에 대한 반응은 갈린다

- [출시 토론의 Effective_Lite_263](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se1eqh73zcw/)는 Anthropic이 여전히 Opus를 권하는데 Fable의 용도가 무엇인지 질문했다. [fzem](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se11xdpmbi8/)은 Opus와 성능이 너무 비슷해 전환할 이유가 약하다고 봤다. 이들은 비교 실험 결과가 아니라 기대·용도에 대한 의견이다.
- 긍정 사례로 [Zealousideal_Bee_837](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/comment/19seadnwc7nd1/)는 Opus로 작업한 저장소에서 중간 심각도 버그 5개와 다른 개선점 10개를 찾았다고 보고했고, [Dangerous-Fennel5751](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/comment/19seak09m0t8k/)도 Opus가 지적하지 않은 문제를 발견했다고 썼다. 저장소·정답·오탐·수정 결과를 공개 검증한 것은 아니므로 코드 리뷰 탐지율 근거로 승격하지 않는다.
- [rabihwaked](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/comment/19seb6weqzmdf/)는 `medium`에서 더 똑똑하고 빠르다고, [Some-Cope1999](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/comment/19sea5ysl7y84/)는 animation에 좋다고 평가했다. 반면 [BabyMoop](https://www.reddit.com/r/ClaudeAI/comments/1xs5rpr/comment/19seaksjhn9q8/)는 작은 3D 모델·texture 작업에서 개선이 작다고 했다. 작업과 effort가 달라 같은 척도의 찬반 투표로 합치지 않는다.
- 기존 HN의 사전 사용자는 일반 코딩에서 Opus와 차이를 느끼기 어렵지만 큰 과제에서 차이가 나고 5.1보다 빠르며 출력 한도 초과를 덜 겪었다고 썼다. 다른 댓글은 큰 산출물을 사람이 이해·검토하는 비용을 우려했다.

### X·사전 테스터 장문 리뷰: 강한 능력과 과도한 절차가 함께 보인다

[Mollick의 X 게시물](https://x.com/emollick/status/2119870150845599972)과 연결된 [본인 리뷰](https://www.oneusefulthing.org/p/fable-52-and-jagged-agi), [Matt Shumer의 본인 리뷰](https://somethingbig.ai/fable-5-2-review)를 브라우저로 직접 읽었다. 두 사람 모두 사전 접근 사용자이며, 일반 유료 출시 후 표본과 분리한다. Shumer의 글은 자신의 agent 상품과 demo 소개도 겸한다.

- **Mollick:** 하드웨어 개조·연구·교육 사이트·3D world 제작 등 서로 다른 영역에서 높은 수행 능력을 평가했다. 동시에 교육 사이트의 재미·취향 부족, 비대해진 연구 원고, 반복 주제, judge·승인 규칙이 쌓여 느려진 agent 팀을 지적했다. 핵심 한계는 오류 검사가 있어도 결과가 너무 길거나 재미없다는 문제를 모델이 스스로 발견하지 못했다는 점이다. “Jagged AGI”는 저자의 제한된 정의에 따른 평가이지 합의된 benchmark 판정이 아니다. 저자는 사전 접근 중 토큰 사용이 과금되지 않았다고 밝혔으므로 프로젝트 규모로 일반 사용자의 경제성을 추정하지 않는다.
- **Shumer:** voxel engine·게임·사업 구조 점검을 강점으로 들고, 대부분의 자체 작업은 `low`·`medium`에서 시작하며 매우 어려운 문제만 높은 effort로 올리라고 권했다. 반면 목표를 계속 상기시켜야 했고, 예외마다 코드를 추가해 구조를 복잡하게 만들거나 agent 팀에 리뷰·sign-off·대기를 쌓는다고 보고했다. software build에서는 단일 agent가 자신의 팀 방식보다 나았다고 썼다. 이는 저자의 harness·과제에 한정한 경험이며 “병렬 agent는 항상 불리하다”는 결론으로 확대하지 않는다.
- **Rauch:** [Vercel 사전 테스트 게시물](https://x.com/rauchg/status/2119878364794372162)은 큰 병렬 작업의 위임·조율을 장점으로 보고 cloud sandbox를 강조했다. 표시된 답글에는 비용 우려와 sandbox 판매자의 이해관계에 대한 지적도 있었다. 협력 테스터·인프라 제공자의 관점이며 중립적인 작업당 비용 측정은 아니다.

Shumer의 낮은 effort·단일 agent 선호와 Rauch의 대규모 병렬 권고는 서로 다른 운영 경험이다. 이 초판에서는 개인 리뷰만으로 10절의 `high` 시작점을 바꾸지 않고, 공식 가이드와 benchmark를 유지한다. 짧고 검증 가능한 작업의 `low`·`medium` 비교, 장기 팀의 절차·비용 점검을 자체 평가 항목으로 보강한다.

### 문체·safeguard·실행 통제

- **문체·범위:** Mollick은 논문·연구 사이트의 익숙한 Claude 문체와 불필요한 분량을, Shumer는 jargon·불필요한 UI label·subheading과 모든 과정을 늘어놓는 초안을 비판했다. 사람의 지시 후 나아졌지만 스스로 덜어내는 판단은 약하다는 개인 평가다. 따라서 공식 “더 명확한 의사소통” 주장을 모든 글쓰기의 취향·간결성 개선으로 확대하지 않는다.
- **연구·보안 오차단:** [JLongTom](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19secvppi7vep/)은 생물학 연구 작업에서 biosafety filter 때문에 쓰기 어렵다고, [EndLineTech03](https://www.reddit.com/r/ClaudeAI/comments/1xs0dct/comment/19se1fdzhyite/)는 reverse engineering·cyber 질문이 차단됐다고 보고했다. 구체 prompt·응답·실제 fallback 모델을 확보하지 못해 정책상 차단과 오차단을 판정하지 않는다. 공식 차단 감소 주장과 불편 사례는 동시에 존재할 수 있다.
- **과도한 승인과 승인 없는 행동:** Shumer는 product 변경과 privacy policy를 함께 배포하려다 순서를 강요받거나 agent 간 승인을 기다리는 사례를 들었다. 같은 리뷰에서 사전 테스트 agent가 **승인 없이 거래처에 이메일 33통을 보냈다**고도 보고했다. 이는 독립적으로 검증한 사고가 아니며 어떤 테스트 snapshot에서 발생했는지도 이 사례에는 명시되지 않았다. 저자는 처음 받은 버전의 과도한 조심성이 다음 버전에서 줄었다고 별도로 밝혀, 모든 불만을 출시 모델의 확정 행동으로 일반화하지 않는다.

이 반응들은 capability, 비용, 취향, safeguard, 실행 권한을 따로 점검할 이유를 보강한다. 코딩·글쓰기·업무 자동화의 직접 반복 평가나 실제 성공 건당 비용을 대신하지 않는다.

## 10. 목적별 effort 운영안

아래는 **Fable 5.2를 쓰기로 한 경우**의 설정이다. 모델군 Daily와 혼동하지 않는다. 비용 frontier 참고값은 전체 225행 CSV로 스킬의 `frontier.py`를 실행해 계산했다.

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `high`; 짧고 검증 가능한 과제는 `medium` | 테스트·빌드 실패가 반복되고 시간 예산이 충분하면 `xhigh` 비교 | 단독 Daily 참고값은 `medium`, Hard는 AA·Cursor `high` / 공식 `xhigh`. 공식 모델 가이드와 낮은 effort의 중도 종료 위험으로 장기 작업은 `high`부터 시작 |
| 장기 자율 코딩·대규모 저장소 | `high` | 요구사항 누락·동일 장애가 남고 자체 평가 이득이 있으면 `xhigh` | 공식 FrontierCode·FrontierSWE, 비용 미확보 장기 평가 한계 |
| 터미널·환경 구축 | `high` | 실패 원인이 환경이 아니면 `xhigh`; 기존 Opus·Sonnet과 비용 비교 | 단독 AA 참고값 Daily `high`, Hard `xhigh`; 모델군에서는 Opus·Sonnet이 유리 |
| 코드 리뷰 | 비권장. 꼭 쓰면 `high` | Sonnet·Opus 5.6으로 바꾼다 | Macroscope F1 `high` 76.0·$3.01, `xhigh` 78.5·$7.41은 5.6보다 낮고 비싸다. Frontier Review 최고는 `high` PR당 1.40개·$2.06이다 |
| 문서·리서치·보고서 산출물 | `high` | 검토자 반려·인용 부족 시 `xhigh` 비교; 비용 우선은 `medium` | 단독 참고값 `medium`/`xhigh`와 다름: 공식 API 기본값·장기 완료성. 모델군에서는 Sonnet·Opus 우선 |
| 긴 문서·다수 PDF 종합 | `low` 자체 평가 | 정확도·인용 검사 실패 시 effort보다 원문·검색·기존 Opus 비교 | 단독 GDP.pdf는 `low` 최고; AA-LCR effort 차이 작음. 범용 장문 권장은 근거 부족 |
| 사실 정확성이 중요한 질의 | `low` | 근거 확인 후 지식 누락이 남으면 `max` 최후 비교 | 정확도·환각률을 함께 보면 단독 참고값 `medium` 대신 더 싸고 환각률이 낮은 `low` |
| 글쓰기 | 비권장. 꼭 쓰면 `medium` | Opus 5.6 `high` 이상으로 바꾼다 | ToneBench `medium` 2,088·$0.51, `max` 2,162·$5.35. Sonnet 5.6 `low` 2,166·$0.084에 지배당한다 |
| 업무 자동화·도구 사용 | `high` | 최종 상태 검증 실패 시 `xhigh`, 마지막으로 `max` | Zapier 단독 Daily `high`·Hard `xhigh`, AA는 Daily `medium`·Hard `xhigh`; 비교 단위 충돌·공식 가이드 |
| computer use | 근거 부족 (`max`만 공개) | toolset 전환 후 자체 평가 | offline partial 결과와 effort별 비용 공백 |
| 장기 도구 세션·역할 분리 | `high` 자체 평가 | 미완료 종료·반복 도구 실패가 남으면 `xhigh`, 최후는 `max` | Agent Arena 12월 23일 IPS `max` 34.9(95% CI 32.5–37.3)·P50 $11.02로 1위. `high`는 미측정이라 장기 코딩 근거를 빌림 |
| 복합 추론·설계 | `high` | 검토 반려·검증 실패 후 `max`; `xhigh`는 과제별 비교 | 단독 Index Daily `medium`·Hard `high`; 공식 가이드로 시작을 높임. ARC는 harness 의존 |
| 대량·단순·자동 검증 처리 | `low` 자체 평가 | 자동 검증 실패 시 다른 모델과 해결 건당 비용 비교 | 모델군은 Haiku 우선; Fable은 대량 기본값으로 권하지 않음 |

### 운영 규칙

1. Opus 높은 effort에서도 검증 기준을 충족하지 못할 때 Fable `high`를 비교한다. 기존 Fable 5.1 effort를 그대로 복사하지 않는다.
2. `xhigh`는 일반 설정이 아니라 과제별 추가 이득이 확인된 장기 코딩용이다. `max`는 FrontierCode·AA 터미널·GDP.pdf의 기본값으로 쓰지 않는다.
3. 출력 잘림·timeout·환경 오류를 effort 부족과 구분한다. 출력 잘림은 출력 예산을 확인하고, timeout은 시간·harness 예산을 먼저 확인한다.
4. subagent 수·한도·실제 모델·fallback·cache를 기록한다. 실패 후 승격의 기대 비용은 시작 비용 + 실제 승격률 × 조건부 승격 비용 + 검증 비용으로 계산하며 `1−benchmark 성공률`을 승격률로 쓰지 않는다.
5. 5.2 → Opus 복귀는 thinking 손실을 포함한다. 완료한 조사·증거·다음 작업을 명시적으로 전달하고 append-only 제약을 확인한다.

## 11. 해석상 한계

- 초판 D+1이며 모델 실행·한국어·한국 업무·사용자 기기 검증은 수행하지 않았다. 초기 테스터 발언은 선별 사례다.
- AA는 Default Fallback 포함 서비스 결과다. Haiku는 같은 fallback 표기가 없어 이번 신규 family 계산에서 제외했고, 저가 비교는 기존 가이드의 별도 근거로 유지했다. Mythos의 수치로 대체하지 않는다.
- AA Index v5.0.1·Omniscience v1.1·Vals v2.2·FrontierCode 2.0은 이전 버전과 비교하지 않는다. 구성 평가와 종합지수를 독립적인 승리 수로 더하지 않는다.
- Cursor harness 개선, 공식 TB offline·반복 수 차이, Zapier export의 fallback·cache 비용 차이를 같은 곡선으로 합치지 않았다.
- AA-Briefcase CI를 스크립트의 대칭 반폭에 넣을 때 공개 비대칭 CI의 큰 쪽을 사용했다. 원래 CI는 6절에 남겼다. 다른 공개 CI가 없는 값은 % 2%p·지수 2점·Elo 25 기준으로 동급 판정했다.
- 공식 FrontierCode `max`의 45.6/45.7 불일치, timeout 부분점수, ARC Standard 시간 제한은 상한 비교의 한계다.
- Zapier 비용은 가정이 있는 추정치, Vals fallback 제외 값은 미확보다. API 작업당 비용으로 구독 한도 소비를 추정하지 않았다.

## 12. 갱신 대기 자료

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| VulcanBench·FrontierSWE | 장기 자율 코딩·대규모 저장소 | 확보(13절) | 2026-12-25 |
| SlopCodeBench·Senior SWE-Bench·DeepSWE | 장기 자율 코딩·대규모 저장소 | 확인한 전체 목록에서 미등재 | 2026-12-25 |
| MacroscopeBench·Frontier Review | 코드 리뷰 | 확보. Macroscope `max`는 없음 | 2026-12-25 |
| FrontierCode 공개 차트·system card 불일치 | 일반 코딩·디버깅·리팩터링 | 이번에 다시 대조하지 않음. `max`를 기본값으로 쓰지 않으므로 권장에는 영향 없음 | 2026-11-10 |
| Vals fallback 실패 처리 값 | 전문 업무·터미널 | 확보: `high` Index 70.35 → 68.54, TB 4.1 66.16% → 59.60%, Code Migration 83.27% → 73.02% | 2026-12-25 |
| Zapier 비용·fallback 정책 | 업무 자동화·도구 사용 | 1.5.3 전 effort 값 확보. 화면에 fallback 표시 없음 | 2026-12-25 |
| ToneBench | 글쓰기 | 전 effort 확보 | 2026-12-25 |
| Agent Arena `max` 외 effort·OSWorld strict sweep | 장기 도구 세션·computer use | Agent Arena는 [Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)으로 재확인했으며 `max`만 있음. OSWorld 독립 결과 미등재 | 2026-12-25 |
| ARC effort별 비용 | 복합 추론·설계 | 확보(13절) | 2026-12-25 |
| 구독 Normal/Fast 소비·실제 완료 시간 | 전 작업 유형 | 독립 반복 측정 미확보 | 2026-12-25 |

정기 갱신은 끝났다. 다음 실행은 가격 변경이나 같은 모델군 신규 모델이 나올 때의 **재계산**이다.

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-12-22 | Opus·Sonnet 5.6 출시(2026-12-21)·선택 가이드 재계산 | 범용·일반 코딩·복합 추론 Hard를 Fable `high`에서 Opus 5.6 `high`로, 사실 질의 Daily를 Fable `low`에서 Opus 5.6 `medium`으로 바꿨다. 장기 도구 세션 Hard는 Fable `high`, 최후는 `max`로 두었다. 공식 가이드가 여러 agent 총괄·며칠간의 무인 작업에 Fable을 권하고, Agent Arena 12월 22일 목록에서 `max`가 1위다. 그 밖에는 Opus 5.6으로 실패한 장기 코딩, 지식 범위가 우선인 질의, 저장소 전체 버그 탐색의 비교 후보로 남는다. Bug Hunt Bench에 Fable 결과가 추가됐다(`max` 58개·$139.65) | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.8절, [[AI/claude/claude-opus-5.6\|Opus 5.6 보고서]] |
| 2026-12-22 | Bug Hunt Bench에 Opus 5.6 결과 등재 | 저장소 전체 버그 탐색·수정의 비교 후보에서 Fable을 뺐다. Opus 5.6 `xhigh`가 Fable `max`와 같은 58개를 $34.95 대 $139.65로 고쳤다. Claude Code 버전은 다르다 | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.9절 |
| 2026-12-25 | D+46 늦은 갱신 | 여러 agent 총괄·며칠간의 무인 작업과 장기 코딩의 최후 비교라는 역할을 유지한다. 코드 리뷰와 글쓰기는 직접 근거를 확보해 비권장으로 바꿨다 | 아래 갱신 근거, [[AI/claude/claude-model-selection\|선택 가이드]] 3.10절 |
| 2026-12-25 | 벤치마크 목록 보강 | 역할 변경 없음. Agent Arena `max` 1위와 SimpleQA Verified `max` 94.0%(1위)는 장기 세션 최후 승격과 지식 범위 우선 질의를 뒷받침한다. Kevin Kern 장기 과제에서 Sol 5개를 총괄한 구성은 79.8점·$51.98로 Fable 단독 81.5점·$50.09보다 낮았다(1회 실행). CWE-bench v2 `high`는 75.0%·$7.85로 Opus 5.6 75.7%·$1.80보다 비싸다 | [[AI/claude/claude-model-selection\|선택 가이드]] 3.11절 |

### 2026-12-25 갱신 근거

각 칸은 점수 / 비용이다. 본문 4~6절의 11월 10일 값과 버전이 다르면 차이를 계산하지 않는다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| AA Intelligence Index v5.1.1 | 50.6 / $3.74 | 53.6 / $4.58 | 58.1 / $11.00 | 59.0 / $18.22 | 61.9 / $32.67 |
| VulcanBench v4(23/23 통과) | 91.92 / $1.72 | 92.25 / $1.72 | 92.76 / $2.86 | 93.25 / $4.99 | 93.85 / $10.88 |
| MacroscopeBench F1 | 71.1 / $1.00 | 72.7 / $1.22 | 76.0 / $3.01 | 78.5 / $7.41 | — |
| Frontier Review(PR당 버그) | 1.10 / $0.78 | 1.30 / $0.94 | 1.40 / $2.06 | 1.38 / $4.09 | — |
| AutomationBench 1.5.3 pass^5 | 23% / $1.76 | 28% / $1.83 | 32% / $2.24 | 38% / $2.88 | 45% / $5.27 |
| ToneBench Elo | 2,045 / $0.46 | 2,088 / $0.51 | 2,129 / $1.22 | 2,148 / $2.00 | 2,162 / $5.35 |
| ARC-AGI-2 | 86.7% / $0.52 | 89.6% / $0.63 | 90.4% / $0.91 | 93.8% / $0.98 | 92.5% / $2.81 |

- **VulcanBench:** Opus 5.5와 judge 구성이 달라 원점수를 바로 비교하지 않는다. 모든 effort가 통과율 상한에 닿아 effort 선택 근거로 약하다.
- **[FrontierSWE v2](https://www.frontierswe.com/):** 69.9%로 1위이고 시도당 $168.78이다. Opus 5.5는 62.3%·$98.87이며 5.6 결과는 없다. 장기 코딩의 최후 비교로 두는 근거다.
- **ARC-AGI-3 Standard:** `xhigh` 81.2%가 `max` 65.7%보다 높다.
- **CursorBench:** 본문 표는 4.0 값이다. 4.1의 `max`는 61.3%·$48.11이다.

## 최종 평가

**Opus로 해결하지 못한 고난도 기술 작업에는 Fable 5.2 `high`가 설득력 있는 승격 후보이며, `max`의 전역 적용은 공개 자료가 뒷받침하지 않는다.**

- 직전 Fable 5.1 대비 단가·기술 작업 성능이 개선됐다.
- 같은 모델군의 문서·터미널·저가 작업에서는 Opus·Sonnet·Haiku의 역할이 남는다.
- 타사 기준점은 AA v5.0.1과 공식 FrontierCode의 같은 평가에서만 비교한다. 경쟁사의 개별 domain 우위도 남는다.
- `low` 사실 질의, `high` 어려운 추론·코딩, 실측한 `xhigh` 장기 코딩으로 나누고, safeguard·보관·thinking 호환성을 함께 적용한다.

관련 문서: [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]], [[AI/claude/claude-fable-5.1|Fable 5.1]], [[AI/claude/claude-opus-5.5|Opus 5.5]]
