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
> - **출처:** [[AI/claude/claude-opus-5.6|Opus 5.6 보고서]], [[AI/claude/claude-sonnet-5.6|Sonnet 5.6 보고서]], [[AI/claude/claude-fable-5.2|Fable 5.2 보고서]], [[AI/claude/claude-haiku-5.5|Claude Haiku 5.5 보고서]], [[AI/claude/claude-sonnet-5.5|Claude Sonnet 5.5 보고서]], [[AI/claude/claude-opus-5.5|Claude Opus 5.5 보고서]], [[AI/claude/claude-fable-5.1|Claude Fable 5.1 보고서]], AA Intelligence Index v5.1, AA Coding Agent Index v2.1, CursorBench 4.1, FrontierCode 2.0, Terminal-Bench 4.1, AA-Briefcase v1.1, AutomationBench 1.5.3, [CodeRabbit](https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review). 과거 표의 버전은 각 절에 적었다, [Bug Hunt Bench](https://bughunt.productcompass.pm/data/benchmark.json), [MacroscopeBench](https://macroscope.com/benchmark), [ToneBench](https://benchmark.towardsai.com)
> - **개발자 가이드:** Addy Osmani, [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/) (2026-11-09 발행, 11월 18일 반영). 신규 작업은 Opus 5.5 `medium`에서 시작하고, 자동 검증이 가능하면 실패분만 높은 effort로 재시도한다. 작업별 시작점과 평가 방법은 1.4절을 따른다. 원문은 5.5 세대 기준이며, 5.6의 시작점은 12월 21일에 나온 [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)를 함께 따른다.
> - **원문 기준:** 2026년 12월 22일 KST(Opus·Sonnet 5.6 초판 및 재계산), 12월 25일 조기 재확인(D+4, AA Index v5.1.1)과 Fable 5.2 늦은 갱신(D+46). 현 모델군은 Fable 5.2, Opus 5.6, Sonnet 5.6, Haiku 5.5다. Mythos 5.2는 검증 조직용이고, Opus 5.5·Sonnet 5.5는 이전 세대이며 Sonnet 5.5만 문서 산출물에서 계속 권장한다. Opus·Sonnet 5.6 가격은 12월 22일, 나머지 가격·평가 snapshot은 각 절 날짜를 따른다.
> - **주제:** 작업 유형별 Claude 모델·effort 선택
> - **핵심 결론:** 범용 Daily는 Opus 5.6 `medium`, Hard는 Opus 5.6 `high`다. 범위가 분명하고 test로 확인되는 구현은 `low`로 내려도 된다. 코드 리뷰와 PDF 종합은 Sonnet 5.6 `medium`, 업무 자동화는 Sonnet 5.6 `high`에서 시작한다. Fable 5.2는 대부분의 비교 단위에서 Opus 5.6에 지배당해 범용 Hard에서 제외하고, 여러 agent 총괄·며칠간의 무인 작업과 Opus 5.6으로 실패한 장기 작업에 쓴다. 문서 산출물의 Hard는 5.6이 후퇴해 Sonnet 5.5 `xhigh`를 유지한다. 글쓰기는 Sonnet 5.6 `low`/Opus 5.6 `xhigh`로 바꾸고, 대량 처리는 Haiku 5.5 `low`를 유지한다.
> - **적용 조건:** API 작업당 비용과 공개 벤치마크 기준이다. 규칙 참고값은 판단 보조이며, 실제 도입은 자체 업무 표본의 완전 해결률·성공 건당 비용·사람의 수정 부담으로 확인한다.

## 1. 현재 권장안

### 1.1 작업 유형별 선택

2026년 12월 22일 계산이다. 품질 하한은 **직전 권장 Daily**(대부분 Opus 5.5·Sonnet 5.5)의 같은 비교 단위 점수다. 새 권장을 계산한 뒤 하한을 다시 바꾸지 않았다. 규칙 참고값은 모델군 frontier의 `Daily / Hard / 최후 승격`이며 전체 표는 3.8·3.9절에 있다. 12월 25일에 새 버전 수치와 추가 벤치마크로 다시 확인했고 권장은 바뀌지 않았다(3.10·3.11절). Haiku는 AA에 Default Fallback 표기가 없어 새 모델군 계산에서 제외했다.

| 그룹 | 작업 유형 | Daily | Hard | 최후 승격 | 규칙 참고값 | 근거 |
| --- | --- | --- | --- | --- | --- | --- |
| 코딩 | 일반 코딩·디버깅·리팩터링 | Opus 5.6 `medium` | Opus 5.6 `high` | Opus 5.6 `max`(자체 평가 후) | Cursor 4.1: Sonnet 5.6 `medium` / Opus 5.6 `high` / Opus 5.6 `max`. FC 2.0 Cognition: Sonnet 5.6 `low` / Opus 5.6 `low`. FC 2.0 AA: Sonnet 5.6 `medium` / `high` | 벤치마크 충돌·벤더 가이드: Opus `medium`은 Sonnet `medium`보다 Cursor 7.5%p, FC 9.4%p 높고 공식 시작점이다. Opus `low`는 점수가 동급이고 비용이 5~11% 낮아 범위가 분명하고 test로 확인되는 구현에 쓴다. 절감 폭이 작아 재작업 한 번으로 사라질 수 있고, 코드 작성을 두 설정으로 직접 비교한 사용자 사례도 없어 기본값은 `medium`으로 둔다. `high`는 Cursor에서 +2.4%p지만 FC에서는 이득이 없다. `max`는 Cursor에서만 이득이 있다. 비용 우선은 Sonnet 5.6 `medium`이다 |
| 코딩 | 장기 자율 코딩·대규모 저장소 | Opus 5.6 `high` | Opus 5.6 `xhigh` | Fable 5.2 `high`(자체 평가 후) | AA CAI v2.1: Sonnet 5.6 `high` / Opus 5.6 `xhigh`. Vulcan v5·FrontierSWE의 5.6 결과 없음 | 벤더 가이드·표본 한계: 장기 평가의 직접 결과가 없어 CAI를 인접 근거로 쓴다. Opus `high` 58.7·$2.06은 Fable `xhigh` 58.5·$15.47과 동급이다. Fable은 측정된 코딩 비교에서 열세지만 공식 가이드가 Opus의 높은 effort로 부족한 장기 작업에 권해 최후 비교로만 남긴다. ProgramBench에서 남은 context를 표시하면 78.6%에서 95.4%로 올랐으므로 harness부터 점검한다 12월 25일에도 VulcanBench·FrontierSWE·DeepSWE·SlopCodeBench에 5.6이 없다. FrontierSWE v2에서 Fable 5.2는 69.9%·$168.78로 1위, Opus 5.5는 62.3%·$98.87이라 Fable을 최후 비교로 유지한다 |
| 코딩 | 터미널·환경 구축 | Opus 5.6 `medium` | Opus 5.6 `xhigh` | Opus 5.6 `max` | AA TB 4.1: Opus 5.6 `low` / `high` / `max`. Opus 단독: `medium` / `xhigh` / `max` | 벤더 가이드: Daily `medium` 66.2%·$1.55는 `low` 64.6%·$1.46과 동급이라 공식 시작점을 따른다. `high` 67.7%는 `medium`과 2%p 미만 차이여서, 구분되는 다음 단계인 `xhigh` 68.7%·$3.32를 Hard로 둔다. `max`는 73.2%·$10.31이다 12월 25일 AA v5.1.1에서 `max`는 73.7%·$10.33이다. 공식 tbench.ai `max`는 Opus 70.3% ±2.3·$11.27, Sonnet 69.4% ±2.7·$5.06으로 구간이 겹친다. `max`가 필요하면 Sonnet도 비교한다 |
| 코딩 | 코드 리뷰 | Sonnet 5.6 `medium` | Sonnet 5.6 `high`. 중대 버그·잡음이 문제면 Opus 5.6 `high` | 저장소 전체 탐색·수정: Opus 5.6 `xhigh`, 비용을 감수하면 `max` | MacroscopeBench: Sonnet 5.6 `medium` / `high`. Bug Hunt(저장소 전체 수정): Opus 5.6 `xhigh`(Daily = Hard) / `max`. CodeRabbit은 비용 미공개로 미산출 | 행동 문제·표본 한계: Macroscope에서 Sonnet `high` 83.6%·$0.75는 Opus `xhigh` 83.5%·$2.09와 동급이다. Opus는 SNR 4.09(`high`)로 Sonnet 3.28보다 잡음이 적고, CodeRabbit의 `low` 중대 버그 탐지율도 82.5% 대 78.4%로 높다. CodeRabbit에서는 effort를 올려도 탐지율이 거의 변하지 않고 5.6의 댓글 수가 크게 늘었으므로 게시 전 검증을 둔다. Bug Hunt에서는 Opus `xhigh` 58개·$34.95가 Fable `max` 58개·$139.65와 같다. Opus `max`는 64.3개지만 $216.14에 7시간이 넘는다. diff 리뷰와 다른 과제이므로 최후 열에만 쓴다 12월 25일 Bug Hunt에 Sonnet 5.6이 등재됐다. `high` 43.7개·$10.46, `max` 49.0개·$37.41로, Opus `low` 51.3개·$17.95가 Sonnet `max`보다 많이 고치고 싸다. Sonnet `high` 다음은 Opus로 바꾼다 |
| 지식작업·글쓰기 | 문서·리서치·보고서 산출물 | Opus 5.6 `medium` | Sonnet 5.5 `xhigh` | Sonnet 5.5 `max` | AA-Briefcase, 현 세대만: Opus 5.6 `medium` / Sonnet 5.6 `max` / Opus 5.6 `max`. 5.5 포함: Opus 5.6 `medium` / Opus 5.5 `xhigh` / Sonnet 5.5 `max` | 벤치마크 충돌: 5.6의 `xhigh`·`max`가 Briefcase와 GDPval-AA에서 대체로 5.5보다 낮아 이전 세대를 유지한다. Sonnet 5.5 `xhigh` 1,730·$6.98은 Opus 5.6 `xhigh` 1,702·$6.49보다 28 Elo 높다. 참고값인 Opus 5.5 `xhigh`는 +23 Elo로 동급이면서 약 1.8배 비싸 제외했다. 5.6으로 통일해야 하면 Opus 5.6 `xhigh`를 쓴다 넓은 범위의 자료 수집(WANDR, Anthropic 측정)에서는 Opus 5.6 `medium` 70.4%가 Opus 5.5 `max` 69.0%와 동급이고 비용은 약 5분의 1이라 Daily를 뒷받침한다(3.11절) |
| 지식작업·글쓰기 | 긴 문서·다수 PDF 종합 | Sonnet 5.6 `medium` | Opus 5.6 `high` | — | GDP.pdf v1.1: Sonnet 5.6 `medium` / Opus 5.6 `high` | 참고값을 따른다. 40.2%·$0.13 → 42.2%·$0.34로 차이는 약 2%p다. Opus `low`도 42.0%·$0.24이므로 비용 우선 대안이다. effort보다 원문 분할과 인용 검사가 먼저다. 의료 기록 60문항을 쓰는 MLCR-AA에서는 `max` 기준 Opus 5.6 58.9%, Sonnet 5.6 47.8%, Fable 5.2 43.9%로 Opus를 Hard로 둔 판단을 뒷받침한다. AA-LCR은 5.6 미측정이다 100쪽 규정을 따르는 HANDBOOK.md(`max`)도 Opus 5.6 59.8%가 Fable 5.2 52.3%보다 높다(3.11절) |
| 지식작업·글쓰기 | 사실 정확성이 중요한 질의 | Opus 5.6 `medium` | — | Opus 5.6 `max`. 지식 범위가 우선이면 Fable 5.2 `max` | Omniscience Accuracy: Fable 5.2 `medium`(Daily = Hard) / Fable 5.2 `max` | 행동 문제: 참고값은 정확도만 본다. Opus `medium`은 정확도 74.2%·환각률 35.2%, 이전 Daily인 Fable `low`는 76.3%·56.4%다. 정확도 2.1%p를 내주고 환각률을 21.2%p 낮추며 비용도 $0.0061로 절반 이하다. `max`는 76.2%·31.0%다. 근거 검증이 뒤따르고 누락이 더 비싸면 Fable `max` 79.1%·59.3%를 쓴다 Epoch SimpleQA Verified `max`도 Fable 94.0%, Opus 5.6 89.1%, Sonnet 5.6 72.4%로 같은 순서다(3.11절) |
| 지식작업·글쓰기 | 글쓰기 | Sonnet 5.6 `low` | Opus 5.6 `xhigh`. 비용을 줄이려면 `high` | — | ToneBench 12월 22일: Sonnet 5.6 `low` / Opus 5.6 `xhigh` | 참고값을 따른다. Sonnet `low` 2,166·$0.084는 이전 Daily인 Opus 5.5 `high` 1,998·$0.325보다 높고 싸다. Opus `xhigh` 2,296·$0.54는 `high` 2,241·$0.26과 95% 구간이 겹친다. Opus `low`·`medium`은 Sonnet `low`보다 낮아 쓰지 않는다. 표본 한계: 영어 영상 원고 한 유형이고, 초기 후기는 Opus 5.6의 문체를 약점으로 꼽았다. 고유 문체가 중요하면 Opus 5.5 `high`와 자체 비교한다 창작 선호 투표인 Arena Creative Writing에서도 Opus 5.5 `high` 1529가 Opus 5.6 `medium` 1474보다 높다. effort가 다르고 style control을 적용하면 CI가 겹친다(3.11절) |
| 에이전트 운영 | 업무 자동화·도구 사용 | Sonnet 5.6 `high` | Opus 5.6 `high` | Opus 5.6 `max` | AutomationBench-AA: Sonnet 5.6 `high` / Opus 5.6 `xhigh` / `max`. Zapier 1.5.3 pass^5: Sonnet 5.6 `low` / Opus 5.6 `high` / `max` | 벤치마크 충돌: Daily는 1회 성공률이 뚜렷이 오르는 Sonnet `high`(79.0%·$0.48)로 둔다. Hard는 반복 성공을 재는 Zapier를 우선해 Opus `high` 59%·$0.97로 둔다. 같은 평가에서 `xhigh`는 56%·$1.12로 불리하다. `max`는 63%·$1.95다 |
| 에이전트 운영 | computer use | Opus 5.6 `medium` | — | Opus 5.6 `max` | OSWorld 2.1 offline partial: Opus 5.6 `medium`(Daily = Hard) / `max`. strict: `medium` | 참고값을 따른다. 공식 차트 판독 근사값이다. `medium` partial 87.4%·strict 55.9%·$2.03, `max` 89.9%·57.6%·$8.79다. 완전 성공률이 60% 미만이므로 최종 상태를 검증한다 12월 25일 확인한 Vals CUA-bench Work(40과제 1회, GUI 전용, `max`)는 Opus 45.0% ±8.0·$32.51, Sonnet 42.1% ±8.1·$17.18로 동급이다 |
| 에이전트 운영 | 장기 도구 세션·역할 분리 | Opus 5.6 `high` | Fable 5.2 `high`: 여러 agent 총괄이나 며칠간의 무인 작업은 처음부터 사용 | Fable 5.2 `max` | Agent Arena 2026-12-23 Overall IPS(하한 Opus 5.5 `high` 18.7): Opus 5.6 `high`(Daily = Hard) / Fable 5.2 `max` | 참고값을 따르되 Hard는 벤더 가이드: Opus 5.6 `high` 26.5(95% CI 24.2–28.8)·P50 $2.66은 이전 Daily Opus 5.5 `high` 18.7·$2.36보다 뚜렷이 높고, Opus 5.5 `max` 28.8·$7.49와 CI가 겹친다. Sonnet 5.6 `max` 24.1·$2.86은 Opus `high`에 지배당한다. Fable `max` 34.9·$11.02가 1위다. 공식 활용 가이드가 여러 agent 총괄과 며칠간의 무인 작업에 Fable을 권해 Hard에 두지만 `high`는 Arena에서 미측정이다. 5.5 세대의 1회 실행 비교에서는 Fable 총괄이 단독 실행보다 비싸고 낮았으므로, 나눌 필요가 분명할 때만 총괄 구성을 쓴다(3.11절) |
| 추론·대량 처리 | 복합 추론·설계 | Opus 5.6 `medium` | Opus 5.6 `high` | Opus 5.6 `max` | AA Index v5.1: Sonnet 5.6 `medium` / Opus 5.6 `high` / `max`. HLE-Diamond: Sonnet 5.6 `medium` / Opus 5.6 `max` / Fable 5.2 `max` | 벤더 가이드: Daily는 Sonnet `medium` 49.1점·$0.74보다 9.8점 높은 Opus `medium` 58.9점·$1.62를 쓴다. Hard와 최후는 Index 참고값을 따른다. `high` 61.2점·$2.20은 Fable `max` 61.6점·$32.63과 동급이다. 전문 지식 추론에서는 Fable `max`도 비교한다 12월 25일 Vals Index effort sweep에서 Opus는 `low` 69.4·$9.44, `high` 70.0·$10.98, `max` 68.7·$27.30, Sonnet은 `high` 68.3·$6.10이다. `max`를 실패 과제에만 쓰는 근거다 검색·코드 도구를 쓰는 HLE-Diamond에서는 Opus `low` 85.1%와 `high` 85.0%가 같아, 도구로 확인할 수 있는 전문 질의는 `low`로 시작해도 된다(벤더 측정, 3.11절) |
| 추론·대량 처리 | 대량·단순·자동 검증 처리 | Haiku 5.5 `low` | Sonnet 5.6 `low` | Sonnet 5.6 `medium` | Haiku와 5.6의 같은 fallback 조건 계산은 미산출 | 비용 외 제약: 절대 비용이 가장 낮은 Haiku `low`를 유지한다. AA 표시값은 Haiku `medium` 22.1점·$0.46, `high` 26.3점·$0.84, Sonnet 5.6 `low` 45.9점·$0.56이다. fallback 표기가 다르지만 격차가 커서 Haiku의 effort를 올리기보다 Sonnet으로 바꾼다 |

### 1.2 가장 단순한 운영안

| 역할 | 설정 |
| --- | --- |
| 범용 Daily | Opus 5.6 `medium`. 범위가 분명하고 test로 확인되는 구현은 `low` |
| 범용 Hard | Opus 5.6 `high`. 터미널은 `xhigh`, 추론·자동화의 마지막 단계는 `max` |
| 저비용 기본 | Sonnet 5.6 `medium`: 코드 리뷰, PDF 종합, 범위가 분명한 코딩·subagent |
| 업무 자동화 | Sonnet 5.6 `high`, 어려우면 Opus 5.6 `high` |
| 여러 agent 총괄·며칠간의 무인 작업 | Fable 5.2 `high` |
| 문서 산출물의 높은 품질 | Sonnet 5.5 `xhigh` |
| 글쓰기 | Sonnet 5.6 `low`, 높은 품질은 Opus 5.6 `xhigh` |
| 대량 처리 | Haiku 5.5 `low`, 검증 실패 시 Sonnet 5.6 `low` |

### 1.3 승격 조건

- **코딩·추론:** 테스트·빌드 실패, 요구사항 누락, 검토자 반려가 남으면 Opus 5.6 `medium` → `high`로 올린다. 장기 코딩은 `xhigh`까지 비교하고, 그래도 실패한 과제만 Fable 5.2 `high`와 비교한다. 여러 agent 총괄과 며칠간의 무인 작업은 처음부터 Fable 5.2 `high`를 비교한다.
- **`low`로 시작한 코딩:** test 실패나 요구사항 누락이 나오면 점수가 동급인 `medium`을 거치지 말고 `high`로 올린다. 요구사항이 모호하거나 자동 검증이 없는 작업, 긴 자율 작업은 `low`로 시작하지 않는다. 사용자 의견은 [[AI/claude/claude-opus-5.6|Opus 5.6 보고서]] 9절에 있다.
- **Sonnet에서 시작한 작업:** Sonnet 5.6 `high`로 부족하면 `xhigh`·`max`보다 Opus 5.6 `low`~`high`를 먼저 비교한다. Sonnet 5.6의 thinking은 Opus 5.6으로 이월된다.
- **코드 리뷰:** 재현 가능한 누락이 남으면 Sonnet 5.6 `medium` → `high`를 비교한다. 중대 버그 누락이나 과도한 댓글이 문제면 Opus 5.6 `high`로 바꾼다. 저장소 전체에서 버그를 찾아 고칠 때는 Opus 5.6 `xhigh`를 쓴다.
- **글쓰기:** Sonnet 5.6 `low`가 반려되면 Sonnet의 effort를 올리지 말고 Opus 5.6 `high`·`xhigh`로 바꾼다.
- **사실 질의:** Opus 5.6 `medium`에서 원문·인용을 검증한다. 틀린 답의 비용이 크면 `max`, 지식 누락이 더 문제면 Fable 5.2 `max`를 비교한다.
- **문서 산출물:** Opus 5.6 `medium`이 반려되면 5.6의 effort를 올리기보다 Sonnet 5.5 `xhigh`·`max`와 비교한다. 정보가 빠진 정도라면 원하는 상세도부터 지정한다.
- **업무 자동화:** 최종 상태 검증에 실패하면 Sonnet 5.6 `high` → Opus 5.6 `high` → `max` 순으로 올린다.
- **effort 문제가 아닌 실패:** `stop_reason: max_tokens`, timeout, 환경 오류, 권한 누락, context 소진은 해당 원인을 먼저 고친다. 장기 작업에는 남은 context를 표시한다.
- **구조화 출력 실패:** 5.6은 schema 일치를 보장하지 않는다. `schema_enforcement_failed`는 200으로 과금되고 SDK가 재시도하지 않는다. 자동화에서는 결과를 직접 검증하고 재시도를 구현한다([문서](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)).
- **거절:** `stop_reason`과 실제 응답 `model`을 확인한다. fallback 모델이 완료한 결과를 5.6의 성공으로 세지 않는다.
- **모델 하향 전환:** Opus 5.6·Fable 5.2의 thinking은 다른 모델로 이어지지 않을 수 있다. 조사 결과·증거·남은 작업을 명시적으로 넘긴다.
- **기대 비용:** 시작 비용 + 실제 승격률 × 조건부 승격 비용 + 검증 비용으로 계산한다. benchmark 실패율을 승격률로 쓰지 않는다.

### 1.4 신규 작업의 모델 선택과 검증

> [!note] 5.6 적용
> 아래 표는 5.5 세대에 쓰인 원문 기록이다. 5.6으로 옮길 때는 Opus 5.5를 Opus 5.6 `medium`으로, Sonnet 5.5를 Sonnet 5.6 `medium`으로 바꿔 다시 시험한다. 문서·슬라이드 산출물은 1.1절을 따른다. 원문의 재실행 수치가 5.6에도 적용되는지는 확인하지 않았다.

**5.6 공식 시작점.** 12월 21일 Claude 개발자 블로그의 [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)가 제시한 표다.

| 작업 | 시작점 |
| --- | --- |
| 도면·screenshot·3D·마우스 조작 | Opus 5.6 |
| 점수로 결과를 판정할 수 있는 개방형 문제 | Opus 5.6 |
| 일반 기능 구현·버그 수정 | Opus 5.6 `medium`. 기다리는 작업이면 test 범위를 제한 |
| 답을 바로 읽으며 주고받는 작업 | Opus 5.6 또는 Sonnet 5.6, `low`부터 |
| 여러 agent 총괄·며칠간의 무인 작업 | Fable 5.2 |
| Opus 5.5에서 이미 잘 되는 prompt | 두 모델을 함께 실행해 시간·비용 비교 |

아래부터는 11월 9일 원문의 기록이다.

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
| Opus 5.6 (`claude-opus-5-6`) | 범용 기본·Hard. 장기 agentic coding과 지식 업무 | $4 / $20 | $0.20 | 1M | `low`~`max` (API·Claude Code `medium`) | [[AI/claude/claude-opus-5.6\|Opus 5.6]] |
| Sonnet 5.6 (`claude-sonnet-5-6`) | 저비용 기본. 코드 리뷰·PDF·업무 자동화 | $2 / $10 | $0.10 | 1M | `low`~`max` (API·Claude Code `medium`) | [[AI/claude/claude-sonnet-5.6\|Sonnet 5.6]] |
| Opus 5.5 (`claude-opus-5-5`) | 이전 세대. 세무·법률·의료 agent와 고유 문체 비교 | $4 / $20 | $0.20 | 1M | `low`~`max` (API·Claude Code `medium`) | [[AI/claude/claude-opus-5.5\|Opus 5.5]] |
| Sonnet 5.5 (`claude-sonnet-5-5`) | 이전 세대. 문서 산출물 Hard | $2 / $10 | $0.10 | 1M | `low`~`max` (API `high`, Claude Code `medium`) | [[AI/claude/claude-sonnet-5.5\|Sonnet 5.5]] |
| Haiku 5.5 (`claude-haiku-5-5`) | 대량·지연 민감 작업, 좁은 subagent | ≤100K: $0.10 / $0.50; >100K: $0.50 / $2.50 | $0.01 / $0.05 | 1M | `low`~`max` (API `medium`) | [[AI/claude/claude-haiku-5.5\|Haiku 5.5]] |

- 최대 출력은 표의 모든 제품이 일반 Messages API에서 128K다. Opus·Sonnet 5.6의 캐시 쓰기 단가는 5.5와 같고 Batch는 입력·출력이 절반이다. Opus 5.6 Fast mode는 $8/$40이며 현재 Google Cloud에서만 제공된다([가격](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-22). Haiku는 `low`~`high`에서 thinking을 끌 수 있고 `xhigh`·`max`에서는 adaptive가 필요하다. 기존 세 모델의 호환성은 각 보고서를 따른다.
- 5분 캐시 쓰기는 Fable·Mythos 5.2 $10, Opus $5, Sonnet $2.50, Haiku ≤100K $0.125 / >100K $0.625다. Sonnet 캐시 읽기는 10월 7일 $0.20에서 $0.10으로 내려 Opus $0.20의 절반이다.
- Haiku의 100K 기준은 prompt 길이로 판정하고 해당 요청의 입력·출력·캐시 전체에 그 tier 단가를 적용한다. 다른 표의 모델은 1M 전 구간 표준 단가다. 장기 세션에 짧은 prompt용 비용을 일괄 적용하지 않는다.
- Fast mode는 Opus 5.5(입력 $8, 출력 $40, 최대 2.5배 속도)를 지원한다. 10월 15일 research preview를 종료해 Opus 5.5 요청에는 beta header와 사전 접근 신청이 필요 없어졌다. 기존 Opus 5·4.8은 preview를 유지한다.
- 가격·제공 조건은 [모델 개요](https://platform.claude.com/docs/en/models/overview), [Haiku 사양](https://platform.claude.com/docs/en/models/haiku-5-5/overview), [release notes](https://platform.claude.com/docs/en/release-notes/overview)를 교차 확인했다(2026-10-21).

- Fable·Mythos 5.2의 1시간 cache write는 $16, Batch 입력/출력 $4/$20, Fast $16/$80(최대 2.5배 토큰 생성)이다. Fable 5.1은 입력/출력 $10/$50인 이전 세대 기준점으로 남긴다. 기본 30일 보관, ZDR은 명시적 승인 조건이다([공통 변경 문서](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2), 2026-11-10).

## 3. 비교 단위별 frontier

**현재 권장은 3.8절(2026-12-22)을 따른다.** 3.5~3.7절은 11월 10일 기록이다. 아래 3.1~3.4는 각 날짜의 과거 snapshot이며, 버전·harness가 달라진 값은 새 표로 대체해 읽는다. 2026년 10월 21일 재계산에서 CursorBench·FrontierCode·AA Index·Agent Arena·MacroscopeBench를 갱신하고 ARC-AGI-2 비교 단위를 추가했다. 다른 표는 적힌 확인일의 snapshot이다. 품질 하한은 각 표 머리의 `현재 Daily`이며, 직전 권장의 Daily가 측정되지 않은 비교 단위는 하한 없이 계산했다. 작업당 비용은 각 출처의 API 가격 기준이다. 기존 표의 단가 변경분은 토큰 구성이 공개되지 않으면 추정하지 않았다.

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

### 3.8 Opus·Sonnet 5.6 출시 재계산 — 2026-12-22

모든 표는 2026-12-22 확인, 일반 API 작업당 비용이다. 이전 버전의 점수와 연결하지 않는다. `family`는 현 세대인 Opus 5.6·Sonnet 5.6·Fable 5.2와 품질 하한으로 쓴 직전 Daily를 포함한다. `alone`은 모델 한 종의 effort 곡선이다.

| 비교 단위 | harness·분모·반복 | 지표·비용 | fallback·불확실성 |
| --- | --- | --- | --- |
| AA Index v5.1 | AA의 9개 구성 평가 | 종합 지수 / 가중 평균 작업당 비용 | Default Fallback |
| AA 구성 평가 | Briefcase v1.1, AutomationBench-AA v1.5, GDP.pdf v1.1, FrontierCode-AA 2.0, TB 4.1, TB-Science 0.1, FrontierPhysics, Omniscience v1.1, HLE-Diamond | 평가별 점수 / 가중 비용을 가중치로 나눈 값 | Default Fallback |
| AA CAI v2.1 | Claude Code. FC-AA 2.0·TB 4.1·SWE-Atlas-QnA, 과제당 3회 | 지수 / 작업당 비용 | Opus 5.6은 effort별 966회 중 44~55회 fallback |
| CursorBench 4.1 | Cursor harness, 비공개 과제 | 점수 / 작업당 비용 | 5.6은 다른 모델이 개입한 실행 제외 |
| FrontierCode 2.0 Main | Cognition의 Claude Code, 132과제×5회 | 점수 / 작업당 비용 | 5.6은 차단·fallback 0건 |
| AutomationBench 1.5.3 | Zapier, 100과제×5회 | pass^5 / 작업당 비용 | fallback 없음 |
| MacroscopeBench | Macroscope 리뷰, 3회 평균 | Score / 리뷰당 비용 | 5.6 `max` 미게시 |
| ARC-AGI-2 | ARC Prize semi-private | 정답률 / 과제당 비용 | Sonnet 5.6은 출시본과 다른 checkpoint. 대부분 partial coverage |
| OSWorld 2.1 offline | Anthropic, 82과제×5회 | partial·strict / 작업당 비용 | fallback 없음. 그림 판독 근사값 |

AA 구성 비용의 환산은 기존 Fable 표의 값과 맞는지 확인했다. 공식 FrontierCode 차트는 점수가 Cognition과 같지만 Fable 5.2·5.5 세대의 비용이 달라, 한 표에는 Cognition 값만 썼다. 같은 세대만 비교하는 원칙의 예외로, 문서 산출물은 5.5 세대를 넣은 `AA-Briefcase v1.1 with 5.5 generation`도 계산했다. TB-Science·FrontierPhysics는 도메인 참고용이다.

**Agent Arena.** [전체 목록](https://arena.ai/leaderboard/agent)을 2026-12-22에 Chrome으로 확인했다. 5.6은 없다. 지표가 과거의 Net Improvement에서 Agent Arena Index로 바뀌어 3.3절과 비교하지 않는다. 비용은 실제 세션의 P50이며 과제를 통제한 effort sweep이 아니다. 신뢰구간을 읽지 못해 25점 미만을 동급으로 계산했다. 결과는 이 절의 마지막 표에 있다.

**계산하지 않은 비교 단위.** CodeRabbit은 effort별 비용을 공개하지 않는다. 당시 Vals의 effort sweep은 확인하지 못했다(12월 25일 값은 3.10절). Bug Hunt Bench와 ToneBench의 5.6 결과는 이 계산 뒤에 확인해 3.9절에 두었다. Bug Hunt 12월 21일 자료에서 Claude Code 2.1.321로 실행한 Fable 5.2의 실제 수정 수와 비용은 `low` 41개·$24.32, `medium` 41.5개·$26.55, `high` 43개·$46.67(각 2회), `xhigh` 49개·$61.01, `max` 58개·$139.65(각 3회)다.

아래는 `frontier.py` 출력이며 지배당한 설정도 보존한다.

#### AA Intelligence Index v5.1 / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 44.71
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.92 | $0.5562 | — | — |  |
| Sonnet 5.6 `medium` | 49.07 | $0.741 | 17.01 | — | Daily |
| Sonnet 5.6 `high` | 54.25 | $1.425 | 7.583 | 0.45 | 승격 단계 |
| Opus 5.6 `low` | 58.71 | $1.443 | 239.9 | 31.63 | 승격 단계 |
| Opus 5.6 `medium` | 58.91 | $1.622 | 1.145 | 0.00 |  |
| Opus 5.6 `high` | 61.2 | $2.198 | 3.975 | 3.47 | Hard |
| Opus 5.6 `xhigh` | 61.99 | $3.477 | 0.6128 | 0.15 |  |
| Opus 5.6 `max` | 64.82 | $11.56 | 0.3511 | 0.57 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `xhigh` (57.4, $2.829) ← Opus 5.6 `high`
- Opus 5.5 `medium` (44.71, $2.912) ← Opus 5.6 `high`
- Fable 5.2 `low` (50.64, $3.74) ← Opus 5.6 `xhigh`
- Fable 5.2 `medium` (53.54, $4.612) ← Opus 5.6 `xhigh`
- Sonnet 5.6 `max` (59.14, $7.886) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (58.05, $11) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (58.98, $18.26) ← Opus 5.6 `max`
- Fable 5.2 `max` (61.62, $32.63) ← Opus 5.6 `max`

#### AA Intelligence Index v5.1 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 58.71 | $1.443 | — | — |  |
| Opus 5.6 `medium` | 58.91 | $1.622 | 1.145 | — |  |
| Opus 5.6 `high` | 61.2 | $2.198 | 3.975 | 3.47 | Daily = Hard |
| Opus 5.6 `xhigh` | 61.99 | $3.477 | 0.6128 | 0.15 |  |
| Opus 5.6 `max` | 64.82 | $11.56 | 0.3511 | 0.57 | 최후 승격 |

#### AA Intelligence Index v5.1 / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.92 | $0.5562 | — | — |  |
| Sonnet 5.6 `medium` | 49.07 | $0.741 | 17.01 | — | Daily |
| Sonnet 5.6 `high` | 54.25 | $1.425 | 7.583 | 0.45 | 승격 단계 |
| Sonnet 5.6 `xhigh` | 57.4 | $2.829 | 2.242 | 0.30 | Hard |
| Sonnet 5.6 `max` | 59.14 | $7.886 | 0.3445 | 0.15 |  |

#### AA FrontierCode 2.0 (Stirrup) / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 33.08
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 44.59 | $0.4676 | — | — |  |
| Sonnet 5.6 `medium` | 48.25 | $0.6095 | 25.79 | — | Daily |
| Sonnet 5.6 `high` | 52.39 | $1.229 | 6.686 | 0.26 | Hard |
| Opus 5.6 `low` | 54.35 | $1.272 | 45.88 | 6.86 |  |

지배당한 설정:

- Opus 5.6 `medium` (52.93, $1.386) ← Opus 5.6 `low`
- Opus 5.5 `medium` (33.08, $1.709) ← Opus 5.6 `low`
- Opus 5.6 `high` (53.22, $1.837) ← Opus 5.6 `low`
- Fable 5.2 `low` (38.44, $2.117) ← Opus 5.6 `low`
- Sonnet 5.6 `xhigh` (51.13, $2.196) ← Opus 5.6 `low`
- Fable 5.2 `medium` (41.3, $2.686) ← Opus 5.6 `low`
- Opus 5.6 `xhigh` (53.24, $3.273) ← Opus 5.6 `low`
- Sonnet 5.6 `max` (48.85, $5.224) ← Opus 5.6 `low`
- Fable 5.2 `high` (49.13, $9.635) ← Opus 5.6 `low`
- Opus 5.6 `max` (50.87, $13.65) ← Opus 5.6 `low`
- Fable 5.2 `xhigh` (47.58, $21.41) ← Opus 5.6 `low`
- Fable 5.2 `max` (48.76, $43.37) ← Opus 5.6 `low`

#### AA FrontierCode 2.0 (Stirrup) / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 54.35 | $1.272 | — | — | Daily = Hard |

지배당한 설정:

- Opus 5.6 `medium` (52.93, $1.386) ← Opus 5.6 `low`
- Opus 5.6 `high` (53.22, $1.837) ← Opus 5.6 `low`
- Opus 5.6 `xhigh` (53.24, $3.273) ← Opus 5.6 `low`
- Opus 5.6 `max` (50.87, $13.65) ← Opus 5.6 `low`

#### AA FrontierCode 2.0 (Stirrup) / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 44.59 | $0.4676 | — | — |  |
| Sonnet 5.6 `medium` | 48.25 | $0.6095 | 25.79 | — | Daily |
| Sonnet 5.6 `high` | 52.39 | $1.229 | 6.686 | 0.26 | Hard |

지배당한 설정:

- Sonnet 5.6 `xhigh` (51.13, $2.196) ← Sonnet 5.6 `high`
- Sonnet 5.6 `max` (48.85, $5.224) ← Sonnet 5.6 `high`

#### AA Terminal-Bench 4.1 / family

- 품질 하한: 현재 Daily Opus 5.5 `high` 56.06
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.96 | $0.7328 | — | — |  |
| Sonnet 5.6 `medium` | 52.02 | $1.002 | 22.5 | — |  |
| Opus 5.6 `low` | 64.65 | $1.46 | 27.59 | 1.23 | Daily |
| Opus 5.6 `medium` | 66.16 | $1.55 | 16.9 | 0.61 |  |
| Opus 5.6 `high` | 67.68 | $2.066 | 2.934 | 0.17 | Hard |
| Opus 5.6 `xhigh` | 68.69 | $3.323 | 0.8038 | 0.27 |  |
| Opus 5.6 `max` | 73.23 | $10.31 | 0.6505 | 0.81 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `high` (57.07, $1.632) ← Opus 5.6 `medium`
- Sonnet 5.6 `xhigh` (61.62, $2.805) ← Opus 5.6 `high`
- Fable 5.2 `low` (54.55, $4.34) ← Opus 5.6 `xhigh`
- Fable 5.2 `medium` (54.55, $5.251) ← Opus 5.6 `xhigh`
- Opus 5.5 `high` (56.06, $5.835) ← Opus 5.6 `xhigh`
- Sonnet 5.6 `max` (62.63, $7.219) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (60.1, $13.47) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (61.62, $20.81) ← Opus 5.6 `max`
- Fable 5.2 `max` (61.62, $31.59) ← Opus 5.6 `max`

#### AA Terminal-Bench 4.1 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 64.65 | $1.46 | — | — |  |
| Opus 5.6 `medium` | 66.16 | $1.55 | 16.9 | — | Daily |
| Opus 5.6 `high` | 67.68 | $2.066 | 2.934 | 0.17 |  |
| Opus 5.6 `xhigh` | 68.69 | $3.323 | 0.8038 | 0.27 | Hard |
| Opus 5.6 `max` | 73.23 | $10.31 | 0.6505 | 0.81 | 최후 승격 |

#### AA Terminal-Bench 4.1 / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.96 | $0.7328 | — | — |  |
| Sonnet 5.6 `medium` | 52.02 | $1.002 | 22.5 | — | Daily |
| Sonnet 5.6 `high` | 57.07 | $1.632 | 8.024 | 0.36 | 승격 단계 |
| Sonnet 5.6 `xhigh` | 61.62 | $2.805 | 3.873 | 0.48 | Hard |
| Sonnet 5.6 `max` | 62.63 | $7.219 | 0.2288 | 0.06 |  |

#### AA-Briefcase v1.1 / family

- 품질 하한: 현재 Daily Sonnet 5.5 `high` 1,628
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 1,428 | $0.9466 | — | — |  |
| Sonnet 5.6 `medium` | 1,496 | $1.16 | 322 | — |  |
| Sonnet 5.6 `high` | 1,605 | $2.43 | 85.57 | 0.27 |  |
| Opus 5.6 `low` | 1,616 | $3.06 | 16.69 | 0.20 |  |
| Sonnet 5.5 `high` | 1,628 | $3.271 | 59.47 | 3.56 |  |
| Opus 5.6 `medium` | 1,647 | $3.409 | 134.8 | 2.27 | Daily |
| Opus 5.6 `high` | 1,678 | $4.483 | 29.48 | 0.22 | 승격 단계 |
| Opus 5.6 `xhigh` | 1,702 | $6.49 | 11.62 | 0.39 | 승격 단계 |
| Sonnet 5.6 `max` | 1,732 | $16.56 | 3.039 | 0.26 | Hard |
| Opus 5.6 `max` | 1,758 | $22.29 | 4.52 | 1.49 | 최후 승격 |
| Fable 5.2 `max` | 1,778 | $59.35 | 0.5259 | 0.12 |  |

지배당한 설정:

- Sonnet 5.6 `xhigh` (1,666, $5.2) ← Opus 5.6 `high`
- Fable 5.2 `low` (1,559, $5.617) ← Opus 5.6 `high`
- Fable 5.2 `medium` (1,617, $6.835) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (1,672, $15.49) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (1,731, $28.56) ← Opus 5.6 `max`

#### AA-Briefcase v1.1 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 1,616 | $3.06 | — | — |  |
| Opus 5.6 `medium` | 1,647 | $3.409 | 89.28 | — | Daily |
| Opus 5.6 `high` | 1,678 | $4.483 | 29.48 | 0.33 | 승격 단계 |
| Opus 5.6 `xhigh` | 1,702 | $6.49 | 11.62 | 0.39 | Hard |
| Opus 5.6 `max` | 1,758 | $22.29 | 3.577 | 0.31 | 최후 승격 |

#### AA-Briefcase v1.1 / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 1,428 | $0.9466 | — | — |  |
| Sonnet 5.6 `medium` | 1,496 | $1.16 | 322 | — | Daily |
| Sonnet 5.6 `high` | 1,605 | $2.43 | 85.57 | 0.27 | 승격 단계 |
| Sonnet 5.6 `xhigh` | 1,666 | $5.2 | 21.91 | 0.26 | Hard |
| Sonnet 5.6 `max` | 1,732 | $16.56 | 5.854 | 0.27 | 최후 승격 |

#### AA GDP.pdf v1.1 / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 39.8
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 39.6 | $0.119 | — | — |  |
| Sonnet 5.6 `medium` | 40.2 | $0.1347 | 38.24 | — | Daily |
| Opus 5.6 `low` | 42 | $0.2366 | 17.66 | 0.46 |  |
| Opus 5.6 `high` | 42.2 | $0.3359 | 2.015 | 0.11 | Hard |
| Fable 5.2 `xhigh` | 42.8 | $1.456 | 0.5357 | 0.27 |  |
| Fable 5.2 `max` | 43.6 | $4.286 | 0.2827 | 0.53 |  |

지배당한 설정:

- Sonnet 5.6 `high` (38.8, $0.1863) ← Sonnet 5.6 `medium`
- Opus 5.6 `medium` (41, $0.2655) ← Opus 5.6 `low`
- Opus 5.5 `medium` (39.8, $0.2694) ← Opus 5.6 `low`
- Sonnet 5.6 `xhigh` (40.2, $0.2876) ← Opus 5.6 `low`
- Opus 5.6 `xhigh` (41.8, $0.4432) ← Opus 5.6 `high`
- Fable 5.2 `low` (39.8, $0.4651) ← Opus 5.6 `high`
- Fable 5.2 `medium` (40.4, $0.511) ← Opus 5.6 `high`
- Sonnet 5.6 `max` (39.2, $0.6063) ← Opus 5.6 `high`
- Fable 5.2 `high` (41.6, $0.872) ← Opus 5.6 `high`
- Opus 5.6 `max` (42, $1.434) ← Opus 5.6 `high`

#### AA GDP.pdf v1.1 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 42 | $0.2366 | — | — |  |
| Opus 5.6 `high` | 42.2 | $0.3359 | 2.015 | — | Daily = Hard |

지배당한 설정:

- Opus 5.6 `medium` (41, $0.2655) ← Opus 5.6 `low`
- Opus 5.6 `xhigh` (41.8, $0.4432) ← Opus 5.6 `high`
- Opus 5.6 `max` (42, $1.434) ← Opus 5.6 `high`

#### AA GDP.pdf v1.1 / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 39.6 | $0.119 | — | — |  |
| Sonnet 5.6 `medium` | 40.2 | $0.1347 | 38.24 | — | Daily = Hard |

지배당한 설정:

- Sonnet 5.6 `high` (38.8, $0.1863) ← Sonnet 5.6 `medium`
- Sonnet 5.6 `xhigh` (40.2, $0.2876) ← Sonnet 5.6 `medium`
- Sonnet 5.6 `max` (39.2, $0.6063) ← Sonnet 5.6 `medium`

#### AA-Omniscience v1.1 Accuracy / family

- 품질 하한: 현재 Daily Fable 5.2 `low` 76.3
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 69.1 | $0.00242 | — | — |  |
| Sonnet 5.6 `medium` | 69.7 | $0.00273 | 1,935 | — |  |
| Sonnet 5.6 `high` | 70.57 | $0.00389 | 747.2 | 0.39 |  |
| Opus 5.6 `low` | 74.17 | $0.00567 | 2,022 | 2.71 |  |
| Opus 5.6 `high` | 74.93 | $0.0076 | 397.2 | 0.20 |  |
| Opus 5.6 `xhigh` | 76.1 | $0.01 | 486.1 | 1.22 |  |
| Fable 5.2 `low` | 76.3 | $0.01375 | 53.33 | 0.11 |  |
| Fable 5.2 `medium` | 76.97 | $0.01534 | 419.3 | 7.86 | Daily = Hard |
| Fable 5.2 `high` | 77.23 | $0.01955 | 63.33 | 0.15 |  |
| Fable 5.2 `xhigh` | 78.03 | $0.03259 | 61.35 | 0.97 |  |
| Fable 5.2 `max` | 79.13 | $0.219 | 5.902 | 0.10 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `medium` (74.17, $0.00607) ← Opus 5.6 `low`
- Sonnet 5.6 `xhigh` (71.13, $0.00638) ← Opus 5.6 `low`
- Sonnet 5.6 `max` (71.6, $0.01625) ← Fable 5.2 `medium`
- Opus 5.6 `max` (76.2, $0.04981) ← Fable 5.2 `xhigh`

#### AA-Omniscience v1.1 Accuracy / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 74.17 | $0.00567 | — | — |  |
| Opus 5.6 `high` | 74.93 | $0.0076 | 397.2 | — |  |
| Opus 5.6 `xhigh` | 76.1 | $0.01 | 486.1 | 1.22 | Daily = Hard |
| Opus 5.6 `max` | 76.2 | $0.04981 | 2.512 | 0.01 |  |

지배당한 설정:

- Opus 5.6 `medium` (74.17, $0.00607) ← Opus 5.6 `low`

#### AA-Omniscience v1.1 Accuracy / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 69.1 | $0.00242 | — | — |  |
| Sonnet 5.6 `medium` | 69.7 | $0.00273 | 1,935 | — | Daily = Hard |
| Sonnet 5.6 `high` | 70.57 | $0.00389 | 747.2 | 0.39 |  |
| Sonnet 5.6 `xhigh` | 71.13 | $0.00638 | 227.6 | 0.30 |  |
| Sonnet 5.6 `max` | 71.6 | $0.01625 | 47.28 | 0.21 |  |

#### AutomationBench-AA v1.5 / family

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 73.59 | $0.3639 | — | — |  |
| Sonnet 5.6 `medium` | 74.1 | $0.3895 | 20.09 | — |  |
| Sonnet 5.6 `high` | 79 | $0.4822 | 52.83 | 2.63 | Daily |
| Sonnet 5.6 `xhigh` | 80.03 | $0.6064 | 8.325 | 0.16 |  |
| Sonnet 5.6 `max` | 83.43 | $0.8527 | 13.78 | 1.66 | 승격 단계 |
| Opus 5.6 `high` | 83.66 | $1.01 | 1.484 | 0.11 |  |
| Opus 5.6 `xhigh` | 85.73 | $1.168 | 13.15 | 8.86 | Hard |
| Opus 5.6 `max` | 91.76 | $2.039 | 6.918 | 0.53 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `low` (79.41, $0.9372) ← Sonnet 5.6 `max`
- Opus 5.6 `medium` (82.1, $0.9377) ← Sonnet 5.6 `max`
- Fable 5.2 `low` (64.31, $1.855) ← Opus 5.6 `xhigh`
- Fable 5.2 `medium` (63.42, $1.951) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (68.56, $2.431) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (71.13, $3.002) ← Opus 5.6 `max`
- Fable 5.2 `max` (81.31, $5.299) ← Opus 5.6 `max`

#### AutomationBench-AA v1.5 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 79.41 | $0.9372 | — | — |  |
| Opus 5.6 `medium` | 82.1 | $0.9377 | 5,177 | — | Daily |
| Opus 5.6 `high` | 83.66 | $1.01 | 21.63 | 0.00 |  |
| Opus 5.6 `xhigh` | 85.73 | $1.168 | 13.15 | 0.61 | Hard |
| Opus 5.6 `max` | 91.76 | $2.039 | 6.918 | 0.53 | 최후 승격 |

#### AutomationBench-AA v1.5 / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 73.59 | $0.3639 | — | — |  |
| Sonnet 5.6 `medium` | 74.1 | $0.3895 | 20.09 | — |  |
| Sonnet 5.6 `high` | 79 | $0.4822 | 52.83 | 2.63 | Daily = Hard |
| Sonnet 5.6 `xhigh` | 80.03 | $0.6064 | 8.325 | 0.16 |  |
| Sonnet 5.6 `max` | 83.43 | $0.8527 | 13.78 | 1.66 | 최후 승격 |

#### AA HLE-Diamond / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 51.4
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 51 | $0.0156 | — | — |  |
| Sonnet 5.6 `medium` | 53.8 | $0.02271 | 393.8 | — | Daily |
| Sonnet 5.6 `high` | 60.5 | $0.05483 | 208.6 | 0.53 | 승격 단계 |
| Opus 5.6 `low` | 68.6 | $0.05901 | 1,938 | 9.29 | 승격 단계 |
| Opus 5.6 `medium` | 70.9 | $0.09761 | 59.59 | 0.03 | 승격 단계 |
| Opus 5.6 `high` | 73.4 | $0.1341 | 68.44 | 1.15 | 승격 단계 |
| Opus 5.6 `xhigh` | 74.8 | $0.1847 | 27.71 | 0.40 |  |
| Opus 5.6 `max` | 75.9 | $0.3941 | 5.253 | 0.19 | Hard |
| Fable 5.2 `max` | 80.2 | $1.734 | 3.209 | 0.61 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `xhigh` (63.9, $0.1094) ← Opus 5.6 `medium`
- Fable 5.2 `low` (60.8, $0.1283) ← Opus 5.6 `medium`
- Opus 5.5 `medium` (51.4, $0.1299) ← Opus 5.6 `medium`
- Fable 5.2 `medium` (66.3, $0.1831) ← Opus 5.6 `high`
- Sonnet 5.6 `max` (65.7, $0.1835) ← Opus 5.6 `high`
- Fable 5.2 `high` (73.8, $0.4645) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (75.8, $0.8756) ← Opus 5.6 `max`

#### AA HLE-Diamond / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 68.6 | $0.05901 | — | — |  |
| Opus 5.6 `medium` | 70.9 | $0.09761 | 59.59 | — |  |
| Opus 5.6 `high` | 73.4 | $0.1341 | 68.44 | 1.15 | Daily = Hard |
| Opus 5.6 `xhigh` | 74.8 | $0.1847 | 27.71 | 0.40 |  |
| Opus 5.6 `max` | 75.9 | $0.3941 | 5.253 | 0.19 | 최후 승격 |

#### AA HLE-Diamond / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 51 | $0.0156 | — | — |  |
| Sonnet 5.6 `medium` | 53.8 | $0.02271 | 393.8 | — | Daily |
| Sonnet 5.6 `high` | 60.5 | $0.05483 | 208.6 | 0.53 | 승격 단계 |
| Sonnet 5.6 `xhigh` | 63.9 | $0.1094 | 62.32 | 0.30 | Hard |
| Sonnet 5.6 `max` | 65.7 | $0.1835 | 24.27 | 0.39 |  |

#### AA FrontierPhysics / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 15.54
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 13.86 | $1.244 | — | — |  |
| Sonnet 5.6 `medium` | 17.23 | $1.764 | 6.474 | — |  |
| Opus 5.6 `low` | 23.32 | $2.885 | 5.438 | 0.84 | Daily |
| Opus 5.6 `medium` | 25 | $3.357 | 3.548 | 0.65 |  |
| Opus 5.6 `xhigh` | 25.29 | $7.307 | 0.07365 | 0.02 |  |
| Fable 5.2 `medium` | 28.06 | $8.67 | 2.029 | 27.55 | Hard |
| Opus 5.6 `max` | 34.38 | $20.14 | 0.551 | 0.27 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `high` (20.73, $3.583) ← Opus 5.6 `medium`
- Opus 5.5 `medium` (15.54, $4.366) ← Opus 5.6 `medium`
- Opus 5.6 `high` (24.36, $4.471) ← Opus 5.6 `medium`
- Sonnet 5.6 `xhigh` (24.65, $6.938) ← Opus 5.6 `medium`
- Fable 5.2 `low` (22.84, $6.987) ← Opus 5.6 `medium`
- Sonnet 5.6 `max` (26.02, $17.43) ← Fable 5.2 `medium`
- Fable 5.2 `high` (26.31, $20.31) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (32, $36.62) ← Opus 5.6 `max`
- Fable 5.2 `max` (32.91, $65.95) ← Opus 5.6 `max`

#### AA FrontierPhysics / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 23.32 | $2.885 | — | — |  |
| Opus 5.6 `medium` | 25 | $3.357 | 3.548 | — | Daily = Hard |
| Opus 5.6 `xhigh` | 25.29 | $7.307 | 0.07365 | 0.02 |  |
| Opus 5.6 `max` | 34.38 | $20.14 | 0.7079 | 9.61 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `high` (24.36, $4.471) ← Opus 5.6 `medium`

#### AA FrontierPhysics / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 13.86 | $1.244 | — | — |  |
| Sonnet 5.6 `medium` | 17.23 | $1.764 | 6.474 | — | Daily |
| Sonnet 5.6 `high` | 20.73 | $3.583 | 1.925 | 0.30 | 승격 단계 |
| Sonnet 5.6 `xhigh` | 24.65 | $6.938 | 1.167 | 0.61 | Hard |
| Sonnet 5.6 `max` | 26.02 | $17.43 | 0.1309 | 0.11 |  |

#### AA Terminal-Bench-Science 0.1 / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 43.33
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 38.1 | $0.8021 | — | — |  |
| Sonnet 5.6 `medium` | 43.33 | $1.133 | 15.81 | — |  |
| Opus 5.6 `low` | 65.71 | $1.956 | 27.2 | 1.72 | Daily |
| Opus 5.6 `high` | 71.9 | $3.434 | 4.19 | 0.15 | Hard |
| Opus 5.6 `xhigh` | 72.86 | $5.66 | 0.4277 | 0.10 |  |
| Opus 5.6 `max` | 77.62 | $19.34 | 0.3481 | 0.81 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `high` (55.24, $2.098) ← Opus 5.6 `low`
- Opus 5.6 `medium` (62.38, $2.278) ← Opus 5.6 `low`
- Sonnet 5.6 `xhigh` (65.24, $4.59) ← Opus 5.6 `high`
- Opus 5.5 `medium` (43.33, $6.93) ← Opus 5.6 `xhigh`
- Fable 5.2 `low` (53.81, $8.776) ← Opus 5.6 `xhigh`
- Fable 5.2 `medium` (60.48, $10.98) ← Opus 5.6 `xhigh`
- Sonnet 5.6 `max` (70.48, $13.73) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (70, $24.28) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (67.62, $31.37) ← Opus 5.6 `max`
- Fable 5.2 `max` (73.33, $45.21) ← Opus 5.6 `max`

#### AA Terminal-Bench-Science 0.1 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 65.71 | $1.956 | — | — |  |
| Opus 5.6 `high` | 71.9 | $3.434 | 4.19 | — | Daily = Hard |
| Opus 5.6 `xhigh` | 72.86 | $5.66 | 0.4277 | 0.10 |  |
| Opus 5.6 `max` | 77.62 | $19.34 | 0.3481 | 0.81 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `medium` (62.38, $2.278) ← Opus 5.6 `low`

#### AA Terminal-Bench-Science 0.1 / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 38.1 | $0.8021 | — | — |  |
| Sonnet 5.6 `medium` | 43.33 | $1.133 | 15.81 | — |  |
| Sonnet 5.6 `high` | 55.24 | $2.098 | 12.34 | 0.78 | Daily |
| Sonnet 5.6 `xhigh` | 65.24 | $4.59 | 4.012 | 0.33 | Hard |
| Sonnet 5.6 `max` | 70.48 | $13.73 | 0.5728 | 0.14 | 최후 승격 |

#### CursorBench 4.1 / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 50
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 27.8 | $0.08 | — | — |  |
| Haiku 5.5 `medium` | 34.2 | $0.17 | 71.11 | — |  |
| Haiku 5.5 `high` | 37.5 | $0.31 | 23.57 | 0.33 |  |
| Haiku 5.5 `xhigh` | 45.2 | $0.56 | 30.8 | 1.31 |  |
| Sonnet 5.6 `low` | 48.5 | $0.72 | 20.62 | 0.67 |  |
| Sonnet 5.6 `medium` | 51.1 | $0.92 | 13 | 0.63 | Daily |
| Sonnet 5.6 `high` | 53.7 | $1.57 | 4 | 0.31 | 승격 단계 |
| Opus 5.6 `low` | 58.9 | $2.27 | 7.429 | 1.86 | 승격 단계 |
| Opus 5.6 `high` | 61 | $3.25 | 2.143 | 0.29 | Hard |
| Opus 5.6 `max` | 63.9 | $15.62 | 0.2344 | 0.11 | 최후 승격 |

지배당한 설정:

- Haiku 5.5 `max` (48.4, $1.14) ← Sonnet 5.6 `medium`
- Opus 5.6 `medium` (58.6, $2.56) ← Opus 5.6 `low`
- Sonnet 5.6 `xhigh` (57, $2.57) ← Opus 5.6 `low`
- Opus 5.5 `medium` (50, $2.85) ← Opus 5.6 `low`
- Fable 5.2 `low` (53.4, $4.26) ← Opus 5.6 `high`
- Opus 5.6 `xhigh` (60.9, $4.62) ← Opus 5.6 `high`
- Fable 5.2 `medium` (54.2, $5.01) ← Opus 5.6 `high`
- Sonnet 5.6 `max` (58.9, $6.24) ← Opus 5.6 `high`
- Fable 5.2 `high` (56.5, $10.51) ← Opus 5.6 `high`
- Fable 5.2 `xhigh` (58.8, $17.84) ← Opus 5.6 `max`
- Fable 5.2 `max` (61.3, $48.11) ← Opus 5.6 `max`

#### CursorBench 4.1 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 58.9 | $2.27 | — | — |  |
| Opus 5.6 `high` | 61 | $3.25 | 2.143 | — | Daily = Hard |
| Opus 5.6 `max` | 63.9 | $15.62 | 0.2344 | 0.11 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `medium` (58.6, $2.56) ← Opus 5.6 `low`
- Opus 5.6 `xhigh` (60.9, $4.62) ← Opus 5.6 `high`

#### CursorBench 4.1 / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 48.5 | $0.72 | — | — |  |
| Sonnet 5.6 `medium` | 51.1 | $0.92 | 13 | — | Daily |
| Sonnet 5.6 `high` | 53.7 | $1.57 | 4 | 0.31 | 승격 단계 |
| Sonnet 5.6 `xhigh` | 57 | $2.57 | 3.3 | 0.82 | Hard |
| Sonnet 5.6 `max` | 58.9 | $6.24 | 0.5177 | 0.16 |  |

#### FrontierCode 2.0 Main (Cognition) / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 31.43
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 10.59 | $0.065 | — | — |  |
| Haiku 5.5 `medium` | 14.05 | $0.097 | 108.1 | — |  |
| Haiku 5.5 `high` | 19.27 | $0.139 | 124.3 | 1.15 |  |
| Haiku 5.5 `xhigh` | 22.92 | $0.226 | 41.95 | 0.34 |  |
| Haiku 5.5 `max` | 28.93 | $0.366 | 42.93 | 1.02 |  |
| Sonnet 5.6 `low` | 42.12 | $0.477 | 118.8 | 2.77 | Daily |
| Sonnet 5.6 `medium` | 46.6 | $0.59 | 39.65 | 0.33 | 승격 단계 |
| Sonnet 5.6 `high` | 49.49 | $0.96 | 7.811 | 0.20 | 승격 단계 |
| Opus 5.6 `low` | 56.21 | $1.277 | 21.2 | 2.71 | Hard |
| Opus 5.6 `xhigh` | 57.6 | $3.116 | 0.7558 | 0.04 |  |

지배당한 설정:

- Opus 5.6 `medium` (55.99, $1.348) ← Opus 5.6 `low`
- Sonnet 5.6 `xhigh` (52.06, $1.608) ← Opus 5.6 `low`
- Opus 5.5 `medium` (31.43, $1.699) ← Opus 5.6 `low`
- Opus 5.6 `high` (55.74, $1.822) ← Opus 5.6 `low`
- Fable 5.2 `low` (35.26, $2.623) ← Opus 5.6 `low`
- Fable 5.2 `medium` (38.78, $3.103) ← Opus 5.6 `low`
- Sonnet 5.6 `max` (52.01, $3.791) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (46.24, $8.402) ← Opus 5.6 `xhigh`
- Opus 5.6 `max` (56.04, $12.68) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (50.18, $17.73) ← Opus 5.6 `xhigh`
- Fable 5.2 `max` (48.23, $55.87) ← Opus 5.6 `xhigh`

#### FrontierCode 2.0 Main (Cognition) / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 56.21 | $1.277 | — | — |  |
| Opus 5.6 `xhigh` | 57.6 | $3.116 | 0.7558 | — | Daily = Hard |

지배당한 설정:

- Opus 5.6 `medium` (55.99, $1.348) ← Opus 5.6 `low`
- Opus 5.6 `high` (55.74, $1.822) ← Opus 5.6 `low`
- Opus 5.6 `max` (56.04, $12.68) ← Opus 5.6 `xhigh`

#### FrontierCode 2.0 Main (Cognition) / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 42.12 | $0.477 | — | — |  |
| Sonnet 5.6 `medium` | 46.6 | $0.59 | 39.65 | — | Daily |
| Sonnet 5.6 `high` | 49.49 | $0.96 | 7.811 | 0.20 | 승격 단계 |
| Sonnet 5.6 `xhigh` | 52.06 | $1.608 | 3.966 | 0.51 | Hard |

지배당한 설정:

- Sonnet 5.6 `max` (52.01, $3.791) ← Sonnet 5.6 `xhigh`

#### AutomationBench 1.5.3 pass^5 (Zapier) / family

- 품질 하한: 현재 Daily Sonnet 5.5 `xhigh` 17
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `medium` | 2 | $0.02 | — | — |  |
| Haiku 5.5 `high` | 3 | $0.03 | 100 | — |  |
| Haiku 5.5 `xhigh` | 6 | $0.04 | 300 | 3.00 |  |
| Sonnet 5.6 `low` | 43 | $0.34 | 123.3 | 0.41 | Daily |
| Sonnet 5.6 `high` | 46 | $0.45 | 27.27 | 0.22 | 승격 단계 |
| Sonnet 5.6 `max` | 50 | $0.81 | 11.11 | 0.41 | 승격 단계 |
| Opus 5.6 `low` | 53 | $0.88 | 42.86 | 3.86 | 승격 단계 |
| Opus 5.6 `medium` | 55 | $0.91 | 66.67 | 1.56 | 승격 단계 |
| Opus 5.6 `high` | 59 | $0.97 | 66.67 | 1.00 | Hard |
| Opus 5.6 `max` | 63 | $1.95 | 4.082 | 0.06 | 최후 승격 |

지배당한 설정:

- Haiku 5.5 `low` (0, $0.02) ← Haiku 5.5 `medium`
- Haiku 5.5 `max` (6, $0.06) ← Haiku 5.5 `xhigh`
- Sonnet 5.6 `medium` (42, $0.37) ← Sonnet 5.6 `low`
- Sonnet 5.5 `xhigh` (17, $0.53) ← Sonnet 5.6 `high`
- Sonnet 5.6 `xhigh` (46, $0.55) ← Sonnet 5.6 `high`
- Opus 5.6 `xhigh` (56, $1.12) ← Opus 5.6 `high`
- Fable 5.2 `low` (23, $1.76) ← Opus 5.6 `high`
- Fable 5.2 `medium` (28, $1.83) ← Opus 5.6 `high`
- Fable 5.2 `high` (32, $2.24) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (38, $2.88) ← Opus 5.6 `max`
- Fable 5.2 `max` (45, $5.27) ← Opus 5.6 `max`

#### AutomationBench 1.5.3 pass^5 (Zapier) / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 53 | $0.88 | — | — |  |
| Opus 5.6 `medium` | 55 | $0.91 | 66.67 | — |  |
| Opus 5.6 `high` | 59 | $0.97 | 66.67 | 1.00 | Daily = Hard |
| Opus 5.6 `max` | 63 | $1.95 | 4.082 | 0.06 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `xhigh` (56, $1.12) ← Opus 5.6 `high`

#### AutomationBench 1.5.3 pass^5 (Zapier) / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 43 | $0.34 | — | — |  |
| Sonnet 5.6 `high` | 46 | $0.45 | 27.27 | — | Daily = Hard |
| Sonnet 5.6 `max` | 50 | $0.81 | 11.11 | 0.41 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `medium` (42, $0.37) ← Sonnet 5.6 `low`
- Sonnet 5.6 `xhigh` (46, $0.55) ← Sonnet 5.6 `high`

#### MacroscopeBench Score / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 70.1
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 79.3 | $0.44 | — | — |  |
| Sonnet 5.6 `medium` | 81.1 | $0.5 | 30 | — | Daily |
| Sonnet 5.6 `high` | 83.6 | $0.75 | 10 | 0.33 | Hard |
| Sonnet 5.6 `xhigh` | 83.7 | $1.17 | 0.2381 | 0.02 |  |

지배당한 설정:

- Opus 5.6 `low` (79.6, $0.81) ← Sonnet 5.6 `high`
- Opus 5.6 `medium` (80.6, $0.88) ← Sonnet 5.6 `high`
- Opus 5.5 `medium` (70.1, $0.97) ← Sonnet 5.6 `high`
- Fable 5.2 `low` (71.1, $1) ← Sonnet 5.6 `high`
- Fable 5.2 `medium` (72.7, $1.22) ← Sonnet 5.6 `xhigh`
- Opus 5.6 `high` (82.3, $1.27) ← Sonnet 5.6 `xhigh`
- Opus 5.6 `xhigh` (83.5, $2.09) ← Sonnet 5.6 `xhigh`
- Fable 5.2 `high` (76, $3.01) ← Sonnet 5.6 `xhigh`
- Fable 5.2 `xhigh` (78.5, $7.41) ← Sonnet 5.6 `xhigh`

#### MacroscopeBench Score / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 79.6 | $0.81 | — | — |  |
| Opus 5.6 `medium` | 80.6 | $0.88 | 14.29 | — | Daily |
| Opus 5.6 `high` | 82.3 | $1.27 | 4.359 | 0.31 |  |
| Opus 5.6 `xhigh` | 83.5 | $2.09 | 1.463 | 0.34 | Hard |

#### MacroscopeBench Score / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 79.3 | $0.44 | — | — |  |
| Sonnet 5.6 `medium` | 81.1 | $0.5 | 30 | — | Daily |
| Sonnet 5.6 `high` | 83.6 | $0.75 | 10 | 0.33 | Hard |
| Sonnet 5.6 `xhigh` | 83.7 | $1.17 | 0.2381 | 0.02 |  |

#### ARC-AGI-2 Semi-Private / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 87.5
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 2.778 | $0.00799 | — | — |  |
| Haiku 5.5 `medium` | 9.444 | $0.01497 | 955.1 | — |  |
| Haiku 5.5 `high` | 30.69 | $0.04668 | 670.1 | 0.70 |  |
| Haiku 5.5 `xhigh` | 61.25 | $0.08499 | 797.6 | 1.19 |  |
| Sonnet 5.6 `low` | 79.58 | $0.1225 | 489 | 0.61 |  |
| Sonnet 5.6 `medium` | 84.58 | $0.1523 | 167.7 | 0.34 |  |
| Sonnet 5.6 `high` | 92.08 | $0.1957 | 172.7 | 1.03 |  |
| Opus 5.6 `low` | 95 | $0.2135 | 163.9 | 0.95 | Daily = Hard |
| Opus 5.6 `max` | 95.42 | $0.7439 | 0.7857 | 0.00 |  |

지배당한 설정:

- Opus 5.6 `medium` (92.5, $0.2182) ← Opus 5.6 `low`
- Opus 5.6 `high` (93.33, $0.233) ← Opus 5.6 `low`
- Opus 5.6 `xhigh` (93.75, $0.2754) ← Opus 5.6 `low`
- Sonnet 5.6 `xhigh` (89.17, $0.2987) ← Opus 5.6 `low`
- Opus 5.5 `medium` (87.5, $0.3369) ← Opus 5.6 `low`
- Fable 5.2 `low` (86.67, $0.5159) ← Opus 5.6 `low`
- Fable 5.2 `medium` (89.58, $0.6268) ← Opus 5.6 `low`
- Sonnet 5.6 `max` (91.25, $0.7517) ← Opus 5.6 `max`
- Fable 5.2 `high` (90.42, $0.9076) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (93.75, $0.9832) ← Opus 5.6 `max`
- Fable 5.2 `max` (92.5, $2.814) ← Opus 5.6 `max`

#### ARC-AGI-2 Semi-Private / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 95 | $0.2135 | — | — |  |
| Opus 5.6 `max` | 95.42 | $0.7439 | 0.7857 | — | Daily = Hard |

지배당한 설정:

- Opus 5.6 `medium` (92.5, $0.2182) ← Opus 5.6 `low`
- Opus 5.6 `high` (93.33, $0.233) ← Opus 5.6 `low`
- Opus 5.6 `xhigh` (93.75, $0.2754) ← Opus 5.6 `low`

#### ARC-AGI-2 Semi-Private / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 79.58 | $0.1225 | — | — |  |
| Sonnet 5.6 `medium` | 84.58 | $0.1523 | 167.7 | — |  |
| Sonnet 5.6 `high` | 92.08 | $0.1957 | 172.7 | 1.03 | Daily = Hard |

지배당한 설정:

- Sonnet 5.6 `xhigh` (89.17, $0.2987) ← Sonnet 5.6 `high`
- Sonnet 5.6 `max` (91.25, $0.7517) ← Sonnet 5.6 `high`

#### AA Coding Agent Index v2.1 (Claude Code) / family

- 품질 하한: 현재 Daily Opus 5.5 `medium` 46.84
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 48.49 | $0.5138 | — | — |  |
| Sonnet 5.6 `medium` | 50.23 | $0.6568 | 12.15 | — |  |
| Sonnet 5.6 `high` | 53.61 | $0.9985 | 9.891 | 0.81 | Daily |
| Opus 5.6 `low` | 57.47 | $1.561 | 6.877 | 0.70 | 승격 단계 |
| Opus 5.6 `medium` | 57.61 | $1.639 | 1.799 | 0.26 |  |
| Opus 5.6 `high` | 58.71 | $2.065 | 2.584 | 1.44 |  |
| Opus 5.6 `xhigh` | 59.75 | $3.11 | 0.9865 | 0.38 | Hard |
| Opus 5.6 `max` | 59.8 | $10.92 | 0.006578 | 0.01 |  |

지배당한 설정:

- Sonnet 5.6 `xhigh` (57.17, $1.678) ← Opus 5.6 `medium`
- Opus 5.5 `medium` (46.84, $1.881) ← Opus 5.6 `medium`
- Fable 5.2 `low` (47.96, $2.495) ← Opus 5.6 `high`
- Fable 5.2 `medium` (53.04, $2.89) ← Opus 5.6 `high`
- Sonnet 5.6 `max` (57.29, $3.927) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (58.24, $7.507) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (58.47, $15.47) ← Opus 5.6 `max`
- Fable 5.2 `max` (55.74, $44.22) ← Opus 5.6 `max`

#### AA Coding Agent Index v2.1 (Claude Code) / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 57.47 | $1.561 | — | — |  |
| Opus 5.6 `medium` | 57.61 | $1.639 | 1.799 | — |  |
| Opus 5.6 `high` | 58.71 | $2.065 | 2.584 | 1.44 | Daily = Hard |
| Opus 5.6 `xhigh` | 59.75 | $3.11 | 0.9865 | 0.38 |  |
| Opus 5.6 `max` | 59.8 | $10.92 | 0.006578 | 0.01 |  |

#### AA Coding Agent Index v2.1 (Claude Code) / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 48.49 | $0.5138 | — | — |  |
| Sonnet 5.6 `medium` | 50.23 | $0.6568 | 12.15 | — |  |
| Sonnet 5.6 `high` | 53.61 | $0.9985 | 9.891 | 0.81 | Daily |
| Sonnet 5.6 `xhigh` | 57.17 | $1.678 | 5.241 | 0.53 | Hard |
| Sonnet 5.6 `max` | 57.29 | $3.927 | 0.05224 | 0.01 |  |

#### OSWorld 2.1 offline partial (Anthropic, approx) / family

- 품질 하한: 현재 Daily Opus 5.5 `max` 87.2
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 83.1 | $1.11 | — | — |  |
| Sonnet 5.6 `medium` | 84.3 | $1.25 | 8.571 | — |  |
| Sonnet 5.6 `high` | 86 | $1.73 | 3.542 | 0.41 |  |
| Opus 5.6 `low` | 87 | $1.98 | 4 | 1.13 |  |
| Opus 5.6 `medium` | 87.4 | $2.03 | 8 | 2.00 | Daily = Hard |
| Opus 5.6 `high` | 87.5 | $2.35 | 0.3125 | 0.04 |  |
| Opus 5.6 `xhigh` | 88.7 | $3.15 | 1.5 | 4.80 |  |
| Sonnet 5.6 `max` | 89.1 | $3.7 | 0.7273 | 0.48 |  |
| Opus 5.6 `max` | 89.9 | $8.79 | 0.1572 | 0.22 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `xhigh` (87.1, $2.37) ← Opus 5.6 `high`
- Fable 5.2 `low` (80.7, $2.88) ← Opus 5.6 `high`
- Fable 5.2 `medium` (82.1, $3.48) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (87.2, $6.53) ← Sonnet 5.6 `max`
- Opus 5.5 `max` (87.2, $8.59) ← Sonnet 5.6 `max`
- Fable 5.2 `xhigh` (88.4, $9.59) ← Opus 5.6 `max`
- Fable 5.2 `max` (89.6, $26.6) ← Opus 5.6 `max`

#### OSWorld 2.1 offline partial (Anthropic, approx) / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 87 | $1.98 | — | — |  |
| Opus 5.6 `medium` | 87.4 | $2.03 | 8 | — | Daily = Hard |
| Opus 5.6 `high` | 87.5 | $2.35 | 0.3125 | 0.04 |  |
| Opus 5.6 `xhigh` | 88.7 | $3.15 | 1.5 | 4.80 |  |
| Opus 5.6 `max` | 89.9 | $8.79 | 0.2128 | 0.14 | 최후 승격 |

#### OSWorld 2.1 offline partial (Anthropic, approx) / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 83.1 | $1.11 | — | — |  |
| Sonnet 5.6 `medium` | 84.3 | $1.25 | 8.571 | — | Daily |
| Sonnet 5.6 `high` | 86 | $1.73 | 3.542 | 0.41 |  |
| Sonnet 5.6 `xhigh` | 87.1 | $2.37 | 1.719 | 0.49 | Hard |
| Sonnet 5.6 `max` | 89.1 | $3.7 | 1.504 | 0.87 | 최후 승격 |

#### OSWorld 2.1 offline strict (Anthropic, approx) / family

- 품질 하한: 현재 Daily Opus 5.5 `max` 54.1
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.6 | $1.11 | — | — |  |
| Sonnet 5.6 `medium` | 49.3 | $1.25 | 26.43 | — |  |
| Sonnet 5.6 `high` | 53.2 | $1.73 | 8.125 | 0.31 |  |
| Opus 5.6 `low` | 53.9 | $1.98 | 2.8 | 0.34 |  |
| Opus 5.6 `medium` | 55.9 | $2.03 | 40 | 14.29 | Daily = Hard |
| Opus 5.6 `xhigh` | 56.6 | $3.15 | 0.625 | 0.02 |  |
| Opus 5.6 `max` | 57.6 | $8.79 | 0.1773 | 0.28 |  |

지배당한 설정:

- Opus 5.6 `high` (53.7, $2.35) ← Opus 5.6 `medium`
- Sonnet 5.6 `xhigh` (52, $2.37) ← Opus 5.6 `medium`
- Fable 5.2 `low` (47.1, $2.88) ← Opus 5.6 `medium`
- Fable 5.2 `medium` (47.8, $3.48) ← Opus 5.6 `xhigh`
- Sonnet 5.6 `max` (56.1, $3.7) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (52.9, $6.53) ← Opus 5.6 `xhigh`
- Opus 5.5 `max` (54.1, $8.59) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (52.7, $9.59) ← Opus 5.6 `max`
- Fable 5.2 `max` (56.3, $26.6) ← Opus 5.6 `max`

#### OSWorld 2.1 offline strict (Anthropic, approx) / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 53.9 | $1.98 | — | — |  |
| Opus 5.6 `medium` | 55.9 | $2.03 | 40 | — | Daily = Hard |
| Opus 5.6 `xhigh` | 56.6 | $3.15 | 0.625 | 0.02 |  |
| Opus 5.6 `max` | 57.6 | $8.79 | 0.1773 | 0.28 |  |

지배당한 설정:

- Opus 5.6 `high` (53.7, $2.35) ← Opus 5.6 `medium`

#### OSWorld 2.1 offline strict (Anthropic, approx) / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.6 | $1.11 | — | — |  |
| Sonnet 5.6 `medium` | 49.3 | $1.25 | 26.43 | — | Daily |
| Sonnet 5.6 `high` | 53.2 | $1.73 | 8.125 | 0.31 | Hard |
| Sonnet 5.6 `max` | 56.1 | $3.7 | 1.472 | 0.18 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `xhigh` (52, $2.37) ← Sonnet 5.6 `high`

#### AA-Briefcase v1.1 with 5.5 generation / family

- 품질 하한: 현재 Daily Sonnet 5.5 `high` 1,628
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.5 `low` | 1,268 | $0.8025 | — | — |  |
| Sonnet 5.6 `low` | 1,428 | $0.9466 | 1,107 | — |  |
| Sonnet 5.6 `medium` | 1,496 | $1.16 | 322 | 0.29 |  |
| Sonnet 5.6 `high` | 1,605 | $2.43 | 85.57 | 0.27 |  |
| Opus 5.6 `low` | 1,616 | $3.06 | 16.69 | 0.20 |  |
| Sonnet 5.5 `high` | 1,628 | $3.271 | 59.47 | 3.56 |  |
| Opus 5.6 `medium` | 1,647 | $3.409 | 134.8 | 2.27 | Daily |
| Opus 5.6 `high` | 1,678 | $4.483 | 29.48 | 0.22 | 승격 단계 |
| Opus 5.6 `xhigh` | 1,702 | $6.49 | 11.62 | 0.39 | 승격 단계 |
| Sonnet 5.5 `xhigh` | 1,730 | $6.976 | 58.02 | 4.99 | 승격 단계 |
| Opus 5.5 `xhigh` | 1,753 | $12.27 | 4.378 | 0.08 | Hard |
| Sonnet 5.5 `max` | 1,804 | $20.47 | 6.248 | 1.43 | 최후 승격 |

지배당한 설정:

- Opus 5.5 `low` (1,276, $1.153) ← Sonnet 5.6 `low`
- Sonnet 5.5 `medium` (1,433, $1.392) ← Sonnet 5.6 `medium`
- Opus 5.5 `medium` (1,612, $4.398) ← Opus 5.6 `medium`
- Sonnet 5.6 `xhigh` (1,666, $5.2) ← Opus 5.6 `high`
- Fable 5.2 `low` (1,559, $5.617) ← Opus 5.6 `high`
- Opus 5.5 `high` (1,675, $6.271) ← Opus 5.6 `high`
- Fable 5.2 `medium` (1,617, $6.835) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (1,672, $15.49) ← Opus 5.5 `xhigh`
- Sonnet 5.6 `max` (1,732, $16.56) ← Opus 5.5 `xhigh`
- Opus 5.5 `max` (1,788, $21.05) ← Sonnet 5.5 `max`
- Opus 5.6 `max` (1,758, $22.29) ← Sonnet 5.5 `max`
- Fable 5.2 `xhigh` (1,731, $28.56) ← Sonnet 5.5 `max`
- Fable 5.2 `max` (1,778, $59.35) ← Sonnet 5.5 `max`

#### Agent Arena Index 2026-12-22 (P50) / Claude

- 품질 하한: 현재 Daily Opus 5.5 `high` 1,288
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `high` | 1,111 | $0.12 | — | — |  |
| Sonnet 5.5 `high` | 1,230 | $0.95 | 143.4 | — |  |
| Opus 5.5 `high` | 1,288 | $2.37 | 40.85 | 0.28 | Daily |
| Sonnet 5.5 `max` | 1,293 | $4.4 | 2.463 | 0.06 |  |
| Opus 5.5 `max` | 1,388 | $7.67 | 29.05 | 11.80 | Hard |
| Fable 5.2 `max` | 1,448 | $11.02 | 17.91 | 0.62 | 최후 승격 |

### 3.9 글쓰기·버그 수정 추가 계산 — 2026-12-22

3.8절 계산 뒤 두 벤치마크에 5.6 결과가 올라와 추가했다.

| 비교 단위 | harness·분모·반복 | 지표·비용 | 불확실성 |
| --- | --- | --- | --- |
| [ToneBench](https://benchmark.towardsai.com) 12월 22일 board | 영상 원고 10개×5회, judge 4명 | Writing Elo / 원고당 API 환산 비용 | 공개 95% 구간의 큰 쪽 반폭 사용. judge에 Opus 5.5 `xhigh` 포함. 채점 구성이 바뀌어 3.6절 Elo와 비교 불가 |
| [Bug Hunt Bench](https://bughunt.productcompass.pm/data/benchmark.json) 12월 22일 자료 | Claude Code, 저장소 2개·버그 105개. Opus 5.6은 각 3회, Fable 5.2는 `low`~`high` 2회·`xhigh`·`max` 3회 | 수정 비율(%) / 전체 1회 실행의 API 정가 환산 비용 | Opus는 Claude Code 2.1.354, Fable은 2.1.321이라 모델 간 비교는 참고용. Sonnet 5.6 미등재 |

- **글쓰기:** 5.6 세대가 5.5를 넘어 권장을 바꾼다. 품질 하한은 직전 Daily인 Opus 5.5 `high` 1,998이다.
- **저장소 전체 버그 수정:** Opus 5.6 `xhigh`와 Fable 5.2 `max`가 58개로 같고 비용은 $34.95 대 $139.65다. 최후 비교 후보를 Fable에서 Opus로 바꾼다.
- **`low`와 `medium`:** Bug Hunt 51.3개 대 51.0개, ToneBench 1,947 대 1,991로 두 평가 모두 동급이다. 코딩 기본값을 바꿀 차이는 아니다.

#### ToneBench 2026-12-22 board / Claude

- 품질 하한: 현재 Daily Opus 5.5 `high` 1,998
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `low` | 1,358 | $0.002982 | — | — |  |
| Haiku 5.5 `medium` | 1,400 | $0.003775 | 53,972 | — |  |
| Haiku 5.5 `high` | 1,516 | $0.007134 | 34,236 | 0.63 |  |
| Haiku 5.5 `xhigh` | 1,722 | $0.01998 | 16,049 | 0.47 |  |
| Sonnet 5.5 `medium` | 1,756 | $0.0724 | 654.3 | 0.04 |  |
| Sonnet 5.6 `low` | 2,166 | $0.08421 | 34,728 | 53.08 | Daily |
| Opus 5.6 `high` | 2,241 | $0.2598 | 424.8 | 0.01 |  |
| Opus 5.6 `xhigh` | 2,296 | $0.5392 | 197.3 | 0.46 | Hard |

지배당한 설정:

- Sonnet 5.5 `low` (1,712, $0.06749) ← Haiku 5.5 `xhigh`
- Sonnet 5.6 `medium` (2,103, $0.08937) ← Sonnet 5.6 `low`
- Sonnet 5.5 `high` (1,863, $0.1043) ← Sonnet 5.6 `low`
- Haiku 5.5 `max` (1,802, $0.1226) ← Sonnet 5.6 `low`
- Opus 5.5 `low` (1,772, $0.148) ← Sonnet 5.6 `low`
- Opus 5.6 `low` (1,947, $0.1634) ← Sonnet 5.6 `low`
- Opus 5.6 `medium` (1,991, $0.1645) ← Sonnet 5.6 `low`
- Sonnet 5.6 `high` (2,165, $0.1739) ← Sonnet 5.6 `low`
- Opus 5.5 `medium` (1,859, $0.2132) ← Sonnet 5.6 `low`
- Opus 5.5 `high` (1,998, $0.3248) ← Opus 5.6 `high`
- Sonnet 5.5 `xhigh` (1,990, $0.3583) ← Opus 5.6 `high`
- Sonnet 5.6 `xhigh` (2,166, $0.4157) ← Opus 5.6 `high`
- Fable 5.2 `low` (2,045, $0.459) ← Opus 5.6 `high`
- Fable 5.2 `medium` (2,088, $0.5083) ← Opus 5.6 `high`
- Opus 5.5 `xhigh` (2,070, $0.939) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (2,129, $1.22) ← Opus 5.6 `xhigh`
- Sonnet 5.6 `max` (2,190, $1.334) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (2,148, $2.003) ← Opus 5.6 `xhigh`
- Sonnet 5.5 `max` (2,046, $3.611) ← Opus 5.6 `xhigh`
- Opus 5.5 `max` (2,118, $4.607) ← Opus 5.6 `xhigh`
- Fable 5.2 `max` (2,162, $5.347) ← Opus 5.6 `xhigh`
- Opus 5.6 `max` (2,215, $5.87) ← Opus 5.6 `xhigh`

#### ToneBench 2026-12-22 board / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 1,947 | $0.1634 | — | — |  |
| Opus 5.6 `medium` | 1,991 | $0.1645 | 40,625 | — | Daily |
| Opus 5.6 `high` | 2,241 | $0.2598 | 2,617 | 0.06 | Hard |
| Opus 5.6 `xhigh` | 2,296 | $0.5392 | 197.3 | 0.08 |  |

지배당한 설정:

- Opus 5.6 `max` (2,215, $5.87) ← Opus 5.6 `xhigh`

#### ToneBench 2026-12-22 board / Sonnet 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- frontier 구간이 2개 미만이라 급락을 판정하지 못한다
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 25 (elo)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 2,166 | $0.08421 | — | — |  |
| Sonnet 5.6 `max` | 2,190 | $1.334 | 19.44 | — | Daily = Hard |

지배당한 설정:

- Sonnet 5.6 `medium` (2,103, $0.08937) ← Sonnet 5.6 `low`
- Sonnet 5.6 `high` (2,165, $0.1739) ← Sonnet 5.6 `low`
- Sonnet 5.6 `xhigh` (2,166, $0.4157) ← Sonnet 5.6 `low`

#### Bug Hunt Bench 2026-12-22 / Opus 5.6·Fable 5.2

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 48.86 | $17.95 | — | — |  |
| Opus 5.6 `high` | 50.19 | $22.25 | 0.3093 | — |  |
| Opus 5.6 `xhigh` | 55.24 | $34.95 | 0.3976 | 1.29 | Daily = Hard |
| Opus 5.6 `max` | 61.24 | $216.1 | 0.03311 | 0.08 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `medium` (48.57, $18.29) ← Opus 5.6 `low`
- Fable 5.2 `low` (39.05, $24.32) ← Opus 5.6 `high`
- Fable 5.2 `medium` (39.52, $26.55) ← Opus 5.6 `high`
- Fable 5.2 `high` (40.95, $46.67) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (46.67, $61.01) ← Opus 5.6 `xhigh`
- Fable 5.2 `max` (55.24, $139.7) ← Opus 5.6 `xhigh`

#### Bug Hunt Bench 2026-12-22 / Opus 5.6 alone

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Opus 5.6 `low` | 48.86 | $17.95 | — | — |  |
| Opus 5.6 `high` | 50.19 | $22.25 | 0.3093 | — |  |
| Opus 5.6 `xhigh` | 55.24 | $34.95 | 0.3976 | 1.29 | Daily = Hard |
| Opus 5.6 `max` | 61.24 | $216.1 | 0.03311 | 0.08 | 최후 승격 |

지배당한 설정:

- Opus 5.6 `medium` (48.57, $18.29) ← Opus 5.6 `low`

### 3.10 새 버전 재확인 — 2026-12-25

Opus·Sonnet 5.6 출시 D+4의 조기 재확인이다. AA가 12월 23일 v5.1.1에서 Terminal-Bench 4.1과 Terminal-Bench-Science의 실행 방식을 바꿔 두 비교 단위를 다시 계산했다. Bug Hunt Bench에는 Sonnet 5.6이 추가됐다. CursorBench 4.1, FrontierCode 2.0, MacroscopeBench, CodeRabbit, AutomationBench 1.5.3, ToneBench의 5.6 값은 3.8·3.9절과 같다.

- **조건:** AA의 Fable·Opus·Sonnet은 모두 Default Fallback이다. AA Terminal-Bench 비용은 과제당 3회 합계다. Bug Hunt의 5.6 행은 3회 평균이고 judge는 GPT-6.2 Sol이다.
- **AA 구성 평가 비용:** 3.8절의 작업당 비용도 과제당 반복 전체의 합이다. 1회 비용은 GDP.pdf가 5분의 1, FrontierCode-AA·Terminal-Bench·AutomationBench-AA가 3분의 1이다. 같은 평가 안의 순서는 그대로지만 Coding Agent Index처럼 시도 평균을 쓰는 비용과 비교하지 않는다.
- **Vals 정정:** 이전 기록은 Vals Terminal-Bench 4.1의 Opus 67.17%·Sonnet 62.63%를 `max` 결과로 적었다. Vals는 `high`로 실행했고, `max`는 두 모델 모두 68.7%다([Vals effort 분석](https://www.vals.ai/research/claude-opus-sonnet-5-6-evaluation)).

| Vals Index v2.3 | `low` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: |
| Opus 5.6 | 69.4 / $9.44 | 70.0 / $10.98 | — | 68.7 / $27.30 |
| Sonnet 5.6 | 62.6 / $2.77 | 68.3 / $6.10 | 67.4 / $8.91 | 67.5 / $17.87 |

`max`가 낮은 이유는 Code Migration의 5시간 제한이다. Opus는 이 평가에서 `high` 85.7%, `max` 68.2%다. Vals는 두 모델 모두 `high`를 권하며, `low`를 써야 하면 Opus를 고르라고 한다.

**fallback을 실패로 처리한 값.** Opus 5.6 `high`는 Index 70.0에서 약 69.1, Terminal-Bench 4.1 67.2%에서 약 59.6%로 내려간다(Vals가 공개한 차단 26/198회와 하락폭으로 계산). Fable 5.2 `high`는 각각 70.35 → 68.54, 66.16% → 59.60%다. Sonnet 5.6은 Terminal-Bench 차단 12/198회만 공개됐다.

#### AA Intelligence Index v5.1.1 · Claude 모델군

- 품질 하한: 현재 Daily Opus 5.6 `medium` 58.91
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.92 | $0.5562 | — | — |  |
| Sonnet 5.6 `medium` | 49.07 | $0.741 | 17 | — |  |
| Sonnet 5.6 `high` | 54.25 | $1.425 | 7.583 | 0.45 |  |
| Opus 5.6 `low` | 58.71 | $1.443 | 239.8 | 31.62 |  |
| Opus 5.6 `medium` | 58.91 | $1.622 | 1.145 | 0.00 |  |
| Opus 5.6 `high` | 61.2 | $2.198 | 3.975 | 3.47 | Daily = Hard |
| Opus 5.6 `xhigh` | 62.06 | $3.477 | 0.6689 | 0.17 |  |
| Opus 5.6 `max` | 65.23 | $11.54 | 0.3937 | 0.59 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `xhigh` (57.4, $2.842) ← Opus 5.6 `high`
- Fable 5.2 `low` (50.64, $3.74) ← Opus 5.6 `xhigh`
- Fable 5.2 `medium` (53.64, $4.575) ← Opus 5.6 `xhigh`
- Sonnet 5.6 `max` (59.31, $7.962) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (58.05, $11) ← Opus 5.6 `xhigh`
- Fable 5.2 `xhigh` (59.04, $18.22) ← Opus 5.6 `max`
- Fable 5.2 `max` (61.89, $32.67) ← Opus 5.6 `max`

#### AA Terminal-Bench 4.1 · Claude 모델군

- 품질 하한: 현재 Daily Opus 5.6 `medium` 66.16
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (pct)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 45.96 | $0.7328 | — | — |  |
| Sonnet 5.6 `medium` | 52.02 | $1.002 | 22.5 | — |  |
| Opus 5.6 `low` | 64.65 | $1.46 | 27.59 | 1.23 |  |
| Opus 5.6 `medium` | 66.16 | $1.55 | 16.9 | 0.61 | Daily |
| Opus 5.6 `high` | 67.68 | $2.066 | 2.934 | 0.17 |  |
| Opus 5.6 `xhigh` | 68.69 | $3.323 | 0.8038 | 0.27 | Hard |
| Opus 5.6 `max` | 73.74 | $10.33 | 0.7206 | 0.90 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `high` (57.07, $1.632) ← Opus 5.6 `medium`
- Sonnet 5.6 `xhigh` (61.62, $2.805) ← Opus 5.6 `high`
- Fable 5.2 `low` (54.55, $4.34) ← Opus 5.6 `xhigh`
- Fable 5.2 `medium` (55.56, $4.885) ← Opus 5.6 `xhigh`
- Sonnet 5.6 `max` (62.63, $7.219) ← Opus 5.6 `xhigh`
- Fable 5.2 `high` (60.1, $13.47) ← Opus 5.6 `max`
- Fable 5.2 `xhigh` (62.12, $20.81) ← Opus 5.6 `max`
- Fable 5.2 `max` (62.12, $31.91) ← Opus 5.6 `max`

#### Bug Hunt Bench 3회 · Opus·Sonnet 5.6

- 품질 하한: 없음 (incumbent 미지정)
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Sonnet 5.6 `low` | 38.3 | $5.32 | — | — |  |
| Sonnet 5.6 `high` | 43.7 | $10.46 | 1.051 | — | Daily |
| Sonnet 5.6 `xhigh` | 44 | $16.75 | 0.04769 | 0.05 |  |
| Opus 5.6 `low` | 51.3 | $17.95 | 6.083 | 127.55 | 승격 단계 |
| Opus 5.6 `high` | 52.7 | $22.25 | 0.3256 | 0.05 |  |
| Opus 5.6 `xhigh` | 58 | $34.95 | 0.4173 | 1.28 | Hard |
| Opus 5.6 `max` | 64.3 | $216.1 | 0.03477 | 0.08 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `medium` (37.3, $7.08) ← Sonnet 5.6 `low`
- Opus 5.6 `medium` (51, $18.29) ← Opus 5.6 `low`
- Sonnet 5.6 `max` (49, $37.41) ← Opus 5.6 `xhigh`

### 3.11 벤치마크 목록 보강 — 2026-12-25

[[AI/ai-benchmarks|AI Benchmarks]]에 있지만 3.10절에서 다루지 않은 평가의 최신 결과를 확인했다. 권장은 바뀌지 않았고, 장기 도구 세션 Daily에 5.6의 직접 근거가 생겼다.

**장기 도구 세션.** Agent Arena는 웹 화면 대신 운영자가 공개한 [Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)의 12월 23일 값을 썼다. 점수는 IPS 추정치에 100을 곱한 값이라 3.8절의 1,000점대 Index와 비교하지 않는다. 과제 배정이 통제되지 않은 관찰 자료다. [Vending-Bench 3](https://andonlabs.com/evals/vending-bench-3)(`max`, agent 2개 팀, 6회, ±SE)에서는 Opus 5.6이 $55.4k ±14.6k·run당 $356, Fable 5.2가 $13.0k다.

#### Agent Arena IPS 2026-12-23 (P50) · Claude 모델군

- 품질 하한: 이전 Daily Opus 5.5 `high` 18.74
- 동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < 2 (index)

| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |
| --- | ---: | ---: | ---: | ---: | --- |
| Haiku 5.5 `high` | 1.1 | $0.115 | — | — |  |
| Sonnet 5.5 `high` | 13.11 | $0.945 | 14.47 | — |  |
| Opus 5.5 `high` | 18.74 | $2.362 | 3.973 | 0.27 |  |
| Opus 5.6 `high` | 26.5 | $2.657 | 26.31 | 6.62 | Daily = Hard |
| Opus 5.5 `max` | 28.79 | $7.49 | 0.4738 | 0.02 |  |
| Fable 5.2 `max` | 34.93 | $11.02 | 1.737 | 3.67 | 최후 승격 |

지배당한 설정:

- Sonnet 5.6 `max` (24.12, $2.856) ← Opus 5.6 `high`
- Sonnet 5.5 `max` (19.04, $4.337) ← Opus 5.6 `high`

**여러 agent 총괄.** [Kevin Kern의 장기 과제](https://kevinkern.dev/meta)(`high`, 구성마다 1회)에서 Fable 5.2가 GPT-6.2 Sol 5개를 총괄한 구성은 79.8점·$51.98로, Fable 단독 81.5점·$50.09나 GPT-6.2 Sol 단독 87.5점·$2.89보다 낫지 않았다. 5.6이 없고 개인 앱의 1회 실행이라 Hard 권장을 뒤집는 근거로는 쓰지 않았다.

**5.6에서 후퇴한 업무와 오른 업무.** 같은 `max`끼리 비교한 값이다.

| 평가 | Opus 5.6 / 5.5 | Sonnet 5.6 / 5.5 |
| --- | ---: | ---: |
| [Access to Justice](https://www.vals.ai/benchmarks/a2j) | 63.6 / **73.8** | 62.5 / **74.9** |
| [Tax Agent Bench](https://www.vals.ai/benchmarks/tax_agent_bench) | 36.2 / **44.5** | 32.1 / **42.0** |
| [PhysicianBench](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) | −11.0%p | −9.6%p |
| [DAYJOB](https://surgehq.ai/benchmarks) 재무 | **51.2** / 42.5 | — |
| DAYJOB 회계 | **32.9** / 20.0 | — |
| DAYJOB 법률 | **30.5** / 23.7 | — |
| DAYJOB 세무 | **14.0** / 9.2 | — |
| DAYJOB 의료 | 47.0 / 48.3 | — |
| Harvey LAB 2.0 Elo(system card) | **2219** / 2031 | **2109** / 2029 |
| HealthBench Professional 길이 보정(system card) | **73.9** / 59.9 | **73.6** / 63.0 |

DAYJOB은 CI를 공개하지 않는다. Harvey LAB-AA 완전 통과율은 Opus 5.3~7.5%, Sonnet 5.8~8.1%로 effort를 올려도 오르지 않는다.

**리서치와 도구를 쓰는 추론.** Anthropic 측정이다. 비용은 차트 축을 읽은 근사값이다.

| 평가·설정 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | ---: | ---: | ---: | ---: | ---: |
| WANDR · Opus 5.6 | 70.0 / ~$7 | 70.4 / ~$7.6 | 72.5 | 74.3 | 76.0 / ~$33 |
| HLE-Diamond 도구 있음 · Opus 5.6 | 85.1 / ~$0.13 | 84.7 / ~$0.16 | 85.0 / ~$0.24 | 86.7 / ~$0.40 | 90.2 / ~$2.1 |
| HLE-Diamond 도구 있음 · Sonnet 5.6 | 72.3 / ~$0.05 | 75.4 / ~$0.06 | 79.0 / ~$0.10 | 82.0 / ~$0.20 | 84.3 / ~$0.76 |
| HLE-Diamond 도구 있음 · Fable 5.2 | 79.5 / ~$0.36 | 80.1 / ~$0.43 | 84.8 / ~$1.2 | 86.3 / ~$2.7 | 88.3 / ~$6.9 |

WANDR의 비교 기준은 Opus 5.5 `max` 69.0(약 $39), Fable 5.2 `max` 73.9(약 $51)다.

**고난도 수학과 safeguard.** Opus 5.6은 Riemann-bench에서 70.7로 Fable 5.2 83.2보다 낮다. ArXivMath 11월은 [MathArena](https://matharena.ai/?comp=arxivmath) 실행 55.1 ±13.9, safeguard를 끈 Anthropic 실행 96.4로 크게 갈린다. safeguard 차단이 원인일 가능성이 크지만 MathArena가 원인을 밝힌 것은 아니다. 연구 수학은 Fable 5.2와 비교하고 실제 응답 모델을 확인한다.

**근거로 쓰지 않은 자료.** Ramp SWE-Bench v2에는 5.6이 없다(Fable 5.2 73.4%·$3.79, Opus 5.5 67.8%·$1.53, 모두 `high`). e2e bench는 33과제뿐이라 effort 사이의 작은 차이를 구분하지 못한다. FrontierMath와 GPQA Diamond는 포화됐다.

## 4. 모델별 effort 역할

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Opus 5.6 | 범위가 분명하고 test로 확인되는 코딩, PDF의 비용 우선 대안 | 범용 Daily: 일반 코딩·터미널·문서·사실 질의·computer use·복합 추론 | 일반 코딩·PDF·자동화·복합 추론 Hard, 장기 코딩·도구 세션 Daily, 저소음 코드 리뷰, 글쓰기 Hard의 저비용 대안 | 장기 코딩·터미널·글쓰기 Hard, 저장소 전체 버그 수정. Zapier 자동화에서는 `high`에 지배당함 | 터미널·자동화·추론·computer use·사실 질의·저장소 전체 버그 수정의 최후 승격. FrontierCode와 글쓰기에서는 이득 없음 |
| Sonnet 5.6 | 글쓰기 Daily, 대량 처리 Hard | 코드 리뷰·PDF Daily, 비용 우선 코딩 | 업무 자동화 Daily, 코드 리뷰 Hard | 대체로 비권장: Opus 5.6 `high`가 지수에서 더 높고 쌈 | 비권장: 출력 한도 소진 위험, 지수·코딩에서 Opus 5.6에 지배당함 |
| Fable 5.2 | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 장기 도구 세션 Hard, 여러 agent 총괄·며칠간의 무인 작업, Opus 5.6 `xhigh`로도 실패한 장기 코딩 | 기존 통합의 회귀 비교. Bug Hunt에서 Opus 5.6 `xhigh`에 지배당함 | 장기 도구 세션 최후 승격, 지식 범위가 우선인 사실 질의, HLE류 지식 추론 |
| Mythos 5.2 | 직접 근거 부족 | 직접 근거 부족 | 승인된 cyber·life sciences API 시작점, 최적값 미확정 | 자체 평가 후 | 공식 전용 평가의 최고 설정; 독립 비용 곡선 미확보 |
| Fable 5.1 (이전 세대) | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 기존 법률·세무·장기 작업 통합의 회귀 비교. 새 범용 승격은 Fable 5.2부터 평가 |
| Opus 5.5 (이전 세대) | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 고유 문체가 중요한 글쓰기의 비교 후보 | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 |
| Sonnet 5.5 (이전 세대) | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 기존 통합의 회귀 비교 | 문서 산출물 Hard | 문서 산출물 최후 승격 |
| Haiku 5.5 | 대량·자동 검증 처리 Daily | 좁은 subagent. 비용이 비슷한 Sonnet 5.6 `low`와 비교 | 비권장: Sonnet 5.6 `low`가 지수에서 더 높고 쌈 | 자체 평가 후 | 자체 평가 후 |

2026-12-22 **단독** 참고값(`Daily / Hard / 최후`)은 다음과 같다. 표의 역할이 이 값과 다른 이유는 1.1절 `근거` 열에 있다.

| 비교 단위 | Opus 5.6 | Sonnet 5.6 |
| --- | --- | --- |
| AA Index v5.1 | `high` / `high` / `max` | `medium` / `xhigh` / — |
| CursorBench 4.1 | `high` / `high` / `max` | `medium` / `xhigh` / — |
| FrontierCode 2.0 Cognition | `xhigh` / `xhigh` / — | `medium` / `xhigh` / — |
| FrontierCode-AA 2.0 | `low` / `low` / — | `medium` / `high` / — |
| AA CAI v2.1 | `high` / `high` / — | `high` / `xhigh` / — |
| AA TB 4.1 | `medium` / `xhigh` / `max` | `medium` / `xhigh` / — |
| MacroscopeBench | `medium` / `xhigh` / — | `medium` / `high` / — |
| AA-Briefcase v1.1 | `medium` / `xhigh` / `max` | `medium` / `xhigh` / `max` |
| GDP.pdf v1.1 | `high` / `high` / — | `medium` / `medium` / — |
| Omniscience Accuracy | `xhigh` / `xhigh` / — | `medium` / `medium` / — |
| AutomationBench-AA v1.5 | `medium` / `xhigh` / `max` | `high` / `high` / `max` |
| AutomationBench 1.5.3 pass^5 | `high` / `high` / `max` | `high` / `high` / `max` |
| HLE-Diamond | `high` / `high` / `max` | `medium` / `xhigh` / — |
| OSWorld partial(근사) | `medium` / `medium` / `max` | `medium` / `xhigh` / `max` |
| ToneBench 12월 22일 | `medium` / `high` / — | `max` / `max` / — |
| Bug Hunt 12월 22일(Sonnet은 12월 25일 확인) | `xhigh` / `xhigh` / `max` | 모델군 계산에서 `high` 다음 Opus `low`로 승격(3.10절) |

아래 단독 모델 계산은 2026-11-10까지의 기록이다. 현재 운영 역할은 위 표와 1절을 따른다.

2026-10-21 재계산에서도 Sonnet 단독 CursorBench·FrontierCode·AA Index 참고값은 Daily `medium`, Hard `xhigh`다. Haiku 단독은 CursorBench·FrontierCode Daily `medium`, Hard `xhigh`, AA 정수 summary는 Daily `high`, Hard `xhigh`다. 대량 처리 Daily `low`는 비용 외 제약과 공식 용도로 정해 참고값과 다르다.

이전 Sonnet 5.5 단독 frontier 참고값은 초판의 모든 비교 단위와 AutomationBench 1.0.6에서 Daily `medium`, Hard `xhigh`, 최후 승격 `max`였다(FrontierCode는 `max`가 `xhigh`에 지배당함). Bug Hunt Bench 3회 평균은 Daily·Hard `high`, 최후 승격 `max`였다. Sonnet 5.5 보고서의 운영안은 `medium` → `high`의 절대 개선 폭(FrontierCode +12.9%p, TB 4.0 +14.2%p, AA-Briefcase +173 Elo, AutomationBench +6.09%p)과 API 기본값을 근거로 `high`에서 시작하고, 업무 자동화만 `xhigh`에서 시작한다.

Opus 5.5 단독 참고값은 FrontierCode·VulcanBench 모두 Daily = Hard `medium`이었고, AutomationBench는 Daily `high`, Hard `xhigh`, 최후 승격 `max`, Bug Hunt Bench는 Daily `medium`, Hard `xhigh`, 최후 승격 `max`였다. Fable 5.1 단독 참고값은 FrontierCode `medium`, VulcanBench `max`였다.

2026-11-10 **Fable 단독** 참고값은 Index `medium`/`high`/최후 `max`, 공식 FC `medium`/`xhigh`, AA FC·Cursor `medium`/`high`, AA TB `high`/`xhigh`, AA-Briefcase `medium`/`xhigh`/최후 `max`, Zapier 자동화 `high`/`xhigh`/최후 `max`다. AA 자동화는 `medium`/`xhigh`/최후 `max`, GDP.pdf는 `low`, Omniscience Accuracy는 `medium`/최후 `max`다. Fable 운영 시작을 `high`로 둔 항목은 공식 가이드·장기 완료성 때문이고, 사실 질의는 환각률을 함께 보아 `low`로 내렸다. 기존 표의 5.1 역할과 아래 단독 계산 기록은 해당 시점의 기록이다.

## 5. 타사 기준점

2026-12-22 확인한 같은 비교 단위의 기준점이다. 타사는 선택 대상에 넣지 않았다. FrontierCode의 타사 비용은 공식 차트 값이다.

| 비교 단위 | Claude 모델군 | GPT-6.3 Astra | Gemini 4 Neon |
| --- | --- | --- | --- |
| AA Index v5.1 | Opus 5.6 `max` 64.82 / $11.56 | `max` 61.46 / $8.06 | `xhigh` 59.10 / $7.52 |
| AA Index v5.1.1(12월 25일) | Opus 5.6 `max` 65.23 / $11.54 | `max` 61.46 / $8.71 | 미수집 |
| tbench.ai 4.1 `max`, 95% CI(12월 25일) | Opus 5.6 70.3% ±2.3 / $11.27 | 68.2% ±2.1 / $5.01 | 미수집 |
| CursorBench 4.1 | Opus 5.6 `max` 63.9% / $15.62 | `max` 67.7% / $11.36 | `xhigh` 65.4% / $10.67 |
| FrontierCode 2.0 | Opus 5.6 `xhigh` 57.6% / $3.12 | `max` 44.1% / $4.56 | `high` 46.2% / $4.38 |
| AutomationBench 1.5.3 pass^5 | Opus 5.6 `max` 63% / $1.95 | 45% | `xhigh` 71% / $2.15 |

- GPT-6.2 Sol `max`는 AA Index 53.81점·$1.14로 Sonnet 5.6 `high` 54.25점·$1.42와 동급이면서 싸다.
- 코드 리뷰에서 GPT-6.1 Terra는 Sonnet 5.6보다 탐지율이 낮지만 precision·F1이 높다(CodeRabbit).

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

**2026-12-22 확인.** 아래 여섯 항목을 이전 기록보다 우선한다.

- **기본 모델:** Claude Code 2.1.354부터 대부분의 플랜과 제공 경로에서 Opus·Sonnet 기본값이 5.6이다. 저장한 5.5 선택도 5.6으로 옮겨진다. 문서 산출물처럼 5.5를 계속 쓸 작업은 `/model claude-sonnet-5-5`처럼 모델 ID를 지정한다([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)).
- **기본 effort:** 두 모델 모두 `medium`에서 시작한다. 5.5에 저장한 effort와 auto-compact 설정은 이어지지 않으므로 `/effort`로 다시 정한다.
- **예외:** Enterprise에서는 관리자가 켜기 전까지 5.6이 꺼져 있다. EU·일본·호주 Bedrock은 이전 모델에 머문다. Fast mode 세션은 Opus 5.6을 빠르게 실행할 수 없는 곳에서 Opus 5.5를 유지한다. claude.ai Free의 기본 모델은 Sonnet 5.6이다.
- **연말 사용량:** 2026년 12월 21일 11:00 PT부터 2027년 1월 3일 16:00 PT까지 사용량이 5시간·주간 한도에 절반만 계산된다. 대상은 12월 21일 10:00 PT 이전에 만든 Pro·Max·Ultra·Team·좌석 기반 Enterprise 계정이다. API와 usage credit은 제외된다. reset 1회는 직접 눌러야 하며 12월 24일 23:59 PT에 만료된다([공식 조건](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)). 이 기간의 소진 속도로 평상시 한도를 추정하지 않는다.
- **12월 25일 추가 확인:** 연말 혜택에서 Pro와 standard seat의 Fable은 제외된다. Claude Code의 실험적 advisor는 2027년 1월 5일부터 기본으로 꺼진다. 2.1.354는 `/usage` Stats의 토큰 합계가 2~3배 크게 나오던 버그를 고쳤으므로 이전 개인 수치와 비교하지 않는다([changelog](https://claude.com/changelog)).
- **CLAUDE.md 점검:** 문체를 강하게 제한하는 옛 규칙은 Opus 5.6의 답을 읽기 어렵게 만들 수 있다. `/doctor prompt-audit`으로 찾는다([Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)).
- **비용:** Anthropic은 Claude Code 기본 설정에서 Sonnet 5.6이 Sonnet 5.5보다 약 10% 비싸다고 밝혔다. 구독 한도의 모델별 소비 배율은 확인하지 못했다.

아래는 이전 기록이다. 11월 16일에 끝난 Fable 출시 혜택처럼 만료된 조건이 포함돼 있다.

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

- **Opus·Sonnet 5.6 safeguard:** cyber는 Opus 4.8·Sonnet 5, 생물학은 Opus 5·Sonnet 5.5, cryptanalysis는 Opus 5.5·Sonnet 5.5로 전환된다. 암호뿐 아니라 정수론·복잡도 이론·quantum algorithm과 일부 대수기하·조합론도 대상이다. LLM pretraining은 Opus 5.6에서만 Opus 5.5로 전환된다. 앱은 자동, API는 opt-in이다.
- **Opus·Sonnet 5.6 전환:** 이전 turn 편집은 기본 400이다. `schema_enforcement_failed`, 비표준 schema keyword, `computer_toolset_20260801`, thinking 이월 방향을 점검한다. Sonnet은 `between_tools`도 400이고 API 기본 effort가 `high`에서 `medium`으로 내려갔다. 세부 항목은 각 보고서 8절에 있다.
- **데이터 보관:** Opus 5.6은 Covered Model이다. API 조직은 기존 ZDR 자격을 확인받거나 workspace별로 30일 보관을 설정해야 하며, 그렇지 않으면 요청이 400을 받는다. Sonnet 5.6은 Covered Model 목록에 없다([보관 정책](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention), 2026-12-25). 구독 Claude Code의 보관 조건은 바뀌지 않았다([안내](https://claude.com/changelog/claude-opus-5-6-data-retention)).
- **5.6에서 후퇴한 업무:** Vals의 Tax Agent·Harvey LAB·Access to Justice와 PhysicianBench는 두 모델 모두 5.5보다 낮다. Access to Justice와 Tax Agent는 양쪽 모두 `max`로 맞춰도 낮다. 반대로 Opus 5.6은 DAYJOB 재무·회계·법률·세무와 Harvey LAB 2.0에서 5.5보다 높다. 도메인 이름으로 한꺼번에 판단하지 말고, 세무 신고·법률 상담·EHR 실행 작업은 5.5를 바로 교체하지 않는다(3.11절).
- **5.6의 행동:** Opus는 과도한 확인·읽기와 지나치게 짧은 답, Sonnet은 요청하지 않은 변경과 보고 누락이 공식 주의 사항이다. 외부 발송·삭제·배포 권한은 따로 제한한다.
- **취약점 수정:** [CWE-bench v2](https://cwe-bench.com/)(`high`, 250과제×4회, Pass@1)는 Opus 5.6 75.7%·$1.80, Fable 5.2 75.0%·$7.85, Sonnet 5.6 67.9%·$0.95, Opus 5.5 67.1%·$1.85다. Opus 5.6을 쓴다.
- **Prompt injection:** Gray Swan IPI 2.0에서 15회 공격했을 때의 성공률은 Sonnet 5.6 2.5%, Opus 5.6 4.1%, Haiku 5.5 5.3%, Fable 5.2 7.2%다. 새 공격은 보호가 없는 자체 API agent에서 coding 기준 Opus 13.1%, Sonnet 20.1%까지 성공하지만, 보호를 켠 Claude Code에서는 0.1% 미만과 0.7%다. 자체 harness에는 권한 제한과 입력 격리를 따로 둔다.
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
| 2026-12-22 | Opus·Sonnet 5.6 초판·재계산(AA Index v5.1, CursorBench 4.1, FrontierCode 2.0, AutomationBench 1.5.3, CodeRabbit) | 범용 Daily Opus 5.5 `medium` → Opus 5.6 `medium`, 범용·일반 코딩·복합 추론 Hard Fable 5.2 `high` → Opus 5.6 `high`. 장기 코딩 Opus 5.5 → 5.6 `high`/`xhigh`. 터미널 Opus 5.5 `high`/`xhigh` → Opus 5.6 `medium`/`xhigh`. 코드 리뷰 Opus 5.5 `medium`/`xhigh` → Sonnet 5.6 `medium`/`high`. 문서 Daily Sonnet 5.5 `high` → Opus 5.6 `medium`, Hard 유지. PDF Opus 5.5 `medium`/`high` → Sonnet 5.6 `medium`/Opus 5.6 `high`. 사실 Daily Fable 5.2 `low` → Opus 5.6 `medium`. 자동화 Sonnet 5.5 `xhigh`/`max` → Sonnet 5.6 `high`/Opus 5.6 `high`. computer use Opus 5.5 → Opus 5.6 `medium`. 장기 도구 세션 Opus 5.5 `high`/`max` → Opus 5.6 `high`/Fable 5.2 `high`(최후 Fable `max`). 대량 처리 Hard Haiku 5.5 `medium`·`high` → Sonnet 5.6 `low`. 글쓰기 유지 | 3.8절, [[AI/claude/claude-opus-5.6\|Opus 5.6 보고서]], [[AI/claude/claude-sonnet-5.6\|Sonnet 5.6 보고서]] |
| 2026-12-22 | 같은 날 추가 재계산(ToneBench·Bug Hunt Bench의 5.6 결과)·effort 사용 후기 반영 | 글쓰기 Daily Opus 5.5 `high` → Sonnet 5.6 `low`, Hard Opus 5.5 `xhigh` → Opus 5.6 `xhigh`. 저장소 전체 버그 탐색·수정 Fable 5.2 `xhigh`·`max` → Opus 5.6 `xhigh`·`max`. 일반 코딩 Daily `medium` 유지, `low`의 적용 조건을 범위가 분명하고 test로 확인되는 구현으로 구체화 | 3.9절, [[AI/claude/claude-opus-5.6\|Opus 5.6 보고서]] 5·6·9절, [[AI/claude/claude-sonnet-5.6\|Sonnet 5.6 보고서]] 6절 |
| 2026-12-25 | 5.6 조기 재확인(D+4)·Fable 5.2 늦은 갱신(D+46), AA v5.1.1 재계산 | Daily·Hard·최후 승격 변경 없음. Vals Terminal-Bench 4.1의 effort 표기를 `max`에서 `high`로 정정. Sonnet 5.6 `high`로 부족한 저장소 전체 버그 수정은 Opus로 바꾸는 근거 추가. 구조화 출력 검증과 Opus 5.6 보관 조건 보강 | 3.10절, [[AI/claude/claude-opus-5.6\|Opus 5.6 보고서]], [[AI/claude/claude-sonnet-5.6\|Sonnet 5.6 보고서]], [[AI/claude/claude-fable-5.2\|Fable 5.2 보고서]] |
| 2026-12-25 | 벤치마크 목록 보강: Agent Arena 공식 dataset의 5.6 결과, WANDR·HLE-Diamond effort별 값, DAYJOB·CWE-bench v2 등 | 권장 변경 없음. 장기 도구 세션 Daily Opus 5.6 `high`를 직접 근거로 확인. 후퇴한 업무를 과제 유형별로 다시 나눔 | 3.11절 |

## 9. 해석상 한계

- 2026-12-25 재확인은 5.6의 정식 갱신이 아니다. 장기 코딩의 5.6 결과가 아직 없어 2026-12-28~2027-01-04에 다시 확인한다. Agent Arena는 웹 화면이 막혀 운영자의 공개 dataset으로 확인했고, 5.6은 Opus `high`와 Sonnet `max`만 있다.

- 2026-12-22 재계산은 출시 직후 자료다. 장기 코딩, 장기 도구 세션, 일반 장문 종합에는 5.6의 직접 결과가 없다. 글쓰기 근거는 ToneBench 하나다. effort 사용 후기는 출시 하루 안팎의 개인 사례이며 권장값을 바꾸는 근거로는 쓰지 않았다.
- 공개 신뢰구간이 거의 없어 동급 여부는 지수 2점·2%p·25 Elo 기준으로 판정했다. 28 Elo 차이인 문서 Hard처럼 경계에 가까운 선택은 갱신 때 다시 확인한다.
- AA의 5.6 결과는 Default Fallback을 포함한다. Cursor·Cognition·Zapier·OSWorld는 fallback 처리가 서로 달라 한 곡선으로 합치지 않았다.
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
