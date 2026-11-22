---
title: Claude 모델·effort 선택 가이드
tags:
  - claude
  - ai/model
  - ai/benchmark
aliases:
  - Claude 모델 선택 가이드
---

# Claude 모델·effort 선택 가이드

#claude

> [!abstract] TLDR
>
> - **출처:** [[AI/claude/claude-fable-5.2|Fable 5.2 보고서]], [[AI/claude/claude-haiku-5.5|Claude Haiku 5.5 보고서]], [[AI/claude/claude-sonnet-5.5|Claude Sonnet 5.5 보고서]], [[AI/claude/claude-opus-5.5|Claude Opus 5.5 보고서]], [[AI/claude/claude-fable-5.1|Claude Fable 5.1 보고서]], AA Intelligence Index v4.3.2, AA Coding Agent Index v1.5, CursorBench 4.0, FrontierCode v1.1, Terminal-Bench 4.0, AA-Briefcase v1.1, Vals Index v2.1, VulcanBench Frontier v4, Zapier AutomationBench 1.0.6, Agent Arena, [Bug Hunt Bench](https://bughunt.productcompass.pm/data/benchmark.json), [MacroscopeBench](https://macroscope.com/benchmark)
> - **개발자 가이드:** Addy Osmani, [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/) (2026-11-09 발행, 11월 18일 반영). 신규 작업은 Opus 5.5 `medium`에서 시작하고, 자동 검증이 가능하면 실패분만 높은 effort로 재시도한다. 작업별 시작점과 평가 방법은 1.4절을 따른다.
> - **원문 기준:** 2026년 11월 10일(Fable·Mythos 5.2 초판 및 재계산). 현 모델군 Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5; Mythos 5.2는 검증 조직용 대응 제품, Fable 5.1은 이전 세대 기준점. Fable 가격은 11월 10일 확인; 기존 가격·평가 snapshot은 각 절 날짜를 따른다. 같은 날 Opus·Sonnet·Haiku 대기 자료를 재확인했으며 3.6절을 추가했다. 코드 리뷰는 같은 날 Bug Hunt Bench의 10월 27일 원자료를 재확인해 3.7절에 반영했다.
> - **주제:** 작업 유형별 Claude 모델·effort 선택
> - **핵심 결론:** 11월 10일 기존 모델 대기 자료 재확인에서 글쓰기 Daily/Hard를 Opus `high`/`xhigh`로 바꾸고 `max` 자동 승격을 해제했다. 범용 Daily는 Opus 5.5 `medium`을 유지하고 Hard는 Fable 5.2 `high`로 바꾼다. 일반 코딩·복합 추론의 승격 대상도 Fable `high`로 갱신한다. 사실 질의 Daily는 Fable `low`, 문서 산출물 Hard는 Sonnet `xhigh`로 바꾼다. 터미널은 Opus·Sonnet, 자동화는 Sonnet `xhigh`/`max`, 대량 처리는 Haiku `low`를 유지한다. Fable `xhigh`·`max`의 적용은 작업·harness별 이득을 확인한 뒤 결정한다. 코드 리뷰는 Opus `medium`/`xhigh`/`max`를 유지하고, 저장소 전체 버그 탐색·수정은 Sonnet `high`와 비용·시간을 허용할 때 `max`를 별도 비교한다.
> - **적용 조건:** API 작업당 비용과 공개 벤치마크 기준이다. 규칙 참고값은 판단 보조이며, 실제 도입은 자체 업무 표본의 완전 해결률·성공 건당 비용·사람의 수정 부담으로 확인한다.

## 1. 현재 권장안

### 1.1 작업 유형별 선택

2026년 11월 10일 계산은 **직전 권장 Daily**의 같은 비교 단위 점수를 품질 하한으로 쓴다. 새 권장을 계산한 뒤 하한을 다시 바꾸지 않았다. AA v5.0.1·FrontierCode 2.0은 구버전과 연결하지 않고 3.5절에 새 비교 단위를 만들었다. Haiku는 AA에 Default Fallback 표기가 없어 이번 신규 family 계산에서 제외했다. Mythos 독립 곡선은 없으므로 Fable과 중복 집계하지 않는다. 이전 표와 다른 값은 현재 날짜의 비교 단위를 우선한다.

| 그룹 | 작업 유형 | Daily | Hard | 최후 승격 | 규칙 참고값 | 근거 |
| --- | --- | --- | --- | --- | --- | --- |
| 코딩 | 일반 코딩·디버깅·리팩터링 | Opus 5.5 `medium` | Fable 5.2 `high` | Fable 5.2 `xhigh`(실측 후) | 공식 FC 2.0: Daily Opus `medium`, Hard Fable `xhigh` / AA FC 2.0: Daily Fable `low`, Hard Fable `high` | 벤치마크 충돌·벤더 가이드·행동 문제: 비용이 낮은 공식 Daily Opus `medium`을 유지한다. Hard는 AA에서 최고인 Fable `high`로 올리고 공식 `xhigh`는 검증 실패 후 과제별 비교한다. 공식 Fable `high` 45.3%·$6.72는 Opus `max` 45.5%·$12.82와 동급이나 Opus `xhigh` 43.4%·$5.18도 비용 우선 대안이다. Fable `low`·`medium`의 중도 종료를 확인한다. Cursor는 새 prompt·harness여서 모델군 합산에서 제외 |
| 코딩 | 장기 자율 코딩·대규모 저장소 | Opus 5.5 `high` | Opus 5.5 `xhigh` | Fable 5.2 `high` → `xhigh`(자체 평가 후) | 기존 VulcanBench: Daily = Hard Opus `medium` / 새 FC 2.0은 일반 코딩 행 참고 / FrontierSWE는 `max` 단일값·비용 미확보 | 벤치마크 충돌·벤더 가이드·표본 한계: 기존 장기 Daily/Hard는 유지하고 과거 Fable 5.1 전환 후보를 Fable 5.2로 갱신한다. FrontierSWE v2 69.9%는 Opus 62.3%보다 높지만 모두 `max`·20시간/과제·비용 미확보다. Fable 일반 코딩의 `high` 우세를 인접 근거로 쓰며, 독립 장기 effort sweep 확보 전 전역 `max`로 올리지 않는다 |
| 코딩 | 터미널·환경 구축 | Opus 5.5 `high` | Opus 5.5 `xhigh` | Sonnet 5.5 `max` | AA TB 4.0: Daily Opus `high`, Hard Opus `xhigh`, 최후 Sonnet `max` / 기존 공식 TB도 동일 | 새 AA 비교 단위에서도 유지. Fable `high` 59.60%·$13.47, `xhigh` 61.62%·$20.81, `max` 59.60%·$31.59는 Sonnet `max` 63.64%·$12.65에 지배당한다. 공식 Fable `max` 67.6±1.8%p는 offline·10회/과제이고 Opus `xhigh` 66.4±2.6%p는 5회/과제로, 동일 frontier에 섞지 않는다. Vals는 또 다른 실행이다 |
| 코딩 | 코드 리뷰 | Opus 5.5 `medium` | Opus 5.5 `xhigh` | diff 리뷰: Opus 5.5 `max`; 저장소 전체 탐색·수정: Sonnet 5.5 `max` 비교 | MacroscopeBench 및 Bug Hunt Opus 단독: `medium`/`xhigh`/`max`; Bug Hunt Sonnet 단독: Daily = Hard `high`, 최후 `max` | 11월 10일 재확인. 직접 diff 리뷰의 Macroscope F1 Score·SNR·리뷰당 비용을 우선해 기본 경로를 유지한다. Bug Hunt는 105개 심은 버그의 실제 수정 수로 Opus `medium` 30.3·$15.68 → `xhigh` 36.0·$34.98 → `max` 41.7·$58.53이다. 독립 전수 탐색은 Sonnet `high` 34.3·$19.85를 비교하고, 검증된 누락이 남으며 예산을 허용하면 `max` 51.3·$154.03·287.1분을 비교한다. CLI 버전·compaction·측정 당시 단가가 달라 엄격한 모델군 우열이나 순차 재실행 이득은 미확정이다. Haiku의 반복 수 혼재·Fable 직접 값 부재로 기본 리뷰어를 바꾸지 않는다(3.7절) |
| 지식작업·글쓰기 | 문서·리서치·보고서 산출물 | Sonnet 5.5 `high` | Sonnet 5.5 `xhigh`(판단 중심이면 Opus `xhigh` 비교) | Sonnet 5.5 `max`(Opus `max` 비교) | 현재 AA-Briefcase: Daily Sonnet `high`, Hard Sonnet `xhigh`, 최후 Sonnet `max` | 참고값을 반영해 Hard를 Opus `xhigh`에서 Sonnet `xhigh`로 바꾼다. Sonnet `xhigh` 1,741.64·$6.98와 Opus `xhigh` 1,759.61·$12.27은 공개 CI가 겹친다. Fable 최고 1,785.32·$59.35는 Sonnet `max` 1,813.33·$20.47에 지배당한다. 공식 rubric 우세만으로 Elo·완료 품질 전체 우위를 주장하지 않는다 |
| 지식작업·글쓰기 | 긴 문서·다수 PDF 종합 | Opus 5.5 `medium` | Opus 5.5 `high` | — | 현재 GDP.pdf: Daily = Hard Opus `high`; AA-LCR effort별 비용 미확보 | 벤치마크 충돌·표본 한계: PDF All-pass는 Opus `high` 28.8%·$0.83이 Fable 전 설정보다 유리하다. AA-LCR에서 Fable은 최대 83.3%로 Opus `max` 84.7%보다 높지 않다. PDF와 장문 종합은 다른 작업이므로 일반 장문 Daily는 기존 `medium`을 유지하고 PDF 검증 실패 시 `high`를 쓴다. MLCR의 이전 버전 수치를 현재 값과 섞지 않는다 |
| 지식작업·글쓰기 | 사실 정확성이 중요한 질의 | Fable 5.2 `low` | — | Fable 5.2 `max`(근거 검증 후) | AA-Omniscience v1.1 Accuracy: Daily = Hard Fable `low`, 최후 `max` | 현재 Daily Opus `xhigh` 정확도 65.53%·환각률 64.99% → Fable `low` 76.30%·56.40%로 두 지표가 개선된다. Fable `max`는 정확도 79.13%지만 환각률 59.27%로 올라 최후 비교만 허용한다. Opus `max`는 65.50%·50.34%로 지식 범위는 낮아도 미지 질문의 오답 시도가 적은 대안이다. 환각률 분모는 오답+부분 답변+미시도 |
| 지식작업·글쓰기 | 글쓰기 | Opus 5.5 `high` | Opus 5.5 `xhigh` | — | ToneBench Opus·Sonnet 부분집합: Daily Opus `high`, Hard `xhigh`; Sonnet 단독 Daily `medium`·Hard `xhigh` | 참고값·표본 한계: 11월 9일 board에서 Opus `high` 2490·$0.328 → `xhigh` 2729·$1.00이다. `max` 2731·$2.58은 xhigh와 CI가 겹쳐 자동 승격을 해제한다. Sonnet 초안은 벤더 용도·완성도 때문에 `high`를 유지하며, 모델 고정 시 `xhigh`, 모델 변경 가능 시 Opus `high`를 비교한다. 고유 문체의 YouTube 원고 10개×5 draft·4 judge 평가이며 다른 장르·한국어는 자체 검증한다(3.6절) |
| 에이전트 운영 | 업무 자동화·도구 사용 | Sonnet 5.5 `xhigh` | Sonnet 5.5 `max` | Fable 5.2 `xhigh` → `max`(자체 평가 후) | AA AutomationBench-AA: Daily Sonnet `xhigh`, Hard Fable `xhigh`, 최후 Fable `max` / Zapier Fable 단독: Daily `high`, Hard `xhigh`, 최후 `max` | 벤치마크 충돌·비용 외 제약: 저비용 일상·Hard는 기존 Sonnet을 유지하고 Fable을 추가 승격으로 둔다. AA Sonnet `max` 71.77%·$1.03 → Fable `xhigh` 74.16%·$2.27은 2.39%p에 비용 약 2.20배다. Zapier 리더보드 Sonnet `max` 44.75%·$1.14 대비 Fable `xhigh` 47.95%·$2.29, `max` 51.45%·$4.64다. 상세 export는 cache write·fallback 집계가 달라 모델군 frontier로 합치지 않았다 |
| 에이전트 운영 | computer use | Opus 5.5 (`max`만 측정) | — | Fable 5.2 (`max`, 자체 평가 후) | 근거 부족(동일 offline set의 effort별 비용 없음) | 공식 Fable OSWorld 2.1 offline partial 89.3%, Opus 87.2%다. strict·비용 sweep과 기존 snapshot의 같은 subset 여부를 확인하지 못해 Daily를 유지한다. 5.2 전환 시 computer_toolset_20260801 필요(Bedrock 예외) |
| 에이전트 운영 | 장기 도구 세션·역할 분리 | Opus 5.5 `high` | Opus 5.5 `max` | Fable 5.2 `high`(자체 평가 후) | Agent Arena 11월 8일: Opus `max` 단일 설정; Fable 직접 값 재검토는 이번 범위에서 제외 | 벤더 가이드·표본 한계: 기존 Daily/Hard 유지. Fable 5.1 전환 후보는 Fable 5.2로 갱신하되 장기 코딩·공식 Advisor/Orchestrator 용도를 인접 근거로 빌렸음을 밝힌다. 11월 8일 웹 원표는 확인했고 실제 Chrome은 Cloudflare 응답 대기 상태다. subagent 비용·작업 중단·모델 하향 전환의 thinking 손실을 측정한다 |
| 추론·대량 처리 | 복합 추론·설계 | Opus 5.5 `medium` | Fable 5.2 `high` | Fable 5.2 `max` | AA Index v5.0.1: Daily Fable `low`, Hard Fable `high`, 최후 `max` / HLE-Diamond: Daily Fable `low`, Hard `xhigh` / CritPt Hard: Daily Fable `low`, Hard `high` | 벤더 가이드·벤치마크 충돌: Opus Daily를 권하는 공식 가이드와 전체 업무의 비용·행동을 고려해 Daily를 유지하고 Hard만 Fable `high`로 바꾼다. `high` 61.82·$9.08은 Opus `max` 59.11·$10.04를 지배한다. `xhigh` 62.22는 지수상 +0.40으로 동급이라 Hard로 강제하지 않는다. HLE의 추가 이득이나 ARC harness별 차이는 자체 표본으로 확인한다 |
| 추론·대량 처리 | 대량·단순·자동 검증 처리 | Haiku 5.5 `low` | Haiku 5.5 `medium` → `high` | Sonnet 5.5 `high` 또는 Opus 5.5 `medium` | Fable의 현재 default-fallback family 참고값과 Haiku 직접 비교는 미산출 | 비용 외 제약·벤더 가이드: 대량 Daily는 Haiku `low` 유지. AA에서 Haiku는 default fallback 표기가 없어 이번 새 family 곡선과 합치지 않았다. Fable `low`의 높은 종합점수만으로 지연·절대 비용이 중요한 대량 처리를 바꾸지 않는다. 100K prompt 가격 구간과 자동 검증을 유지 |

### 1.2 가장 단순한 운영안

| 역할 | 설정 |
| --- | --- |
| 범용 Daily | Opus 5.5 `medium` |
| 범용 Hard | Fable 5.2 `high`: Opus 높은 effort에서도 검증 기준을 못 맞춘 개방형 기술 작업 |
| 저비용·고속 | Sonnet 5.5 `high`: 문서·slide·spreadsheet 산출물, 잘 정의된 반복 코딩·subagent |
| 코드 리뷰 | Opus 5.5 `medium` → `xhigh` → `max`. 저장소 전체 버그 탐색·수정은 Sonnet `high`, 추가 누락 탐색은 예산 허용 시 `max`를 비교 |
| 업무 자동화 | Sonnet 5.5 `xhigh`, 어려우면 `max`: 여러 SaaS를 오가는 다단계 자동화 |
| 대량 처리 | Haiku 5.5 `low`: 자동 검증이 있는 분류·추출·변환. 검증 실패 시 `medium`·`high`; prompt 길이별 가격 확인 |

### 1.3 승격 조건

- 테스트·빌드 실패, 요구사항 누락, 검토자 반려가 반복되면 Opus `medium` → `high`·`xhigh`를 비교하고, 충족하지 못하면 Fable 5.2 `high`로 바꾼다. Fable `xhigh`는 남은 실패를 개선하는지 직접 확인한 장기 작업에 쓴다.
- 코드 리뷰에서 재현 가능한 결함을 놓치거나 검토자 반려가 반복되면 Opus `medium` → `xhigh` → `max`를 비교한다. 저장소 전체 탐색·수정은 Sonnet `high`를 독립 비교하고, 검증된 누락이 남으며 비용·시간 예산이 충분하면 Sonnet `max`를 비교한다. 이는 고정 effort 실행의 인접 근거이며 앞선 리뷰의 미탐지만 추가로 해결한다는 측정은 아니다.
- 사실 질의는 Fable `low`에서 원문·인용을 검증한다. 지식 누락이 남으면 `max`를 최후 비교하되 환각률이 올라갈 수 있어 다시 검증한다. 높은 effort로 입력에 없는 정보·잘못된 질문을 해결한다고 가정하지 않는다.
- 문서 산출물은 Sonnet `high` → `xhigh`·`max`를 비교하고, 판단·모호성 문제가 남으면 Opus `xhigh`·`max`를 비교한다. Fable로 자동 승격하지 않는다.
- 업무 자동화는 Sonnet `xhigh` → `max`, 최종 상태 검증 실패가 남으면 Fable `xhigh`·`max`를 자체 평가한다. Fable `high`와 Sonnet `max`가 비슷한 점수면 저렴한 쪽을 유지한다.
- Fable `low`·`medium`에서 미완료 종료·반복 도구 실패가 나타나면 `high`와 완료 지시를 비교한다. subagent 비용·최종 산출물을 함께 기록한다.
- `stop_reason: max_tokens`·timeout·환경 오류·권한 누락은 effort 부족과 구분한다. 최대 출력 128K 안에서 예산을 확보하고 timeout 원인이면 시간·harness를 먼저 고친다.
- 거절은 `stop_details`와 실제 응답 `model`·fallback을 확인한다. Fable의 cyber Opus 4.8·biology Opus 5 전환 결과를 Fable 단독 성공으로 세지 않는다. 승인된 업무의 Mythos 사용은 접근 조건부터 확인한다.
- 5.2 → Opus 전환은 5.2 thinking을 잃는다. 조사 결과·증거·남은 작업을 명시적으로 전달한다. 모든 계정의 prefix check 때문에 `system`·`tools`·이전 message를 바꾸며 thinking을 재전송하지 않는다.
- 대화 중 effort는 지원 경로에서 per-message beta로 바꾸면 cache를 유지한다. Claude Code `/effort`의 플랫폼별 cache 조건은 기존 운영 근거를 따르고 현재 문서를 확인한다.
- Fable의 실패분 재실행 비용 곡선은 미확보다. 기대 비용은 시작 비용 + 실제 승격률 × 조건부 승격 비용 + 검증 비용으로 계산한다. benchmark 실패율을 실제 승격률로 대체하지 않는다.

### 1.4 신규 작업의 모델 선택과 검증

11월 9일 Claude 개발자 가이드는 실측 전 첫 실행에 쓸 설정을 제시한다. 1.1절의 Daily·Hard는 작업별 벤치마크와 비용을 반영한 운영값이다. [Addy Osmani의 모델 선택 가이드](https://claude.dev/blog/which-claude-model-should-you-build-with/)

| 작업 | 원문의 시작점 | 적용 조건 |
| --- | --- | --- |
| 일반 개발·디버깅 | Opus 5.5 `medium` → `high` | 명세가 있어도 마이그레이션이나 성능 최적화의 구현 난도가 높으면 Opus부터 평가한다. |
| 범위가 좁은 버그 수정·반복 조사 | Sonnet 5.5 `medium` | 수정이 어려우면 `high`를 비교한다. 대화형 응답은 지연을 고려해 `low`도 비교한다. |
| 분류·라우팅·추출 | Haiku 5.5 `medium` | 자동 검증이 가능하면 1.1절의 `low`와 성공 건당 비용을 비교한다. |
| 문서·슬라이드·스프레드시트 | Sonnet 5.5 `high` | 복잡한 재무 모델이나 방대한 자료 종합은 Opus부터 평가한다. |
| 스크린샷을 반복해서 읽는 computer use | Opus 5.5 `medium` | 1.1절의 OSWorld 측정값은 `max`에서 얻었다. |
| 대규모 마이그레이션·아키텍처 설계·과학 및 정량 분석 | Fable 5.2 `medium` → `high` | Opus `high`에서 한계가 드러난 작업도 Fable과 비교한다. |

**승격 전 검증.** 테스트·빌드로 성공 여부를 판정한 뒤 effort를 한 단계 높인다. `high`를 넘길 때는 상위 모델의 낮은 effort도 비교한다. 원문의 SWE-bench Pro 부분집합에서 Opus 5.5 `low`의 실패분만 `high`로 재실행하자 통과율은 약 97%, 과제당 비용은 약 $0.17이었다. 전부 `high`로 실행했을 때는 95.3%, $0.29였다.

**모델 분담.** Haiku·Sonnet subagent에는 파일 탐색과 로그 요약을 맡기고 주 모델이 수정과 판단을 담당한다. 모델을 전환하면 새 모델에서 대화 캐시를 다시 써야 하므로 작업 경계에서 요약을 넘긴다. Advisor를 도입할 때는 실행 모델의 실제 자문 호출률을, 병렬 작업에서는 분할·병합 비용을 포함해 비교한다.

**자체 평가.** 실제 작업마다 합격 기준을 정하고 후보별 effort 2~3개를 독립 세션에서 실행한다. 응답의 `usage`를 합산해 성공률과 완료 비용을 비교하고 고비용 과제도 따로 확인한다. 혼합 구성이 단일 모델보다 유리하면 일부 실제 트래픽에서 shadow 평가를 거쳐 전환한다.

## 2. 모델군 구성과 가격

| 모델 | 포지션 | 입력 / 출력 (1M) | 캐시 읽기 | 컨텍스트 | effort (기본값) | 보고서 |
| --- | --- | --- | --- | --- | --- | --- |
| Fable 5.2 (`claude-fable-5-2`) | 어려운 개방형 기술 작업·승격 | $8 / $40 | $0.20 | 1M | `low`~`max` (API `high`, 앱·Code `medium`) | [[AI/claude/claude-fable-5.2\|Fable 5.2]] |
| Mythos 5.2 (`claude-mythos-5-2`) | 같은 기반 모델의 검증 조직용 제품 | $8 / $40 | $0.20 | 1M | `low`~`max` (API `high`) | 별도 보고서 없음 |
| Opus 5.5 (`claude-opus-5-5`) | 범용 기본. 신중한 판단이 필요한 복잡한 작업 | $4 / $20 | $0.20 | 1M | `low`~`max` (API·Claude Code `medium`) | [[AI/claude/claude-opus-5.5\|Opus 5.5]] |
| Sonnet 5.5 (`claude-sonnet-5-5`) | 저비용·고속. 잘 정의된 일상 작업, 문서 산출물 | $2 / $10 | $0.10 | 1M | `low`~`max` (API `high`, Claude Code `medium`) | [[AI/claude/claude-sonnet-5.5\|Sonnet 5.5]] |
| Haiku 5.5 (`claude-haiku-5-5`) | 대량·지연 민감 작업, 좁은 subagent | ≤100K: $0.10 / $0.50; >100K: $0.50 / $2.50 | $0.01 / $0.05 | 1M | `low`~`max` (API `medium`) | [[AI/claude/claude-haiku-5.5\|Haiku 5.5]] |

- 최대 출력은 표의 다섯 제품 모두 일반 Messages API에서 128K다. Haiku는 `low`~`high`에서 thinking을 끌 수 있고 `xhigh`·`max`에서는 adaptive가 필요하다. 기존 세 모델의 호환성은 각 보고서를 따른다.
- 5분 캐시 쓰기는 Fable·Mythos 5.2 $10, Opus $5, Sonnet $2.50, Haiku ≤100K $0.125 / >100K $0.625다. Sonnet 캐시 읽기는 10월 7일 $0.20에서 $0.10으로 내려 Opus $0.20의 절반이다.
- Haiku의 100K 기준은 prompt 길이로 판정하고 해당 요청의 입력·출력·캐시 전체에 그 tier 단가를 적용한다. 다른 표의 모델은 1M 전 구간 표준 단가다. 장기 세션에 짧은 prompt용 비용을 일괄 적용하지 않는다.
- Fast mode는 Opus 5.5(입력 $8, 출력 $40, 최대 2.5배 속도)를 지원한다. 10월 15일 research preview를 종료해 Opus 5.5 요청에는 beta header와 사전 접근 신청이 필요 없어졌다. 기존 Opus 5·4.8은 preview를 유지한다.
- 가격·제공 조건은 [모델 개요](https://platform.claude.com/docs/en/models/overview), [Haiku 사양](https://platform.claude.com/docs/en/models/haiku-5-5/overview), [release notes](https://platform.claude.com/docs/en/release-notes/overview)를 교차 확인했다(2026-10-21).

- Fable·Mythos 5.2의 1시간 cache write는 $16, Batch 입력/출력 $4/$20, Fast $16/$80(최대 2.5배 토큰 생성)이다. Fable 5.1은 입력/출력 $10/$50인 이전 세대 기준점으로 남긴다. 기본 30일 보관, ZDR은 명시적 승인 조건이다([공통 변경 문서](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2), 2026-11-10).

## 3. 비교 단위별 frontier

**현재 추가분은 3.5절의 Fable 초판, 3.6절의 기존 모델 갱신, 3.7절의 코드 리뷰 재검토(2026-11-10)**다. 아래 3.1~3.4는 각 날짜의 과거 snapshot이며, 버전·harness가 달라진 값은 새 표로 대체해 읽는다. 2026년 10월 21일 재계산에서 CursorBench·FrontierCode·AA Index·Agent Arena·MacroscopeBench를 갱신하고 ARC-AGI-2 비교 단위를 추가했다. 다른 표는 적힌 확인일의 snapshot이다. 품질 하한은 각 표 머리의 `현재 Daily`이며, 직전 권장의 Daily가 측정되지 않은 비교 단위는 하한 없이 계산했다. 작업당 비용은 각 출처의 API 가격 기준이다. 기존 표의 단가 변경분은 토큰 구성이 공개되지 않으면 추정하지 않았다.

### 3.1 코딩

CursorBench 4.0: [리더보드](https://cursor.com/cursorbench), Cursor production harness, fallback 표기 없음, API 작업당 비용, CI 미공개. 2026-10-21 현재 게시값이다. Sonnet 점수·토큰·단계는 기존과 같고 표시 비용이 낮아졌지만 이 사실만으로 재실행을 확정하지 않는다.

#### CursorBench 4.0

- 품질 하한: 현재 Daily Opus 5.5 `medium` 52.5
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 30.9 | $0.08 | — | — |  |
| Haiku 5.5 `medium` | 36.9 | $0.17 | 66.67 | — |  |
| Haiku 5.5 `high` | 42.3 | $0.32 | 36 | 0.54 |  |
| Haiku 5.5 `xhigh` | 44.3 | $0.56 | 8.333 | 0.23 |  |
| Haiku 5.5 `max` | 48.4 | $1.12 | 7.321 | 0.88 |  |
| Sonnet 5.5 `xhigh` | 53.1 | $2.81 | 2.781 | 0.38 |  |
| Opus 5.5 `high` | 56 | $3.97 | 2.5 | 0.90 | Daily = Hard |
| Opus 5.5 `max` | 57.8 | $13.43 | 0.1903 | 0.08 |  |

지배당한 설정:

- Sonnet 5.5 `low` (35.8, $0.37) ← Haiku 5.5 `high`
- Sonnet 5.5 `medium` (39.2, $0.52) ← Haiku 5.5 `high`
- Opus 5.5 `low` (43.7, $1.17) ← Haiku 5.5 `max`
- Sonnet 5.5 `high` (47.8, $1.2) ← Haiku 5.5 `max`
- Opus 5.5 `medium` (52.5, $2.91) ← Sonnet 5.5 `xhigh`
- Fable 5.1 `low` (45.1, $5.44) ← Opus 5.5 `high`
- Opus 5.5 `xhigh` (56, $6.98) ← Opus 5.5 `high`
- Sonnet 5.5 `max` (55.5, $7.05) ← Opus 5.5 `high`
- Fable 5.1 `medium` (46.8, $7.05) ← Opus 5.5 `high`
- Fable 5.1 `high` (49.2, $9.08) ← Opus 5.5 `high`
- Fable 5.1 `xhigh` (51.6, $13.01) ← Opus 5.5 `high`
- Fable 5.1 `max` (51.8, $17.28) ← Opus 5.5 `max`

FrontierCode v1.1 Main: [Cognition 리더보드](https://cognition.com/frontiercode) 데이터(Claude Code harness), rollout당 비용, 신뢰구간 미공개. 2026년 10월 5일 확인. Opus 5.5·Sonnet 5.5 값은 Anthropic 출시 페이지 차트와 같고, Fable 5.1은 리더보드의 전체 effort sweep을 넣었다.

#### FrontierCode v1.1 Main

- 품질 하한: 현재 Daily Opus 5.5 `medium` 54.6
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 34.8 | $0.06 | — | — |  |
| Haiku 5.5 `medium` | 41.6 | $0.13 | 97.14 | — |  |
| Haiku 5.5 `high` | 41.9 | $0.26 | 2.308 | 0.02 |  |
| Opus 5.5 `low` | 47.3 | $0.4 | 38.57 | 16.71 |  |
| Sonnet 5.5 `high` | 49.4 | $0.42 | 105 | 2.72 |  |
| Opus 5.5 `medium` | 54.6 | $0.8 | 13.68 | 0.13 | Daily = Hard |

지배당한 설정:

- Sonnet 5.5 `low` (29.3, $0.19) ← Haiku 5.5 `medium`
- Sonnet 5.5 `medium` (36.5, $0.24) ← Haiku 5.5 `medium`
- Haiku 5.5 `xhigh` (45.8, $0.63) ← Sonnet 5.5 `high`
- Opus 5.5 `high` (54, $1.09) ← Opus 5.5 `medium`
- Haiku 5.5 `max` (46.4, $1.33) ← Opus 5.5 `medium`
- Sonnet 5.5 `xhigh` (52.1, $1.59) ← Opus 5.5 `medium`
- Opus 5.5 `xhigh` (51.4, $2.25) ← Opus 5.5 `medium`
- Fable 5.1 `low` (49.8, $2.38) ← Opus 5.5 `medium`
- Fable 5.1 `medium` (50.9, $3.28) ← Opus 5.5 `medium`
- Fable 5.1 `high` (50.3, $5.27) ← Opus 5.5 `medium`
- Opus 5.5 `max` (54.4, $6.19) ← Opus 5.5 `medium`
- Fable 5.1 `xhigh` (48.7, $9.27) ← Opus 5.5 `medium`
- Fable 5.1 `max` (50.3, $12.83) ← Opus 5.5 `medium`
- Sonnet 5.5 `max` (46.2, $20.78) ← Opus 5.5 `medium`

FrontierCode Extended는 Main과 다른 과제 집합으로 따로 계산한다. [전체 effort 표](https://cognition.com/frontiercode)를 브라우저에서 확인했다(2026-10-21).

#### FrontierCode v1.1 Extended

- 품질 하한: 현재 Daily Opus 5.5 `medium` 65.3
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 48.2 | $0.05 | — | — |  |
| Haiku 5.5 `medium` | 55 | $0.1 | 136 | — |  |
| Haiku 5.5 `high` | 55.9 | $0.2 | 9 | 0.07 |  |
| Sonnet 5.5 `high` | 61.5 | $0.35 | 37.33 | 4.15 |  |
| Opus 5.5 `medium` | 65.3 | $0.67 | 11.87 | 0.32 | Daily = Hard |

지배당한 설정:

- Sonnet 5.5 `low` (43.4, $0.17) ← Haiku 5.5 `medium`
- Sonnet 5.5 `medium` (50.5, $0.21) ← Haiku 5.5 `high`
- Opus 5.5 `low` (60.3, $0.35) ← Sonnet 5.5 `high`
- Haiku 5.5 `xhigh` (58.1, $0.49) ← Sonnet 5.5 `high`
- Opus 5.5 `high` (65.2, $0.9) ← Opus 5.5 `medium`
- Haiku 5.5 `max` (58.4, $1.08) ← Opus 5.5 `medium`
- Sonnet 5.5 `xhigh` (64.4, $1.24) ← Opus 5.5 `medium`
- Opus 5.5 `xhigh` (63.5, $1.86) ← Opus 5.5 `medium`
- Fable 5.1 `low` (61.6, $1.94) ← Opus 5.5 `medium`
- Fable 5.1 `medium` (63.6, $2.68) ← Opus 5.5 `medium`
- Fable 5.1 `high` (62.7, $4.28) ← Opus 5.5 `medium`
- Opus 5.5 `max` (63.6, $5.28) ← Opus 5.5 `medium`
- Fable 5.1 `xhigh` (61.4, $7.7) ← Opus 5.5 `medium`
- Fable 5.1 `max` (62, $10.72) ← Opus 5.5 `medium`
- Sonnet 5.5 `max` (59.1, $16.29) ← Opus 5.5 `medium`


#### AA Coding Agent Index v1.5 (Claude Code)

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 42.1 | $0.48 | — | — |  |
| Sonnet 5.5 `medium` | 45.9 | $0.62 | 27.14 | — | Daily |
| Sonnet 5.5 `high` | 55 | $1.24 | 14.68 | 0.54 | 승격 단계 |
| Sonnet 5.5 `xhigh` | 62.9 | $3.33 | 3.78 | 0.26 | 승격 단계 |
| Opus 5.5 `max` | 66 | $13.04 | 0.3193 | 0.08 | Hard |
| Sonnet 5.5 `max` | 68.4 | $14.19 | 2.087 | 6.54 | 최후 승격 |

지배당한 설정:

- Fable 5.1 `max` (62.2, $12.39) ← Sonnet 5.5 `xhigh`

VulcanBench Frontier v4: [Opus 5.5 effort 보고서](https://www.vulcanbench.com/benchmarks/swe-v4-opus55-v315.html)(9월 26일)와 [리더보드](https://www.vulcanbench.com/benchmarks.html), 23과제 × effort당 1회, Claude Code 구독 실행, refusal fallback(Opus 4.8) 포함, API 정가 환산 작업당 비용, ±는 과제 표준오차. 2026년 10월 5일 확인. Fable 5.1은 Claude Code 2.1.259~2.1.261로 실행한 v3.4 공개 행이고 Opus 5.5는 2.1.280이다. 운영자는 같은 채점 기준을 적용했다고 밝혔지만 작은 차이는 harness 버전 차이와 구분되지 않는다.

#### VulcanBench Frontier v4

- 품질 하한: 현재 Daily Opus 5.5 `xhigh` 90.68
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.5 `low` | 86.36 | $1.7 | — | — |  |
| Opus 5.5 `medium` | 90.86 | $2.84 | 3.947 | — | Daily = Hard |
| Opus 5.5 `high` | 91.11 | $3.27 | 0.5814 | 0.15 |  |
| Fable 5.1 `max` | 91.84 | $9.06 | 0.1261 | 0.22 |  |

지배당한 설정:

- Opus 5.5 `xhigh` (90.68, $4.11) ← Opus 5.5 `high`
- Fable 5.1 `low` (89.12, $7.96) ← Opus 5.5 `high`
- Opus 5.5 `max` (90.22, $8.75) ← Opus 5.5 `high`
- Fable 5.1 `medium` (90.13, $9.19) ← Fable 5.1 `max`
- Fable 5.1 `high` (90.07, $9.7) ← Fable 5.1 `max`
- Fable 5.1 `xhigh` (90.75, $14.49) ← Fable 5.1 `max`

Terminal-Bench 4.0: Anthropic 출시 페이지 차트, Claude Code harness, production safeguard와 기본 fallback 포함, 시도당 비용. Fable 5.1은 이 차트에 없다. 2026년 9월 30일 확인.

#### Terminal-Bench 4.0 (Anthropic Claude Code)

- 품질 하한: 현재 Daily Opus 5.5 `high` 64.2
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 20 | $0.76 | — | — |  |
| Sonnet 5.5 `medium` | 28.8 | $0.83 | 125.7 | — |  |
| Opus 5.5 `low` | 38.5 | $1.29 | 21.09 | 0.17 |  |
| Sonnet 5.5 `high` | 43 | $1.94 | 6.923 | 0.33 |  |
| Opus 5.5 `medium` | 57.6 | $2.94 | 14.6 | 2.11 |  |
| Opus 5.5 `high` | 64.2 | $3.88 | 7.021 | 0.48 | Daily |
| Opus 5.5 `xhigh` | 66.4 | $7.35 | 0.634 | 0.09 | Hard |
| Sonnet 5.5 `max` | 70.6 | $12.54 | 0.8092 | 1.28 | 최후 승격 |

지배당한 설정:

- Sonnet 5.5 `xhigh` (61.5, $5.3) ← Opus 5.5 `high`
- Opus 5.5 `max` (64.8, $11.24) ← Opus 5.5 `xhigh`

Vals Terminal-Bench 4.0: [Vals AI](https://www.vals.ai/benchmarks/terminal-bench-4) 10월 1일 재측정, `max`, mini-swe-agent, 과제당 8시간, avg@3, 과제당 비용. Sonnet 5.5만 ±1.01이 공개돼 pct 기준으로 판정했다. 9월 28일 초판 값(Opus 5.5 61.62%, Sonnet 5.5 53.03%)과는 다른 비교 단위다. fallback 포함과 fallback 실패 처리를 따로 계산했다.

#### Vals Terminal-Bench 4.0 (mini-swe-agent; fallback 포함)

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.5 `max` | 65.15 | $13.2 | — | — | Daily = Hard |

지배당한 설정:

- Sonnet 5.5 `max` (64.14, $16.51) ← Opus 5.5 `max`
- Fable 5.1 `max` (58.08, $17.18) ← Opus 5.5 `max`

#### Vals Terminal-Bench 4.0 (mini-swe-agent; fallback 실패 처리)

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.5 `max` | 58.08 | $13.2 | — | — |  |
| Sonnet 5.5 `max` | 62.63 | $16.51 | 1.375 | — | Daily = Hard |

지배당한 설정:

- Fable 5.1 `max` (50, $17.18) ← Sonnet 5.5 `max`

Bug Hunt Bench: [공개 데이터](https://bughunt.productcompass.pm/data/benchmark.json)(10월 1일 갱신), 실제 저장소 2개의 심은 버그 105개, Claude Code, 설정별 3회 평균, 공개 단가로 환산한 전체 1회 실행 비용. 개인 운영 벤치마크이고 3회 범위가 최대 14점이다. Fable 5.1은 1회 실행만 있어(29/21/33/29/43) 다른 비교 단위로 두고 넣지 않았다. 2026년 10월 5일 확인.

#### Bug Hunt Bench (3회 평균)

- 품질 하한: 현재 Daily Opus 5.5 `low` 22.3
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 19 | $5.73 | — | — |  |
| Opus 5.5 `low` | 22.3 | $8.34 | 1.264 | — | Daily |
| Sonnet 5.5 `medium` | 23.3 | $11.11 | 0.361 | 0.29 |  |
| Opus 5.5 `medium` | 30.3 | $15.68 | 1.532 | 4.24 | 승격 단계 |
| Sonnet 5.5 `high` | 34.3 | $19.85 | 0.9592 | 0.63 | 승격 단계 |
| Opus 5.5 `xhigh` | 36 | $34.98 | 0.1124 | 0.12 |  |
| Opus 5.5 `max` | 41.7 | $58.53 | 0.242 | 2.15 | Hard |
| Sonnet 5.5 `max` | 51.3 | $154 | 0.1005 | 0.42 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `high` (31.7, $22.25) ← Sonnet 5.5 `high`
- Sonnet 5.5 `xhigh` (36, $42.86) ← Opus 5.5 `xhigh`

[MacroscopeBench](https://macroscope.com/benchmark): 리뷰 precision·recall 조화평균 Score, 동일 harness, 3회 평균, CI 미공개, API 과제당 비용(judge 제외). 2026-10-21 확인. Sonnet·Haiku 미등재. Bug Hunt Bench의 105개 버그 전체 1회 실행 비용과 합치지 않는다.

#### MacroscopeBench 2026-10-21 (review Score)

- 품질 하한: 현재 Daily Opus 5.5 `low` 61.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.5 `low` | 61.4 | $0.68 | — | — |  |
| Opus 5.5 `medium` | 70.1 | $0.97 | 30 | — | Daily |
| Opus 5.5 `high` | 73.1 | $1.3 | 9.091 | 0.30 | 승격 단계 |
| Opus 5.5 `xhigh` | 78.9 | $3.51 | 2.624 | 0.29 | Hard |
| Opus 5.5 `max` | 83.9 | $11.58 | 0.6196 | 0.24 | 최후 승격 |

### 3.2 지식작업·글쓰기

AA-Briefcase v1.1: Anthropic 출시 페이지 차트(Artificial Analysis 측정, 출시 전 Sonnet 5.5 배포), Elo, 작업당 비용. Fable 5.1은 이 차트에 없다. 2026년 9월 30일 확인.

#### AA-Briefcase v1.1 (Anthropic chart)

- 품질 하한: 현재 Daily Sonnet 5.5 `high` 1,634
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 1,264 | $0.87 | — | — |  |
| Opus 5.5 `low` | 1,285 | $1.15 | 75 | — |  |
| Sonnet 5.5 `medium` | 1,461 | $1.64 | 359.2 | 4.79 |  |
| Sonnet 5.5 `high` | 1,634 | $3.95 | 74.89 | 0.21 | Daily |
| Opus 5.5 `medium` | 1,642 | $4.4 | 17.78 | 0.24 |  |
| Opus 5.5 `high` | 1,705 | $6.27 | 33.69 | 1.90 | 승격 단계 |
| Sonnet 5.5 `xhigh` | 1,746 | $9.63 | 12.2 | 0.36 | 승격 단계 |
| Opus 5.5 `xhigh` | 1,780 | $12.27 | 12.88 | 1.06 | Hard |
| Opus 5.5 `max` | 1,822 | $21.05 | 4.784 | 0.37 | 최후 승격 |

지배당한 설정:

- Sonnet 5.5 `max` (1,811, $29.19) ← Opus 5.5 `max`

Vals Index v2.1: [Vals AI](https://www.vals.ai/benchmarks/vals_index)(9월 25일 v2.1 공개, 10월 2일 갱신), Terminal-Bench 4.0과 Tax가 추가된 구성, `max`, 서버 측 fallback 포함, 과제당 비용. Sonnet 5.5 ±0.92, Opus 5.5 ±0.89가 공개돼 두 설정은 신뢰구간이 겹친다. fallback 과제를 실패로 처리하면 Sonnet 5.5 65.85%, Opus 5.5 65.05%, Fable 5.1 64.59%다. v2 값(Opus 5.5 69.69%, Sonnet 5.5 69.22%, Fable 5.1 68.83%)과는 다른 비교 단위다.

#### Vals Index v2.1 (max)

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `max` | 67.04 | $21.34 | — | — | Daily = Hard |

지배당한 설정:

- Fable 5.1 `max` (65.83, $28.71) ← Sonnet 5.5 `max`
- Opus 5.5 `max` (66.97, $32.14) ← Sonnet 5.5 `max`

### 3.3 에이전트 운영

Zapier AutomationBench 1.0.6: [Zapier 공개 리더보드](https://zapier.com/benchmarks), Anthropic 기본 fallback(거절 과제 재실행) 포함, 과제당 비용, 신뢰구간 미공개. 2026년 10월 5일 확인. Fable 5.1(`xhigh` 21.31%·$2.14, `max` 22.37%·$2.45)은 fallback 없이 측정돼 넣지 않았다.

#### AutomationBench 1.0.6 (Zapier)

- 품질 하한: 현재 Daily Opus 5.5 `xhigh` 35.77
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 18.26 | $0.28 | — | — |  |
| Sonnet 5.5 `between_tools` | 18.57 | $0.3 | 15.5 | — |  |
| Sonnet 5.5 `medium` | 23.29 | $0.31 | 472 | 30.45 |  |
| Sonnet 5.5 `high` | 29.38 | $0.36 | 121.8 | 0.26 |  |
| Sonnet 5.5 `xhigh` | 36.83 | $0.48 | 62.08 | 0.51 | Daily = Hard |
| Sonnet 5.5 `max` | 44.75 | $1.14 | 12 | 0.19 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `low` (24.2, $0.51) ← Sonnet 5.5 `xhigh`
- Opus 5.5 `medium` (29.53, $0.65) ← Sonnet 5.5 `xhigh`
- Opus 5.5 `high` (33.03, $0.71) ← Sonnet 5.5 `xhigh`
- Opus 5.5 `xhigh` (35.77, $0.89) ← Sonnet 5.5 `xhigh`
- Opus 5.5 `max` (42.47, $1.44) ← Sonnet 5.5 `max`

Agent Arena: [Overall 리더보드](https://arena.ai/leaderboard/agent), 2026-10-20 집계(10월 21일 확인), 실제 세션의 Net Improvement·공개 CI·P50 비용. 과제 난이도와 세션 구성이 통제된 effort sweep이 아니다. 현재 세 모델은 `max`만 표시돼 이전 Opus `high`와 합치지 않는다.

#### Agent Arena 2026-10-20 (Net Improvement; P50)

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `max` | 12.67 | $4.02 | — | — |  |
| Opus 5.5 `max` | 20.92 | $6.18 | 3.819 | — | Daily = Hard |

지배당한 설정:

- Fable 5.1 `max` (14.17, $7.93) ← Opus 5.5 `max`

### 3.4 추론·대량 처리

AA Intelligence Index v4.3.2: 현재 [모델별 summary](https://artificialanalysis.ai/models/claude-sonnet-5-5), 기본 fallback 포함, Index 과제당 가중 평균 API 비용. 2026-10-21 확인. 지수는 페이지가 공개한 정수 표시값이며 기존 소수점과 정밀도가 다르다. rounded 동급 경계·참고값 변화만으로 성능 변동이나 재측정 완료를 판단하지 않는다. Haiku 가격 구간이 실제 비용에 반영됐는지는 출처의 집계 방식을 따르며 단순 5배 환산을 하지 않았다.

#### AA Intelligence Index v4.3.2 (summary rounded)

- 품질 하한: 현재 Daily Opus 5.5 `medium` 51
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 29 | $0.02 | — | — |  |
| Haiku 5.5 `medium` | 34 | $0.05 | 166.7 | — |  |
| Haiku 5.5 `high` | 38 | $0.08 | 133.3 | 0.80 |  |
| Haiku 5.5 `xhigh` | 41 | $0.12 | 75 | 0.56 |  |
| Haiku 5.5 `max` | 43 | $0.21 | 22.22 | 0.30 |  |
| Sonnet 5.5 `high` | 47 | $0.88 | 5.97 | 0.27 |  |
| Opus 5.5 `medium` | 51 | $1.34 | 8.696 | 1.46 |  |
| Opus 5.5 `high` | 54 | $1.82 | 6.25 | 0.72 | Daily |
| Opus 5.5 `xhigh` | 56 | $3.46 | 1.22 | 0.20 | Hard |
| Opus 5.5 `max` | 58 | $5.98 | 0.7937 | 0.65 | 최후 승격 |

지배당한 설정:

- Sonnet 5.5 `low` (36, $0.35) ← Haiku 5.5 `max`
- Sonnet 5.5 `medium` (41, $0.48) ← Haiku 5.5 `max`
- Opus 5.5 `low` (42, $0.55) ← Haiku 5.5 `max`
- Sonnet 5.5 `xhigh` (52, $2.01) ← Opus 5.5 `high`
- Fable 5.1 `low` (47, $2.37) ← Opus 5.5 `high`
- Fable 5.1 `medium` (49, $2.98) ← Opus 5.5 `high`
- Fable 5.1 `high` (51, $3.91) ← Opus 5.5 `xhigh`
- Sonnet 5.5 `max` (56, $5.46) ← Opus 5.5 `xhigh`
- Fable 5.1 `xhigh` (53, $5.98) ← Opus 5.5 `max`
- Fable 5.1 `max` (53, $7.63) ← Opus 5.5 `max`

[ARC Prize](https://arcprize.org/leaderboard)의 ARC-AGI-2 semi-private, 과제당 USD, CI 미공개, 2026-10-21 확인값이다. 모델군과 Haiku 단독을 따로 계산했다. Sonnet은 현재 표에 없고 Haiku `max`는 N/A라 수치를 만들지 않았다. ARC-AGI-1은 상위 설정에서 포화되어 주 선택 근거로 쓰지 않는다.

#### ARC-AGI-2 (ARC Prize)

- 품질 하한: 현재 Daily Opus 5.5 `medium` 87.5
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 2.8 | $0.008 | — | — |  |
| Haiku 5.5 `medium` | 9.4 | $0.015 | 942.9 | — |  |
| Haiku 5.5 `high` | 30.7 | $0.047 | 665.6 | 0.71 |  |
| Haiku 5.5 `xhigh` | 61.3 | $0.085 | 805.3 | 1.21 |  |
| Opus 5.5 `low` | 70.1 | $0.241 | 56.41 | 0.07 |  |
| Opus 5.5 `medium` | 87.5 | $0.337 | 181.2 | 3.21 | Daily |
| Opus 5.5 `high` | 93.3 | $0.408 | 81.69 | 0.45 | Hard |

지배당한 설정:

- Opus 5.5 `xhigh` (92.5, $0.671) ← Opus 5.5 `high`
- Fable 5.1 `low` (78.3, $0.952) ← Opus 5.5 `high`
- Fable 5.1 `medium` (86.3, $1.22) ← Opus 5.5 `high`
- Fable 5.1 `high` (88.8, $1.67) ← Opus 5.5 `high`
- Opus 5.5 `max` (91.7, $1.85) ← Opus 5.5 `high`
- Fable 5.1 `xhigh` (90, $3.12) ← Opus 5.5 `high`
- Fable 5.1 `max` (90, $4.49) ← Opus 5.5 `high`

Haiku 단독은 Daily = Hard `xhigh`(61.3%·$0.085)지만 현재 Opus `medium` 품질 하한 87.5%에는 못 미친다. 퍼즐형 과제의 모델군 참고값은 Opus `medium` → `high`다. 범용 복합 추론은 AA·공식 용도를 함께 반영해 기존 `medium`/`xhigh`를 유지하며, 이 퍼즐형 결과를 다른 추론 업무에 일반화하지 않는다.

### 3.5 Fable 5.2 출시 재계산 — 2026-11-10

AA는 [현재 모델 페이지](https://artificialanalysis.ai/models/claude-fable-5-2)와 [리더보드](https://artificialanalysis.ai/leaderboards/models)가 전달하는 소수점 원값·평가별 `costPerTask`를 사용했다. 모든 표는 2026-11-10 확인, 일반 API Normal 비용이다. 지수는 v5.0.1, Omniscience는 v1.1이며 이전 버전과 연결하지 않는다.

| 비교 단위 | harness·분모·반복 | 지표·비용 | fallback·불확실성 |
| --- | --- | --- | --- |
| AA Index v5.0.1 | AA 현 9개 구성 평가 | 종합 지수 / 가중 평균 작업당 비용 | Default Fallback; 전체 CI 미공개 |
| AA-Briefcase v1.1 | Stirrup·91 task·4 scenario, task별 독립 실행·1회 | Elo / 작업당 비용 | Default Fallback; 공개 95% CI 사용 |
| AutomationBench-AA | AA의 657 task×1회 | 최종 상태 성공률 / 작업당 비용 | Default Fallback; guardrail 위반은 0 |
| TB 4.0 AA | mini-swe-agent·66 task×3회, 500 step | Pass@1 평균 / 작업당 비용 | Default Fallback; 여기 사용한 모델 데이터에 CI 없음 |
| FC 2.0 AA | Stirrup·132 task×3회·GPT-6 Luna medium judge | blocker·rubric 점수 / 작업당 비용 | Default Fallback; CI 미공개 |
| Omniscience v1.1 Accuracy | 3,000문항×1회·closed book | 정답률 / 해당 평가 작업당 비용 | Default Fallback; 환각률은 별도로 판단 |
| GDP.pdf AA | 100 task×5회·multimodal | All-pass / 작업당 비용 | Default Fallback; CI 미공개 |
| HLE-Diamond AA | 1,000문항×1회·도구 없음 | Pass@1 / 작업당 비용 | Default Fallback; CI 미공개 |
| CritPt v2 Hard AA | 40문항×5회·도구 사용 | Pass@1 / 작업당 비용 | Default Fallback; CI 미공개 |
| TB-Science 0.1 AA | mini-swe-agent·70 task×3회·1,000 step | Pass@1 평균 / 작업당 비용 | Default Fallback; CI 미공개 |
| 공식 FC 2.0 | Claude Code·132 task×5회 | blocker·rubric 점수 / 작업당 비용 | safeguard 적용; CI 미공개, `max` timeout 부분 점수 포함 |

AA의 비용은 캐시·출력을 포함한 공개 작업당 값이다. cache 비중·live 단가로 계산하는 방법론 특성상 예전 비용의 변경을 모델 자체 개선으로 해석하지 않는다. Haiku에는 동일 Default Fallback 표기가 없어 새 family 표에서 제외했다. Mythos 자체 독립 곡선은 없으며 Fable 값을 복사하지 않았다.

공식 FC는 [출시 차트](https://www.anthropic.com/claude-fable-and-mythos-5-2)의 accessibility label, AA는 [자체 방법론](https://artificialanalysis.ai/methodology/intelligence-benchmarking)을 사용했다. 공식 곡선은 현 세대 중 Fable·Opus만 공개된 부분집합이다. Fable `max`는 차트 45.6%, system card 45.7% 불일치가 있어 계산에는 차트 45.6을 쓴다. timeout 22/660을 0으로 처리한 값은 44.4%다. 두 비용 곡선을 합치지 않는다.

AA-Briefcase의 비대칭 CI는 큰 쪽 반폭을 스크립트에 넣었고 원래 CI는 보고서에 남겼다. 한계 가성비 단위는 % 평가 `%p/$`, 지수 `지수/$`, Elo `Elo/$`로 서로 비교하지 않는다. 아래는 `frontier.py` 출력을 옮겼으며 **지배당한 설정도 보존**한다. 품질 하한은 1절 권장을 바꾸기 전 Daily다. TB-Science는 도메인 특화 참고로만 두며 별도 작업 유형을 만들지 않는다.

#### AA Intelligence Index v5.0.1 / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 48.21
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 25.65 | $0.5113 | — | — |  |
| Sonnet 5.5 `medium` | 30.82 | $0.7807 | 19.2 | — |  |
| Opus 5.5 `low` | 34.75 | $0.9755 | 20.18 | 1.05 |  |
| Sonnet 5.5 `high` | 41.52 | $1.636 | 10.24 | 0.51 |  |
| Opus 5.5 `medium` | 48.21 | $2.451 | 8.213 | 0.80 |  |
| Fable 5.2 `low` | 53.92 | $3.097 | 8.848 | 1.08 | Daily |
| Fable 5.2 `medium` | 56.41 | $3.803 | 3.521 | 0.40 | 승격 단계 |
| Opus 5.5 `xhigh` | 57.44 | $6.047 | 0.4617 | 0.13 |  |
| Fable 5.2 `high` | 61.82 | $9.078 | 1.444 | 3.13 | Hard |
| Fable 5.2 `xhigh` | 62.22 | $14.83 | 0.06867 | 0.05 |  |
| Fable 5.2 `max` | 64.56 | $26.54 | 0.2004 | 2.92 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `high` (51.84, $3.465) ← Fable 5.2 `low`
- Sonnet 5.5 `xhigh` (49.92, $4.092) ← Fable 5.2 `medium`
- Sonnet 5.5 `max` (54.54, $10.02) ← Fable 5.2 `high`
- Opus 5.5 `max` (59.11, $10.04) ← Fable 5.2 `high`

#### AA-Briefcase v1.1 / family

- 품질 하한: 현재 Daily Sonnet 5.5 `high` 1,634
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 1,268 | $0.8025 | — | — |  |
| Opus 5.5 `low` | 1,279 | $1.153 | 32.4 | — |  |
| Sonnet 5.5 `medium` | 1,439 | $1.392 | 669.9 | 20.68 |  |
| Sonnet 5.5 `high` | 1,634 | $3.271 | 103.9 | 0.16 | Daily |
| Opus 5.5 `high` | 1,682 | $6.271 | 16.02 | 0.15 | 승격 단계 |
| Sonnet 5.5 `xhigh` | 1,742 | $6.976 | 83.99 | 5.24 | Hard |
| Opus 5.5 `xhigh` | 1,760 | $12.27 | 3.397 | 0.04 |  |
| Sonnet 5.5 `max` | 1,813 | $20.47 | 6.545 | 1.93 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `medium` (1,620, $4.398) ← Sonnet 5.5 `high`
- Fable 5.2 `low` (1,563, $5.617) ← Sonnet 5.5 `high`
- Fable 5.2 `medium` (1,622, $6.835) ← Opus 5.5 `high`
- Fable 5.2 `high` (1,677, $15.49) ← Opus 5.5 `xhigh`
- Opus 5.5 `max` (1,801, $21.05) ← Sonnet 5.5 `max`
- Fable 5.2 `xhigh` (1,738, $28.56) ← Sonnet 5.5 `max`
- Fable 5.2 `max` (1,785, $59.35) ← Sonnet 5.5 `max`

#### AutomationBench-AA / family

- 품질 하한: 현재 Daily Sonnet 5.5 `xhigh` 65.52
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 49.42 | $0.2408 | — | — |  |
| Sonnet 5.5 `medium` | 54.91 | $0.2621 | 257.4 | — |  |
| Sonnet 5.5 `high` | 59.43 | $0.3126 | 89.47 | 0.35 |  |
| Sonnet 5.5 `xhigh` | 65.52 | $0.4224 | 55.49 | 0.62 | Daily |
| Sonnet 5.5 `max` | 71.77 | $1.032 | 10.24 | 0.18 | 승격 단계 |
| Fable 5.2 `xhigh` | 74.16 | $2.274 | 1.928 | 0.19 | Hard |
| Fable 5.2 `max` | 76.42 | $4.448 | 1.039 | 0.54 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `low` (52.93, $0.4926) ← Sonnet 5.5 `xhigh`
- Opus 5.5 `medium` (61.22, $0.6384) ← Sonnet 5.5 `xhigh`
- Opus 5.5 `high` (63.21, $0.6986) ← Sonnet 5.5 `xhigh`
- Opus 5.5 `xhigh` (64.95, $0.878) ← Sonnet 5.5 `xhigh`
- Fable 5.2 `low` (68, $1.278) ← Sonnet 5.5 `max`
- Fable 5.2 `medium` (68.82, $1.332) ← Sonnet 5.5 `max`
- Opus 5.5 `max` (69.54, $1.429) ← Sonnet 5.5 `max`
- Fable 5.2 `high` (71.36, $1.691) ← Sonnet 5.5 `max`

#### Terminal-Bench 4.0 AA / family

- 품질 하한: 현재 Daily Opus 5.5 `high` 56.57
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 20.71 | $1.285 | — | — |  |
| Sonnet 5.5 `medium` | 29.8 | $1.578 | 30.99 | — |  |
| Opus 5.5 `low` | 31.31 | $2.078 | 3.033 | 0.10 |  |
| Sonnet 5.5 `high` | 43.94 | $2.186 | 116.3 | 38.34 |  |
| Opus 5.5 `medium` | 52.53 | $4.043 | 4.624 | 0.04 |  |
| Fable 5.2 `low` | 54.55 | $4.34 | 6.803 | 1.47 |  |
| Opus 5.5 `high` | 56.57 | $5.119 | 2.593 | 0.38 | Daily |
| Sonnet 5.5 `xhigh` | 57.07 | $6.078 | 0.5264 | 0.20 |  |
| Opus 5.5 `xhigh` | 59.6 | $8.778 | 0.9353 | 1.78 | Hard |
| Sonnet 5.5 `max` | 63.64 | $12.65 | 1.045 | 1.12 | 최후 승격 |

지배당한 설정:

- Fable 5.2 `medium` (55.05, $5.251) ← Opus 5.5 `high`
- Opus 5.5 `max` (59.6, $13.11) ← Sonnet 5.5 `max`
- Fable 5.2 `high` (59.6, $13.47) ← Sonnet 5.5 `max`
- Fable 5.2 `xhigh` (61.62, $20.81) ← Sonnet 5.5 `max`
- Fable 5.2 `max` (59.6, $31.59) ← Sonnet 5.5 `max`

#### FrontierCode 2.0 AA / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 33.08
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 7.126 | $0.2495 | — | — |  |
| Sonnet 5.5 `medium` | 10.97 | $0.3235 | 51.93 | — |  |
| Opus 5.5 `low` | 15.84 | $0.6271 | 16.03 | 0.31 |  |
| Sonnet 5.5 `high` | 25.74 | $0.7604 | 74.28 | 4.63 |  |
| Opus 5.5 `medium` | 33.08 | $1.709 | 7.736 | 0.10 |  |
| Fable 5.2 `low` | 38.44 | $2.117 | 13.16 | 1.70 | Daily |
| Fable 5.2 `medium` | 41.3 | $2.686 | 5.016 | 0.38 | 승격 단계 |
| Opus 5.5 `xhigh` | 43.75 | $6.494 | 0.6451 | 0.13 | 승격 단계 |
| Fable 5.2 `high` | 49.13 | $9.635 | 1.71 | 2.65 | Hard |

지배당한 설정:

- Opus 5.5 `high` (35.93, $2.488) ← Fable 5.2 `low`
- Sonnet 5.5 `xhigh` (35.65, $2.714) ← Fable 5.2 `medium`
- Sonnet 5.5 `max` (41.7, $11.56) ← Fable 5.2 `high`
- Opus 5.5 `max` (46.44, $13.46) ← Fable 5.2 `high`
- Fable 5.2 `xhigh` (47.58, $21.41) ← Fable 5.2 `high`
- Fable 5.2 `max` (48.76, $43.37) ← Fable 5.2 `high`

#### AA-Omniscience v1.1 Accuracy / family

- 품질 하한: 현재 Daily Opus 5.5 `xhigh` 65.53
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 46 | $0.002906 | — | — |  |
| Sonnet 5.5 `high` | 50.33 | $0.00567 | 1,568 | — |  |
| Opus 5.5 `low` | 63.33 | $0.006269 | 21,699 | 13.84 |  |
| Opus 5.5 `medium` | 63.9 | $0.008242 | 287.2 | 0.01 |  |
| Opus 5.5 `high` | 64.83 | $0.009314 | 870.7 | 3.03 |  |
| Fable 5.2 `low` | 76.3 | $0.01375 | 2,585 | 2.97 | Daily = Hard |
| Fable 5.2 `medium` | 76.97 | $0.01534 | 419 | 0.16 |  |
| Fable 5.2 `high` | 77.23 | $0.01955 | 63.3 | 0.15 |  |
| Fable 5.2 `xhigh` | 78.03 | $0.03259 | 61.35 | 0.97 |  |
| Fable 5.2 `max` | 79.13 | $0.219 | 5.902 | 0.10 | 최후 승격 |

지배당한 설정:

- Sonnet 5.5 `medium` (45.77, $0.003118) ← Sonnet 5.5 `low`
- Sonnet 5.5 `xhigh` (50.9, $0.008827) ← Opus 5.5 `medium`
- Opus 5.5 `xhigh` (65.53, $0.01478) ← Fable 5.2 `low`
- Sonnet 5.5 `max` (51.47, $0.1518) ← Fable 5.2 `xhigh`
- Opus 5.5 `max` (65.5, $0.1874) ← Fable 5.2 `xhigh`

#### GDP.pdf AA / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 25.6
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 16 | $0.3723 | — | — |  |
| Sonnet 5.5 `medium` | 20.2 | $0.3814 | 461.1 | — |  |
| Sonnet 5.5 `high` | 25.2 | $0.4086 | 184 | 0.40 |  |
| Opus 5.5 `low` | 25.6 | $0.7641 | 1.125 | 0.01 |  |
| Sonnet 5.5 `max` | 25.8 | $0.7943 | 6.62 | 5.88 |  |
| Opus 5.5 `high` | 28.8 | $0.8254 | 96.47 | 14.57 | Daily = Hard |

지배당한 설정:

- Sonnet 5.5 `xhigh` (24.6, $0.4601) ← Sonnet 5.5 `high`
- Opus 5.5 `medium` (25.6, $0.7953) ← Sonnet 5.5 `max`
- Opus 5.5 `xhigh` (26.6, $0.9643) ← Opus 5.5 `high`
- Fable 5.2 `low` (26.8, $1.533) ← Opus 5.5 `high`
- Opus 5.5 `max` (26.2, $1.552) ← Opus 5.5 `high`
- Fable 5.2 `medium` (23.8, $1.557) ← Opus 5.5 `high`
- Fable 5.2 `high` (21.8, $1.644) ← Opus 5.5 `high`
- Fable 5.2 `xhigh` (21.4, $1.849) ← Opus 5.5 `high`
- Fable 5.2 `max` (24.2, $2.518) ← Opus 5.5 `high`

#### HLE-Diamond AA / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 51.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 20.6 | $0.01497 | — | — |  |
| Sonnet 5.5 `medium` | 23.8 | $0.03273 | 180.2 | — |  |
| Opus 5.5 `low` | 41.7 | $0.03513 | 7,447 | 41.33 |  |
| Fable 5.2 `low` | 60.8 | $0.1282 | 205.1 | 0.03 | Daily |
| Fable 5.2 `medium` | 66.3 | $0.1831 | 100.2 | 0.49 | 승격 단계 |
| Fable 5.2 `high` | 73.8 | $0.4645 | 26.66 | 0.27 | 승격 단계 |
| Fable 5.2 `xhigh` | 75.8 | $0.8756 | 4.865 | 0.18 | Hard |
| Fable 5.2 `max` | 80.2 | $1.734 | 5.126 | 1.05 | 최후 승격 |

지배당한 설정:

- Sonnet 5.5 `high` (33.8, $0.1068) ← Opus 5.5 `low`
- Opus 5.5 `medium` (51.4, $0.1299) ← Fable 5.2 `low`
- Opus 5.5 `high` (55.6, $0.1935) ← Fable 5.2 `medium`
- Sonnet 5.5 `xhigh` (44.1, $0.2463) ← Fable 5.2 `medium`
- Opus 5.5 `xhigh` (64, $0.47) ← Fable 5.2 `high`
- Sonnet 5.5 `max` (53.3, $0.8037) ← Fable 5.2 `high`
- Opus 5.5 `max` (67.9, $1.198) ← Fable 5.2 `xhigh`

#### CritPt v2 Hard AA / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 54
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 26 | $0.07313 | — | — |  |
| Sonnet 5.5 `medium` | 33.5 | $0.09263 | 384.7 | — |  |
| Opus 5.5 `low` | 36 | $0.1191 | 94.6 | 0.25 |  |
| Sonnet 5.5 `high` | 51.5 | $0.1805 | 252.2 | 2.67 |  |
| Opus 5.5 `medium` | 54 | $0.2512 | 35.39 | 0.14 |  |
| Fable 5.2 `low` | 60 | $0.313 | 97.07 | 2.74 | Daily |
| Fable 5.2 `medium` | 61.5 | $0.3669 | 27.79 | 0.29 |  |
| Opus 5.5 `xhigh` | 67.5 | $0.9657 | 10.02 | 0.36 | 승격 단계 |
| Fable 5.2 `high` | 73 | $1.049 | 65.75 | 6.56 | Hard |
| Fable 5.2 `xhigh` | 73.5 | $2.472 | 0.3514 | 0.01 |  |
| Fable 5.2 `max` | 76.5 | $6.353 | 0.773 | 2.20 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `high` (59.5, $0.3844) ← Fable 5.2 `medium`
- Sonnet 5.5 `xhigh` (57.5, $0.4478) ← Fable 5.2 `medium`
- Sonnet 5.5 `max` (59, $1.927) ← Fable 5.2 `high`
- Opus 5.5 `max` (68, $2.577) ← Fable 5.2 `xhigh`

#### Terminal-Bench-Science 0.1 AA / family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 10.48 | $1.234 | — | — |  |
| Sonnet 5.5 `medium` | 16.19 | $2.135 | 6.342 | — |  |
| Opus 5.5 `low` | 24.29 | $2.811 | 11.99 | 1.89 | Daily |
| Sonnet 5.5 `high` | 34.29 | $4.981 | 4.607 | 0.38 | 승격 단계 |
| Opus 5.5 `medium` | 43.33 | $6.797 | 4.982 | 1.08 | 승격 단계 |
| Fable 5.2 `low` | 53.81 | $8.776 | 5.294 | 1.06 | 승격 단계 |
| Fable 5.2 `medium` | 60.48 | $10.98 | 3.021 | 0.57 | 승격 단계 |
| Opus 5.5 `xhigh` | 61.9 | $14.12 | 0.456 | 0.15 |  |
| Fable 5.2 `high` | 70 | $24.28 | 0.7964 | 1.75 | Hard |
| Fable 5.2 `max` | 73.33 | $45.21 | 0.1593 | 0.20 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `high` (49.05, $10.02) ← Fable 5.2 `low`
- Sonnet 5.5 `xhigh` (52.38, $12.77) ← Fable 5.2 `medium`
- Opus 5.5 `max` (59.05, $19.97) ← Opus 5.5 `xhigh`
- Sonnet 5.5 `max` (53.33, $23.76) ← Opus 5.5 `xhigh`
- Fable 5.2 `xhigh` (67.62, $31.37) ← Fable 5.2 `high`

#### FrontierCode 2.0 official chart / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 30.1
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.5 `low` | 14.7 | $0.75 | — | — |  |
| Opus 5.5 `medium` | 30.1 | $1.7 | 16.21 | — | Daily |
| Fable 5.2 `low` | 34.2 | $2.1 | 10.25 | 0.63 | 승격 단계 |
| Opus 5.5 `high` | 34.5 | $2.42 | 0.9375 | 0.09 |  |
| Fable 5.2 `medium` | 37.6 | $2.48 | 51.67 | 55.11 | 승격 단계 |
| Opus 5.5 `xhigh` | 43.4 | $5.18 | 2.148 | 0.04 | 승격 단계 |
| Fable 5.2 `high` | 45.3 | $6.72 | 1.234 | 0.57 |  |
| Opus 5.5 `max` | 45.5 | $12.82 | 0.03279 | 0.03 | 승격 단계 |
| Fable 5.2 `xhigh` | 49.1 | $14.19 | 2.628 | 80.15 | Hard |

지배당한 설정:

- Fable 5.2 `max` (45.6, $44.7) ← Fable 5.2 `xhigh`

#### 합치지 않은 비교 단위

- **CursorBench 4.0:** Fable 5.2의 추가 prompt·harness 개선 때문에 예전 Opus·Sonnet과 신규 family frontier를 만들지 않았다. Fable 단독 참고값은 Daily `medium`, Hard `high`, 최후 `max`다. `xhigh` 56.3%·$15.48은 `high` 56.9%·$9.70에 지배당한다. 다섯 설정의 원값은 [[AI/claude/claude-fable-5.2|Fable 보고서]] 5절에 모두 남겼다.
- **Zapier AutomationBench 1.0.6 상세 export:** Fable 비용은 cache write 가정 포함, Opus·Sonnet은 제외이며 Opus는 fallback도 없어 family frontier를 합치지 않았다. Fable 단독 참고값은 Daily `high`, Hard `xhigh`, 최후 `max`다. 점수·비용·가정·657과제 분모는 보고서 6절에 모두 남겼다. 현재 리더보드의 default fallback 수치와 상세 export의 옛 비교 수치도 분리했다.
- **공식 TB 4.0:** Fable offline setup·10회와 Opus `xhigh`·5회 결과는 family 비용 곡선에 넣지 않았다.
- **ARC-AGI-3:** Standard·Provider Adapter를 분리한다. Fable Standard `xhigh` 81.2%, Adapter `high` 97.7%다. effort별 같은 비용 단위 확인이 끝나지 않아 참고값은 미산출이다.

### 3.6 기존 모델 갱신 대기 자료 재확인 — 2026-11-10

이번 범위는 **Opus 5.5·Sonnet 5.5·Haiku 5.5**다. 3.5절의 기존 Fable 5.2 근거와 권장은 보존했으며 Fable 보고서를 재조사하지 않았다. AA v5.0.1의 Opus·Sonnet 정밀값은 3.5절과 대조했고, 구 v4.3.2·CAI v1.5의 수치와 변화율을 계산하지 않는다.

#### 글쓰기: 공개 ToneBench

[ToneBench](https://benchmark.towardsai.com)·[방법론](https://benchmark.towardsai.com/methodology.html)·[Opus](https://benchmark.towardsai.com/thinking/claude-code-claude-opus-5-5.html)·[Sonnet](https://benchmark.towardsai.com/thinking/claude-code-claude-sonnet-5-5.html)을 확인했다. **2026-11-09 board**는 10월에 모든 draft·rubric·judge를 다시 만든 결과여서 과거 X 내부 board의 Elo와 비교하지 않는다. 같은 brief·research packet으로 YouTube 원고 10개×각 5개 초안을 도구 없이 생성하고, judge 4명과 코드 검사를 결합한 Writing Elo·95% 구간을 쓴다. Opus `medium`이 judge에 포함되므로 자기 계열 선호 가능성이 있다. API 정가로 환산한 **완성 script당 비용**과 평균 시간이며 구독 실제 사용량이 아니다. 작성자의 고유 문체·제한된 원고 표본을 다른 장르·한국어·일반 기술 문서로 확대하지 않는다.

현재 대상 Opus·Sonnet의 부분집합과 Sonnet 단독을 계산했다. Fable·Haiku가 포함된 현 세대 전체 frontier라고 부르지 않는다. 품질 하한은 직전 글쓰기 Daily Opus `medium` 2463이며 한계 가성비는 `Elo/$`다. 공개 비대칭 CI는 큰 쪽 반폭을 사용했다.

글쓰기 Daily는 **Opus `medium` → `high`**, Hard는 **`high` → `xhigh`**로 바꾼다. `xhigh` 2729·$1.00은 `max` 2731·$2.58과 95% 구간이 겹치므로 `max` 자동 승격을 해제한다. Sonnet은 단독 참고 Daily `medium`이지만 완성도·벤더 용도·낮은 절대 비용 때문에 초안 `high`를 유지한다. Sonnet `max` 2515·$1.38 대신 Opus `high` 2490·$0.328을 비교하고, 모델을 고정해야 할 때 Sonnet `xhigh`를 쓴다.

##### ToneBench October rerun November 9 board / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 2,463
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 1,753 | $0.061 | — | — |  |
| Sonnet 5.5 `medium` | 1,802 | $0.065 | 12,250 | — |  |
| Sonnet 5.5 `high` | 1,990 | $0.092 | 6,963 | 0.57 |  |
| Opus 5.5 `low` | 2,443 | $0.243 | 3,000 | 0.43 |  |
| Opus 5.5 `medium` | 2,463 | $0.31 | 298.5 | 0.10 |  |
| Opus 5.5 `high` | 2,490 | $0.328 | 1,500 | 5.02 | Daily |
| Opus 5.5 `xhigh` | 2,729 | $1 | 355.7 | 0.24 | Hard |
| Opus 5.5 `max` | 2,731 | $2.58 | 1.266 | 0.00 |  |

지배당한 설정:

- Sonnet 5.5 `xhigh` (2,287, $0.302) ← Opus 5.5 `low`
- Sonnet 5.5 `max` (2,515, $1.38) ← Opus 5.5 `xhigh`

##### ToneBench October rerun November 9 board / Sonnet only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 1,753 | $0.061 | — | — |  |
| Sonnet 5.5 `medium` | 1,802 | $0.065 | 12,250 | — | Daily |
| Sonnet 5.5 `high` | 1,990 | $0.092 | 6,963 | 0.57 | 승격 단계 |
| Sonnet 5.5 `xhigh` | 2,287 | $0.302 | 1,414 | 0.20 | Hard |
| Sonnet 5.5 `max` | 2,515 | $1.38 | 211.5 | 0.15 | 최후 승격 |

#### 장기 코딩: Sonnet VulcanBench

[Sonnet v3.23 보고서](https://www.vulcanbench.com/benchmarks/swe-v4-sonnet55-v323.html)는 10월 8일 실행, Frontier v4의 23과제·effort당 1회·3시간 제한·Claude Code 2.1.291~293이다. 지표는 Combined score이며 공개 ±는 **SE**이므로 CI로 넣지 않았다. 비용은 구독 CLI의 API 상당 추정 작업당 비용(judge 제외)이고, fallback은 켰으나 실제 0회였다. [비교 보고서](https://www.vulcanbench.com/benchmarks/swe-v4-sonnet55-vs-frontier.html)의 Opus 곡선은 기존 v3.15·Claude Code 2.1.280을 재사용한다. harness·judge protocol이 달라 엄격한 모델군 frontier로 합치지 않았다.

Sonnet 단독 참고값은 `xhigh`다. 완전 해결 22/23 → `max` 23/23의 차이는 단일 실행의 1과제이므로 전역 장기 코딩 권장을 바꾸지 않는다. Opus `high`/`xhigh`는 유지하고, Sonnet 사용 시 `high`에서 검증한 뒤 `xhigh`를 비교한다. 한계 가성비는 `점수/$`다.

##### VulcanBench Frontier v4 v3.23 / Sonnet only

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `high` | 86.79 | $2.39 | — | — |  |
| Sonnet 5.5 `xhigh` | 90.2 | $3.38 | 3.444 | — | Daily = Hard |
| Sonnet 5.5 `max` | 92.02 | $5.52 | 0.8505 | 0.25 |  |

지배당한 설정:

- Sonnet 5.5 `low` (81.63, $2.88) ← Sonnet 5.5 `high`
- Sonnet 5.5 `medium` (84.1, $3) ← Sonnet 5.5 `high`

#### 전문 업무: Vals effort 실험

[Vals reasoning effort](https://www.vals.ai/blogs/reasoning-effort)는 11월 3일 글·10월 27일 chart이며 각 평가의 고정된 약 절반 표본·대부분 1회 실행이다. 비용은 8평가 단순 평균과 CodeMigration 토큰 추정치를 포함한다. full Vals Index v2.2 및 다른 출처의 작업당 비용과 합치지 않았다. Opus만 측정한 부분집합이며, 아래 참고값은 전체 Claude 모델군 선택이 아니다. 공개 ±는 SE라 CI로 입력하지 않았다. Opus `high` 68.1·$10.7634와 `max` 69.6·$26.4926는 점수 차이 1.5로 동급 기준 안이고 비용은 약 2.46배라 자동 `max` 승격을 권하지 않는다. 한계 가성비는 `%p/$`다.

##### Vals v2.2 half subset Oct27 / Opus alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.5 `low` | 55.9 | $4.258 | — | — |  |
| Opus 5.5 `high` | 68.1 | $10.76 | 1.875 | — | Daily = Hard |
| Opus 5.5 `max` | 69.6 | $26.49 | 0.09536 | 0.05 |  |

#### 현재 게시 상태: 단일 설정·운영 측정

| 자료·측정일 | 새 확인값 | 해석·권장 영향 |
| --- | --- | --- |
| [AA Coding Agent Index v2.0](https://artificialanalysis.ai/agents/coding-agents) | Opus `max` 61.6529·$11.42272, Sonnet `max` 59.3374·$13.30151 | FrontierCode 1.1·TB 4.0·SWE-Atlas-QnA-AA, 각 3회·Claude Code 2.1.280. 구 v1.5의 DeepSWE 구성과 비교하지 않는다. lower effort 미확보라 전체 effort 역할은 유지 |
| [공식 Terminal-Bench 4.1](https://www.tbench.ai/) | Opus `max` Claude Code 65.8±3.1%, Sonnet `max` 63.9±3.0% | CI 겹침·단일 effort. 표시 비용 $4.7k/$7.3k는 평가 전체이므로 작업당 frontier에 넣지 않는다. AA·Vals TB 4.0과 분리 |
| [Agent Arena](https://arena.ai/leaderboard/agent), 11월 8일 | Opus `max` NI 19.96±2.05%·P50 $6.04·14,358 sessions; Sonnet `max` 15.99±2.84%·$3.35·8,670 sessions | 과제분포·선택 편향·CI 겹침, Net Improvement는 성공률이 아니다. 장기 도구 세션 Opus `high`/`max` 유지. 웹 원표와 Chrome challenge 접근 경계를 구분 |
| [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/) | Opus `high` mini-swe-agent Tasteful pass@1 39.3% | 기존 미게시 공백 해소. 비용·effort sweep 미확보라 Daily 변경 근거로 쓰지 않음 |
| [BridgeBench Nerf Bench](https://www.bridgebench.ai/nerf-bench), 마지막 측정 10월 16일 | Opus 105.8%, Sonnet 98.9% | 운영자 기준 정상 범위. 오늘의 측정이나 보편적 성능 불변으로 해석하지 않는다 |

#### Haiku: 표시 비용·fallback의 새 확인 범위

[AA Haiku](https://artificialanalysis.ai/models/claude-haiku-5-5)의 v5.0.1은 `low` 18.6180·$0.04376, `medium` 24.6013·$0.09176, `xhigh` 34.6388·$0.24836, `max` 36.4845·$0.41101이다. **AA는 100K 초과 prompt의 5배 가격 tier를 비용에 아직 반영하지 않았다고 명시한다.** 이 표시 비용을 실제 장문 비용이나 같은 fallback의 모델군 frontier에 넣지 않는다. 기존 대량 `low`·좁은 subagent `medium`·지식작업 `high`는 검증 가능한 업무의 시작점으로 유지한다.

[AA CAI v2.0](https://artificialanalysis.ai/agents/coding-agents)의 Haiku `max`는 37.3496·추정 $2.67388/작업이다. FC 1.1·QnA·TB 4.0 각 3회이며 Claude Code 버전이 구성 평가별로 2.1.296·2.1.289로 다르다. TB 198회 중 **Opus 5 fallback 3회**가 발생했으므로 Haiku 단독 성능으로 읽지 않는다. API server-side fallback 미지원과 CLI 경로의 실제 fallback은 다르다.

[VulcanBench v3.24](https://www.vulcanbench.com/benchmarks/swe-v4-haiku55-v324.html)는 `xhigh` 22/23·API 환산 $0.84, `max`도 22/23·$1.54다. 완료율과 비용으로 `xhigh` 자체 평가 후보를 추가하지만 23과제·1회·별도 judge protocol이므로 장기 업무의 모델군 기본값을 바꾸지 않는다. [Bug Hunt Bench](https://bughunt.productcompass.pm/data/benchmark.json)는 10월 27일 `max` 2회 평균 21.5·$5.83으로 보강됐으나 effort별 반복 수가 달라 같은 곡선으로 합치지 않는다. 자세한 단독 참고값과 제한은 [[AI/claude/claude-haiku-5.5|Haiku 보고서]] 4~6절을 따른다.

### 3.7 코드 리뷰 재검토: Bug Hunt Bench (2026-11-10)

[공개 원자료](https://bughunt.productcompass.pm/data/benchmark.json)(`meta.updated: 2026-10-27`)의 `superseded`가 아닌 행을 확인했다. **Macroscope는 diff 리뷰의 탐지·오탐 평가, Bug Hunt는 저장소 전체를 탐색해 실제로 수정하는 평가**다. 두 점수·비용을 합산하지 않는다. Macroscope의 Opus `medium`은 F1 Score 70.1·SNR 2.35·$0.97/리뷰, `xhigh`는 78.9·2.95·$3.51, `max`는 83.9·3.01·$11.58이다. 동일 harness의 3회 평균이며 judge 비용은 제외한다. Sonnet·Haiku의 직접 리뷰 값은 없어 기본 리뷰어 교체의 근거로 삼지 않는다([원표](https://macroscope.com/benchmark)).

Bug Hunt는 production 저장소 2개(TypeScript extension 약 28K줄·45개, React/Supabase LMS 약 60K줄·60개)에 심은 **105개 버그 중 실제 diff로 수정이 확인된 수**를 blind Codex `gpt-5.5` judge가 판정한다. 부분 수정·주장만 한 수정·심지 않은 실제 버그는 점수에서 제외한다. 아래 비용은 **두 저장소 전체 실행 1회에 대한 API 정가 토큰 환산값(`list`)의 평균**으로, 실제 청구액·리뷰 1건 비용·실패분만 재실행한 비용이 아니다. 시간도 두 저장소 agent time의 합이며 일부 행은 machine contention을 포함한다. `false_positive_fixes = 0`은 잘못된 수정이 없었다는 뜻으로, 순수 리뷰의 오탐률 0%나 precision 100%를 뜻하지 않는다.

모델군 전체를 하나의 frontier로 합치지 않고 **Claude Code 버전·반복 수별 부분집합과 단독 곡선**을 각각 계산했다. 각 부분집합에 모델 하나만 남아 두 계산은 같다. Opus의 품질 하한은 직전 Daily `medium` 30.3/105, Sonnet·Haiku 부분집합은 같은 비교 단위의 현 리뷰 Daily가 없어 하한 없이 계산했다. 입력 점수는 수정 수를 105로 나눈 비율(%)이며 CI 미공개 시 동급 기준은 2%p, 한계 가성비 급락 기준은 0.7이다. 각 Opus·Sonnet 곡선에서 지배당한 설정은 없다. 3.1절의 서로 다른 CLI를 합친 과거 Bug Hunt 모델군 계산은 현재 선택에 적용하지 않는다.

#### Opus 5.5: Claude Code 2.1.280·각 3회

| effort | 수정 수 / 105 (비율) | 전체 실행 비용 | 시간(분) | 한계 가성비(%p/$) | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| `low` | 22.3 (21.24%) | $8.34 | 11.5 | — | — |
| `medium` | 30.3 (28.86%) | $15.68 | 17.0 | 1.038 | Daily |
| `high` | 31.7 (30.19%) | $22.25 | 23.9 | 0.2029 | — |
| `xhigh` | 36.0 (34.29%) | $34.98 | 42.5 | 0.3217 | Hard |
| `max` | 41.7 (39.71%) | $58.53 | 66.9 | 0.2305 | 최후 승격 |

#### Sonnet 5.5: Claude Code 2.1.283·각 3회

| effort | 수정 수 / 105 (비율) | 전체 실행 비용 | 시간(분) | 한계 가성비(%p/$) | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| `low` | 19.0 (18.10%) | $5.73 | 8.5 | — | — |
| `medium` | 23.3 (22.19%) | $11.11 | 17.4 | 0.7612 | — |
| `high` | 34.3 (32.67%) | $19.85 | 27.9 | 1.199 | Daily = Hard |
| `xhigh` | 36.0 (34.29%) | $42.86 | 72.7 | 0.07036 | — |
| `max` | 51.3 (48.86%) | $154.03 | 287.1 | 0.1311 | 최후 승격 |

Opus는 1M context·기본 autocompact에서 전 effort 0회 compaction이다. 단독 참고값은 `medium` → `xhigh` → `max`로 직접 리뷰의 경로와 일치한다. `high`의 31.7/105는 `medium`보다 1.33%p 높아 규칙상 동급이다. `max`의 3회 수정 수는 39~43개다.

Sonnet은 같은 1M 요청·기본 autocompact지만 Claude Code 버전이 다르며 `max`의 6개 저장소 실행에서 compaction 8회가 발생했다. 단독 참고값은 Daily = Hard `high`, 최후 `max`다. `xhigh`의 추가 1.7개(1.62%p)는 동급 기준 미만이라 기본 승격 단계로 두지 않는다. `max`의 평균 51.3개는 Opus `max` 41.7개보다 높지만 관측 범위 43~57개와 39~43개가 겹치며, 이 범위는 CI나 변동의 상한이 아니다. **Sonnet `high`는 독립 버그 탐색·수정의 비교 후보, `max`는 검증된 누락이 남고 비용·시간을 허용할 때의 최후 비교 후보**로 둔다. 다른 CLI의 점수만으로 diff 리뷰 우열이나 순차 실행의 추가 탐지량을 확정하지 않는다.

Sonnet 비용은 9월 28일 cache read $0.20/1M·1시간 cache write $4를 적용한 당시 정가다. 현재 cache read $0.10으로 재가격산정한 값이 아니며 임의로 반값 환산하지 않는다. Opus도 1시간 cache write $8을 적용해 5분 캐시 가격과 구분한다. 원자료의 구조화 필드를 우선했으며 Sonnet `max`의 $154.03·287.1분과 note의 $154.04·287.2분 등 일부 반올림·집계 불일치는 남아 있다.

#### Haiku: 반복 수별로 분리

Claude Code 2.1.292의 **1회 부분집합**은 `low` 11/105·$1.61·8.7분, `medium` 12/105·$2.66·15.5분이다. **2회 부분집합**은 `high` 16/105·$3.56·19.3분, `max` 21.5/105·$5.83·32.5분이다. **3회 부분집합**은 `xhigh` 18.3/105·$4.80·24.1분뿐이다. 각 부분집합에서 지배당한 설정은 없고, 기계적 Daily = Hard 참고값은 각각 `medium`·`max`·`xhigh`지만 모두 frontier 구간이 부족해 급락을 판정하지 못한다. 반복 수가 다른 세 집합을 하나의 effort 곡선으로 연결하거나 이 참고값을 리뷰 기본값으로 채택하지 않는다.

Haiku 비용은 요청별 100K prompt 가격 tier를 반영하며, `xhigh`·`max`의 실제 요청 effort를 확인했다. 나머지 effort는 같은 CLI 경로의 통과를 근거로 하며 별도 wire capture는 없다. title call은 `high`다. Haiku `max`도 구조화 비용 $5.83과 note의 실행별 $6.92·$4.72 평균 $5.82가 다르다. 낮은 비용만으로 Opus·Sonnet의 리뷰 품질을 대체한다고 판단하지 않는다. Fable 5.2의 Bug Hunt 값은 원자료에 없어 이번 코드 리뷰 재검토에서 자동 승격 대상으로 추가하지 않았다.

## 4. 모델별 effort 역할

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Fable 5.2 | 사실 질의 Daily; 짧고 검증 가능한 기술 작업 후보 | 앱·Code 기본값; 단독 곡선의 일반 Daily 참고값 | 일반 코딩·복합 추론 Hard; 장기 작업·API 기본 시작점 | 공식 FC 장기 코딩, 자동화 추가 승격. AA 일반 코딩에서는 `high`에 지배당함 | 추론·사실성·자동화의 최후 비교. 공식 FC·AA 터미널·GDP.pdf에서는 기본값 비권장 |
| Mythos 5.2 | 직접 근거 부족 | 직접 근거 부족 | 승인된 cyber·life sciences API 시작점, 최적값 미확정 | 자체 평가 후 | 공식 전용 평가의 최고 설정; 독립 비용 곡선 미확보 |
| Fable 5.1 (이전 세대) | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 기존 법률·세무·장기 작업 통합의 회귀 비교. 새 범용 승격은 Fable 5.2부터 평가 |
| Opus 5.5 | 짧은 비교·저비용 후보 | 범용 Daily: 일반 코딩·긴 문서·복합 추론·코드 리뷰 | 장기 자율 코딩·터미널·장기 도구 세션·글쓰기 Daily | 장기 자율 코딩·터미널·코드 리뷰·글쓰기 Hard, 판단 중심 문서 산출물 대안 | 코드 리뷰 최후·장기 도구 세션 Hard; 사실성에서 낮은 환각률의 대안 |
| Sonnet 5.5 | 좁은 저지연 작업 자체 평가 | 잘 정의된 짧은 agentic 작업·Code 기본값 | 문서·보고서 Daily, 반복 코딩·글쓰기 초안; 독립 전체 버그 탐색·수정 비교 후보 | 문서·보고서 Hard, 업무 자동화 Daily, 모델 고정 시 글쓰기 승격 | 문서 최후·업무 자동화 Hard·터미널 최후; 예산 허용 시 전체 버그 누락 탐색·수정 비교 후보 |
| Haiku 5.5 | 대량·자동 검증 처리 Daily | 좁은 코딩·subagent 기본값, 대량 처리 승격 | 문서·엄격한 지시 준수, 대량 처리 승격 | 자체 평가 후; FrontierCode는 Sonnet `high`에 지배당함 | CursorBench의 Sonnet `high` 저비용 대안. FrontierCode는 Opus `medium`에 지배당함 |

아래 단독 모델 계산은 2026-10-21까지의 기록이다. 현재 운영 역할은 위 표와 1절, 코드 리뷰의 최신 재확인은 3.7절을 따른다.

2026-10-21 재계산에서도 Sonnet 단독 CursorBench·FrontierCode·AA Index 참고값은 Daily `medium`, Hard `xhigh`다. Haiku 단독은 CursorBench·FrontierCode Daily `medium`, Hard `xhigh`, AA 정수 summary는 Daily `high`, Hard `xhigh`다. 대량 처리 Daily `low`는 비용 외 제약과 공식 용도로 정해 참고값과 다르다.

이전 Sonnet 5.5 단독 frontier 참고값은 초판의 모든 비교 단위와 AutomationBench 1.0.6에서 Daily `medium`, Hard `xhigh`, 최후 승격 `max`였다(FrontierCode는 `max`가 `xhigh`에 지배당함). Bug Hunt Bench 3회 평균은 Daily·Hard `high`, 최후 승격 `max`였다. Sonnet 5.5 보고서의 운영안은 `medium` → `high`의 절대 개선 폭(FrontierCode +12.9%p, TB 4.0 +14.2%p, AA-Briefcase +173 Elo, AutomationBench +6.09%p)과 API 기본값을 근거로 `high`에서 시작하고, 업무 자동화만 `xhigh`에서 시작한다.

Opus 5.5 단독 참고값은 FrontierCode·VulcanBench 모두 Daily = Hard `medium`이었고, AutomationBench는 Daily `high`, Hard `xhigh`, 최후 승격 `max`, Bug Hunt Bench는 Daily `medium`, Hard `xhigh`, 최후 승격 `max`였다. Fable 5.1 단독 참고값은 FrontierCode `medium`, VulcanBench `max`였다.

2026-11-10 **Fable 단독** 참고값은 Index `medium`/`high`/최후 `max`, 공식 FC `medium`/`xhigh`, AA FC·Cursor `medium`/`high`, AA TB `high`/`xhigh`, AA-Briefcase `medium`/`xhigh`/최후 `max`, Zapier 자동화 `high`/`xhigh`/최후 `max`다. AA 자동화는 `medium`/`xhigh`/최후 `max`, GDP.pdf는 `low`, Omniscience Accuracy는 `medium`/최후 `max`다. Fable 운영 시작을 `high`로 둔 항목은 공식 가이드·장기 완료성 때문이고, 사실 질의는 환각률을 함께 보아 `low`로 내렸다. 기존 표의 5.1 역할과 아래 단독 계산 기록은 해당 시점의 기록이다.

## 5. 타사 기준점

2026-11-10 AA의 같은 비교 단위 기준점이다. 타사는 선택 대상에 넣지 않았다. 지수는 점, 나머지는 %다.

| 비교 단위 | Fable 5.2 `max` | GPT-6 Astra `max` | Gemini 4 Carbon `high` |
| --- | --- | --- | --- |
| AA Index v5.0.1 | 64.56 / $26.54 | 56.85 / $6.24 | 60.03 / $7.76 |
| FrontierCode 2.0 AA | 48.76 / $43.37 | 42.37 / $6.54 | 40.56 / $12.02 |
| TB 4.0 AA | 59.60 / $31.59 | 59.09 / $8.50 | 65.15 / $10.05 |


아래 표는 2026-10-05 비교 기록이며 선택 대상이 아니다. 현재 Sonnet 가격·평가 값은 3절의 날짜별 비교 단위를 따른다. Vals Index v2.1은 이후 v2.2와 구성이 달라 같은 점수 곡선으로 연결하지 않는다.

| 비교 단위 | GPT-6 Astra | GPT-6 Sol | Claude 모델군 최고 |
| --- | --- | --- | --- |
| AA Intelligence Index v4.3.2 | `max` 52.7 · $3.26 | `max` 47.5 · $1.05 | Opus 5.5 `max` 57.6 · $5.98 |
| AA Coding Agent Index v1.5 (Codex) | `max` 61.6 · $7.47 | `max` 56.7 · $2.99 | Sonnet 5.5 `max` 68.4 · $14.19 |
| FrontierCode v1.1 Main | `max` 53.3% · $4.59 | `max` 49.3% · $2.07 | Opus 5.5 `medium` 54.6% · $0.80 |
| AA-Briefcase v1.1 | `max` 1,569 | `max` 1,483 · $2.67 | Opus 5.5 `max` 1,822 · $21.05 |
| Vals Index v2.1 | 63.13% · $18.46 | (GPT-6.1 Sol) 61.15% · $3.24 | Sonnet 5.5 67.04% · $21.34 |
| Vals Terminal-Bench 4.0 (10월 1일 재측정) | 59.60% · $9.58 | (GPT-6.1 Sol) 55.05% · $1.72 | Opus 5.5 65.15% · $13.20 |
| Zapier AutomationBench 1.0.6 | `max` 41.4% · $1.73 | — | Sonnet 5.5 `max` 44.75% · $1.14 |

- GPT-6 Sol은 AA Index 기준 작업당 비용이 Sonnet 5.5 `high`($1.08)와 비슷한 $1.05에 47.5점으로, Sonnet 5.5 `high`(46.7)와 비슷하다. 저비용 구간에서 Sonnet 5.5의 직접 경쟁 상대다.
- Terminal-Bench 4.0 Anthropic 차트는 GPT-6 Sol 대신 GPT-5.6 Sol(`max` 37.3%, $7.89)을 비교했다.
- Gemini 4 Argon은 Vals Index v2.1(68.90%, $15.68)과 AutomationBench 1.0.6(`high` 51.29%, $1.70)에서 Claude 모델군 최고보다 높다. Surge GDP.xlsx도 38.3%로 Opus 5.5(30.3%)보다 높다.

## 6. 구독 사용 시 차이

- 2026-11-10 확인: Fable 5.2의 앱·Claude Code 기본 effort는 `medium`, API는 `high`다. Claude Code 2.1.321은 Fable alias를 5.2로 바꿨고 계정의 범용 기본 모델 변경은 아니다([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)).
- Fable·Mythos 5.2 Fast는 입력/출력 $16/$80, 최대 2.5배 토큰 생성 속도다. Normal API의 비용 곡선과 섞지 않으며 실제 완료 시간·구독 quota 소비는 별도 측정한다.
- [Fable 출시 프로모션](https://support.claude.com/en/articles/17506494): Pro·Team standard는 11월 16일 23:59 PT까지 주간 한도 최대 50%의 Fable 포함·reset 1회다. Max·Ultra·Team premium·legacy seat Enterprise premium은 구독 기간별 1~3회, 2027년 3월 8일 23:59 PT 만료다. 대상 billing·가입 cutoff를 확인한다. reset은 주간 Fable 소비분만 복원하고, 5시간 한도가 있는 계정은 해당 창 전체를 복원한다. 기본 한도 자체를 늘리지 않는다. Mythos 혜택으로 확대하지 않는다.

아래는 2026-10-21까지 확인한 기존 모델 운영 기록이다. Fable 5.2 추가 조건은 위 세 항목을 우선한다.


- Claude Code의 계정 기본 모델은 Opus 5.5이고, Opus 5.5와 Sonnet 5.5의 기본 effort는 `medium`이다. API 기본값(Opus 5.5 `medium`, Sonnet 5.5 `high`)과 다르다.
- Claude Code 2.1.280부터 Pro·Team Standard의 기본 모델도 Sonnet에서 Opus로 바뀌었다. 모델별 `/effort` 이전에 저장한 effort는 Opus 5.5에 적용되지 않고 `medium`에서 시작하므로, 예전에 `high` 등을 저장해 둔 사용자는 다시 설정한다. 2.1.287부터 flag 후 자동 모델 전환 시 현재 effort를 유지한다.
- Claude Code의 `/effort` 변경은 API key·구독에서는 prompt cache를 유지하고 Amazon Bedrock·Google Cloud·gateway에서는 지운다.
- Claude Code v2.1.284부터 Anthropic API의 `sonnet` alias가 Sonnet 5.5를 가리킨다. `/model sonnet`으로 바꾼다. Claude Code에서는 Sonnet 5.5의 thinking을 끌 수 없다.
- 10월 확인 당시 Fast mode 대상은 Opus 5.5·Opus 5·Opus 4.8이었고 Sonnet 5.5는 지원하지 않았다. 11월 9일부터 Fable·Mythos 5.2도 추가됐다.
- Anthropic 직원은 Opus 5.5 전환 때 Opus 5보다 rate limit이 25% 더 오래 간다고 밝혔다. Sonnet 5.5는 “Sonnet 5보다 30% 적은 사용량”(Claude Code 담당 Boris Cherny)이라고 밝혔지만, 구독 한도 변경 공지는 확인하지 못했다.
- HN에서 Claude Code `/model`의 “Opus는 Sonnet의 2배 사용량” 경고가 사라졌다는 개인 관찰이 있었다. Opus 5.5로 20x 요금제 주간 한도를 2.5~4일에 소진했다는 개인 사례도 있어, session limit 관리용으로 Sonnet 5.5를 쓰자는 의견이 나왔다.
- Opus 5.5 출시 때 Pro·Max·Team·좌석 기반 Enterprise의 5시간 한도가 늘었고 rate limit reset 1회가 제공됐다.
- Anthropic은 10월 1일부터 2주 동안 Claude 앱에서 design·deck·doc 작업으로 시작한 대화의 사용량 차감을 50% 줄이는 프로모션을 했다(10월 15일 종료). 현재 적용 중인 할인으로 읽지 않는다. 10월 7일 Max·Team 월 API credit도 별도로 발표됐다. [공식 조건](https://platform.claude.com/docs/en/about-claude/pricing)과 구독 약관을 확인하며, credit을 구독 quota 증가로 해석하지 않는다.

## 7. 주의 영역

- **Fable·Mythos 5.2 전환:** 모든 계정의 prefix check, 5.2 thinking의 하향 모델 비호환, computer toolset, advisor 조합, CMEK 조직 structured outputs 제약을 점검한다. 기본 30일 보관·ZDR 명시적 승인 조건은 [[AI/claude/claude-fable-5.2|Fable 보고서]] 8절을 따른다.
- **Fable·Mythos의 구분:** 같은 기반 모델이며 일반 성능 tier를 둘로 세지 않는다. Fable은 cyber Opus 4.8·biology Opus 5 fallback, Mythos는 승인된 조직용이다. 둘 모두 일부 AI R&D 주제의 Opus 5 fallback이 남는다.
- **전문 업무의 현재 공백:** Fable 5.2 Vals `high`는 Tax Agent 32.09%, HLAB-Vals-1.1 5.00%다. 아래의 Fable 5.1·Opus·Sonnet 옛 점수와 버전·effort·fallback을 맞추지 않고 비교하지 않는다.

아래는 기존 모델의 출시·갱신 기록이다. 5.2의 현재 조건으로 일반화하지 않는다.


- **Safeguard 전환:** cyber 거절은 Opus 5.5가 Opus 4.8로, Sonnet 5.5가 Sonnet 5로 넘어간다. Sonnet 5.5의 bio·reasoning 추출 거절은 fallback이 없다. Vals SRE Bench(48%)와 CyberBench(47%)는 Sonnet 5.5 과제의 절반 가까이가 fallback으로 처리됐다. 보안·운영·생물학 인접 작업은 전환 여부를 먼저 확인한다.
- **법률·세무·재무 에이전트:** Vals Harvey 완전 해결률은 Fable 5.1 6.67%, Opus 5.5 3.75%, Sonnet 5.5 2.92%다. Legal Research도 Fable 5.1(55.29%)이 가장 높다. Tax Agent는 Fable 5.1 77.64%, Sonnet 5.5 73.40%, Opus 5.5 70.50% 순이다. 해당 업무는 세 모델을 함께 평가한다.
- **API 호환성:** 세 모델 모두 thinking을 끌 수 없고 `tool_choice` `any`·`tool`은 400이다. Sonnet 5.5는 이에 더해 `computer_toolset_20260801`로의 교체, advisor 제약, 계정·대화에 묶인 thinking block이 있다. Opus 5.5는 2026년 8월 31일 이후 생성된 계정에 preserved thinking이 적용된다.
- **행동 특성:** Sonnet 5.5는 `low`에서 검증을 건너뛰고, `low`·`medium`의 긴 작업에서 사용자 확인을 위해 멈추며, `xhigh`·`max`에서 요청 범위 밖 파일 추가와 자체 리뷰 라운드를 돈다. Sonnet 5.5·Opus 5.5 모두 `max`에서 128,000 출력 한도를 thinking으로 소진한 사례가 있다.
- **effort 이름:** 같은 이름이 모델마다 다른 추론량을 뜻한다. Opus 5.5 `medium`은 Opus 5 `high`와 비슷하거나 높았고, Sonnet 5.5 effort도 Sonnet 5 대비 재보정됐다.

## 8. 변경 이력

| 날짜 | 사건 | 바뀐 권장 | 근거 |
| --- | --- | --- | --- |
| 2026-09-30 | 가이드 신설(Sonnet 5.5 초판, D+2) | 최초 권장. 범용 Opus 5.5 `medium`/`xhigh`, 문서 산출물 Sonnet 5.5 `high`, 대량 처리 Sonnet 5.5 `low` | [[AI/claude/claude-sonnet-5.5\|Sonnet 5.5 보고서]], 3절 frontier |
| 2026-09-30 | X 추가 조사(Zapier CEO AutomationBench 비용 공개) | 업무 자동화 Hard: Opus 5.5 `max` → Sonnet 5.5 `max` | Sonnet 5.5 `max` 44.7%·$1.08, Opus 5.5 40%·$1.28(같은 게시물) |
| 2026-10-05 | 재계산(Sonnet 5.5 D+7·Opus 5.5 D+13 갱신: AutomationBench 1.0.6 sweep, VulcanBench Frontier v4, Bug Hunt Bench 3회 평균, Vals TB 4.0 재측정·Vals Index v2.1, Agent Arena 10월 2일) | 업무 자동화 Daily: Opus 5.5 `xhigh` → Sonnet 5.5 `xhigh`. 장기 자율 코딩: Daily Opus 5.5 `xhigh` → `high`, Hard `max` → `xhigh`. 코드 리뷰 최후 승격 Sonnet 5.5 `max` 추가. 나머지 권장은 유지하고 수치·frontier 표를 갱신 | AutomationBench에서 Opus 5.5 전 설정이 Sonnet 5.5에 지배당함; VulcanBench에서 Opus 5.5 `xhigh`·`max`가 `high`에 지배당함; [[AI/claude/claude-sonnet-5.5\|Sonnet 5.5 보고서]], [[AI/claude/claude-opus-5.5\|Opus 5.5 보고서]] |
| 2026-10-06 | 미확인 자료 보강(LiveCodeBench, AA τ³-Banking·GPQA·AA-AnalystAgent, BridgeBench Nerf Bench, Vals TB 2.1 비용) | 변경 없음. Vals TB 2.1 Opus 5.5 과제당 비용 $0.50을 터미널·환경 구축 근거에 다시 넣음 | AA-AnalystAgent `max`만 게시(Opus 5.5 56.25%, Sonnet 5.5 57.5%), τ³-Banking·GPQA·LiveCodeBench는 Opus 5.5·Sonnet 5.5 값 없음, Nerf Bench 두 모델 모두 정상 분산; [[AI/claude/claude-opus-5.5\|Opus 5.5 보고서]] 5·12절 |
| 2026-10-21 | Sonnet 캐시 인하·Haiku 출시·현재 CursorBench/FrontierCode/AA/Arena·MacroscopeBench 반영 | 대량 Daily Sonnet `low` → Haiku `low`; 코드 리뷰 Opus `low`/`high` → `medium`/`xhigh`; 장기 도구 세션 Hard Fable `max` → Opus `max`. 범용 Daily/Hard 유지. Sonnet 고 effort 일괄 Opus 전환 규칙 해제 | 3절의 개별 비교 단위, [[AI/claude/claude-haiku-5.5\|Haiku 5.5 보고서]] |
| 2026-11-10 | Fable 5.2 초판·Mythos 5.2 출시·현재 AA v5.0.1·공식 FC 2.0 재계산 | 범용 Hard Opus `xhigh` → Fable `high`; 일반 코딩 Hard Opus `high` → Fable `high`; 복합 추론 Hard Opus `xhigh` → Fable `high`; 사실 Daily Opus `xhigh` → Fable `low`; 문서 Hard Opus `xhigh` → Sonnet `xhigh`. Daily·터미널·자동화·대량 기본은 유지, 추가 Fable 승격 경로를 표시 | 3.5절, [[AI/claude/claude-fable-5.2\|Fable 보고서]] |
| 2026-11-10 | Opus·Sonnet·Haiku 갱신 대기 자료 재확인, 공개 ToneBench·Sonnet Vulcan·CAI v2.0·공식 TB 4.1 반영 | 글쓰기 Daily Opus `medium` → `high`, Hard `high` → `xhigh`; `max` 자동 승격 해제. 범용·장기 코딩·자동화는 유지. Haiku 현재 비용·fallback 조건은 보고서 기준으로 한정 | 3.6절, [[AI/claude/claude-opus-5.5\|Opus 보고서]], [[AI/claude/claude-sonnet-5.5\|Sonnet 보고서]], [[AI/claude/claude-haiku-5.5\|Haiku 보고서]] |
| 2026-11-10 | 코드 리뷰의 Bug Hunt Bench 10월 27일 원자료 재확인·CLI/반복 수별 재계산 | 기본 Opus `medium`/`xhigh`/`max` 유지. 전체 버그 탐색·수정의 Sonnet `high` 비교 및 예산 허용 시 `max` 최후 비교를 현재 권장·승격 조건에 명시 | 3.7절. 과거 혼합 모델군 frontier 대신 모델별 조건을 분리하고 당시 정가·실제 수정 수·관측 범위를 반영 |
| 2026-11-18 | 11월 9일 Claude 개발자 가이드 반영 | 신규 작업의 시작 effort, 실패분 재실행, 모델 분담과 자체 평가 기준 추가 | 1.4절 |

## 9. 해석상 한계

- 2026-11-10 새 근거는 3.5·3.6·3.7절이다. 아래 기존 해석은 각 과거 snapshot에 한정한다. 특히 구성 평가별 비용 미공개라는 과거 문구는 3.5절에서 확보한 AA 작업당 비용에 적용하지 않는다.
- 11월 10일 Haiku의 AA 비용은 100K 초과 5배 tier 미반영이므로 실제 장문 비용으로 사용하지 않았다. CAI의 실제 Opus 5 fallback도 API 기능과 구분한다.
- 신규 Fable family 계산은 같은 Default Fallback인 Fable·Opus·Sonnet으로 한정했다. Haiku·Mythos와 정책이 같은 비용 곡선은 미확보이며, 직접 리뷰·글쓰기·장기 도구 세션은 Fable의 직접 근거가 부족하다.
- 공식 FC·AA FC·Cursor·Zapier export·공식 TB는 서로 다른 실행·fallback·비용·timeout 조건을 유지했다. 공개 CI가 없는 작은 차이·초판 D+1 결과를 장기 운영 우위로 확정하지 않는다.


- 첫 작성(9월 30일)은 품질 하한 없이 계산해 Daily 참고값이 Sonnet 5.5 `medium`으로 쏠렸다. 10월 5일 재계산부터 직전 Daily를 하한으로 넣었지만, AA Coding Agent Index·Vals Terminal-Bench 4.0·Vals Index v2.1은 직전 Daily가 측정되지 않아 여전히 하한 없이 계산했다.
- 코드 리뷰는 MacroscopeBench의 직접 평가를 우선하고 Bug Hunt Bench를 버그 탐색·수정의 인접 근거로 둔다. 직접 평가에 Sonnet·Haiku가 없고 Bug Hunt는 CLI·반복 수·compaction·측정 당시 가격이 달라 모델 간 우열은 확정하지 않는다. 현재 비교 후보·비용·원자료 불일치는 3.7절을 따른다.
- VulcanBench Frontier v4는 effort당 23과제 1회 실행이고 구독 Claude Code와 refusal fallback이 섞여 있다. 같은 사이트의 Routine v1(일상 티켓 12개)은 Opus 5.5·Fable 5.1 모두 `low`에서 12/12를 통과해 포화에 가까우므로 권장 근거로 쓰지 않았다.
- effort별 비용이 공개된 비교 단위는 CursorBench, FrontierCode, AA Coding Agent Index(Sonnet 5.5만), Terminal-Bench 4.0(공식 차트), AA-Briefcase(공식 차트), AA Intelligence Index, VulcanBench(Opus 5.5·Fable 5.1), AutomationBench 1.0.6(Sonnet 5.5·Opus 5.5), Bug Hunt Bench(Sonnet 5.5·Opus 5.5)다. 긴 문서, 사실성, 글쓰기, computer use는 점수만 비교했고, 장기 도구 세션(Agent Arena)은 모델마다 한 설정만 있다.
- Fable 5.1은 공식 차트(Terminal-Bench 4.0, AA-Briefcase)에 effort별 값이 없고, AutomationBench는 fallback 없이, Bug Hunt Bench는 1회만 측정돼 해당 비교 단위에서 빠졌다.
- Vals는 10월 1~2일 Terminal-Bench 4.0(mini-swe-agent·과제당 8시간, 재측정 사유 미기재)과 Vals Index(v2 → v2.1)를 바꿨다. 출시 직후 값과 섞지 않았다.
- Sonnet 5.5의 AA 측정은 structured outputs 버그가 있던 출시 전 배포 결과이며 재실행이 예고됐지만 2026년 10월 21일에도 출시 기사에는 재실행 예정 문구가 남아 있다. 현재 비용·표시 지수 변화만으로 재실행 완료를 확정하지 못했다.
- 대부분의 수치에 safeguard fallback이 섞여 있고, fallback 처리 방식이 출처마다 달라 Terminal-Bench 4.0의 Sonnet 5.5·Opus 5.5 순위가 뒤집힌다.
- 모델별 기본 구독 소모율 비교에는 직원 발언·개인 관찰의 한계가 남는다. 공식 Fast·프로모션 조건은 6절의 확인 범위로 한정하며 일반 메시지 수로 환산하지 않는다.
