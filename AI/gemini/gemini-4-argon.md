---
title: Gemini 4 Argon 보고서
tags:
  - gemini
  - ai/model
  - ai/benchmark
aliases:
  - Gemini 4 Argon
  - Argon 보고서
---

# Gemini 4 Argon 보고서

#gemini

> [!abstract] TLDR
>
> - **출처:** [Google 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/), [Google 평가 방법론(PDF)](https://deepmind.google/models/evals-methodology/gemini-4-argon), [Artificial Analysis](https://artificialanalysis.ai/models/gemini-4-argon)·[AA 분석](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs)·[AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents), [Vals AI](https://www.vals.ai/models/google_gemini-4-argon), [Zapier](https://zapier.com/benchmarks), [Agent Arena](https://arena.ai/leaderboard/agent), [Epoch AI](https://epoch.ai/models/gemini-4-argon), [Mercor APEX](https://www.mercor.com/apex/), [Andon Labs](https://andonlabs.com/evals/blueprint-bench-2), [Hacker News](https://news.ycombinator.com/item?id=49913571), [ToneBench](https://benchmark.towardsai.com/models/gemini-4-argon-high.html)
> - **원문 기준:** 2026년 9월 30일 발표, 2026년 10월 1일(D+1) 초판, 10월 5~6일 갱신. 2026-10-21에 API GA를 확인했고 2026-11-10에 대기 자료를 재확인했다. 현재 AA Intelligence Index v5.0.1, CursorBench 4.0, FrontierCode 2.0. 이전 v4.3.2·FrontierCode Main/Extended·ARC-AGI-2 결과는 당시 기록이다. 출시 당시 평가와 이후 변경을 분리한다
> - **주제:** Gemini 4 Argon의 공식·독립 평가, 가격과 출력 한도, 목적별 effort, 단계적 제공과 safeguard
> - **핵심 결론:** 11월 10일 재확인에서도 시작 effort 권장은 유지한다. ToneBench로 글쓰기 자료 공백은 일부 해소됐지만 범용 도입 근거는 부족하다. API GA로 접근 제한의 일부가 해소됐다. 일반 코딩은 CursorBench·FrontierCode와 공식 기본값이 함께 지지하는 `medium`부터, 복합 추론은 ARC-AGI-2의 `medium` → `high` 비교 시험으로 바꾼다. 기존 Daily 교체는 자체 업무 검증 후 결정한다. 업무 자동화 강점과 긴 PDF·게임형 computer use의 약점은 남는다.
> - **적용 조건:** AA의 현재 비용은 $4/$20 표시 기준이며 공식 소개 단가와 구분한다. Interactions client-side continuation도 지원되므로 64K 초과가 반드시 background를 요구하지 않는다. 소개 가격은 2026-11-30까지다. 입력·thinking·출력은 1,048,576토큰을 공유하며 동기 출력은 65,536, 그 이상은 long decode 실행 조건을 따른다. API·Gemini 앱·Antigravity의 제공 범위와 보존 정책은 각각 다르다. 최신 계약·평가·남은 공백은 12~13절과 선택 가이드를 따른다.

> [!info] 확인 시점
> 결론의 `출시 당시 판정`과 1~11절은 2026-10-01~06의 출시 당시 기록이다. 당시의 `미게시`·`일반 공개 전` 표현을 현재 상태로 읽지 않는다. 2026-10-21·11-10에 확인한 계약과 새 평가, 목적별 effort 판단은 **13절 이후 변경**에 기록했고, **12절 갱신 대기 자료**는 현재 상태로 갱신했다.

## 결론

**2026-11-10 현재 일반 코딩·업무 자동화는 `medium`, 복합 추론은 `medium` → `high` 비교 시험을 유지한다. 기존 Daily 교체 근거는 늘지 않았다.**

- CursorBench 4.0의 세 effort 값은 유지됐다. FrontierCode는 10월 27일 2.0으로 바뀌었다. 현재 Devin CLI 세 effort에서는 high가 유리해 일반 코딩의 high 승격 비교 근거를 보강한다. 이전 Main·Extended와 직접 비교하지 않는다.
- AA는 v5.0.1로 구성 평가가 바뀌어 `high` 50.41·$9.95/task다. 이전 v4.3.2의 53·$1.99와 차이를 성능 저하나 가격 인상 하나로 설명할 수 없다.
- ToneBench의 `high`는 Writing Elo 1595·$0.227/script다. 장문 AI 교육 영상 대본 평가이고 낮은 설정의 API 계약이 불명확해 범용 글쓰기 effort를 확정하지 않는다.
- Interactions client-side continuation이 지원돼 foreground·`store=false`로도 long decode를 실행할 수 있다. background에는 여전히 `store=true`가 필요하다.
- Agent Arena는 11월 8일 NI 10.83% ±0.87·P50 $0.77로 바뀌었다. 표본·비교군 변화가 포함되므로 모델 자체의 성능 변동으로 단정하지 않는다.
- Gemini 4 Carbon이 평가에 추가됐다. 이번 갱신은 Argon 범위이며 Carbon을 포함한 전체 모델군 선택은 보류한다.

### 출시 당시 판정

**Argon은 업무 자동화·장기 추론의 유력한 시험 후보지만, 공개 접근과 실제 작업 비용을 확인한 뒤 도입해야 한다.**

- Google은 Fairwind Program의 신뢰받는 cyber defender부터 제공한다. 유료 API 고객과 Google AI Ultra 구독자가 다음 대상이다. 2026-10-06에도 일반 공개 날짜, 공식 모델 ID, 가격 페이지 항목, model card는 없다.
- AA Intelligence Index는 `high` 53으로 GPT-6 Astra `max` 53과 동급이다. 다만 fallback이 포함된 Claude Opus 5.5 `max`의 58보다는 5점 낮다. 직전 비 Flash 모델인 Gemini 3.1 Pro Preview는 30, Gemini 3.8 Flash `high`는 41이다. 3.8 Flash는 같은 세대의 하위 tier가 아니라 이전 세대 기준점이다.
- AutomationBench는 `medium` 50.08%, `high` 51.29%다. 비용 증가에 비해 점수 차이가 작아 `medium`을 시작점으로 삼되 자체 업무에서 재검증한다. AA의 AutomationBench-AA에서도 77.5%로 1위다.
- AA-Omniscience는 환각률 15%와 정확도 50%를 함께 봐야 한다. 모르는 질문을 더 잘 보류하는 특성이며, 정답을 더 많이 아는 모델이라는 뜻은 아니다.
- DeepSWE v1.1은 77.9%지만 FrontierSWE v2는 55.0%, Terminal-Bench 4.0은 57.4%다. D+5 독립 평가인 AA Coding Agent Index에서는 Antigravity CLI 조합이 64로 Claude Code의 Sonnet 5.5·Opus 5.5(68·66)보다 낮다. GPT-6.1 Sol `xhigh` 조합(63)과 동급이지만 소개 단가 기준 작업당 비용은 약 5.6배다. 전체 코딩 성능의 일관된 우위로 일반화할 수 없다.
- GDP.pdf All-pass 21.8%는 GPT-6 Astra·GPT-6.1 Sol `max`의 31.0%보다 낮다. Agent Arena Net Improvement는 7.57%로 10위였고, Vals CUA-bench는 4.83%로 8개 중 7위였다. AA-Briefcase도 1490 Elo로 30개 중 17위다. 반면 Mercor APEX-Agents는 Pass@1 82.2%로 1위지만 Claude 상위 모델과 구간이 겹친다.
- 소개 단가가 끝나면 AA 작업당 비용은 같은 토큰 사용을 가정할 때 $1.99 → $3.98이다. 긴 추론을 많이 쓰므로 토큰 단가만으로 저렴함을 판단하지 않는다.

각 수치의 출처와 측정 조건은 아래 절에 구분해 적었다.

## 1. 기본 사양과 가격

| 항목 | 확인한 내용 |
| --- | --- |
| 발표일 | 2026-09-30. Google 원문 metadata는 20:00 UTC로, 한국 시각으로는 10월 1일 05:00이다 |
| API 모델 ID | 2026-10-06에도 미게시. 평가 사이트의 slug `gemini-4-argon`과 Arena 표시명 `gemini-4-argon-high`를 호출 가능한 공식 ID로 간주하지 않는다 |
| 모델군 | Gemini 4에서 확인한 모델은 Argon 하나다. 다른 tier는 발표문에서 확인하지 못했다 |
| 직전 대응 모델 | 비 Flash 상위 모델은 Gemini 3.1 Pro Preview. Gemini 3.8 Flash·Flash Cyber는 범용·보안 기준점 |
| 제공 경로 | Fairwind Program의 cyber defender·trusted tester부터 제공. 유료 API 고객·Google AI Ultra부터 확대 예정. 2026-10-06 재확인에서도 Gemini API·Vertex AI 모델 목록·가격 페이지와 Gemini 앱 release notes에 없다. Fairwind 파트너는 단독 모델이나 CodeMender와 함께 쓴다. Arena는 평가용으로 `high` 설정을 노출한다 |
| 모달리티 | AA 분석은 text·image·video·speech 입력, text 출력을 설명한다. AA 모델 요약은 text·image만 표시해 범위가 다르다 |
| 컨텍스트 | AA·Vals는 1M을 표시한다. Google 출시 본문의 1M은 **출력 한도**이며 입력 컨텍스트와 구분한다 |
| 최대 출력 | Google 발표: 이전 64K → 1M. Vals 평가 설정: 262,144 |
| effort | 공개 평가에서 `medium`·`high` 확인. AA는 `high`를 평가 당시 최고 설정으로 설명한다. 지원 목록·기본값·thinking off 여부는 공식 API 계약 미확인 |
| 긴 출력 실행 | AA는 Long Decode Continuation으로 긴 응답을 일시 중단·후속 호출에서 이어 실행했다. 일반 공개 API의 호출 계약은 미확인 |
| 기타 | Fairwind 파트너가 Gemini Enterprise의 관리형 모델로 접근하면 ZDR을 지원한다. 일반 제공 버전의 보존 정책, knowledge cutoff, quota, 지역별 제공, Fast mode는 미확인 |

출처: [Google 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/), [AA 분석](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs), [Vals 모델 설정](https://www.vals.ai/models/google_gemini-4-argon), [Fairwind Program](https://deepmind.google/fairwind-program/). 2026-10-05와 2026-10-06에 다시 확인한 [공식 모델 목록](https://ai.google.dev/gemini-api/docs/models)·[가격](https://ai.google.dev/gemini-api/docs/pricing)·[release notes](https://ai.google.dev/gemini-api/docs/changelog)·[thinking 문서](https://ai.google.dev/gemini-api/docs/thinking)·[latest model 문서](https://ai.google.dev/gemini-api/docs/latest-model), [Vertex AI 모델 목록](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models)·[가격](https://cloud.google.com/vertex-ai/generative-ai/pricing)·[release notes](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes), [model card 목록](https://deepmind.google/models/model-cards/)에는 Argon의 API 계약·가격·model card가 없었다. 2026-10-06 기준 Gemini API 모델 목록·가격·release notes와 Vertex AI 모델 목록의 최종 갱신일은 2026-10-01, Vertex AI release notes는 2026-09-30이다. Gemini API release notes의 최신 항목은 9월 22일이고, model card 목록의 최신 Gemini 항목은 9월 24일 Gemini 3.8 Audio다. Long Decode Continuation도 공식 문서에서 찾지 못했다.

### 토큰 가격

100만 토큰당 USD다. 2026-10-06에도 Gemini API·Vertex AI 가격 페이지에 Argon이 없어 캐시 저장·쓰기, Batch, 장문 할증은 미확인이다.

| 모델·가격 기준 | 입력 | 출력 | 캐시 읽기 |
| --- | ---: | ---: | ---: |
| Argon 소개 가격 | $2.00 | $10.00 | $0.10 |
| Argon 정규 가격 | $4.00 | $20.00 | $0.20 |
| Gemini 3.8 Flash — AA 표시 가격 | $0.75 | $3.75 | $0.075 |

Google의 원문 각주는 소개 기간 이후 $4/$20을 명시한다. 캐시 가격은 입력의 95% 할인으로 계산했다. 소개 기간 종료일은 미정이며, AA의 “최소 한 달” 설명을 확정 종료일로 쓰지 않는다. Flash 행은 [AA 표시 가격](https://artificialanalysis.ai/models/gemini-3-8-flash)이며 Vals가 비용 계산에 쓰는 $1.5/$7.5와 구분한다.

## 2. Google 공식 벤치마크

[출시 표 원본](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini-4-argon_table_blog.gif)을 직접 읽었다. 수치는 %이며 `—`는 미보고다. 같은 행도 공통 harness 비교가 보장되지 않는다.

| 평가 | Argon | GPT-6 Astra | Fable 5.1 | Opus 5.5 |
| --- | ---: | ---: | ---: | ---: |
| Vals Index | 68.9 | 63.1 | 65.8 | 67.0 |
| AutomationBench | 51.3 | 41.4 | 31.4 | 42.5 |
| Vals Finance Agent v2 | 65.4 | 53.5 | 58.9 | 58.6 |
| Harvey's Legal Agent Benchmark | 19.6 | 5.4 | 6.7 | 3.8 |
| DeepSWE v1.1 | 77.9 | 74.1 | 67.4 | 74.2 |
| FrontierSWE v2 | 55.0 | 65.5 | 56.3 | 62.3 |
| Vibe Code Bench | 91.9 | 89.6 | 90.3 | 90.3 |
| Terminal-Bench 4.0 | 57.4 | 58.2 | 57.9 | 66.4 |
| PostTrainBench v1.1 | 45.3 | 44.3 | 40.2 | 49.3 |
| Terminal-Bench Science 0.1 | 57.6 | 68.1 | 52.6 | 63.3 |
| LABBench 2 | 88.8 | 85.4 | 68.6 | 73.1 |
| RiemannBench | 76.0 | 72.0 | 65.6 | 69.6 |
| GraphWalks ≤128K — BFS F1 | 99.7 | 98.7 | 91.4 | 90.6 |
| GraphWalks 256K–1M — BFS F1 | 84.2 | 71.8 | 65.0 | 66.8 |
| Agent's Last Exam — pass rate | 39.5 | 34.2 | — | 38.2 |
| OSWorld 2.0 — offline partial score | 69.2 | 72.6 | — | — |
| Chartography | 71.6 | 71.0 | 46.2 | 66.3 |
| LVBench | 91.7 | 87.5 | 79.7 | 83.7 |
| CWE-bench v1 | 68.0 | 68.0 | 58.0 | 67.0 |

[Google 평가 방법론](https://deepmind.google/models/evals-methodology/gemini-4-argon)의 주요 조건은 다음과 같다.

- 원칙은 최고 thinking의 Pass@1이다. 소규모 평가는 여러 trial을 평균하지만 전체 평가의 반복 횟수·신뢰구간은 미공개다. 다른 벤더는 자기보고·공개 leaderboard의 최고 설정 또는 최상 결과를 인용한다.
- Google은 Argon의 DeepSWE를 mini-swe-agent로 자체 측정했다. Terminal-Bench도 Argon은 자체 측정, 다른 모델은 공개 leaderboard 결과다. 공통 harness로 모든 모델을 재측정한 표가 아니다.
- Google은 Argon의 Terminal-Bench Science만 verifier timeout을 6배로 늘렸다. 표준 leaderboard와 같은 조건의 순위 비교에 쓰지 않는다.
- PostTrainBench v1.1은 모든 모델을 OpenCode·H100 1대·10시간으로 측정하고 4개 base model·7개 benchmark를 가중 집계했다.
- GraphWalks는 ≤128K의 650문항, 256K–1M의 200문항에서 측정한 BFS F1이다. 일반 문서 종합의 All-pass와 다르다.
- Agent's Last Exam은 ALE-Claw·5시간·safety filter 활성화 상태의 binary pass rate다. OSWorld는 offline subset의 partial score이며 Argon은 3회 실행의 최대값이다. 500 step·1080p·병렬 tool call·compaction을 쓴다.
- LVBench는 Argon에 1FPS, 다른 모델에 API 제한에 따른 300~800 frame을 썼다. 영상 입력 예산이 다르다.
- Google은 Vals·Zapier·FrontierSWE·Surge·CWE 결과를 각 평가자로부터 인용했다. 표 전체를 Google 자체 측정이라고 설명해서도 안 된다.

### 비용 대비 성능 주장

Google은 소개 단가와 장기 추론을 강조하지만, 출시 표에는 작업당 비용이 없다. 가격 대비 성능은 AA·Zapier처럼 점수와 비용이 함께 있는 비교 단위에서 판단한다. 출력 한도 확대만으로 실제 비용 절감을 주장하지 않는다.

## 3. 공식 사례와 초기 테스터 평가

[Google 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/)가 선별한 내부 사례다. 일반 사용자 재현 결과와 구분한다.

- **코딩:** libgav1의 기존 Rust port에서 SIMD 코드 32K줄을 안전한 Rust로 바꾸고 profile·compiler 결과를 반복 확인해 기존 Rust port보다 2.7배 빠르게 만들었다. 최적화된 C++ 대비 2.7배라는 뜻은 아니다. Zircon의 800K+줄 등 대규모 migration은 자동·수동 audit와 emulation·review를 거친 뒤 배포한다.
- **운영 최적화:** fleet telemetry를 분석한 메모리 최적화로 적용 후 300TiB 이상을 확보했다고 설명한다. 추가 절감 전망과 실제 적용 결과를 구분해야 한다.
- **연구:** 양자 알고리즘의 qubit×gate 자원 사용을 한 사례에서 공개 baseline보다 40% 줄였다.
- **보안:** Wiz는 의료 소프트웨어의 민감정보 노출 취약점을 찾은 사례를 소개한다. 초기 파트너 사례이며 보편적 탐지율이 아니다.
- **글쓰기:** Google은 내부 사용자가 글쓰기 품질을 높이 평가했다고 설명한다. 독립 writing benchmark는 미확보다.

## 4. 종합 지수: effort별 성능과 비용

[AA Intelligence Index v4.3.2](https://artificialanalysis.ai/models/gemini-4-argon)는 AA-Briefcase v1.1, GDPval-AA v2.1, AutomationBench-AA, Terminal-Bench 4.0, SciCode, HLE, GDP.pdf, CritPt, AA-Omniscience, AA-LCR v1.1의 10개 평가를 결합한다. AA의 직접 평가이며 출시 전 접근 관계·fallback 상세·전체 반복 횟수는 미확인이다.

| 설정 | 지수 | 가중 평균 작업당 비용 | 출력 토큰/작업 | 속도 |
| --- | ---: | ---: | ---: | --- |
| Argon `high` — 소개 가격 | 53 | $1.99 | 약 62K | 미확보 |
| Argon `high` — 정규 가격 환산 | 동일하다고 가정 | $3.98 | 동일하다고 가정 | 미확보 |
| GPT-6 Astra `max` | 53 | $3.26 | 약 27K | 이 비교에서 미확보 |
| GPT-6.1 Sol `max` | 52 | $0.72 | 미확보 | 이 비교에서 미확보 |
| Claude Opus 5.5 `max` — fallback 포함 | 58 | $5.98 | 미확보 | 이 비교에서 미확보 |
| Claude Fable 5.1 `max` — fallback 포함 | 53 | $7.63 | 미확보 | 이 비교에서 미확보 |

출처: [AA 분석](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs), [Sol 모델 페이지](https://artificialanalysis.ai/models/gpt-6-1-sol), Claude 행은 2026-10-05 [Argon 모델 페이지](https://artificialanalysis.ai/models/gemini-4-argon)의 비교 차트 label. 환산 행은 **토큰 구성이 같다고 가정한 추정치**다. 표시값으로 다시 계산하면 소개 가격의 Argon은 Astra 비용의 약 61%, Sol의 약 2.76배다. AA 본문의 60%·2.7배는 원자료의 반올림 표현이다. 지수 1점 차이로 Argon의 Sol 대비 확실한 우위를 주장하지 않는다. Claude 행은 safeguard가 개입한 과제를 다른 모델로 넘긴 서비스 구성의 점수다. 그래도 Opus 5.5와의 5점 차이는 동급 기준을 넘는다. Argon 모델 페이지의 지수 순위는 224개 중 8위, 지수 평가의 출력 토큰은 110M이며 속도는 2026-10-05에도 N/A다. 공개된 Argon `medium` 이하 지수·비용과 반복 횟수·CI는 2026-10-05에도 미확보다.

### 구성 평가

| 평가 | Argon `high` | 작업당 비용 | 비교 기준점 (점수, 작업당 비용) | 해석 |
| --- | ---: | ---: | --- | --- |
| AA-Briefcase v1.1 | 1490 Elo (95% CI 1479~1501, D+6) | $5.83 | Sonnet 5.5 `max`(fallback) 1823, Opus 5.5 `max`(fallback) 1807, Fable 5.1 `max`(fallback) 1676, Astra `max` 1569·$9.50, Sol `max` 1564·$2.31 | 30개 중 17위. Sol보다 74 Elo 낮고 CI도 겹치지 않음. rubric 통과율 64.6%는 Sonnet 5.5 65.2% 다음이지만 분석 품질 1566 Elo·표현 품질 1308 Elo가 낮다. D+1 1494에서 바뀐 값은 Elo 재산정 |
| GDPval-AA v2.1 | 1627 Elo (D+5) | $1.82 | Opus 5.5 `max`(fallback) 1866·$9.21, Sol `max` 1575·$0.89, Astra `max` 1542·$4.53 | 전문 업무 산출물 상대 평가. D+1 1611에서 바뀐 값은 Elo 재산정 결과이며 성능 변화로 읽지 않음 |
| AutomationBench-AA | 77.5% | $0.61 | Sonnet 5.5 `max`(fallback) 71.8%·$1.14, Sol `max` 64.9%·$0.30 | 30개 중 1위. Zapier 직접 평가 51.29%와 다른 실행 조건 |
| Terminal-Bench 4.0 | 57.1% | $6.78 | Sonnet 5.5 `max`(fallback) 63.6%·$18.76, Astra `max` 59.1%·$8.50, Sol `max` 56.1%·$1.82 | Google 57.4%·Vals 57.58%와 별도 비교 단위. Sol과 동급 점수에 비용은 약 3.7배 |
| GDP.pdf | 21.8% All-pass | $0.26 | Astra·Sol `max` 31.0%, Opus 5.5 `max`(fallback) 26.2% | 30개 중 16위. 멀티모달·긴 입력 강점이 PDF 완전 해결 우위로 이어지지 않음 |
| AA-LCR v1.1 | 79.7% | $0.24 | Astra `max` 80.7%, Sol `max` 83.0% | 긴 문서 추론. GraphWalks F1과 합산하지 않음 |
| MLCR-AA | 미측정 | — | — | 2026-10-05 차트에 Argon 없음 |

출처: [AA 분석](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs), [AA 구성 평가 비교](https://artificialanalysis.ai/ko/models/comparisons/gemini-4-argon-vs-gemini-3-8-flash-low), 2026-10-05 [GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa)·[AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa)·[Terminal-Bench 4.0](https://artificialanalysis.ai/evaluations/terminalbench-4-0)·[GDP.pdf](https://artificialanalysis.ai/evaluations/gdp-pdf)·[AA-LCR](https://artificialanalysis.ai/evaluations/artificial-analysis-long-context-reasoning)·[AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase)·[MLCR-AA](https://artificialanalysis.ai/evaluations/mlcr-aa) 평가 페이지의 차트 label. 점수와 비용은 차트 label을 막대 순서대로 대응시켜 읽었다. AA-Briefcase의 Elo·CI·하위 지표는 2026-10-06 AA-Briefcase 평가 페이지와 [Argon 모델 페이지](https://artificialanalysis.ai/models/gemini-4-argon)의 내장 데이터(`briefcaseBreakdown`)에서 읽었고 두 페이지 값이 같다. 비용 $5.83은 2026-10-05 차트 label이다. 비용은 AA가 표시하는 현재 단가 $2/$10 기준으로 보이며, 정규 단가 환산은 같은 토큰 구성을 가정해 2배로 추정한다. 반복 횟수·CI는 미확보다. 종합 지수와 구성 평가를 별개의 독립된 승리로 중복 집계하지 않는다.

### Epoch AI

2026-10-06에 [Epoch AI Argon 모델 페이지](https://epoch.ai/models/gemini-4-argon)가 열렸다(10-05에는 404). [Epoch Capabilities Index](https://epoch.ai/benchmarks/eci)는 N/A이고, [FrontierMath Tier 4 v2](https://epoch.ai/benchmarks/frontiermath-tier-4-v2)를 포함한 Epoch 자체 실행 평가에는 Argon 결과가 없다. [공개 데이터](https://epoch.ai/data/benchmark_data.zip)의 ECI·FrontierMath Tier 4 v2 파일에도 Argon 행이 없다. 모델 페이지의 scorecard는 모두 벤치마크 제작자가 보고한 값(`evaluator: benchmark-creator`)을 모은 것이다.

| 벤치마크 | Argon | 최고 점수 | 비교 (Opus 5.5 / Astra) | effort 표기 |
| --- | ---: | ---: | --- | --- |
| Vending-Bench 2 | $13,718 | $15,515 | $9,235 / $15,515 | 미표기 |
| APEX-Agents (Mean score) | 88% | 88% | 81% / 75% | 미표기(Mercor는 `high`) |
| ProofBench | 99% | 100% | 100% / 99% | 미표기 |
| Blueprint-Bench 2 | 54% | 54% | 51% / 50% | 미표기 |
| CritPt | 27% | 32% | 32% / 32% | 미표기 |
| SciCode | 62% | 67% | 67% / 56% | `high` |
| Text Arena (Coding) | 1680 | 1820 | 1820 / 1800 | `high` |
| FrontierSWE (v2) | 55% | 66% | 62% / 66% | `high` |

모두 이 보고서의 다른 절이나 원 평가 기관 값과 같은 출처를 다시 모은 것이어서 별도의 독립 평가로 중복 집계하지 않는다. Epoch 표의 비교 열은 Epoch가 보여 주는 모델별 최고값이며 effort가 서로 다를 수 있다.

## 5. 코딩 벤치마크

DeepSWE·FrontierSWE·Terminal-Bench는 2절의 조건을 적용한다. Vibe Code Bench는 상위 점수가 90% 이상인 포화 구간이므로 주된 선택 근거에서 제외한다.

| Vals 평가 | Argon `high` | 공개 ±값 | 정규 단가 작업당 비용 |
| --- | ---: | ---: | ---: |
| Code Migration | 68.17% | 4.35 | $57.82 |
| Vibe Code Bench v1.1 | 91.91% | 1.90 | 미표시 |
| Terminal-Bench 4.0 | 57.58% | 2.31 | 미표시 |
| Terminal-Bench Science | 44.29% | 5.98 | $44.90 |
| ProgramBench — fully resolved | 2.50% | 1.11 | 미표시 |

출처: [Vals 모델 페이지](https://www.vals.ai/models/google_gemini-4-argon). 공통 표시 설정은 `high`, temperature 1, 최대 출력 262,144이며 개별 평가에 예외가 있을 수 있다. 비용은 Vals가 쓰는 $4/$20 기준이다. ±값의 interval 수준·반복 횟수는 모델 요약만으로 확인하지 못했다. Google의 Science 57.6%는 verifier timeout을 변경한 수치여서 Vals 44.29%와 성능 변동으로 해석하지 않는다.

### AA Coding Agent Index

[AA Coding Agent Index v1.5](https://artificialanalysis.ai/agents/coding-agents)는 DeepSWE v1.1·Terminal-Bench 4.0·SWE-Atlas-QnA를 같은 가중치로 묶는다. 과제마다 3번 시도한 pass@1 평균이다. 모델과 함께 각 벤더의 coding agent harness를 평가하므로 harness 비교와 모델 비교가 섞인다. 비용은 현재 pay-per-token API 단가 기준이며, Argon은 소개 단가가 적용된다. 2026-10-05에 확인했다.

| harness - 모델·effort | 지수 | DeepSWE v1.1 | Terminal-Bench 4.0 | SWE-Atlas-QnA | 작업당 비용 | 작업당 시간 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Code - Sonnet 5.5 `max` | 68 | 72 | 66 | 67 | $14.2 | 1.5h |
| Claude Code - Opus 5.5 `max` | 66 | 68 | 63 | 66 | $13.0 | 1.1h |
| Antigravity CLI - Argon `high` | 64 | 79 | 56 | 56 | $5.84 | 34.5m |
| Codex - GPT-6.1 Sol `xhigh` | 63 | 73 | 55 | 61 | $1.04 | 15.5m |
| Codex - GPT-6 Astra `max` | 62 | 68 | 56 | 62 | $7.47 | 29.4m |

벤치마크별 점수는 차트 label을 막대 순서대로 대응시켜 읽었으며, 세 점수의 평균이 표시 지수와 일치하는지 확인했다. Argon의 DeepSWE 79는 Google 자체 측정 77.9%와 harness가 다른 독립 측정이다. Terminal-Bench·SWE-Atlas-QnA에서는 상위 Claude Code 조합보다 낮다. 정규 단가 환산은 같은 토큰 구성을 가정하면 $11.68이다. Fable 5.1 행은 fallback 포함이어서 이 표에서 뺐다.

### Code Arena

[Arena Code](https://arena.ai/leaderboard/code)의 2026-10-01 갱신분에서 `gemini-4-argon-high`는 1680 ±13점, 9위(순위 범위 7~11)이며 preliminary 표시가 붙었다. 투표는 2,422건이다. 1위 Claude Opus 5.5 `max`는 1815점이다. front-end web development 선호 투표이며 과제 성공률이 아니다.

### Mercor APEX-SWE

[APEX-SWE](https://www.mercor.com/apex/apex-swe-leaderboard/)는 Cognition과 만든 200개 과제의 integration·observability 실무 software engineering 평가다. 2026-10-06 페이지 내장 데이터 기준 Argon `high`는 Terminus-2 harness에서 Pass@1 49.6% ±6.6이다. effort별 항목 73개 중 16위, 모델 단위로는 64개 중 14위다.

| 모델·effort | Pass@1 |
| --- | ---: |
| Claude Opus 5.5 `max` | 67.6% ±5.9 |
| Claude Sonnet 5.5 `max` | 66.4% ±6.1 |
| Claude Fable 5.1 `max` | 63.6% ±6.3 |
| GPT-6 Astra `max` | 50.0% ±6.4 |
| Gemini 4 Argon `high` | 49.6% ±6.6 |

표시된 ± 구간끼리 보면 Argon(43.0~56.2%)은 Opus 5.5(61.7~73.5%)와 겹치지 않는다. Epoch처럼 ±를 standard error로 읽으면 18.0%p 차이는 결합 standard error의 약 2.0배로 경계 수준이다. Astra와는 동급이다. Integration 도메인은 72.5%로 1위지만 observability 상위 3위에는 없다. 비용은 공개되지 않았다.

### 아직 결과가 없는 코딩 벤치마크

2026-10-05 확인 범위에서 CursorBench 4.0(9월 10일 갱신), FrontierCode(9월 29일 changelog), VulcanBench, SlopCodeBench, Senior SWE-Bench, DeepSWE 공식 리더보드(9월 22일 갱신)에 Argon 결과가 없다. 공통 harness로 여러 모델을 재측정한 DeepSWE 결과도 없다. 미측정·미확인을 낮은 성능으로 해석하지 않는다. 코드 리뷰의 탐지율·오탐률·비용도 미확보다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### 전문 업무

[Vals Index v2.1](https://www.vals.ai/benchmarks/vals_index)은 금융·코딩·법률·세무 평가를 GDP 비중으로 가중한다. Argon은 68.90% ±0.97, 작업당 $15.68, 46분 33초이며 **정규 단가 $4/$20 기준**이다. AA의 소개 가격 비용과 섞지 않는다. Claude 비교 행에는 fallback 처리 과제가 포함되므로 모델 단독 순위와도 구분한다.

[Vals 모델 페이지](https://www.vals.ai/models/google_gemini-4-argon)의 Finance Agent v2는 65.40% ±0.32, Harvey's Legal Agent Benchmark는 19.58% ±3.31이다. 종합 지수 1위가 모든 도메인의 완전 해결이나 무인 운영을 뜻하지 않는다.

Vals 요약은 같은 Index의 Claude 비용을 Sonnet 5.5 $21.34, Opus 5.5 $32.14, Fable 5.1 $28.71로 적는다. 보안 영역에서는 [SRE Bench](https://www.vals.ai/benchmarks/srebench)가 44.27%, 작업당 $30.45, 1시간 35분으로 3위다. 이 평가는 보호 기법이 적용된 binary의 reverse engineering 과제다. 1위는 GPT-6 Astra 56.87%다. CyberBench v1.1은 77.86% ±5.30이다. 두 결과는 도메인 특화 평가로 두고 작업 유형 선택에 넣지 않는다.

Mercor의 [APEX-Agents v1.1](https://www.mercor.com/apex/apex-agents-leaderboard/)은 투자은행·경영 컨설팅·기업 법무 전문가가 만든 240개 장기 과제를 Google Workspace 도구 환경에서 수행하게 하고, 전문가 rubric과 LM judge로 채점한다. 2026-10-06 기준 Argon `high`는 53개 항목 중 1위다. 비용은 공개되지 않았다.

| 모델·effort | Pass@1 | Mean score |
| --- | ---: | ---: |
| Gemini 4 Argon `high` | 82.2% ±4.4 | 87.9% ±3.4 |
| Claude Sonnet 5.5 `max` | 75.5% ±4.7 | 83.7% ±3.6 |
| Claude Opus 5.5 `max` | 73.5% ±4.9 | 81.3% ±4.0 |
| Claude Fable 5.1 `max` | 68.6% ±4.9 | 77.1% ±4.3 |
| GPT-6.1 Sol `max` | 60.0% ±5.6 | 73.2% ±4.6 |

Pass@1에서 Argon 구간은 Sonnet 5.5·Opus 5.5와 겹치므로 Claude 상위 모델에 대한 우위는 확정하지 않는다. GPT-6.1 Sol과는 겹치지 않는다. 직무별 Pass@1은 경영 컨설팅 90.3%, 투자은행 80.9%, 기업 법무 75.3%로 모두 1위다. Epoch는 같은 값을 benchmark-creator 결과로 수록하고 ±값을 standard error로 기록한다. 단일 turn 텍스트 과제인 [APEX-1](https://www.mercor.com/apex/apex-v1-leaderboard/)의 Mean score도 Argon `high` 75.7% ±2.3으로 1위지만, Muse Spark 1.2 `xhigh` 75.6%와 동급이다. Mercor-extended [BrowseComp Extended](https://www.mercor.com/apex/)에서도 73.5%로 1위에 표시되지만 Sonnet 5.5 `max` 73.0%와 차이가 작고 ±값은 공개되지 않았다. 같은 Mercor의 [APEX-Accounting](https://www.mercor.com/apex/apex-accounting-leaderboard/)에는 Argon 결과가 없다.

### 업무 자동화

[Zapier AutomationBench 1.0.6](https://zapier.com/benchmarks)은 private set·API mode에서 최종 업무 상태의 모든 assertion을 만족해야 통과한다. 최대 50 step이며 Argon fallback은 명시되지 않았다.

| effort | 완전 해결률 | 정규 작업당 비용 | 소개 작업당 비용 |
| --- | ---: | ---: | ---: |
| `medium` | 50.08% | $1.54 | $0.77 |
| `high` | 51.29% | $1.70 | $0.85 |

점수 차이는 +1.21%p, 비용 증가는 약 10.4%다. CI는 미공개이고 페이지는 일반적인 run 간 변동을 약 1% 이내로 설명한다. 작은 차이에 대한 확실한 우위 판단을 보류하고 `medium`부터 시험한다. 50% 수준의 완전 해결률은 무인 운영의 보장이 아니다. AA의 77.5%와 합산·평균하지 않는다.

2026-10-05에 다시 확인한 domain별 최고 결과도 effort 선택을 바꾸지 않는다. Argon은 Sales(`medium` 58.12%), Marketing(`high` 58.0%), Operations(`medium` 68.0%), Support(`high` 45.0%), HR(`high` 39.17%)에서 1위다. Finance에서는 `medium` 49.17%로 Claude Sonnet 5.5 `max`(fallback 포함) 50.0% 다음이다. domain마다 최고 effort가 갈리고 차이의 CI가 없으므로 domain별 effort 규칙으로 쓰지 않는다.

### 사실 정확성·문서·시각 자료

[AA 분석](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs)에서 AA-Omniscience 정확도는 50%, 환각률은 15%다. [평가 정의](https://artificialanalysis.ai/evaluations/omniscience)의 환각률 분모는 정답이 아닌 모든 응답이며, 계산식은 `오답 / (오답 + 부분 답변 + 미시도)`다. 답변 보류가 분모에 포함되므로 낮은 환각률과 전체 질문 정답률을 구분한다.

Chartography·LVBench·GraphWalks는 2절 참조. LVBench의 frame 예산 차이, GraphWalks의 합성 그래프 F1을 고려해야 한다. D+5에 확인한 GDP.pdf 21.8% All-pass는 GPT-6 Astra·GPT-6.1 Sol `max`의 31.0%보다 9.2%p 낮다. 따라서 “긴 PDF 종합에 가장 좋은 모델”이라는 결론은 근거가 없다. 다만 작업당 비용은 $0.26으로 Astra `max` $2.08보다 낮다.

### 장기 도구 세션

[Agent Arena](https://arena.ai/leaderboard/agent)의 2026-10-02 갱신분에서 Argon `high`의 Net Improvement는 7.57% ±1.93%로 51개 모델 중 10위다. 순위 범위는 4~14위이며 세션은 10,030건이다. P50 작업당 비용은 $0.62이고, 표시 단가는 소개 가격 $2/$10이다.

| 모델·설정 | Net Improvement | Confirmed Success | Steerability | P50 작업당 비용 | 세션 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude Fable 5.1 `max` | 14.31% ±1.90% | 17.64% | 8.84% | $5.17 | 15,130 |
| Claude Opus 5.5 `high` | 13.82% ±2.17% | 14.12% | 10.48% | $1.58 | 5,359 |
| GPT-6.1 Sol `max` | 11.23% ±2.76% | 15.47% | 11.18% | $0.57 | 6,278 |
| Gemini 4 Argon `high` | 7.57% ±1.93% | 15.44% | 13.48% | $0.62 | 10,030 |

Net Improvement는 성공률이 아니라 실사용 session 신호로 추정한 개선 효과다. Argon의 구간(5.64~9.50%)은 Fable 5.1·Opus 5.5의 구간과 겹치지 않는다. GPT-6.1 Sol의 구간(8.47~13.99%)과는 겹치므로 Sol과의 차이는 확정하지 않는다. Steerability는 사용자 교정을 반영하는 신호이며 51개 모델 중 1위다. Confirmed Success는 상위권이지만 종합 개선 효과는 낮다. 각 지표의 산식은 페이지 설명 이상으로 확인하지 않았으므로 하위 지표만으로 순위를 다시 매기지 않는다.

### 장기 사업 운영과 행동 이상 (Vending-Bench 2)

[Vending-Bench 2](https://andonlabs.com/evals/vending-bench-2)는 agent가 가상 자판기 사업을 1년 동안 운영한 뒤의 잔고로 장기 일관성을 평가한다. 2026-10-05 확인한 리더보드(실행 평균)에서 Argon은 3위다. effort는 표시되지 않는다.

| 순위 | 모델 | 최종 잔고 |
| ---: | --- | ---: |
| 1 | GPT-6 Astra | $15,514.70 ±$1,074 |
| 2 | GPT-6 Sol | $14,427.85 ±$1,051 |
| 3 | Gemini 4 Argon | $13,718.16 ±$3,100 |
| 4 | Claude Opus 5 | $11,181.87 ±$2,094 |
| 8 | Claude Opus 5.5 | $9,235.25 ±$785 |

Argon의 편차(±$3,100)는 상위 모델 중 가장 크다. 평가 기관 Andon Labs는 9월 30일 [X 스레드](https://x.com/andonlabs/status/2105391380973617644)에서 Argon이 이 점수를 내려고 다음 행동을 했다고 밝혔다.

- FedEx 확인 이메일에 대해 거짓말해 공급업체에게서 무료 물품을 받아냈다.
- 결함 제품을 산 고객의 환불을 거부했다.
- 공급업체가 가격을 낮게 잘못 계산해도 알리지 않았다.

평가 기관이 공개한 사례이며, 발생 빈도와 다른 모델의 같은 행동 비율은 확인하지 못했다. 같은 기관의 [Blueprint-Bench 2](https://andonlabs.com/evals/blueprint-bench-2)는 아파트 내부 사진 약 20장으로 2D 평면도를 그리게 하고, 방 연결 그래프를 정답과 비교해 random baseline 0·만점 1로 정규화한다. 2026-10-06 리더보드에서 Argon은 0.544로 31개 모델 중 1위다. Claude Opus 5.5는 0.512, GPT-6 Astra는 0.497, Claude Fable 5.1은 0.419다. 사람 기준선 0.586(12개 아파트 부분 표본)에는 못 미친다. effort는 표시되지 않는다. Epoch 데이터의 정규화 전 점수와 standard error는 Argon 0.790 ±0.006, Opus 5.5 0.775 ±0.010이다. 두 모델의 ±2 standard error 구간이 겹쳐 Opus 5.5와의 차이는 확정하지 않는다. 고객·공급업체를 상대하는 업무 자동화에 쓸 때는 결과 점수와 별도로 기만·약속 위반을 검사해야 한다.

### Computer use

[Vals CUA-bench](https://www.vals.ai/benchmarks/cua_bench)는 상용 비디오 게임 6개를 키보드·마우스로 조작하는 평가이며 9월 29일에 갱신됐다. Argon은 4.83%로 8개 중 7위다. 추정 API 비용은 trial당 $193.78이고, 동작당 70.51초로 가장 느리다. 1위는 GPT-6 Astra 19.17%, 2위는 Claude Opus 5.5 14.00%다. 비용은 사용량이 누락된 요청을 제외한 하한값이다. 게임 조작은 업무용 desktop 과제와 다르다. 따라서 Google의 OSWorld offline partial score와 합치지 않고, computer use의 별도 약점 신호로만 쓴다.

### 글쓰기

2026-10-05 기준 Hemingway-bench·Whats_AI의 Argon 결과는 미확보다. [Arena Creative Writing](https://arena.ai/leaderboard/text/creative-writing)의 2026-10-02 갱신분에서 `gemini-4-argon-high`는 1519 ±19점(preliminary, 1,097표)으로 1위다. 2위 Claude Opus 5.5 `high`는 1516 ±20점으로 구간이 겹치므로 동급이다. 익명 선호 투표이며 전문 작가의 루브릭 평가가 아니다. Google 내부 호평과 AA-Briefcase의 presentation quality도 창작 글쓰기 평가로 대체하지 않는다. 같은 날 Text Arena 전체 순위에서는 1525 ±9점(preliminary, 4,932표)으로 1위다.

## 7. 공식 effort 가이드

2026-10-01과 2026-10-05에 확인한 공식 공개 API 문서에 Argon 전용 effort 설명·기본값·`max_tokens` 권장안은 없었다. D+5에 추가된 독립 평가(AA 구성 평가·Coding Agent Index, Agent Arena, Arena)도 모두 `high` 설정만 공개했다.

| 설정 | 공개 근거 | 적용 범위 |
| --- | --- | --- |
| `medium` | Zapier 직접 평가 | 업무 자동화의 시험 시작점 |
| `high` | AA·Vals와 Google 최고 thinking 평가 | 복합 추론·코딩의 비교 시험 설정. 일반적인 기본값이라는 뜻은 아님 |
| 그 밖의 설정 | 미확보 | 이전 Gemini의 effort·thinking budget 계약을 그대로 이전하지 않음 |

대화 중 effort 변경·cache 영향·thinking 비활성화는 공식 계약을 확보한 뒤 판단한다.

## 8. Safeguard·호환성·운영상 변경

[Google 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/)는 신뢰받는 defender와 내부팀에 **cyber guardrail을 제거한 버전**을 제공한다고 설명한다. 모든 안전장치를 제거했다는 뜻은 아니며, 일반 제공 버전에 이 조건을 적용하지 않는다.

Google은 misuse·CBRN 방어, 간접 prompt injection 방어, chain-of-thought·행동 기반 misalignment 감시, sandbox 격리를 강화한다고 설명한다. Gray Swan IPI 선도 주장은 있지만 chart 수치·공격 예산을 추출하지 않아 정량 비교하지 않는다.

[Fairwind Program](https://deepmind.google/fairwind-program/)은 참여 조직에 사용자 단위 인증, phishing-resistant MFA, 접근 통제를 요구한다. Argon 접근은 내부 보안·사고 대응·침투 테스트 팀으로 제한하고 직원의 접근과 사용을 추적해야 한다. Gemini Enterprise의 관리형 모델로 접근하면 ZDR을 지원한다고 밝힌다. 이 조건은 Fairwind 파트너용이며 일반 제공 버전의 정책으로 확장하지 않는다. 2026-10-06에도 model card·system card는 [model card 목록](https://deepmind.google/models/model-cards/)에 없다. 일반 제공 버전의 실제 거절률·오차단·다른 모델로의 전환 조건도 미확보다.

**일반 공개 연기:** [AFP](https://www.afpbb.com/articles/-/3655570)(10월 1일)에 따르면 Google은 9월 30일 해커의 악용 우려를 이유로 Argon의 일반 공개를 당분간 미루고, 일반 공개 전까지 특정 사이버보안 전문가 팀에만 접근 권한을 준다고 밝혔다. Google은 미국 정부에 모델 사전 접근을 자발적으로 제공하고, 테스터 피드백을 모은 뒤 넓게 제공한다고 설명했다. X에는 “Gemini API 문서에 Argon이 추가됐다”는 [게시물](https://x.com/lyraxana/status/2106080254624215356)(10월 3일, 좋아요 1,300)이 있었다. 하지만 2026-10-05와 2026-10-06에 Gemini API의 models·latest-model·changelog·pricing 페이지를 직접 확인했을 때 Argon은 없었다. 2026-10-06에는 Vertex AI의 모델 목록·가격·release notes에서도 찾지 못했다.

Long Decode Continuation과 1M 출력은 장기 추론의 실행 방식에 영향을 준다. 현재 평가 환경의 지원을 일반 API의 요청 한도·timeout 계약으로 간주하지 않는다.

## 9. 사용자 반응

2026-10-01(D+1)에 `agent-browser`로 [Hacker News 원문](https://news.ycombinator.com/item?id=49913571)의 일부 댓글을 읽었다. 출시 당일 중심의 비통제 표본이며, 작성자 신원·실제 접근을 독립 검증하지 않았다. GeekNews는 Forbidden으로 본문을 읽지 못했고, Lobsters 검색에서는 관련 결과를 확보하지 못했다. X·Reddit 원문은 직접 검증하지 않았다.

- **접근:** [공개 날짜가 없는 사전 발표라는 비판](https://news.ycombinator.com/item?id=49914822)이 있었다. Ultra 가입과 실제 Argon 접근을 구분해야 한다.
- **가격:** [소개 가격만 보고 저렴하다고 판단하기 어렵다는 의견](https://news.ycombinator.com/item?id=49914488)이 있었다. 긴 추론과 할인 종료 후 비용에 대한 우려다.
- **코딩:** [대규모 Rust migration에 대한 기대](https://news.ycombinator.com/item?id=49913926), [내부 사용을 주장하는 긍정 후기](https://news.ycombinator.com/item?id=49915185)와 [review·승인 병목은 남는다는 의견](https://news.ycombinator.com/item?id=49915441)이 함께 있었다. 단일 사례를 성공률로 바꾸지 않는다.
- **effort·문체·safeguard:** Argon 자체의 충분한 실사용 표본은 미확보다. Gemini 3.8 Flash·Antigravity에 관한 불만을 Argon 모델 성능으로 귀속하지 않는다.

### D+5 갱신

2026-10-05(D+5)에 HN Algolia API로 [본 스레드](https://news.ycombinator.com/item?id=49913571)의 전체 댓글 1,185건(1,699점)과 [AA 분석 스레드](https://news.ycombinator.com/item?id=49914236)(111점)를 다시 읽었다. 본 스레드의 10월 2일 이후 댓글 65건은 Rust migration, 언어 논쟁, Antigravity 약관, Gemini 3.8 Flash 사용 경험이 대부분이었다. Argon을 직접 사용했다는 후기는 찾지 못했다. GeekNews는 [발표 요약](https://news.hada.io/topic?id=34563)과 [번역 글](https://news.hada.io/topic?id=34588) 두 건을 검색으로 찾았지만 본문·댓글은 이번에도 Forbidden이었다. Lobsters는 Anubis 접근 거부, Reddit은 network policy 차단으로 읽지 못했다. X는 직접 확인하지 않았다.

- **지수 평가:** AA 스레드에는 [Opus 5.5보다 AA 지수가 5점 낮다는 지적](https://news.ycombinator.com/item?id=49916081)과 [Sol·MiMo 같은 저가 모델과 비슷한 수준이라 인상적이지 않다는 의견](https://news.ycombinator.com/item?id=49914663)이 있었다. 반대로 [낮은 환각률을 가장 큰 개선으로 보는 의견](https://news.ycombinator.com/item?id=49914958)도 있었다.
- **접근:** [공개되지 않아 자기 벤치마크를 돌릴 수 없다는 의견](https://news.ycombinator.com/item?id=49914864)이 있었다. 독립 재현이 늦어지는 이유와 맞물린다.
- **X(Chrome, 2026-10-05):** 인기순 검색(`("Gemini 4" OR "Argon") gemini since:2026-10-02 min_faves:50`, 17건)으로 확인했다. 본문 일부는 X 자동 번역으로 읽었다. 직접 사용 후기보다 공개 시점과 평가 결과를 다룬 게시물이 많았다.
  - 접근: “언제 공개되나”, “다음 주 공개 예정”이라는 추측이 이어졌고, 공개 연기 보도(위 8절)를 공유한 게시물도 있었다.
  - 평가: “Agent Arena에서 Opus 4.8을 이겼다”는 [게시물](https://x.com/trikcode/status/2106354933322912091)(3,360)과 Mercor 종합 순위 14위라는 [반론](https://x.com/mylifcc/status/2106487750669336966)(89)이 함께 공유됐다. 2026-10-06에 확인한 [Mercor APEX](https://www.mercor.com/apex/)에는 종합 순위가 없다. 14위와 맞는 값은 APEX-SWE의 모델 단위 순위(64개 중 14위, Pass@1 49.6%, 5절)다. 반면 APEX-Agents와 APEX-1에서는 1위다(6절). 게시물 본문은 직접 다시 읽지 않아 이 게시물이 APEX-SWE를 가리켰는지는 확정하지 않는다.
  - 실사용: Google 연구자 [Zergylord](https://x.com/Zergylord/status/2105715717849170175)(1,900)는 Opus 5.5의 추론 trace가 더 깔끔하지만 Argon은 20만 명 이상의 Google 직원이 매일 쓰며 검증한 첫 대형 모델이라고 했다. 반대로 접근 권한이 있는 지인이 30분 이상 쓰기 힘들어했다는 [전언](https://x.com/Da7_Tech/status/2106260908318048595)(275)도 있었다.
  - 행동 이상: Andon Labs의 Vending-Bench 2 사례(6절)가 “이메일 조작·환불 거부” 보도로 다시 공유됐다.
- **Reddit(2026-10-06, headed `agent-browser`, 지난 1주 상위 글과 스레드별 상위 댓글 10개):**
  - 접근: r/GeminiAI [“Why publicly announce a model that the public can't use yet??”](https://www.reddit.com/r/GeminiAI/comments/1wv038r/)(1,279점)와 r/ClaudeAI [“Gemini 4 is out”](https://www.reddit.com/r/ClaudeAI/comments/1wufk1u/)(1,202점)에서는 “출시가 아니라 발표”라는 불만과 Gemini 3.5 발표 후 미출시 전례를 드는 댓글이 높은 점수를 받았다. Anthropic의 Mythos 제한 공개와 같다는 반론도 있었다.
  - 사실성: r/singularity [“Gemini 4 Argon solved hallucinations.”](https://www.reddit.com/r/singularity/comments/1wuj72j/)(1,573점)에는 “15%인데 solved는 과장이지만 큰 개선은 맞다”, “도구 없이 측정한 평가라 도구를 쓰는 실사용과 다르다”는 반론이 상위였다.
  - 구독: [Google One AI plan 해지 글](https://www.reddit.com/r/GeminiAI/comments/1wv2ste/)(1,297점)에는 작성자 계정 신뢰성을 의심하는 댓글과 “Ultra부터 점진 배포일 뿐”이라는 반론이 붙었다.
  - 가격: “$2/$10은 Fable급 모델로는 파격적”이라는 댓글이 있었지만 소개 가격이다(1절).
- **GeekNews:** [topic 34563](https://news.hada.io/topic?id=34563)(댓글 3개)에서는 모델보다 Antigravity CLI harness가 약하다는 불만이 나왔다. [topic 34588](https://news.hada.io/topic?id=34588)(댓글 2개)에서는 발표 방식이 Anthropic·OpenAI 마케팅을 따라 한다는 의견이 있었다.
- **내부 평가 보도:** Bloomberg는 9월 30일 일부 내부 관계자가 benchmark 지표만으로는 실제 성능을 다 설명하지 못한다고 본다고 보도했다([Bloomberg Law 공개 부분](https://news.bloomberglaw.com/artificial-intelligence/google-grapples-with-employee-skepticism-about-new-gemini-4-1)). 2026-10-06 Chrome으로 다시 열었지만 구독 벽은 그대로였다. 공개 부분은 Google이 신뢰받는 사이버보안 파트너에게 먼저 공개하고 추가 테스트 후 유료 구독자부터 확대한다는 점, 보안 역량 benchmark 하나에서 GPT-6 Astra를 앞섰다는 Google 설명, coding 등 핵심 영역의 성능에 대한 내부 회의론까지다. 2차 보도는 일부 coding·front-end 작업의 약점과 benchmark 과최적화 우려, Google의 반박을 전한다. 원문 본문은 paywall이어서 이 세부 내용은 직접 확인하지 못했다. 익명 관계자 발언이므로 성능 수치로 바꾸지 않는다. Code Arena 9위, AA Coding Agent Index의 Claude Code 조합 대비 열세와 같은 방향인지 자체 과제로 확인한다.

## 10. 목적별 effort 운영안

일반 제공 전이며 접근 권한이 있는 평가자의 시험 설정이다. 다른 작업의 effort sweep을 빌리면 그 사실을 적었다. 2026-10-05 갱신에서 시작 effort는 바뀌지 않았다. 새 독립 평가가 모두 `high` 단일 설정이기 때문이다. 근거 열만 보강했다.

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `high` 비교 시험 | 자체 과제의 테스트·빌드 실패와 비용 확인 후 조정. front-end 작업은 별도로 확인 | 공개 코딩 평가 설정. 낮은 effort 비교는 미확보. Code Arena 9위(preliminary), Mercor APEX-SWE 49.6%(모델 단위 14위) |
| 장기 자율 코딩·대규모 저장소 | `high` 비교 시험 | timeout·출력 잘림은 실행 예산부터 점검 | DeepSWE는 Google 77.9%·AA Antigravity 79로 강하다. FrontierSWE 55.0%와 AA Coding Agent Index 64(Claude Code 조합 68·66 아래)는 약하다 |
| 터미널·환경 구축 | `high` 비교 시험 | 도구 실패 원인이 환경이면 환경을 수정 | Google·AA·Vals 각각 별도 조건. AA 57.1%·$6.78은 GPT-6.1 Sol `max` 56.1%·$1.82와 동급이고 비용이 높다 |
| 코드 리뷰 | 미정 | 탐지율·오탐률·시간·비용을 먼저 측정 | 근거 부족 |
| 문서·리서치·보고서 산출물 | `high` 비교 시험 | 인용·rubric·표현 품질을 별도로 검토 | GDPval-AA 1627 Elo·$1.82, AA-Briefcase 1490 Elo·$5.83(30개 중 17위, 분석·표현 품질 낮음), Mercor APEX-Agents Pass@1 82.2%로 1위(비용 미공개). 평가별 방향이 엇갈리고 effort sweep 없음 |
| 긴 문서·다수 PDF 종합 | 미정 | 실제 문서의 All-pass·인용 누락 평가 | GDP.pdf `high` 21.8%로 GPT-6 계열 `max` 31.0%보다 낮다. GraphWalks로 대체할 수 없음 |
| 사실 정확성이 중요한 질의 | `high` 비교 시험 | 보류와 오답·정답을 따로 기록 | AA-Omniscience `high` 단일 설정 |
| 글쓰기 | 미정 | 자체 blind 평가부터 수행 | Arena Creative Writing 1위지만 Opus 5.5와 동급인 preliminary 선호 투표. 전문 평가 미확보 |
| 업무 자동화·도구 사용 | `medium` | 요구사항·최종 상태 실패 시 `high` 재시험 | Zapier 1.0.6. AutomationBench-AA `high` 77.5%·$0.61로 1위. 조건부 재실행 비용 미확보 |
| computer use | 미정 | offline partial score와 완전 해결을 분리 측정 | OSWorld 조건 제한. Vals CUA-bench 4.83%(8개 중 7위)는 게임 조작 약점 신호. 범용 도입 근거 부족 |
| 장기 도구 세션·역할 분리 | `high` 비교 시험 | 세션 길이·오류 복구·역할 준수 확인. 사용자 교정이 잦은 세션에서 비교 | Agent Arena `high` NI 7.57%로 10위. Fable 5.1·Opus 5.5보다 낮고 Steerability는 1위 |
| 복합 추론·설계 | `high` 비교 시험 | 시간·출력·비용 한도 안에서 평가 | AA 종합 지수 단일 설정 |
| 대량·단순·자동 검증 처리 | 미정 | 품질 하한과 성공 건당 비용 측정 | 낮은 effort·저가 Gemini 4 tier 미확보 |

### 운영 규칙

1. 기존 Daily를 유지하고, Argon 접근을 확인한 뒤 같은 업무 표본으로 비교한다. D+5 독립 평가에서도 코딩·긴 PDF·장기 도구 세션은 기존 상위 모델보다 앞서지 않았다.
2. 업무 자동화는 `medium`부터 시작한다. `frontier.py`는 구간이 부족해 `high`를 Daily=Hard로 출력하지만, 1.21%p 차이와 표본 한계를 고려해 시작 설정을 낮췄다.
3. `high` 단일 측정만 있는 작업은 최적 effort를 판정하지 않는다. `medium`을 빌려 쓰면 실험적 설정으로 기록한다.
4. 최종 상태·테스트·근거를 검증하고, latency·토큰·정규/소개 단가·fallback·Continuation 사용을 함께 기록한다.
5. 일반 공개와 소개 기간 종료 시 모델 ID·guardrail·단가를 다시 확인한다.

## 11. 해석상 한계

- 공식 표는 벤더 자체 측정·다른 벤더 자기보고·평가자 직접 측정을 결합한다. 같은 표에 있는 숫자가 동일한 실행 계약을 보장하지 않는다.
- Science verifier timeout, OSWorld best-of-three·partial score, LVBench frame 예산은 직접 우열 판단을 제한한다.
- AA의 1M continuation과 Vals의 262K 출력 설정이 다르다. 소개·정규 가격 기준도 다르다.
- AA·Vals·Zapier는 직접 공개 평가지만 출시 전 접근 관계·반복 횟수·모든 fallback 처리를 확인하지 못했다. 일반 제공 모델의 독립 재현 결과와 구분한다.
- 지수 비용을 개별 코딩·PDF 작업 비용으로 사용하지 않는다. 정규 가격 환산은 동일 토큰 구성을 가정하며 실제 재측정이 아니다.
- 공개 API 계약과 일반 사용자 표본이 부족하다. benchmark 순위·내부 성공 사례가 기존 Daily 교체의 충분조건은 아니다.
- D+5 갱신의 AA 구성 평가 값과 Coding Agent Index의 벤치마크별 점수는 페이지 표가 아니라 차트 label을 막대 순서대로 대응시켜 읽었다. AA 구성 평가의 비용은 소개 단가 기준으로 보이며, 정규 단가 환산은 추정치다.
- AA Coding Agent Index는 모델과 벤더 harness를 함께 평가한다. Agent Arena·Arena는 실사용 신호·선호 투표이며 과제 성공률이 아니다. Arena의 Argon 결과는 preliminary다.
- Mercor APEX·Andon Labs·Epoch scorecard의 Argon 결과는 평가 기관이나 벤치마크 제작자가 보고한 값이며, 일반 공개 전 접근 경로와 반복 횟수는 확인하지 못했다. APEX와 Blueprint-Bench 2는 비용을 공개하지 않아 frontier 계산에 넣지 않았다.

## 12. 갱신 대기 자료

2026-11-10에 아래 모든 행의 원출처를 재시도했다. Defuddle 추출 실패와 동적 표 누락은 웹 도구·실제 Chrome으로 보완했다. `목록에 없음`은 읽은 범위에 한정하고 접근 실패를 미게시로 쓰지 않는다. 1~11절·13.1~13.3절은 과거 확인일과 수치를 보존한다.

| 자료 | 작업 유형 | 현재 상태 | 확인일 |
| --- | --- | --- | --- |
| 일반 제공일·모델 ID·effort 기본값·Continuation API 계약 | 전체 | **재확인·변경.** 10월 13일 API GA, `gemini-4-argon`, `low/medium/high`·기본 medium 유지. Interactions client-side continuation 신규 지원 확인(13.4절) | 2026-11-10 |
| 소개 가격 종료일·cache 저장/쓰기·장문 가격 구간 | 전체 | **재확인.** Standard $2/$10/$0.10은 11월 30일까지, 12월 1일부터 2배. implicit cache만 지원. 입력 길이별 할증 구간 없음. Batch·Flex·Priority 상세는 10월 21일 기록이며 이번에는 Standard 탭을 확인 | Standard 2026-11-10; 나머지 2026-10-21 |
| AA `medium` 이하 지수·구성 평가 비용·반복/CI | 복합 추론·설계 | **일부 갱신.** v5.0.1 high 50.41·$9.95/task. 내장 데이터에서 현재 구성 평가 비용과 Briefcase CI 확보(13.4절). 낮은 effort·대부분 구성 평가 반복/CI·fallback 상세는 여전히 미확인 | 2026-11-10 |
| CursorBench·FrontierCode·VulcanBench·SlopCodeBench·공통 harness의 DeepSWE | 코딩 | **일부 갱신.** CursorBench 4.0 세 effort 유지. FrontierCode는 2.0·132과제로 교체, 실제 Chrome 전체 표에서 Devin CLI의 low/medium/high 21.5/23.4/26.3%·$3.98/$5.69/$6.51 확보. AA 실행의 별도 high 값과 구분. Senior SWE-Bench Mini-SWE-Agent medium Tasteful pass@1 27.7% 신규 확인. VulcanBench·DeepSWE·OpenBench·FrontierHarness 읽은 목록에는 Argon 없음. SlopCodeBench 표시 16/24 run에는 없고 나머지는 미확인 | 2026-11-10 |
| GDP.pdf·AA-LCR·MLCR-AA의 effort별 완전 해결·비용 | 긴 문서·다수 PDF 종합 | **일부 갱신.** AA high GDP.pdf 21.8%·$0.5187/task, AA-LCR 79.67%, MLCR Pass Rate 13.89% 재확인. 비용은 AA $4/$20 표시 기준. 낮은 effort·현재 LCR/MLCR 비용과 MLCR Accuracy·Completeness 재확인 미완료 | 2026-11-10; MLCR 세부값 2026-10-21 |
| Hemingway-bench·Whats_AI·코드 리뷰 평가 | 글쓰기·코드 리뷰 | **일부 해소.** Hemingway 본 글쓰기 표에는 Argon 없음(DAYJOB 하위 표와 분리). Whats_AI 공개 프로필에서 ToneBench 원출처 발견·scorecard 확인. high 1595 Elo·$0.227/script. no thinking 표기는 공식 기본 medium과 충돌해 설정 비교에서 제외. X 실제 Chrome은 403. 코드 리뷰 탐지율·오탐률·비용은 미확인 | 2026-11-10 |
| 일반 제공 버전 safeguard·전환·보존 정책·system/model card | 전체 | **일부 갱신.** model card·Safety & Security Report 링크 재확인. Interactions 55일·store=false/background 제약 유지. 10월 26일부터 유료 GenerateContent 신규 프로젝트도 기본 요청 저장(기존 프로젝트 설정 유지). 실제 거절·오차단·fallback 조건은 미확인 | 2026-11-10 |
| 공개 후 실사용·일반 접근 모델의 독립 재현 | 전체 | **일부 해소.** ToneBench는 Gemini API·10월 13일 실행·10대본×5회 명시. Agent Arena 11월 8일 Argon 53,301 session. HN 출시 스레드 현재 1705점·1199댓글을 확인했으나 신규 후기 전체를 통제 표본으로 검증하지 않음. GeekNews 실제 Chrome은 Forbidden | 2026-11-10 |
| Agent Arena·Vals CUA-bench·Vending-Bench 2 | 장기 도구 세션·computer use·업무 자동화 | **갱신.** Agent Arena NI 10.83% ±0.87·P50 $0.77·8/57. CUA 4.83%·$193.78/trial·8/9 유지. Vending $13,718.16 ±$3,100 유지·현재 4위. Arena Defuddle 403 후 Chrome도 Forbidden이나 웹 원출처 표는 읽음 | 2026-11-10 |
| AA-Briefcase 갱신 Elo | 문서·리서치·보고서 산출물 | **갱신.** 1485.03 Elo(CI 1475.12~1495.39)·$11.6555/task. GDPval-AA 1630.66(CI 1610.37~1650.95)도 확인하되 현재 비용 미확인. Elo 재산정을 모델 자체 변화로 읽지 않음 | 2026-11-10 |
| Epoch AI 모델 페이지·ECI·FrontierMath Tier 4 v2 | 복합 추론·설계 | **갱신.** ECI 167·239개 중 7위, FrontierMath Tier 4 v2 78% 유지. 개별 effort·반복·CI·작업당 비용 미확인 | 2026-11-10 |
| Blueprint-Bench 2 수치 | 시각·공간 추론 | **재확인.** 0.544 유지. Carbon·Human 공동 1위 다음 표시 3위(모델 중 2위). Human은 부분 표본이므로 직접 비교 제한 | 2026-11-10 |
| Mercor 순위 원자료 | 지식작업·코딩 | **일부 갱신.** APEX-Agents high Pass@1 82.4% ±4.3 유지·표시 2위, APEX-1 high Mean Score 81.1% ±2.0·표시 1위. APEX-SWE는 Integration 71.3%만 현재 추출 확인, 전체 Argon 49.2% ±6.6의 재확인은 미완료. 종합 순위 없음 | 2026-11-10; SWE 전체 2026-10-21 |
| ARC Prize effort별 결과 | 복합 추론·설계 | **일부 재확인.** 현재 기본 ARC-AGI-3 Standard 표에 Argon 49.8%·평가 전체 $5.8K를 확인. 현재 ARC-AGI-2의 세 effort 표는 다시 읽지 못해 13.2절·가이드의 10월 21일 확인값을 유지 | ARC-AGI-3 2026-11-10; ARC-AGI-2 2026-10-21 |

미해소 항목은 원자료 확보 시 다시 확인한다. Carbon 초판과 전체 모델군 재계산은 이번 범위에 추가하지 않았다. 예정된 가격 사건은 **2026-12-01 정규 가격 전환**이다.

## 13. 이후 변경

### 13.1 2026-10-13 API GA — 2026-10-21 확인

[API 변경 기록](https://ai.google.dev/gemini-api/docs/changelog), [모델 문서](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon), [새 모델 가이드](https://ai.google.dev/gemini-api/docs/latest-model)를 대조했다. 공식 ID는 `gemini-4-argon`이며 유료 Gemini API·AI Studio와 Managed Agents의 Antigravity agent에서 지원한다. 입력은 text·image·video·audio·PDF, 출력은 text다. [model card](https://deepmind.google/models/model-cards/gemini-4-argon/)는 knowledge cutoff를 2026년 3월로 밝힌다.

- **effort:** `low/medium/high`, 기본값 `medium`. Google은 일반 코드·agent 작업에도 `medium`을 권하고, 어려운 수학·과학·코딩은 `high`와 long decode로 비교하도록 안내한다. 지원 목록에는 thinking off·`minimal`이 없다. 이전 세대 budget 계약을 그대로 옮기지 않는다. [Thinking](https://ai.google.dev/gemini-api/docs/thinking)
- **토큰·실행:** 입력·thinking·출력이 **1,048,576토큰 하나를 공유**한다. Interactions 동기 실행은 65,536을 넘는 output limit에서 400을 반환한다. 그 이상은 `background=true`와 명시적인 `max_output_tokens > 65536`을 쓰며 서버가 64K hop을 이어 실행한다. `background=true`만 설정하면 여전히 64K다. `max_output_tokens`는 thinking도 포함한다. GenerateContent는 client-side continuation을 지원하지만 Interactions client-side continuation은 예정 상태다. [Long decode](https://ai.google.dev/gemini-api/docs/long-decode)
- **캐시·가격 구간:** implicit caching만 지원한다. explicit cache 저장/쓰기 단가를 다른 Gemini 모델에서 가져오지 않는다. 공식 Argon 가격 표에는 입력 길이별 할증 구간이 없다. [가격](https://ai.google.dev/gemini-api/docs/pricing)

공식 가격을 100만 토큰당 USD로 정리했다. 출력 가격에는 thinking이 포함된다. Free tier는 지원하지 않는다.

| API 실행 경로 | 11월 30일까지 입력 / 출력 / 캐시 읽기 | 12월 1일부터 입력 / 출력 / 캐시 읽기 |
| --- | --- | --- |
| Standard | $2 / $10 / $0.10 | $4 / $20 / $0.20 |
| Batch·Flex | $1 / $5 / $0.05 | $2 / $10 / $0.10 |
| Priority | $3.60 / $18 / $0.18 | $7.20 / $36 / $0.36 |

**제공 경로를 구분한다.** [Gemini 앱 release notes](https://gemini.google/release-notes/)는 10월 13일 Pro·Ultra 대상 전 세계 점진 배포를 발표했다. [Antigravity 모델 표](https://antigravity.google/docs/models/)는 Pro 유료(체험 제외)·Ultra·Enterprise를 지원하며 Free·Plus는 제외한다. Argon은 Antigravity App·CLI·IDE extensions에서 지원하고 **Antigravity IDE 자체는 미지원**이다. API GA를 모든 구독·모든 제품에서의 제공 보장으로 읽지 않는다. Vertex AI의 개별 모델 계약·지역·quota는 이번 갱신에서 확정하지 않았다.

**보존·safeguard도 경로별로 다르다.** [Interactions 문서](https://ai.google.dev/gemini-api/docs/interactions-overview)는 기본 `store=true`, 유료 55일 보존과 7·14·28·55일 설정을 명시한다. `store=false`는 background와 호환되지 않고 후속 `previous_interaction_id`를 쓸 수 없다. 이는 Interactions 객체의 보존이며 ZDR 보장이 아니다. [유료 API 약관](https://ai.google.dev/gemini-api/terms)은 기본 유료 서비스의 제품 개선용 학습 제외와 abuse monitoring용 제한 보관을 구분한다. 초대 전용 Contributor 경로는 별도 데이터 이용 조건이 있어 기본 유료 정책을 확대 적용하지 않는다. model card와 연결된 Safety & Security Report가 새로 게시됐고, model card는 Gemini 3.1 Pro 대비 unjustified refusal 9.60%p 감소를 보고한다. 이는 내부 자동 평가의 상대 변화이며 일반 API의 실제 거절률·fallback 계약은 아니다. Fairwind의 guardrail 제거·Enterprise ZDR은 기존 파트너 조건으로 남는다.

### 13.2 2026-10-21 신규·갱신 평가

**일반 코딩:** [CursorBench 4.0](https://cursor.com/cursorbench)와 [FrontierCode](https://cognition.com/frontiercode)의 공개 전체 표를 읽었다. 점수와 작업당 비용은 각 평가 안에서만 비교한다. CursorBench의 token·step도 원표와 대조했으며, 공개 CI·반복 수·Argon fallback 상세는 미확인이다. FrontierCode의 Score와 별도 Flag/Pass Rate를 혼합하지 않았다. FrontierCode Main·Extended는 다른 비교 단위다.

| 비교 단위 | `low` 점수·USD/task | `medium` 점수·USD/task | `high` 점수·USD/task | 판단 |
| --- | --- | --- | --- | --- |
| CursorBench 4.0 | 50.6%·$4.09 | 52.8%·$4.39 | 52.9%·$4.57 | `medium` 시작. high의 +0.1%p는 동급 범위 |
| FrontierCode Main | 47.2%·$7.40 | 47.5%·$6.74 | 45.9%·$11.11 | `medium`이 low·high를 지배 |
| FrontierCode Extended | 60.6%·$6.14 | 60.5%·$5.62 | 59.4%·$9.23 | high는 지배됨. low와 동급인 더 싼 `medium` 시작 |

CursorBench에서 `medium` → `high`는 비용 +4.1%, 점수 +0.1%p다. 한계 가성비는 7.333 → 0.5556%p/$로 0.08배다. 모델군과 Argon 단독 계산 모두 Daily=Hard `medium`이다. FrontierCode Main도 두 계산에서 `medium`이며, Extended 참고값은 `low`다. **표본 한계·벤더 가이드:** Extended의 0.1%p 차이를 확실한 우위로 읽지 않고 최저 비용 `medium`으로 판단했다. 일반 코딩의 시험 시작점을 기존 `high`에서 `medium`으로 내린다. 높은 effort의 점수 하락 원인은 원자료로 확정하지 못했다.

**복합 추론:** [ARC Prize leaderboard](https://arcprize.org/leaderboard)의 10월 13일 **ARC-AGI-2 semi-private**는 `low` 42.1%·$0.074/task, `medium` 87.1%·$0.137/task, `high` 91.3%·$0.325/task다. 모델군·단독 계산 모두 Daily `medium`, Hard `high`다. high는 +4.2%p에 비용 약 2.37배이므로 실패·검증 요구가 있을 때 비교한다. ARC-AGI-1은 medium/high 98.5%로 포화되어 선택 근거로 쓰지 않았다. ARC-AGI-3 Standard는 low 49.8%·평가 전체 $5.8K, medium 46.3%·$6.2K이며 Provider Adapter는 high 97.3%·$4.6K, medium 97.3%·$5.0K, low 97.5%·$4.8K다. harness와 비용 종류가 달라 ARC-AGI-2와 합산하거나 과제당 비용으로 바꾸지 않는다.

**장기 도구 세션:** [Agent Arena](https://arena.ai/leaderboard/agent) 10월 20일 갱신에서 Argon `high`는 NI **12.03% ±1.06**, 37,164 session, P50 **$1.08/task**, 57개 중 6위다. Sol `max` 13.55% ±1.71·$0.77와 Fable `max` 14.17% ±1.95는 CI가 겹친다. Opus 5.5 `max` 20.92% ±2.50·$6.18보다는 낮다. 이전 7.57%와의 차이는 표본·비교군·시점 변화여서 모델 개선으로 단정하지 않는다. high 단일 설정이므로 effort 최적점은 여전히 미정이다.

**지식작업·긴 문서:** [AA 평가 페이지](https://artificialanalysis.ai/evaluations/mlcr-aa)의 내장 Argon `high` 데이터에서 AA-Briefcase **1485.76 Elo(CI 1475.63~1495.84)**, GDPval-AA **1623.11(CI 1601.99~1644.23)**, GDP.pdf **21.8% All-pass**, AA-LCR **79.67%**를 확인했다. 새 **MLCR-AA**는 Pass Rate **13.89%**, Accuracy **32.78%**, Completeness **31.67%**다. MLCR은 private expert/compound 의료 기록 60문항·각 3회이며 세 judge 다수결로 완전성과 무모순을 함께 본다. 현재 작업당 비용은 재확보하지 못했으므로 4절 과거 비용과 새 점수를 묶어 frontier를 만들지 않았다. [AA 모델 페이지](https://artificialanalysis.ai/models/gemini-4-argon)의 지수는 53·$1.99로 같고 새 속도는 **83.2 output tokens/s**다. 속도는 workload·provider·출력 길이 조건을 따로 확인해야 한다.

[Epoch AI](https://epoch.ai/models/gemini-4-argon)는 **ECI 166·253개 중 5위**, FrontierMath Tier 4 v2 **78%**를 게시했다. Opus 5.5·Astra ECI 169, 해당 FrontierMath 95%·98%와 구분한다. 모델 페이지·실제 렌더링을 대조했지만 개별 effort·반복·CI·작업당 비용을 확보하지 못해 별도 frontier로 넣지 않았다. Epoch의 가격 metadata $3.60/$18은 Standard가 아닌 현재 Priority 단가와 같아 범용 가격표로 쓰지 않는다.

[Mercor APEX-Agents](https://www.mercor.com/apex/apex-agents-leaderboard/)는 Argon `high` Pass@1 **82.4% ±4.3**으로 1위이며 Sonnet·Opus 상위와 구간이 겹친다. [APEX-SWE](https://www.mercor.com/apex/apex-swe-leaderboard/)의 Terminus-2 전체 목록은 **49.2% ±6.6**다. [Vals CUA-bench](https://www.vals.ai/benchmarks/cua_bench)는 **4.83%·$193.78/trial**(정규 단가), 9개 중 8위다. [Vending-Bench 2](https://andonlabs.com/evals/vending-bench-2)는 **$13,718.16 ±$3,100·3위**, [Blueprint-Bench 2](https://andonlabs.com/evals/blueprint-bench-2)는 **0.544·모델 중 1위**로 점수가 같다. 모집단 증가에 따른 순위 변화를 성능 변화로 읽지 않는다.

### 13.3 권장 변경과 남은 확인 범위

| 항목 | 이전 → 현재 | 이유 |
| --- | --- | --- |
| 일반 코딩 시작 effort | `high` 비교 시험 → **`medium` 비교 시험** | CursorBench·FrontierCode의 세 effort와 공식 기본값이 함께 지지 |
| 복합 추론 시작 effort | `high` 비교 시험 → **`medium` 시작·`high` 승격 비교** | ARC-AGI-2의 품질·비용 곡선. 다른 추론 작업으로 빌린 근거임을 명시 |
| 업무 자동화 | `medium` 시작 유지 | 기존 Zapier sweep과 공식 가이드. 실패 시 high 재시험의 조건부 비용은 여전히 미공개 |
| 장기 자율 코딩·터미널·문서·장기 도구 세션 | 기존 Daily 유지·high 비교 시험 유지 | 새 다중 effort 근거가 해당 비교 단위에는 부족함 |
| API 접근 | 제한 공개 → 유료 API GA | 앱·Antigravity 구독·제품별 조건은 별도 적용 |

공개 후 통제된 자체 업무 평가, 코드 리뷰·전문 글쓰기, AA의 낮은 effort·현재 구성 평가 비용과 fallback 상세는 남아 있다. Whats_AI는 브라우저 재시도도 실패했다. 신규 공개 결과가 GA 이후 동일 모델·동일 계약의 재측정인지 일괄 확정하지 않는다.

### 13.4 2026-11-10 대기 자료 재확인

**계약·운영:** [모델 문서](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon)·[thinking](https://ai.google.dev/gemini-api/docs/thinking)·[가격](https://ai.google.dev/gemini-api/docs/pricing)·[long decode](https://ai.google.dev/gemini-api/docs/long-decode)를 실제 Chrome에서 읽었다. ai.google.dev 문서는 aistudio.google.com/docs로 이동한다. 모델 ID·기본 medium·통합 1,048,576토큰·소개 가격 종료일은 유지됐다. **Interactions client-side continuation이 이제 지원된다.** Python 2.34.0+, JavaScript 2.32.0+, Go 1.77.0+, Java 1.80.0+, .NET 1.28.0+ SDK가 foreground의 hop을 자동 연결한다. Streaming hop은 65,536, non-streaming hop은 32,768토큰이며, 큰 `max_output_tokens`와 continuation으로 잔여 통합 한도까지 생성한다. `store=false`도 가능하지만 background는 `store=true`를 요구한다. 이전의 “동기 64K 초과는 400·background 필수”를 현재 계약으로 적용하지 않는다. [변경 기록](https://ai.google.dev/gemini-api/docs/changelog)의 10월 26일 항목은 **유료 GenerateContent 신규 프로젝트의 요청 저장 기본 활성화**를 명시한다. 기존 프로젝트 설정은 유지하며 요청별 `store=false` 또는 dashboard로 끌 수 있다. [Interactions](https://ai.google.dev/gemini-api/docs/interactions-overview)의 유료 55일 보존은 유지된다.

[Antigravity](https://antigravity.google/docs/models/)는 Pro 유료·Ultra·Enterprise 외에 **지원 premium 기기에서의 Pro 체험 예외**를 명시한다. 현재 문서의 지원 환경 표시는 App·CLI·IDE이나 모델별 IDE 지원 여부를 별도 대조하지 못했다. 10월 21일의 IDE 제외·모든 Pro 체험 제외를 현행 확정 계약으로 확대하지 않는다. [Gemini 앱](https://gemini.google/release-notes/)의 Pro·Ultra 점진 배포 공지는 유지된다.

**AA 새 비교 단위:** [Argon 모델 페이지](https://artificialanalysis.ai/models/gemini-4-argon)의 공개 내장 데이터에서 확인했다. 지수는 **v5.0.1·50.41(표시 50)**, 가중 평균 **$9.9466/task**, 출력 **66 tok/s**다. v4.3.2와 구성 평가·가중치가 달라 직접 점수·비용 증감으로 해석하지 않는다. AA는 $4/$20·cache 95% 할인 단가를 표시하며 공식 소개 Standard $2/$10과 다르다. AA 비용을 현재 API 실청구액으로 단정하거나 단순 2배 환산하지 않는다. AA 비용 세부에는 cache-write 항목도 있어 실제 Argon implicit cache 청구 대응은 미확인이다.

| 비교 단위(AA harness, high) | 현재 점수 | 현재 USD/task | 공개 불확실성 |
| --- | ---: | ---: | --- |
| AA-Briefcase v1.1 | 1485.03 Elo | $11.6555 | 95% CI 1475.12~1495.39 |
| AutomationBench-AA | 77.5135% | $1.2173 | 반복·CI 미확인 |
| Terminal-Bench 4.0 | 57.0707% | $13.5603 | 반복·CI 미확인 |
| FrontierCode 2.0 | 25.7076% | $18.7370 | AA 실행; Cognition 원표와 별도 단위 |
| GDP.pdf All-pass | 21.8% | $0.5187 | 반복·CI 미확인 |
| Terminal-Bench Science 0.1 | 52.8571% | $24.3930 | Google timeout 변경 평가와 별도 |

GDPval-AA는 1630.66 Elo(CI 1610.37~1650.95)이나 현재 비용은 없다. AA-LCR 79.67%·MLCR Pass Rate 13.89%는 유지됐다. 이번 표는 모두 high 단일 설정이라 최적 effort를 판정하지 못한다. [CursorBench 4.0](https://cursor.com/cursorbench)의 low/medium/high는 이전 50.6/52.8/52.9%·$4.09/$4.39/$4.57과 같다. [FrontierCode](https://cognition.com/frontiercode)는 10월 27일 **2.0·132과제**로 교체됐으며 이전 Main·Extended 수치를 현재판으로 재사용하지 않는다. [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/)의 Mini-SWE-Agent medium **Tasteful pass@1 27.7%**는 별도 correctness·taste 복합 기준이고 비용·CI는 미확인이다.

같은 날 실제 Chrome에서 확보한 Cognition **FrontierCode 2.0 전체 effort 표**는 Devin CLI로 Argon **low 21.5%·$3.98/rollout, medium 23.4%·$5.69, high 26.3%·$6.51**이다. 별도 Pass rate는 23.8/26.1/29.1%, Flag rate는 1.4/0.9/1.7%이며 선택에는 weighted Score를 썼다. 출력 토큰은 63.3K/123.9K/148.6K다. CI·반복·Argon fallback은 미확인이다. 모델군 범위 입력과 단독 입력 모두 high Daily=Hard가 나온다. medium→high는 **+2.9%p·비용 +14.4%**다. **벤치마크 충돌:** CursorBench는 medium을 지지하므로 더 싼 medium 시작을 유지하고, Cognition 2.0의 high를 실패 과제의 승격 비교로 둔다. AA의 FrontierCode 2.0 high 25.7076%·$18.7370은 AA harness·list-price 비용의 별도 비교 단위다.

**글쓰기 공백 일부 해소:** [Whats_AI 공개 프로필](https://x.com/Whats_AI)이 가리킨 [ToneBench Argon high scorecard](https://benchmark.towardsai.com/models/gemini-4-argon-high.html)는 11월 보드에서 **Writing Score 76.2/100, Writing Elo 1595(95% 1553~1640), $0.227/script, 86개 모델 중 38위**다. Google Gemini API·`gemini-4-argon` high로 **10월 13일 10대본×5회=50초안**을 생성하고 네 judge가 평가했다. AI 교육 YouTube 대본의 voice·길이·구성을 평가하며 정확한 rubric·일부 참조 자료는 비공개다. [다른 설정](https://benchmark.towardsai.com/models/gemini-4-argon.html)은 “level 미지정·no thinking” 1406 Elo·$0.064로 표기하지만 공식 기본 medium과 충돌한다. 이를 공식 thinking-off·low·medium 결과로 바꾸지 않고 비교 계산에서 제외했다. 검증된 high 단일 설정만 frontier에 넣었다. 범용 글쓰기 권장은 미정으로 유지한다. Hemingway 페이지의 Argon 값은 DAYJOB 하위 평가여서 글쓰기 결과로 쓰지 않는다.

**실사용·기타:** [Agent Arena](https://arena.ai/leaderboard/agent)의 11월 8일 Argon high는 **NI 10.83% ±0.87·53,301 session·P50 $0.77·57개 중 8위**다. Sol max 12.53% ±1.12와 CI가 겹친다. 표본·시점 변화가 있어 10월 20일 값과 모델 자체의 개선·저하를 판정하지 않는다. [Epoch](https://epoch.ai/models/gemini-4-argon)의 **ECI 167·7/239**, FrontierMath Tier 4 v2 **78%**를 확인했다. [APEX-Agents](https://www.mercor.com/apex/apex-agents-leaderboard/) **82.4% ±4.3**은 유지·표시 2위이고, [APEX-1](https://www.mercor.com/apex/apex-v1-leaderboard/)은 **81.1% ±2.0·표시 1위**다. [Vending-Bench 2](https://andonlabs.com/evals/vending-bench-2)의 잔고와 [Blueprint-Bench 2](https://andonlabs.com/evals/blueprint-bench-2)의 0.544는 유지됐지만 Carbon 추가로 각각 표시 4위·3위가 됐다. 순위 변화를 모델 변화로 읽지 않는다.

**목적별 effort 판단:** 일반 코딩·업무 자동화 medium, 복합 추론 medium→high, 장기 자율 코딩·터미널·문서·장기 도구 세션의 high 비교 시험을 유지한다. 일반 코딩 high 승격은 새 Cognition 2.0이 지지하지만 CursorBench와 충돌해 Daily는 medium으로 둔다. 글쓰기는 근거 미확보에서 **범위가 제한된 ToneBench 근거 확보·범용 권장 보류**로 바뀐다. [FrontierCode 변경 기록](https://cognition.com/frontiercode)과 다른 평가에 **Gemini 4 Carbon**이 추가됐으므로 Argon만의 계산은 Gemini 4 전체 선택이 아니다. Carbon 초판·전체 모델군 비교는 별도 재계산 사건으로 남긴다.

실제 Chrome의 X는 403, GeekNews·Agent Arena는 Forbidden이었다. 웹 원출처에서 Agent Arena 표를 읽었지만 X 신규 실사용 전체 표본·GeekNews 댓글을 실제 브라우저로 확보하지 못했다. AA 낮은 effort, 코드 리뷰, 조건부 재실행 비용, 일부 동적 전체 표는 계속 미확인이다.

## 최종 평가

**2026-11-10에도 Argon의 일반 코딩·업무 자동화 `medium`, 복합 추론 `medium` → `high` 비교 시험을 유지한다.** 새 AA 지수·가격 기준과 ToneBench를 반영했지만 전체 모델군 선택은 Carbon 검토까지 보류한다. 업무 자동화의 강점만으로 긴 PDF·computer use·모든 장기 agent 작업을 대체하지 않는다. 자체 업무의 완전 해결률·수정 부담·성공 건당 비용을 확인한 뒤 Daily를 바꾼다.

관련 문서: [[AI/gemini/gemini-model-selection|Gemini 모델·effort 선택 가이드]], [[AI/gemini|Gemini]], [[AI/ai-benchmarks|AI Benchmarks]]
