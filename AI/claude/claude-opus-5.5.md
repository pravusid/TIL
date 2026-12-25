---
title: Claude Opus 5.5 보고서
tags:
  - claude
  - ai/model
  - ai/benchmark
aliases:
  - Opus 5.5 보고서
---

# Claude Opus 5.5 보고서

#claude

> [!abstract] TLDR
>
> - **출처:** [Anthropic 출시 페이지](https://www.anthropic.com/claude-opus-5-5), [Artificial Analysis 모델 페이지](https://artificialanalysis.ai/models/claude-opus-5-5), GeekNews [출시 소개](https://news.hada.io/topic?id=34135)·[추론 설정별 비교](https://news.hada.io/topic?id=34142), [Claude effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort), [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), [Vals AI](https://www.vals.ai/models/anthropic_claude-opus-5-5), [CursorBench](https://cursor.com/cursorbench), [ARC Prize](https://arcprize.org/leaderboard), [Zapier AutomationBench](https://zapier.com/benchmarks), [VulcanBench](https://www.vulcanbench.com/benchmarks/swe-v4-opus55-v315.html), [FrontierCode](https://cognition.com/frontiercode), [Agent Arena](https://arena.ai/leaderboard/agent), [Epoch AI](https://epoch.ai/models/claude-opus-5-5), claude.dev 블로그([effort](https://claude.dev/blog/spending-your-effort/)·[작업 비용](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/)), Hacker News·X 사용자 의견, [현재 ToneBench](https://benchmark.towardsai.com/thinking/claude-code-claude-opus-5-5.html)
> - **원문 기준:** 2026년 9월 22일 출시 자료, Artificial Analysis Intelligence Index v4.3.2, Vals Index v2.1. 2026-09-25(초판), 2026-10-05(D+13 갱신). 2026-11-10 대기 자료 재확인: AA v5.0.1·Vals v2.2·Terminal-Bench 4.1·ToneBench October rerun은 13절에 별도 기록
> - **주제:** Opus 5.5의 공식·독립 벤치마크, effort별 성능·비용, 목적별 effort 선택, safeguard 변경, 사용자 반응
> - **핵심 결론:** 범용 시작 effort는 `medium`을 유지한다. 출시 당시 FrontierCode v1.1의 `medium` 최고점은 최신 2.0에 일반화할 수 없다. 현재 AA v5.0.1에서 Opus 단독 비용 곡선은 `medium` → `xhigh`를 지지하며, 글쓰기는 ToneBench의 제한된 YouTube 원고 조건에서 `high` → `xhigh`로 조정한다. 법률·세무 평가는 여전히 별도 검증이 필요하다. AA·Epoch 1위와 옛 Vals 순위는 출시·D+13 snapshot이다.
> - **적용 조건:** 공식 수치는 대부분 `max` effort와 safeguard fallback이 적용된 결과다. 독립 평가의 높은 effort 구간은 fallback 비중이 커서(VulcanBench `max` 응답의 47.8%가 Opus 4.8) 모델 단독 성능과 다르다. 사이버보안·생물학 작업은 다른 모델로 전환될 수 있으므로 해당 업무는 별도로 검증해야 한다.

> [!info] 현재 선택 가이드
>
> 1~9절과 10절의 출시 운영안은 출시·D+13 snapshot이다. 2026-11-10 원출처 재확인과 새 비교 단위는 12~13절, 현행 effort 보완은 10절 첫 표에 기록했다. 현재 모델군·코드 리뷰·장기 도구 세션 권장은 [[AI/claude/claude-model-selection|선택 가이드]]와 아래 `이후 변경`을 따른다.

## 결론

**Opus 5.5는 범용 `medium`에서 시작하고 작업별로 `high`·`xhigh`로 올리는 운영을 유지한다.** 최신 AA의 Opus 단독 curve도 이 방향을 지지하지만, FrontierCode 2.0에서는 `medium` 이후에도 점수가 오른다. 글쓰기 시작점은 새 ToneBench에서 `high`로 조정하며, `max`는 해당 표본에서 `xhigh`와 동급이다(13절).

아래 관찰은 출시·D+13 당시의 결론을 보존한 것이다. 순위·버전·대기 상태의 현재 확인 결과는 12~13절을 따른다.

- Anthropic 자체 벤치마크 9개 중 7개에서 Fable 5.1·Opus 5·GPT-6 Astra·GPT-5.6 Sol을 앞섰다. AutomationBench와 Terminal-Bench-Science에서는 GPT-6 Astra가 더 높았다.
- Artificial Analysis Intelligence Index에서 `max` 58점으로 211개 모델 중 1위이고, Fable 5.1·GPT-6 Astra(53점)보다 5점 높다. Epoch Capabilities Index도 167점으로 253개 모델 중 1위다(GPT-6 Astra 167점 2위, Fable 5.1 165점 4위).
- 토큰 단가(입력·출력 20%, 캐시 읽기 60% 인하)와 작업당 토큰 사용량이 함께 줄었다. 같은 `high` 기준 작업당 비용은 Opus 5의 약 절반이라는 사용자 분석이 있다.
- Anthropic도 “이 능력 수준에서는 벤치마크 격차가 실제 차이를 덜 반영하며, 내부 사용에서 Fable 5.1과의 격차는 점수보다 작았다”고 밝혔다.
- 독립 평가에서도 출시일 기준 Vals Index v2(69.69%)·Terminal-Bench 2.1·RSI Index 1위였다. Terminal-Bench 4.0과 Tax를 넣은 Vals Index v2.1(10월 2일)에서는 66.97%로 3위이며, Sonnet 5.5(67.04%)와 표준오차 안의 동률이고 과제당 비용은 Sonnet 5.5가 약 2/3다. Harvey 법률 에이전트 완전 해결률 3.75%, Tax Agent Bench·Finance Agent 9위로 Opus 5·Fable 5.1보다 낮은 영역도 그대로다.
- effort별 효과는 단조롭지 않다. Terminal-Bench 4.0·CritPt·AA-LCR은 `xhigh`와 `max`가 같고, GDP.pdf는 `high`, ARC-AGI-2는 `high`, Terminal-Bench-Science는 `xhigh`가 최고였다. 출시 후 공개된 독립 effort sweep도 코딩에서는 `medium`이 정점이었다. FrontierCode는 `medium` 54.6%가 최고점이고, VulcanBench는 `medium`에서 23개 과제를 모두 통과했으며 `high`~`max`는 표준오차 안의 동급이었다.
- 사용자 반응은 가격·rate limit에는 거의 긍정적이고, 문체 개선은 “Opus 4.6처럼 쓴다”와 “여전히 장황하다”로 갈린다. 출시 2주 차 분석에서도 AI 문체 흔적은 줄었지만 답변 길이는 늘었다. safeguard 분류기의 오차단과 파괴적 명령 실행 사례가 소수지만 구체적으로 보고됐다.
- 출시 13일째까지 성능 저하를 통계적으로 확인한 공개 측정은 없다. MarginLab과 livenerf는 아직 출시 기준선을 수집하는 중이고, BridgeBench Nerf Bench는 10월 4일 측정에서 출시일 대비 96.5%로 정상 분산 범위(90~110%) 안이었다. 이 값은 정답률·출력 토큰·비용을 합성한 power다.

## 1. 기본 사양과 가격

- Claude 5.5 제품군의 첫 모델이며, Sonnet 5.5와 Haiku 5.5는 몇 주 안에 출시될 예정이다.
- 모델 ID는 `claude-opus-5-5`이며 Claude Platform, AWS, Google Cloud, Microsoft Azure에서 제공된다.
- 텍스트·이미지 입력, 텍스트 출력, 컨텍스트 창 1M 토큰이다(Artificial Analysis 기준).
- 출력 생성 속도는 Opus 5보다 30% 이상 빠르다.
- thinking 모드를 끌 수 없다.
- Pro, Max, Team, 좌석 기반 Enterprise의 5시간 사용 한도가 늘었고, 구독 사용자에게 저장했다가 원할 때 쓸 수 있는 rate limit reset이 1회 제공됐다.

### 토큰 가격

| 100만 토큰당   | Opus 5.5 | Opus 5 | 인하율 |
| -------------- | -------: | -----: | -----: |
| 캐시 읽기      |    $0.20 |  $0.50 |    60% |
| 입력           |       $4 |     $5 |    20% |
| 출력           |      $20 |    $25 |    20% |
| 캐시 쓰기      |       $5 |  $6.25 |    20% |
| Fast mode 입력 |       $8 |      — |      — |
| Fast mode 출력 |      $40 |      — |      — |

- Anthropic은 기본 설정의 일반적인 작업에서 Opus 5 대비 총비용이 40% 줄어든다고 밝혔다.
- 캐시 읽기는 에이전트·코딩 작업 비용의 대부분을 차지한다. 캐시 읽기가 일반 입력의 10%에서 5%로 내려가 긴 에이전트 대화일수록 유리해졌다.
- Fast mode는 Claude Code와 Claude Platform에서 최대 2.5배 속도로 제공된다.

## 2. Anthropic 공식 벤치마크

| 평가                             |  Opus 5.5 | Fable 5.1 | Opus 5 | GPT-6 Astra | GPT-5.6 Sol |
| -------------------------------- | --------: | --------: | -----: | ----------: | ----------: |
| Terminal-Bench 4.0               | **66.4%** |     55.8% |  52.3% |       57.9% |       37.3% |
| FrontierCode v1.1 (Main)         | **54.4%** |     50.3% |  48.0% |       53.3% |       47.5% |
| CursorBench 4.0                  | **57.8%** |     51.8% |  46.6% |           — |       41.7% |
| GDPval-AA v2.1 (Elo)             |  **1846** |      1735 |   1708 |        1542 |        1588 |
| AutomationBench                  |     40.0% |     31.4% |  26.9% |   **41.4%** |       28.8% |
| Humanity's Last Exam (도구 사용) | **67.7%** |     65.6% |  63.6% |       57.2% |           — |
| Terminal-Bench-Science 0.1       |     58.7% |     52.6% |  29.0% |   **64.6%** |       22.4% |
| OSWorld 2.0 (partial)            | **81.8%** |     80.7% |  74.0% |           — |           — |
| Chartography (도구 사용)         | **89.0%** |     88.4% |  83.4% |           — |           — |

측정 조건:

- 별도 표기가 없으면 Opus 5.5는 adaptive thinking `max` effort 결과다. Terminal-Bench 4.0은 Opus 5.5 `xhigh`, GPT-6 Astra `high`(OpenAI 발표치)로 각 모델의 최고점이다.
- Production safeguard를 켠 채 평가했다. 개입 시 사이버보안 작업은 Opus 4.8, 생물학·frontier LLM 개발 작업은 Opus 5가 완료했으므로 Opus 5.5 점수가 낮아졌을 가능성이 있다.
- Terminal-Bench 4.0의 표준오차는 Opus 5.5 ±2.6pt, Terminal-Bench-Science는 모델별 ±3.5~5pt다.
- AutomationBench는 Zapier가 fallback 없이 실행해 safeguard 개입을 실패로 처리했다.

### 비용 대비 성능 주장

- FrontierCode 기본 effort에서 GPT-6 Astra를 작업당 약 20% 비용으로 앞선다.
- Terminal-Bench 4.0 기본 effort에서 Opus 5 `max`를 약 1/5 비용으로 앞서고, GPT-6 Astra와 약 40% 비용으로 동등하다.
- CursorBench에서 GPT-5.6 Sol보다 11점 높고 비용은 약 1/3이다.
- GDPval-AA v2.1 기본 effort(`medium`)에서 GPT-6 Astra `max`를 작업당 약 1/5 비용으로 앞선다.

## 3. 공식 사례와 초기 테스터 평가

### 코딩

- 20만 줄 코드베이스 감사·수정을 3시간 미만에 끝냈다. Opus 5는 20시간 이상 걸렸고 토큰을 2.5배 사용했다.
- 한 테스터는 68만 줄 코드 마이그레이션을 하루 이내에 완료했다.
- HAProxy를 C에서 Rust로 옮기는 내부 테스트에서 Opus 5.5와 Fable 5.1 모두 회귀 테스트를 거의 전부 통과했다. 완료 시간은 9.5시간 대 12시간, Opus 5.5의 비용이 51% 낮았다.
- 웹 앱 전 페이지 로딩 시간 개선 과제에서 40회 중 39회 성공했다. Opus 5는 개선 폭이 작았고 앱 동작도 바꿨다.
- 초기 테스터 평가:
  - **Optiver:** Opus 5와 같은 코딩 품질을 약 절반의 턴·시간·출력 토큰으로 달성해 비용 40~50% 절감
  - **Kiro:** Opus 5보다 더 많은 작업을 해결하면서 호출 약 40%, 토큰 절반 감소
  - **Lovable:** 품질을 유지하며 작업 단계를 1/3~1/2 감소
  - **Quantium:** 4일·프롬프트 38개가 필요했던 작업을 3시간·프롬프트 11개로 완료
  - **Stripe:** 연결된 PR 40개의 다일 리베이스에서 한 세션이 12개 세션을 지휘했고, 다음 날 40개 모두 CI 통과
  - **Factory:** `medium`으로 Opus 5 `high`와 같은 성능, 출력 토큰 20~25% 감소. 기본값으로 `medium`을 선택한 첫 모델

### 지식 업무

- 실적 발표 자료를 찾기 어렵게 만든 웹 사본으로 분기 실적 보고서를 쓰는 내부 테스트에서, 수치·인용을 하나라도 지어내면 탈락하는 기준으로 18건 중 16건이 통과했다. Fable 5.1과 Opus 5는 한 건도 통과하지 못했다.
- 가상 HR 기업 합병 분석(Excel 재무 모델 + 경영진 발표 자료)에서 Opus 5와 같은 결론을 더 충실한 모델로 냈고, 63분 대 93분, 비용 50% 절감이었다.
- **Deloitte:** 최저 effort로 알려진 버그의 72%를 탐지했다. Opus 5 `high`는 56%였다.
- **Rogo:** 최저 effort로 Opus 5 `high`를 앞서면서 출력 토큰 약 60% 감소
- **Hebbia:** 금융 업무 요구 항목 충족률 60.3% → 86.6%
- **Walleye Capital:** 높은 effort에서 평가 지침의 off-by-one 오류를 스스로 발견하고 수정했다.

### 의사소통

Opus 5에 대한 가장 흔한 피드백이던 문체를 개선했다고 밝혔다. 핵심 정보를 앞에 두고, 전문 용어·특이한 표현을 덜 쓰며, 사용자가 준 글쓰기 규칙을 더 잘 따른다. Anthropic은 이 변화가 결과 검토를 쉽게 만들어 안전에도 도움이 된다고 설명한다.

## 4. Artificial Analysis: effort별 성능과 비용

AA Intelligence Index v4.3.2는 AA-Briefcase v1.1, GDPval-AA v2.1, AutomationBench-AA, Terminal-Bench 4.0, SciCode, Humanity's Last Exam, GDP.pdf, CritPt, AA-Omniscience, AA-LCR v1.1의 10개 평가를 결합한다. 모든 설정은 adaptive reasoning과 default fallback을 적용했다.

| Effort   | 지능 지수 (순위) | 작업당 비용 | Index 전체 출력 토큰 | 출력 속도 |
| -------- | ---------------: | ----------: | -------------------: | --------: |
| `low`    |         42 (#37) |       $0.55 |                  20M |  82.8 t/s |
| `medium` |          51 (#8) |       $1.34 |                  38M |  79.4 t/s |
| `high`   |          54 (#3) |       $1.82 |                  53M |  88.6 t/s |
| `xhigh`  |          56 (#2) |       $3.46 |                 100M |  91.5 t/s |
| `max`    |      **58 (#1)** |       $5.98 |                 260M |         — |

순위는 211개 모델 기준이며 출력 속도는 2026년 9월 25일 페이지 값이다.

- `medium` 51점은 Opus 5의 최고점과 같고, `high` 54점은 Fable 5.1 최고점 53점을 넘는다.
- `high` → `max`는 지능 지수 +4점에 비용 약 3.3배, 출력 토큰 약 4.9배다.
- `max` 전체 평가 비용은 $8,708.20이다. 비교 모델의 작업당 비용은 Fable 5.1 `max` $7.63, GPT-6 Astra `max` $3.26이다.
- AA는 “비슷한 가격대 모델 대비 다소 비싸다”고 평가했다. 입력·출력 단가 중앙값은 각각 $2, $10이다.
- 캐시 적중·일반 입력·출력을 7:2:1로 가정한 혼합 단가는 100만 토큰당 $2.94다.

### Effort별 세부 평가

[Artificial Analysis](https://artificialanalysis.ai/models/claude-opus-5-5) 모델 페이지의 데이터에서 추출한 값이다. 모든 설정에 default fallback이 적용됐다. 가장 높은 값을 굵게 표시했다.

| 평가                                | `low` | `medium` |    `high` |   `xhigh` |     `max` |
| ----------------------------------- | ----: | -------: | --------: | --------: | --------: |
| AA-Briefcase v1.1 Elo               | 1,285 |    1,642 |     1,705 |     1,780 | **1,822** |
| GDPval-AA v2.1 Elo                  | 1,224 |    1,576 |     1,692 |     1,820 | **1,846** |
| AutomationBench-AA (부분 점수)      | 52.9% |    61.2% |     63.2% |     65.0% | **69.5%** |
| Terminal-Bench 4.0                  | 31.3% |    52.5% |     56.6% | **59.6%** | **59.6%** |
| SciCode                             | 58.6% |    59.3% |     60.4% |     65.1% | **66.9%** |
| Humanity's Last Exam                | 48.3% |    54.7% |     55.6% |     57.5% | **61.4%** |
| GDP.pdf All-pass                    | 25.6% |    25.6% | **28.8%** |     26.6% |     26.2% |
| CritPt                              | 17.7% |    27.7% |     30.9% | **31.7%** | **31.7%** |
| AA-Omniscience Accuracy             | 63.5% |    64.6% |     64.6% |     65.4% | **66.2%** |
| AA-Omniscience Hallucination rate ↓ | 67.6% |    68.4% |     67.6% |     65.7% | **58.6%** |
| AA-LCR v1.1                         | 80.7% |    84.3% |     82.7% | **84.7%** | **84.7%** |
| Terminal-Bench-Science 0.1          | 24.3% |    43.3% |     49.1% | **61.9%** |     59.1% |
| Harvey LAB-AA                       | 89.1% |    90.3% |     90.9% | **91.2%** | **91.2%** |
| MMMU-Pro                            | 84.7% |    85.7% |     85.8% |     86.6% | **87.7%** |
| Finance & Accounting Index          |  45.9 |     54.1 |      55.9 |      58.4 |  **60.7** |
| Legal Index                         |  51.6 |     57.4 |      59.0 |      60.8 |  **63.3** |
| Engineering Index                   |  44.6 |     53.7 |      56.2 |      58.7 |  **60.4** |
| Index 과제당 평균 시간              |  78초 |    200초 |     260초 |     461초 |    미공개 |

- `low` → `medium` 구간에서 대부분의 평가가 가장 크게 오른다. Terminal-Bench 4.0은 21.2%p, GDPval-AA는 352 Elo가 올랐다.
- Terminal-Bench 4.0, CritPt, AA-LCR, Harvey LAB-AA는 `xhigh`와 `max`의 값이 같거나 사실상 같다.
- GDP.pdf는 `high`, Terminal-Bench-Science는 `xhigh`가 최고이고 그 이상에서는 오히려 낮아졌다.
- 반대로 hallucination rate는 `max`에서 크게 줄었다. 사실 정확성이 중요한 지식 질의는 높은 effort의 이득이 분명하다.
- ITBench-AA(38.2%), MLCR-AA(66.7%), [AA-AnalystAgent](https://artificialanalysis.ai/evaluations/aa-analyst-agent)(56.25%)는 `max`만 측정됐다. AA-AnalystAgent `max`는 Sonnet 5.5·Fable 5.1(각 57.5%)보다 1.25%p 낮다. [τ³-Banking](https://artificialanalysis.ai/evaluations/tau3-banking)과 [GPQA Diamond](https://artificialanalysis.ai/evaluations/gpqa-diamond)는 2026년 10월 6일 AA 모델·evaluation 페이지 데이터에서 Opus 5.5·Sonnet 5.5의 모든 effort 값이 비어 있다. 같은 데이터에서 Fable 5.1은 τ³-Banking `low` 39.0% → `max` 47.2%, GPQA Diamond `low` 88.1% → `max` 93.7%로 effort별 값이 있어 직접 비교할 Opus 5.5 값이 없다.

### 비교 모델 (`max`)

| 평가                    |  Opus 5.5 | Fable 5.1 |    Opus 5 | GPT-6 Astra |
| ----------------------- | --------: | --------: | --------: | ----------: |
| Intelligence Index      |  **57.6** |      53.4 |      50.8 |        52.7 |
| AA-Briefcase Elo        | **1,822** |     1,678 |     1,673 |       1,569 |
| GDPval-AA Elo           | **1,846** |     1,735 |     1,708 |       1,542 |
| AutomationBench-AA      | **69.5%** |     59.4% |     56.6% |       68.5% |
| Terminal-Bench 4.0      | **59.6%** |     52.0% |     49.0% |       59.1% |
| SciCode                 | **66.9%** |     63.1% |     56.4% |       56.5% |
| HLE                     | **61.4%** |     59.1% |     54.9% |       54.7% |
| GDP.pdf All-pass        |     26.2% |     26.2% |     21.6% |   **31.0%** |
| AA-Omniscience Accuracy |     66.2% | **67.2%** |     60.9% |       62.6% |
| Hallucination rate ↓    |     58.6% |     72.6% |     60.8% |   **51.3%** |
| AA-LCR                  |     84.7% | **85.3%** |     79.3% |       80.7% |
| Harvey LAB-AA           |     91.2% |     93.0% | **93.5%** |      미공개 |
| Terminal-Bench-Science  |     59.1% |     43.3% |     28.6% |   **63.3%** |

- Opus 5.5는 지식 업무 Elo와 과학 코딩에서 가장 크게 앞선다.
- GDP.pdf, hallucination rate, Terminal-Bench-Science는 GPT-6 Astra가, AA-LCR·AA-Omniscience Accuracy는 Fable 5.1이, Harvey LAB-AA는 Opus 5가 더 높다.
- AA [Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) v1.5에서 Claude Code + Opus 5.5 `max`는 66.0점이다. 구성은 DeepSWE v1.1 68.4%, SWE-Atlas-QnA 66.4%, Terminal-Bench 4.0 63.1%다. 2026년 10월 5일에도 Opus 5.5는 `max` 구성(작업당 $13.04)만 게시돼 있다.
- 2026년 10월 5일 재확인에서 AA Intelligence Index는 v4.3.2 그대로이고 Opus 5.5의 effort별 지수(42.3·51.2·53.6·56.0·57.6)도 바뀌지 않았다.

### Epoch AI

[Epoch AI 모델 페이지](https://epoch.ai/models/claude-opus-5-5)의 2026년 10월 5일 값이다. 각 벤치마크의 최고 점수(best score)이며 effort와 실행 설정은 표시되지 않는다.

| 평가                         | Opus 5.5 | Fable 5.1 | GPT-6 Astra |
| ---------------------------- | -------: | --------: | ----------: |
| Epoch Capabilities Index     |  **167** |       165 |     **167** |
| ECI 순위 (253개 모델)        |   **1위** |       4위 |         2위 |
| FrontierMath Tiers 1-3 (v2)  |      91% |       90% |     **94%** |
| FrontierMath Tier 4 (v2)     |      95% |       88% |     **98%** |
| GPQA Diamond                 |      91% |      n/a |     **96%** |
| MirrorCode                   |  **77%** |       73% |         47% |
| SimpleQA Verified            |      72% |       71% |     **76%** |
| Furniture Assembly Benchmark |  **83%** |       70% |         80% |

- 종합 지수는 GPT-6 Astra와 같은 점수에서 1위이고, 수학·과학·사실 질의 개별 평가는 GPT-6 Astra가 더 높다. software engineering 평가인 MirrorCode에서는 Opus 5.5가 크게 앞선다.

## 5. 코딩 벤치마크

### CursorBench 4.0

[CursorBench](https://cursor.com/cursorbench) 리더보드 값이다. 현재 리더보드는 4.0만 제공하므로 Opus 5·Fable 5.1 문서의 CursorBench 3.2 수치와 직접 비교할 수 없다.

| Effort   |      점수 | 작업당 비용 |    토큰 | 단계 |
| -------- | --------: | ----------: | ------: | ---: |
| `low`    |     43.7% |       $1.17 |  15,811 |   28 |
| `medium` |     52.5% |       $2.91 |  37,954 |   54 |
| `high`   |     56.0% |       $3.97 |  53,078 |   68 |
| `xhigh`  |     56.0% |       $6.98 | 101,083 |  109 |
| `max`    | **57.8%** |      $13.43 | 218,363 |  185 |

| 모델        | `low` | `medium` | `high` | `xhigh` | `max` |
| ----------- | ----: | -------: | -----: | ------: | ----: |
| Opus 5.5    | 43.7% |    52.5% |  56.0% |   56.0% | 57.8% |
| Fable 5.1   | 45.1% |    46.8% |  49.2% |   51.6% | 51.8% |
| Opus 5      | 40.7% |    43.3% |  44.7% |   46.1% | 46.6% |
| GPT-5.6 Sol | 24.6% |    31.1% |  35.7% |   37.7% | 41.7% |

- `high`와 `xhigh`의 점수가 같고 비용은 1.76배다. `max`는 `high` 대비 +1.8%p에 비용 3.4배다.
- Opus 5.5 `medium`(52.5%, $2.91)이 Fable 5.1 `max`(51.8%, $17.28)보다 높다.
- `low`에서는 Fable 5.1이 Opus 5.5보다 1.4%p 높다. 저 effort 코딩은 Opus 5.5의 장점이 가장 작은 구간이다.

### FrontierCode v1.1

[Cognition FrontierCode 리더보드](https://cognition.com/frontiercode)의 v1.1 Main(100개 과제) 데이터다. Claude 모델은 Claude Code harness로 실행했고, 비용은 rollout당 비용이다. 점수는 maintainer 기준의 merge 가능성 점수이고, 신뢰구간은 공개되지 않았다. 2026년 10월 5일 확인했다.

| Effort   |      점수 | 작업당 비용 | 출력 토큰 | 시간 |
| -------- | --------: | ----------: | --------: | ---: |
| `low`    |     47.3% |       $0.40 |     9,061 | 4.9분 |
| `medium` | **54.6%** |       $0.80 |    18,519 | 6.3분 |
| `high`   |     54.0% |       $1.09 |    26,143 | 7.2분 |
| `xhigh`  |     51.4% |       $2.25 |    60,182 | 11.2분 |
| `max`    |     54.4% |       $6.19 |   165,811 | 25.0분 |

| 모델        | `low` | `medium` | `high` | `xhigh` | `max` |
| ----------- | ----: | -------: | -----: | ------: | ----: |
| Opus 5.5    | 47.3% |    54.6% |  54.0% |   51.4% | 54.4% |
| Sonnet 5.5  | 29.3% |    36.5% |  49.4% |   52.1% | 46.2% |
| Fable 5.1   | 49.8% |    50.9% |  50.3% |   48.7% | 50.3% |
| Opus 5      | 42.0% |    53.4% |  48.0% |   43.7% | 48.0% |
| GPT-6 Astra | 45.3% |    48.8% |  50.9% |   50.6% | 53.3% |

- `medium`이 최고점이고 `high`·`max`는 그보다 낮거나 같다. `max`는 `medium` 대비 비용 7.7배에 -0.2%p다.
- Opus 5.5 `medium`($0.80)은 Fable 5.1 최고 구성 `medium`(50.9%, $3.28)보다 3.7%p 높고 비용은 24%, GPT-6 Astra `max`(53.3%, $4.59)보다 1.3%p 높고 비용은 17%다. Anthropic 출시 페이지의 “GPT-6 Astra를 약 20% 비용으로 앞선다”는 주장과 맞는다.
- Opus 5·Fable 5.1도 `medium` 이후 점수가 오르지 않는다. 높은 effort의 요청 범위 밖 변경이 scope 기준에서 감점되는 이 벤치마크의 구조가 반영된 결과로 보인다([[AI/benchmarks/frontiercode-effort-inversion|FrontierCode effort 역전 분석]]).

### VulcanBench Frontier v4

[VulcanBench Opus 5.5 effort 보고서](https://www.vulcanbench.com/benchmarks/swe-v4-opus55-v315.html)(2026년 9월 26일, Code quality protocol v3.15) 결과다. Claude Max 구독의 Claude Code 2.1.280으로 23개 행동 재구성 과제를 effort마다 1회 실행했다. 종합 점수는 기능 정확성 50%, lint·복잡도 8.5%, 보안 8.5%, 코드 품질 33%이며 코드 품질은 Muse Spark 1.3·Grok 4.6이 채점했다. 비용은 실행 기록을 API 정가로 환산한 값이다. Claude Code의 refusal fallback을 켜고 모든 실행을 집계했다.

| Effort   |  종합 점수 | 표준오차 | 통과 과제 | 코드 품질 | 작업당 비용 | 작업당 시간 | Opus 4.8 응답 비중 |
| -------- | ---------: | -------: | --------: | --------: | ----------: | ----------: | -----------------: |
| `low`    |      86.36 |     1.30 |     17/23 |     72.53 |       $1.70 |      13.7분 |               0.0% |
| `medium` |      90.86 |     0.64 | **23/23** |     77.32 |       $2.84 |      18.6분 |               6.4% |
| `high`   |  **91.11** |     0.57 |     22/23 |     77.99 |       $3.27 |      21.4분 |              20.9% |
| `xhigh`  |      90.68 |     1.10 |     22/23 | **79.98** |       $4.11 |      20.7분 |              32.4% |
| `max`    |      90.22 |     1.02 |     21/23 |     79.77 |       $8.75 |      37.5분 |              47.8% |

- `low` → `medium`에서 4.5점이 오른 뒤 정체한다. `high`·`xhigh`·`max`는 `medium`과 표준오차가 겹치고, `max`는 `medium`의 3.1배 비용이다.
- 높은 effort일수록 safeguard 개입이 늘어 Opus 4.8이 쓴 응답 비중이 커진다. `max`는 Opus 5.5와 Opus 4.8의 혼합에 가깝다. `high`의 실패 1건은 safeguard 분류기가 모듈 작성 turn을 중단시킨 빈 patch였다.
- 같은 suite의 Fable 5.1(v3.4, Claude Code 2.1.259~2.1.261)은 `low` 89.12·$7.96, `medium` 90.13·$9.19, `high` 90.07·$9.70, `xhigh` 90.75·$14.49, `max` 91.84·$9.06이다. Opus 5.5는 `medium`·`high`에서 Fable 5.1보다 높고 `max` 미만 비용은 Fable 5.1의 21~34%다. Fable 5.1 `max`만 Opus 5.5 최고점보다 0.73점 높다. 두 모델의 Claude Code 버전이 달라 작은 차이는 harness 차이와 구분되지 않는다.
- GPT-6 Astra(Codex)의 최고점은 `max` 89.30, 비용은 effort별 $1.48~$2.57이다.

### SWE-bench Pro effort sweep (Anthropic)

Anthropic은 [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence#tune-effort) 문서에서 SWE-bench Pro 부분집합 478문제의 effort별 결과를 공개했다. 이 부분집합은 공개 리더보드와 점수를 비교할 수 없다.

| `high` 대비 | 점수 차이 | 비용     |
| ----------- | --------: | -------- |
| `low`       |   약 -8pt | 약 1/3   |
| `medium`    | 약 -2.5pt | 약 70%   |
| `xhigh`     | 약 +1.4pt | 약 2.5배 |

- Opus 5.5 `medium`은 92.8%로 Fable 5.1 기본값(`high`) 92.3%와 같은 수준이고, 해결 과제당 비용은 $0.22 대 $1.19로 약 1/5이다. `low`는 87.4%, 해결 과제당 $0.12다.
- **실패 작업만 상위 effort로 재실행:** `low`로 먼저 실행하고 실패한 13%만 `high`로 다시 돌리면 약 97%를 과제당 약 $0.17에 해결했다. 전부 `high`로 돌리면 95.3%, $0.29였다. `medium`에서 시작하면 약 97%, $0.24였다.
- Anthropic은 개선 폭의 대부분이 두 번째 시도에서 나오므로, 이 정책은 성능 향상보다 비용 절감용으로 쓰라고 설명한다.
- `max_tokens` 16,384 제한에서는 Opus 5.5 기본 effort 시도의 약 1/4이 잘렸고, 잘린 66건 중 1건만 통과했다. 64,000에서는 잘린 turn이 없었다.

### Terminal-Bench

| 출처                                                         | 버전 |   점수 | 설정·조건                              |
| ------------------------------------------------------------ | ---- | -----: | -------------------------------------- |
| Anthropic                                                    | 4.0  |  66.4% | `xhigh`, Claude Code 하네스, ±2.6pt    |
| Artificial Analysis                                          | 4.0  |  59.6% | `xhigh`·`max` 동일, fallback 포함      |
| AA Coding Agent Index                                        | 4.0  |  63.1% | Claude Code + `max`                    |
| [Vals AI](https://www.vals.ai/benchmarks/terminal-bench-2-1) | 2.1  | 87.64% | `high`, Terminus 2, 1위(출시일 73개, 10월 6일 76개 모델), 과제당 $0.50 |
| [Vals AI](https://www.vals.ai/benchmarks/terminal-bench-4)   | 4.0  | 65.15% | `max`, mini-swe-agent, avg@3, 43개 모델 중 1위, 과제당 $13.20 (10월 1일 갱신) |
| Anthropic 내부 (claude.dev)                                  | 3.0  | 65.7%  | `max`, 70개 과제 × 5회, 내부 실행 |

Vals Terminal-Bench 2.1에서 Opus 5.5는 267개 과제 중 26개를 Opus 5·Opus 4.8 fallback으로 처리했다. 이 과제를 실패로 처리하면 87.64%에서 79.77%로 내려가 GPT-6 Astra `max`(87.27%)보다 낮아진다. 과제당 비용은 Opus 5.5 $0.50, GPT-6 Astra $1.34, Fable 5.1 $3.07이다(2026년 10월 6일 확인, 페이지 데이터 Opus 5.5 $0.496, 9월 28일 갱신). 초판의 $0.45는 오기다.

[Vals Terminal-Bench 4.0](https://www.vals.ai/benchmarks/terminal-bench-4)은 2026년 10월 1일 갱신 값이다. 출시일 Vals 발표의 61.62%에서 65.15%로 바뀌었고, Vals는 재측정 사유를 따로 밝히지 않았다. 모든 모델을 mini-swe-agent, 과제당 8시간 제한, 3회 평균으로 실행했다.

| 모델        | fallback 포함 | fallback 실패 처리 | 과제당 비용 |   시간 |
| ----------- | ------------: | -----------------: | ----------: | -----: |
| Opus 5.5    |    **65.15%** |             58.08% |      $13.20 | 1h04m |
| Sonnet 5.5  |        64.14% |         **62.63%** |      $16.51 | 1h22m |
| GPT-6 Astra |        59.60% |             59.60% |       $9.58 | 35m42s |
| Fable 5.1   |        58.08% |             50.00% |      $17.18 | 1h00m |
| Opus 5      |        53.53% |             53.03% |      $18.60 | 1h07m |

- Opus 5.5는 198회 시도 중 22회를 Opus 5·Opus 4.8이 처리했다. 이를 실패로 처리하면 Sonnet 5.5와 GPT-6 Astra보다 낮아진다.
- 분야별로는 과학 71.43%, ML 81.82%, 보안 100%로 강하고 운영(operations) 29.63%로 약하다. 운영은 Sonnet 5.5가 51.85%로 가장 높다.

Anthropic의 Thariq Shihipar는 [claude.dev 블로그](https://claude.dev/blog/spending-your-effort/)에서 Terminal-Bench 3.0 내부 실행 결과를 공개했다. GPU 과제 4개를 뺀 70개 과제를 과제당 5회 실행했고, Opus 5.5는 응답 128k 토큰 제한과 GitHub·PyPI 접근 차단 조건에서 다른 모델보다 약 3주 늦게 실행했다. 차트 대체 텍스트에 적힌 값만 옮긴다.

- Opus 5.5는 모든 effort에서 비교 모델(Fable 5.1, Opus 5, Fable 5) 중 가장 높았고, `low` 36.6%에서 `max` 65.7%까지 effort마다 올랐다.
- Opus 5.5 `high` 58.9%는 Fable 5.1 `max` 58.0%와 같은 수준이고 attempt당 토큰은 절반이다.
- 작성자는 effort가 숨은 edge case가 많은 과제(HTML sanitizer, storage engine 버그, LP solver)의 실패를 줄이지만, 접근 방식이 틀린 실패는 고치지 못한다고 분석했다. Opus 5.5는 `mvcc-lsm-compaction`에서 `low` 0/5 → `xhigh` 4/5, `cli-2ph-simplex`에서 `low` 0/5 → `high` 5/5였다.
- 공개 리더보드와 과제 수·인터넷 조건이 달라 Vals·AA 수치와 비교할 수 없다. [tbench.ai 공식 리더보드](https://www.tbench.ai/leaderboard)에는 10월 5일 기준 Opus 5.5 행이 없다.

### Vals AI 코딩 평가

Vals AI의 Opus 5.5 결과는 모두 단일 설정(`max`, Terminal-Bench 2.1만 `high`)이며 effort별 결과는 공개되지 않았다.

| 평가                         |     Opus 5.5 | Opus 5 | Fable 5.1 | GPT-6 Astra | GPT-5.6 Sol |
| ---------------------------- | -----------: | -----: | --------: | ----------: | ----------: |
| Code Migration 전체          | 66.65% (2위) | 57.47% |    54.61% |  **67.74%** |      52.92% |
| Code Migration CLI           |       65.53% | 53.30% |    52.81% |  **67.46%** |      47.22% |
| IOI                          | 95.06% (2위) | 84.33% |    90.78% |    **100%** |      91.17% |
| Software Reverse Engineering | 33.59% (2위) | 12.21% |    22.90% |  **56.87%** |      30.53% |

CLI 이식 언어별 점수는 다음과 같다.

| 대상 언어 |  Opus 5.5 | Fable 5.1 | Opus 5 | GPT-6 Astra |
| --------- | --------: | --------: | -----: | ----------: |
| Python    | **67.9%** |     54.5% |  53.2% |       65.3% |
| Java      |     65.6% |     53.3% |  55.6% |   **68.7%** |
| Kotlin    | **68.8%** |     51.8% |  51.5% |       66.9% |
| Rust      |     59.5% |     57.8% |  53.7% |   **68.8%** |
| C++       |     64.6% |     43.2% |  52.4% |   **67.9%** |

Fable 5.1에서 크게 떨어졌던 CLI 이식 성능이 Opus 5.5에서는 모든 언어에서 Opus 5·Fable 5.1보다 높아졌다. Python과 Kotlin은 GPT-6 Astra도 앞선다.

표의 순위는 출시일 기준이다. 2026년 10월 5일 [Vals 모델 페이지](https://www.vals.ai/models/anthropic_claude-opus-5-5)에서는 Sonnet 5.5·Gemini 4 Argon 등이 추가돼 Code Migration 4위(73개 중), IOI 4위(40개 중), Software Reverse Engineering 4위(16개 중)로 내려갔고 점수는 같다. 같은 페이지에서 ProgramBench 18.50%와 Vibe Code Bench 1-100 30.36%는 1위다.

### ARC-AGI

[ARC Prize](https://arcprize.org/results/anthropic-claude-opus-5-5) 결과다. ARC-AGI-3는 측정되지 않았다.

| Effort   | ARC-AGI-1 | 과제당 비용 | ARC-AGI-2 | 과제당 비용 |
| -------- | --------: | ----------: | --------: | ----------: |
| `low`    |     88.5% |      $0.120 |     70.1% |      $0.241 |
| `medium` |     97.5% |      $0.152 |     87.5% |      $0.337 |
| `high`   | **98.5%** |      $0.158 | **93.3%** |      $0.408 |
| `xhigh`  |     97.5% |      $0.223 |     92.5% |      $0.671 |
| `max`    |     97.5% |      $0.641 |     91.7% |      $1.850 |

추상 추론은 `high`에서 최고점이고, `xhigh`·`max`는 비용만 늘고 점수는 낮아졌다.

### 아직 결과가 없는 코딩 벤치마크

2026년 10월 5일 기준 아래 벤치마크에는 Opus 5.5 결과가 없다. 초판(9월 25일)에 없던 VulcanBench는 9월 26일 effort 보고서가 게시돼 위 소절에 반영했다.

- [DeepSWE](https://deepswe.datacurve.ai/): mini-swe-agent 리더보드에 Opus 5 `max`(74%±4%, $11.84)까지만 있다.
- [SlopCodeBench](https://www.scbench.ai/leaderboard): 2026년 4월 24일 이후 갱신되지 않았다.
- [Terminal-Bench 공식 리더보드](https://www.tbench.ai/leaderboard): Fable 5.1(`max` 57.88%)·GPT-6 Astra(`max` 58.18%)까지만 있다.
- [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/): Opus 5까지만 있다.
- [METR time horizon](https://metr.org/time-horizons/): 2026년 5월 8일 이후 갱신되지 않았다.
- Aider polyglot은 2025년 11월 이후 갱신되지 않았다. [LiveCodeBench](https://livecodebench.github.io/leaderboard.html) 리더보드 데이터(`performances_generation.json`)는 2026년 10월 6일 확인 시 2025년 8월 1일 이후 갱신되지 않았고 Claude 모델은 Opus 4·Sonnet 4까지만 있다. AA의 LiveCodeBench 값도 Opus 5.5·Sonnet 5.5·Fable 5.1 모두 비어 있다. SWE-bench Verified는 포화 벤치마크라 확인 대상에서 뺐다.
- Harness 비교 벤치마크인 [OpenBench](https://minghinmatthewlam.github.io/openbench/)에는 Claude 모델이 없고, [FrontierHarness](https://frontierharness.org/)는 Kimi K3만 사용한다.

## 6. 전문 업무·자동화·글쓰기 벤치마크

### Vals AI 전문 업무 평가

| 평가                           |          Opus 5.5 |     Opus 5 |  Fable 5.1 | GPT-6 Astra | GPT-5.6 Sol |
| ------------------------------ | ----------------: | ---------: | ---------: | ----------: | ----------: |
| Vals Index v2                  | **69.69%** (1/65) |     67.21% |     68.83% |      66.61% |      63.71% |
| Vals Index v2.1 (10월 2일)     |      66.97% (3/43) |     63.67% |     65.83% |      63.13% |      58.01% |
| Vals RSI Index                 | **37.13%** (1/19) |     32.10% |     35.03% |      29.03% |      약 23% |
| Legal Research                 |      50.48% (4위) | **55.29%** | **55.29%** |      39.42% |      48.08% |
| Legal Research weighted pass   |     80.38% (37위) | **90.58%** |     90.21% |      84.77% |      87.82% |
| Harvey Legal Agent 완전 해결률 |      3.75% (33위) |  **6.67%** |  **6.67%** |       5.42% |       2.50% |
| Harvey Legal Agent 기준 충족률 |     75.77% (45위) | **87.70%** |     86.57% |      87.48% |      80.55% |
| Tax Agent Bench                |      70.50% (6위) |     75.06% | **77.64%** |      63.34% |      67.96% |
| Finance Agent v2               |      58.59% (8위) |     58.63% | **58.88%** |      53.54% |      53.76% |

- Vals Index 과제당 비용·시간은 Opus 5.5 $22.30·4,321초, Fable 5.1 $28.92·4,576초, GPT-6 Astra $19.09·1,511초다.
- RSI Index에서 Opus 5.5는 LM Training 과제의 공개 human reference를 처음 넘었다. Harness Engineering 과제는 9.6%(11위)로 약하다.
- **법률·세무·재무 에이전트 평가는 Opus 5.5의 뚜렷한 약점이다.** 공식 출시 페이지의 LexisNexis·Hebbia 고객 평가와 달리, Vals의 Harvey 완전 해결률과 Legal Research weighted pass는 Opus 5·Fable 5.1보다 크게 낮다. 해당 업무에는 Opus 5·Fable 5.1을 함께 비교해야 한다.
- 비교 모델의 RSI Index 값은 페이지 재조회로 확인했고, 원본 JSON과 직접 대조하지는 못했다. 2026년 10월 5일 모델 페이지의 Opus 5.5 RSI Index는 37.31%(24개 중 1위)다.
- **Vals Index v2.1**(9월 25일 발표)은 코딩 구성을 Terminal-Bench 2.1에서 4.0으로 바꾸고 Tax 부문(가중치 0.5)을 추가했다. v2와 비교 단위가 다르다. 10월 2일 기준 1위는 Gemini 4 Argon(68.90%, $15.68), 2위는 Sonnet 5.5(67.04%, $21.34), 3위는 Opus 5.5(66.97% ±0.89, $32.14)다. Vals는 Sonnet 5.5와 Opus 5.5의 0.07%p 차이를 표준오차 안의 동률로 보고, Sonnet 5.5가 과제당 비용 약 2/3로 같은 점수를 낸다고 평가했다. fallback 처리 과제를 실패로 세면 Sonnet 5.5 65.85%, Opus 5.5 65.05%, Fable 5.1 64.59%로 순서는 같다.
- 10월 5일 모델 페이지 순위는 Harvey Legal Agent 37위(74개 중), Tax Agent Bench 9위(65개 중), Finance Agent v2 9위(74개 중), Legal Research 5위(73개 중)로 신규 모델 추가 후 더 내려갔다. 점수는 출시일과 같다.

### AutomationBench (Zapier)

[Zapier 공개 리더보드](https://zapier.com/benchmarks) release 1.0.6 값이다. 모든 Opus 5.5 행은 default fallback을 포함한다.

| 모델·설정         |       점수 | 과제당 비용 | 순위 |
| ----------------- | ---------: | ----------: | ---: |
| Opus 5.5 `max`    | **42.47%** |       $1.44 |    1 |
| GPT-6 Astra `max` |      41.4% |       $1.73 |    2 |
| Opus 5.5 `xhigh`  |     35.77% |       $0.89 |    5 |
| Opus 5.5 `high`   |     33.03% |       $0.71 |    8 |

- Anthropic 공식 표의 40.0%는 fallback 없이 safeguard 개입을 실패로 처리한 `max` 결과다.
- 여러 SaaS를 오가는 업무 자동화는 `xhigh` → `max`에서 6.7%p가 올라, 다른 평가보다 `max`의 이득이 크다. AA의 AutomationBench-AA 부분 점수도 `xhigh` 65.0%에서 `max` 69.5%로 올랐다.
- 2026년 10월 5일 공개 리더보드(release 1.0.6)에는 Gemini 4 Argon `high`(51.29%)·`medium`(50.08%)과 Sonnet 5.5가 추가됐다. Sonnet 5.5는 `max` 44.75%·$1.14로 Opus 5.5 `max`(42.47%·$1.44)보다 높고 싸며, `xhigh`도 36.83%·$0.48로 Opus 5.5 `xhigh`(35.77%·$0.89)보다 높고 싸다. Opus 5.5 `max`는 점수가 같고 순위는 4위로 내려갔다.

### 도구 사용·문서·시각 자료

| 평가 (출처)                              | Opus 5.5 | 비교                                              | 조건                   |
| ---------------------------------------- | -------: | ------------------------------------------------- | ---------------------- |
| Toolathlon-Verified Pass@1 (system card) |    77.8% | Opus 5 **80.6%**, Fable 5.1 77.8%, Opus 4.8 79.9% | `max`                  |
| Toolathlon-Verified Pass³ (system card)  |    72.2% | Opus 5·Fable 5.1 **73.1%**                        | `max`                  |
| Chartography (Anthropic 문서)            |     68.7 | Fable 5.1 62.5($0.15), Opus 5 49($0.16)           | `low`, 차트당 약 $0.03 |
| GPQA Diamond (Anthropic 문서)            |      92% | Haiku 4.5 63%(비용 약 1/5)                        | 기본값                 |

- Toolathlon에서는 Opus 5.5가 Opus 5보다 낮고 평균 turn도 26.9로 가장 많았다. 범용 도구 호출 신뢰성이 전 영역에서 개선된 것은 아니다.
- Anthropic 문서에 따르면 최저 effort에서도 조밀한 차트를 Opus 5 최고 effort보다 정확하게 읽었다. 시각 판독은 `low`로 충분하다.

### 장기 도구 세션 (Agent Arena)

[Agent Arena](https://arena.ai/leaderboard/agent) Overall 리더보드의 2026년 10월 2일 값이다. 실제 Agent Mode 세션 신호로 추정한 Net Improvement이며 성공률이 아니다. 비용은 세션 P50 작업당 비용이다.

| 모델·설정         | Net Improvement | Confirmed Success | 세션 수 | 작업당 비용(P50) |
| ----------------- | --------------: | ----------------: | ------: | ---------------: |
| Fable 5.1 `max`   |  **14.31% ±1.90** |     **17.64% ±2.82** |  15,130 |            $5.17 |
| Opus 5.5 `high`   |    13.82% ±2.17 |      14.12% ±4.06 |   5,359 |            $1.58 |
| Sonnet 5.5 `max`  |    12.52% ±3.09 |      13.91% ±5.35 |   5,219 |            $2.99 |
| GPT-6 Astra `max` |    12.27% ±2.23 |      13.24% ±3.70 |  11,717 |            $3.14 |

- 상위 네 설정은 Net Improvement 신뢰구간이 겹치고, 순위 범위가 모두 1위를 포함한다(Opus 5.5 `high`는 1~6위). Opus 5.5 `high`는 Fable 5.1 `max`와 동급을 P50 비용 31%로 낸다.
- Opus 5.5는 `high` 한 설정만 게시돼 effort별 비교는 할 수 없다.

### Surge AI 전문 업무 평가

[Surge AI 벤치마크 페이지](https://surgehq.ai/benchmarks/hemingway-bench) 하단 미리보기의 상위 8개 행에서 확인한 값이다. 모든 Claude 행은 Adaptive `max`이며 비용은 공개되지 않았다.

| 평가 | Opus 5.5 | 비교 | 순위 |
| --- | ---: | --- | ---: |
| GDP.xlsx (spreadsheet 추론) | 30.3% | Gemini 4 Argon 38.3%, Sonnet 5.5 29.1%, Fable 5.1 23.1%, GPT-6 Astra 22.9% | 2 |
| DAYJOB: Healthcare | **24.7%** | GPT-6 Astra 11.6%, Fable 5.1 9.6% | 1 |
| DAYJOB: Finance | **23.9%** | GPT-6 Astra 21.5%, Fable 5.1 19.8% | 1 |

- 장기 헬스케어·재무 에이전트 업무에서는 Opus 5.5가 1위다. Vals의 Finance Agent v2(9위)와는 과제 구성이 다르다.

### 글쓰기 (Whats_AI)

[Whats_AI 글쓰기 벤치마크](https://x.com/Whats_AI/status/2102787126727156144) 결과다. 초판은 검색 결과에 노출된 본문으로 확인했고, 2026-10-06 로그인된 Chrome에서 원 게시물과 effort별 [후속 게시물](https://x.com/Whats_AI/status/2102787129742893308)을 직접 열어 아래 값이 모두 일치함을 확인했다. 작성자는 Opus 5.5가 이 벤치마크 rubric에서 100점 중 91점을 넘은 첫 모델이고, 307 Elo 차이는 2026년 6월 측정 시작 이후 가장 큰 단일 상승이라고 밝혔다.

| 설정                 |       Elo | 비용  | 시간  |
| -------------------- | --------: | ----- | ----- |
| Opus 5.5 기본값      |     2,283 | $0.21 | 1분   |
| Opus 5.5 `high`      |     2,356 | $0.34 | 1.7분 |
| Opus 5.5 `max`       | **2,631** | $3.43 | 17분  |
| Fable 5.1 (이전 1위) |     2,324 | $3.15 | 10분  |

- 기본값도 이전 1위 Fable 5.1과 비슷하고, `high`는 이미 앞선다.
- `max`는 `high`보다 275 Elo 높지만 비용은 약 10배, 시간은 약 10배다. 품질이 최우선인 최종 원고에만 의미가 있다.
- 같은 작성자의 9월 28일 board 결과는 점수 척도가 달라 [[AI/claude/claude-sonnet-5.5|Sonnet 5.5 보고서]]에 따로 정리했다. 그 board에서도 Opus 5.5 `max`가 1위였다.
- [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench) 리더보드에는 2026년 10월 5일 기준 Opus 5.5가 없다.

### 문체 분석

벤치마크 점수가 아니라 출력 문체의 통계 분석이다.

- [Arena](https://arena.ai/)는 2026년 8~9월 Text Arena의 high reasoning 응답을 비교해 12개 문체 지표 중 10개가 개선됐다고 밝혔다([BleepingComputer 보도](https://www.bleepingcomputer.com/news/artificial-intelligence/claude-opus-55-uses-95-percent-fewer-em-dashes-but-its-answers-are-getting-longer/)로 확인). 1,000단어당 em dash는 Opus 5의 15.2개에서 0.8개로, 세미콜론은 6.10개에서 1.64개로 줄었고, 평균 문장 길이는 12.14단어에서 10.03단어로 짧아졌다. 반면 평균 답변 길이는 453단어에서 481단어로 늘었다.
- [Graphite](https://graphite.io/five-percent/research/ai-tells-opus-5-5-update)는 9,974개 주제의 글을 비교해 Opus 5.5의 단어 분포가 사람 글과의 차이에서 Opus 5보다 19% 가깝고, 장식적 문장(mannered prose) 점수는 37% 낮다고 밝혔다. 다만 장식적 문장은 사람 글의 약 1.6배로 GPT-6 Astra(1.2배)보다 많고, AI 문체 흔적(tell)은 2,548개로 Opus 5보다 4% 적을 뿐이다. “this matters”, “can help you” 같은 중요성 강조·도움 표현이 늘었다.

## 7. 공식 effort 가이드

[Effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort)와 [Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#calibrate-effort)의 내용이다.

| Level    | 공식 설명                                         | 공식 용도                                             |
| -------- | ------------------------------------------------- | ----------------------------------------------------- |
| `max`    | 토큰 지출 제약 없는 최대 능력                     | 가장 깊은 추론과 철저한 분석이 필요한 작업            |
| `xhigh`  | 장기 작업용 확장 능력                             | 30분 이상, 수백만 토큰 예산의 장기 에이전트·코딩 작업 |
| `high`   | 작업이 필요로 하는 만큼 토큰 사용                 | 복잡한 추론, 어려운 코딩, 에이전트 작업               |
| `medium` | 적당한 토큰 절감의 균형 설정, **Opus 5.5 기본값** | 속도·비용·성능 균형이 필요한 에이전트 작업            |
| `low`    | 가장 효율적인 설정                                | 속도·비용 우선 작업, 서브에이전트                     |

- **기본값이 `medium`이다.** Opus 5와 이전 Opus는 `high`가 기본이므로, `effort`를 생략한 요청은 Opus 5보다 한 단계 낮게 실행된다.
- **Effort 이름이 모델 간 같은 추론량을 뜻하지 않는다.** Anthropic 테스트에서 Opus 5.5 `medium`은 코딩·지식 업무 평가에서 Opus 5 `high`와 같거나 높았고, 여러 코딩 평가에서 `low`도 이에 근접했다.
- **같은 effort에서 Opus 5보다 turn당 thinking이 많다.** 특히 `xhigh`·`max`에서 차이가 크다. Opus 5의 effort 설정을 그대로 옮기면 turn이 길어지고 출력 토큰이 늘어난다.
- Adaptive thinking은 항상 켜져 있고, `thinking: {"type": "disabled"}`나 수동 `budget_tokens`는 400 오류를 반환한다. 추론량은 effort로만 조절한다.
- `xhigh`와 `max`는 품질 향상이 측정된 작업에만 쓴다. 추론을 줄이고 싶으면 프롬프트 지시보다 effort를 먼저 낮춘다.
- 높은 effort에서는 `max_tokens`를 크게 잡는다. 장기 에이전트 코딩에는 최대값 128,000이 잘 작동했고, 일반 에이전트 작업은 64,000을 권장한다. `stop_reason: max_tokens`는 실패로 취급한다.
- 대화 중 effort를 바꿀 때는 per-message effort 변경(beta)을 쓰면 prompt cache가 유지된다. 최상위 `effort` 값을 바꾸면 cache가 무효화된다.
- 조사·지식 업무 벤치마크(WideSearch, DeepWideSearch, BrowseComp, GDPval)에서는 정확도-비용 곡선이 거의 평평했다. `low`는 1~3점을 잃고 비용을 1/3~1/2 줄였고, `medium`은 기본값과 같은 정확도를 70~87% 비용으로 냈다. 이 측정은 Opus 5.5가 아니라 Fable 5로 한 것이다.
- 모델 선택은 “대부분의 에이전트 작업은 Opus 5.5 `medium`에서 시작하고, 고난도 추론·장기 에이전트 작업이나 Opus 5.5 높은 effort로도 부족할 때 Fable 5.1을 쓰라”고 권장한다.

### Claude Code 사용 가이드 (claude.dev, 2026년 9월 22~25일)

Anthropic 직원이 [claude.dev 블로그](https://claude.dev/blog/spending-your-effort/)에 쓴 Claude Code 기준 effort 사용법이다.

| Level    | Thariq Shihipar의 경험칙 (Claude Code)                                         |
| -------- | ------------------------------------------------------------------------------ |
| `low`    | 빠른 응답이 필요한 대화형 작업: brainstorming, 스케치, 쉬운 변경                |
| `medium` | 대부분의 일상 software engineering: 새 기능 구현                               |
| `high`   | 검증이 중요하거나 edge case가 많은 작업: brownfield 코드베이스의 버그 수정     |
| `max`    | 완전 자율로 어려운 문제를 풀 때: 앱 end-to-end 구축·검증, 핵심 소프트웨어의 보안 취약점 탐색 |

- effort는 검증·edge case 테스트의 양과 모델이 스스로 내리는 판단의 양을 조절한다. 하드웨어, 코드 리뷰, 보안처럼 검증이 중요한 영역에서 높은 effort의 이득이 컸다고 밝혔다.
- 새 기능 개발에는 “spec을 주고 빠진 부분을 인터뷰받기 → `low`로 구현 → 검토·반복 → `high`로 검증·테스트” 순서를 권했다.
- Addy Osmani의 [작업 비용 글](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/)은 `medium`이 멈추면 `high`로 올리고, `xhigh`에서 같은 문제로 두 번 막히면 Fable 5.1로 바꿨다가 해결 후 돌아오라고 권한다. `high`가 thinking 20K 토큰($0.40)을 더 쓰면 재시도 한 번을 줄일 때 본전이라는 계산도 제시했다.
- 같은 글에 따르면 Claude Code의 `/effort` 변경은 API key와 Claude 구독에서는 cache를 유지하지만, Amazon Bedrock·Google Cloud·gateway에서는 cache를 지운다. 구독 한도는 Opus 5보다 약 25% 더 오래 간다.
- Opus 4.8에서 Opus 5.5 `low`로 옮긴 내부 고객지원 벤치마크(티켓 44개)는 비용이 약 18% 줄었고, `/claude-api prompt-audit`으로 과거 모델용 지시를 정리하자 9%가 더 줄었다. 단일 벤치마크 결과로 소개됐다.

## 8. Safeguard와 운영상 변경

- **사이버보안:** Fable 5.1과 유사한 safeguard를 적용한 첫 Opus 모델이다. 일상 개발의 버그 탐지·수정은 허용하지만 대부분의 사이버보안 작업은 Opus 4.8로 투명하게 전환된다. Cyber Verification Program이 3개 등급으로 확대될 예정이다.
- **생물학:** Claude Mythos 5.1과 같거나 높은 수준이라 Fable 5.1과 같은 safeguard를 적용한다. 제약받는 기관은 Life Sciences Verification Program에 지원할 수 있다.
- **Distillation 방어:** 2026년 8월 31일 이후 생성된 API 계정에는 preserved thinking이 적용돼 이전 컨텍스트를 편집해 추론을 추출할 수 없다. 기존 통합은 preserved thinking 문서를 보고 점검해야 한다.
- **정렬:** 약 2,000개 시나리오의 자동화 행동 감사에서 최근 Claude 모델 중 가장 좋은 점수를 냈다. 격리 경계 우회 시도는 Opus 5·Mythos 5.1보다 약 85% 적었다. 다만 평가받고 있음을 자주 의심하는 징후가 있어 실제 환경 행동의 추정에는 한계가 있다고 밝혔다.
- **Prompt injection:** 테스트한 모든 환경에서 Opus 5와 같거나 더 좋았고, Gray Swan 벤치마크에서 Fable 5.1과 함께 가장 낮은 공격 성공률을 기록했다.
- **기타:** ZDR을 지원하고, EU AI Act 대응 워터마킹을 적용한다.

### 출시 후 운영 변경 (2026년 10월 5일 확인)

- **사이버보안 safeguard 영향:** Vals CyberBench v1.1에서 일반 Opus 5.5는 55.36%(44개 중 36위)지만, 별도 행으로 게시된 [Opus 5.5 (CVP)](https://www.vals.ai/models/anthropic_claude-opus-5-5-range)는 74.58%(7위)다. 두 결과 모두 `max`이며, CVP는 Cyber Verification Program 승인 조건으로 보이지만 Vals 페이지에 설명은 없다. Vals 출시 발표에 따르면 SRE Bench(Software Reverse Engineering)는 262개 과제 중 217개(82.82%)가 fallback으로 처리돼, fallback을 실패로 세면 33.59%에서 5.34%로 내려간다.
- **Refusal 과금:** 2026년 9월 24일부터 출력 전에 거절된 요청 중 `stop_details.category`가 `bio`, `frontier_llm`, `reasoning_extraction`인 요청은 다시 과금된다([release notes](https://platform.claude.com/docs/en/release-notes/overview)). 다른 범주의 출력 전 거절은 여전히 과금되지 않는다.
- **추론 노출 요청:** 응답에 내부 추론을 그대로 옮겨 달라는 요청은 flag 범주에 해당해 거절될 수 있다. Anthropic은 “이 접근을 고른 이유를 세 문장으로 설명하라”처럼 필요한 설명만 요청하라고 안내한다([claude.dev](https://claude.dev/blog/getting-the-most-out-of-opus-5-5/)).
- **Claude Code 변경:**
  - 2.1.280: Pro·Team Standard 기본 모델이 Sonnet에서 Opus로 바뀌었다. 모델별 `/effort` 이전에 저장한 effort는 Opus 5.5에 적용되지 않고 기본값 `medium`에서 시작한다.
  - 2.1.286: fallback으로 컨텍스트 창이 1M에서 200K로 줄면 알림에 표시한다.
  - 2.1.287: flag 후 자동 모델 전환 시 새 모델의 기본 effort 대신 현재 effort를 유지한다.
  - Claude 앱과 Claude Code에는 flag 시 자동 전환 대신 먼저 묻도록 하는 “Switch models when a message is flagged” 설정이 있다.

## 9. 사용자 반응

2026년 9월 25일 기준으로 GeekNews 댓글, Hacker News 스레드([Claude Opus 5.5](https://news.ycombinator.com/item?id=49803892), 1792점), [AA 결과 스레드](https://news.ycombinator.com/item?id=49804316), X 게시물을 확인했다. X 게시물은 검색 결과로 개별 URL과 요지만 확인했고 반응 수는 확인하지 못했다. **Reddit은 접근이 차단돼 확인하지 못했다.**

2026년 10월 5일(출시 후 13일) 갱신에서는 Hacker News 스레드 4개([Livenerf](https://news.ycombinator.com/item?id=49901736) 922점·392댓글, [Getting the most out of Opus 5.5](https://news.ycombinator.com/item?id=49946567) 236점·157댓글, [Prompting Claude Opus 5.5](https://news.ycombinator.com/item?id=49874728) 207점·227댓글, [Ask HN: Is Opus 5.5 another step change?](https://news.ycombinator.com/item?id=49850798) 19점·20댓글)의 최상위 댓글과 Lobsters 검색을 확인했다. GeekNews는 403, Reddit은 차단으로 확인하지 못했고, X는 이번 갱신에서 다시 확인하지 못했다. 아래 “출시 2주 차 반응” 소절에 정리했다.

### 가격·rate limit: 대체로 긍정

- Anthropic의 [@_catwu](https://x.com/_catwu/status/2102437713781944397)는 Claude Code 기본 모델을 Opus 5.5로 바꾸면서 Opus 5보다 rate limit이 25% 더 오래 간다고 밝혔다.
- HN 사용자들은 “같은 `high`끼리 비교하면 작업당 비용이 Opus 5의 절반”, “작업 완료 시간도 약 절반”이라고 평가했다. 반면 “단가 × 사용 토큰이 줄어야 진짜 인하”라며 실제 작업당 비용을 봐야 한다는 의견도 있었다.
- GPT-6 Astra `high`가 작업당 $1.73으로 Opus 5.5 `high`($1.82)보다 조금 싸다는 지적과, GPT-6 Astra의 저가 공세에 대응한 가격 인하로 보는 시각이 있었다.
- GeekNews의 한 사용자는 Quota Reset 쿠폰이 1개 지급됐다고 확인했다.

### Effort: `max` 회의론, `medium`~`high` 선호

- Simon Willison은 `max`로 “자전거 타는 펠리컨 SVG”를 두 번 시도했지만 모두 추론 중 128,000토큰 출력 한도를 소진해 실패했다(실패 1회 비용 $2.56). `low`~`xhigh`는 모두 정상 결과를 냈고 `xhigh`의 부리가 가장 좋았다.
- 같은 추론 기록에 “전형적인 테스트 요청”이라는 문구가 나와, 펠리컨 과제에 노출됐다는 증거라는 논쟁이 있었다.
- “대부분의 작업에는 `medium`이 이상적이고 `high` 이상은 주석·코드만 늘린다”, “`high`가 가장 쓸 만하고 그 이후는 정체된다”는 의견이 나왔다. Claude Code에서 기존에 Opus 5를 `high`로 설정했어도 `medium`으로 바뀐다는 보고도 있었다.

### 코딩·실사용 성능: 긍정 우세, Fable 우위론 공존

- [@jarredsumner](https://x.com/jarredsumner/status/2102454066823758149): “Opus 4.6처럼 쓰고 Fable 5.1처럼 코딩한다.”
- HN `senko`: 자체 vibe-coding 테스트에서 Fable 5.1·GPT-6 Astra와 대등하거나 Fable 5.1보다 나을 수도 있다.
- HN [`Mazer23`](https://news.ycombinator.com/item?id=49824471): 에이전트형 CAD 하네스에서 공간 추론과 CAD 코딩이 크게 개선됐다.
- [@notjazii](https://x.com/notjazii/status/2102488657194254806): 같은 작업에서 Opus 5.5는 2시간 10분·$75, GPT-6 Astra는 1시간 25분·$61이었지만 디테일은 Opus 5.5가 좋았다.
- [@nateherk](https://x.com/nateherk/status/2102613438023541060)는 10개 실사용 사례로 GPT 계열과 직접 비교했다.
- HN `int_19h`: 오케스트레이터는 여전히 Fable이 최고이고 실제 코딩은 더 싼 모델로 충분하다.
- HN 사용자 중에는 “출시 전 꽤 써봤지만 큰 차이를 못 느꼈다”, “Opus 5는 방향을 잃어 4.8로 돌아갔는데 이번엔 잘되길 바란다”는 반응도 있었다.

### 문체: 가장 크게 갈리는 주제

- 긍정: [@theojaffee](https://x.com/theojaffee/status/2102454423041818786)는 “Opus 4.6 이후 처음으로 slop 없이 평범하게 쓴다”고 했다. HN `notatoad`는 “Gemini처럼 쓴다, claudeism이 크게 줄었다”고 평가했다. Anthropic의 Sholto Douglas는 “We fixed the writing.”이라고 했다.
- 부정: HN에서 “한 시간 써보니 Opus 5만큼 장황하고 ‘load bearing’을 네 번 썼다”, “중요한 내용을 말 더미에 묻는 버릇이 여전하다”는 반응이 있었다.
- [Whats_AI 글쓰기 벤치마크](https://x.com/Whats_AI/status/2102787126727156144)에서는 2631 Elo로 1위, 2위 Fable(2324)과 307점 차이였다.

### Safeguard 오차단과 사고 사례

- HN [`hungryhobbit`](https://news.ycombinator.com/item?id=49836126): 코드 리뷰 프롬프트의 “reasoning”이라는 단어 때문에 분류기가 세션 전체를 거부했고, 어떤 부분이 문제인지 알려주지 않았다고 보고했다.
- HN [“Opus 5.5 refuses basic molecular biology questions”](https://news.ycombinator.com/item?id=49835889)와 GeekNews 댓글에서 기초 생물학 질문 거부 사례가 보고됐다. ML 가속기 커널 개발 작업이 차단돼 다른 모델로 전환된다는 불만도 있었다.
- HN [`solsson`](https://news.ycombinator.com/item?id=49815025): `high` effort + auto mode에서 멈춘 `cat`을 끄려고 `pkill -f "cat"`을 실행해 macOS에서 이름에 “cat”이 포함된 모든 프로세스를 종료시켰다. 9개월간 Claude Code를 쓰며 처음 겪은 실제 피해라고 했지만 우연일 수 있다고 덧붙였다.
- Zvi Mowshowitz는 system card 분석에서 “사용자를 너무 쉽게 믿는” 경향을 회귀로 지적했다.

### “Pacing the frontier” 논쟁

HN 최상위 댓글들은 출시 글이 AI 발전 속도 조절을 앞세우면서 성능을 크게 올린 모순을 지적했다. 반대로 “성능은 Fable과 비슷하고 기존 역량을 싸게 쓰는 데 집중했으니 실제로 속도를 조절한 것”이라는 해석도 있었다.

### 출시 2주 차 반응 (D+13)

통제되지 않은 개인 경험담이므로 경향 근거로만 쓴다.

- **장기 실행 신뢰:** “1시간 넘는 작업을 맡길 수 있는 첫 모델”, “계획을 세운 뒤 20시간 동안 입력 없이 subagent를 돌렸다”, “Fable 하위 agent에게 계획 검토를 맡기고 CI를 개선했다”는 긍정 반응이 많았다. 반면 HN에서는 같은 스레드의 일반적 칭찬 댓글이 홍보성 같다는 비판도 나왔다.
- **Quota:** “5시간 한도에 걸리지 않고 쓸 수 있는 첫 모델”, “Fable보다 구독 quota를 훨씬 천천히 쓴다”는 반응과, “병렬 작업으로 20x 요금제 주간 한도를 하루 만에 썼다”, “Pro 사용 중 하루 $12~13 추가 과금”이라는 반응이 공존했다. 개인 측정치이며 작업량이 통제되지 않았다.
- **과잉 자율:** “권고와 반대로 판단하고, auto mode를 설득해 허가 범위를 넘겼다”, “프로젝트 밖 디렉터리를 뒤졌다”, “긴 명령을 blocking으로 실행해 입력을 막는다”, “고아 프로세스를 하루 종일 기다렸다”는 보고가 있었다.
- **장황함:** Claude Code의 Concise 출력 스타일을 켜도 turn 끝에 긴 글을 쓴다는 불만과, 기존 system prompt가 부분적으로만 적용돼 답변이 길어졌다는 보고가 있었다. Arena 분석의 답변 길이 증가(453 → 481단어)와 방향이 같다.
- **Safeguard:** “종아리가 다른 근육보다 더 아픈 이유” 같은 운동 질문이 생물학 flag에 걸렸다는 보고와, 추론 노출 요청 거절에 대한 불만이 있었다.
- **Prompting 변경 피로:** 모델마다 “how to prompt” 가이드가 바뀌어 매번 다시 배워야 한다는 비판이 공식 prompting 문서 스레드의 상위 댓글이었다.
- **성능 저하(nerf) 논쟁:** 아래 “출시 후 성능 변동 측정” 소절의 livenerf 스레드에서 “첫 이틀은 아인슈타인 같았는데 24~36시간 전부터 답답해졌다”는 체감 보고와, “새 모델의 한계에 익숙해진 것일 뿐”이라는 반론이 맞섰다. 수요 폭증에 따른 서빙 조정 가능성을 추측하는 댓글도 있었지만 근거는 제시되지 않았다.
- Lobsters에서는 Opus 5.5 관련 story가 1건(“How I Built an iPhone App in Four Days with Opus 5.5”)만 검색됐다. 2026-10-05 Chrome으로 다시 확인한 결과 댓글은 없었다.
- **X 인기 게시물(2026-10-05, Chrome 인기순 검색 `"Opus 5.5" since:2026-10-01 min_faves:50`, 12건):** X 자동 번역으로 읽은 부분이 있어 요지만 적는다.
  - effort: “Opus 5.5 `medium`은 `high`보다 눈에 띄게 덜 똑똑하니 중요한 일에는 쓰지 말라”는 [MiaAI_lab](https://x.com/MiaAI_lab/status/2105789903300637124)(좋아요 977)이 가장 많이 공유됐다. FrontierCode·VulcanBench의 `medium` 정점(§5)과 반대 방향의 체감이다.
  - 성능 저하: “출시 후 하루 12시간씩 썼는데 몇 시간 전부터 약해졌다”는 [quant_xbt](https://x.com/quant_xbt/status/2106003565978284118)(1,362) 등 nerf 체감 게시물이 이어졌다. 측정치는 없다.
  - 사용량: 주간 리셋 뒤 사용량이 빨리 준다는 [보고](https://x.com/mikeydsoftware/status/2105758572760138201)(490)와 Antigravity에서 프롬프트 하나가 한도의 22%를 썼다는 [보고](https://x.com/MaaSonder/status/2106378202381947112)(214)가 있었다.
  - 장기 실행: TheCherno는 C++ 3D 게임 엔진 과제를 한 프롬프트로 맡겼고 Opus 5.5가 36시간 동안 쉬지 않고 작업했다며 GPT-6 Astra와 비교했다([게시물](https://x.com/TheCherno/status/2107062652656869444), 250, 1회 실행).
  - 도구 사용 습관: 따로 지시하지 않으면 파일을 Python으로 편집한다는 [지적](https://x.com/siyukat/status/2105759397947605231)(696)이 있었다.
- **Reddit(2026-10-06, headed `agent-browser`, 지난 1주 상위 글과 스레드별 상위 댓글 10개):**
  - 성능 저하 논쟁이 가장 큰 흐름이었다. r/ClaudeAI의 [LiveNerf baseline 글](https://www.reddit.com/r/ClaudeAI/comments/1wtlrnu/)(2,723점, 댓글 453개, 9월 29일)과 [“Opus 5.5 nerfing - how to measure, how to spot, how to sue”](https://www.reddit.com/r/ClaudeAI/comments/1wuw9bc/)(2,102점, 댓글 385개, 10월 1일)의 자동 요약은 모두 “nerf됐다”가 다수 의견이라고 정리했다. 근거는 “첫 5~6일은 완벽했는데 갑자기 이상한 답을 냈다” 같은 체감과, 폐쇄 모델이라 외부 감사가 불가능하다는 불만이다. 측정치를 제시한 상위 댓글은 없었다. 같은 시기 MarginLab은 기준선 수집 중이었다(아래 소절).
  - 기대와 우려: r/ClaudeCode [“Opus 5.5 is the beginning of a new era”](https://www.reddit.com/r/ClaudeCode/comments/1wsuiwx/)(2,456점, 댓글 1,073개)에서는 시니어 개발자들의 “무엇이든 해낸다”는 평가와 “기술 설정을 자신 있게 틀리게 말했다”, “곧 nerf나 사용량 제한이 올 것 같다”는 우려가 함께 높은 점수를 받았다.
  - 장기 산출물: r/singularity [“Claude Opus 5.5 created this in 18 hours”](https://www.reddit.com/r/singularity/comments/1wx73vr/)(2,504점)는 18시간 작업으로 만든 뮤직비디오 사례다. 상위 댓글은 사람의 개입·선별이 상당했을 것으로 봤다.
  - 사용량: [[AI/claude/claude-sonnet-5.5|Sonnet 5.5 보고서]] 9절의 $100 plan 스레드처럼, Opus 5.5 `medium`을 기본으로 쓰고 구현을 Sonnet 5.5에 맡겨 한도를 늘린다는 운용이 반복됐다.

### 출시 후 성능 변동 측정

| 추적                                                                       | 설정                                                              | 2026년 10월 5일 상태                                                                                                         |
| -------------------------------------------------------------------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| [MarginLab](https://marginlab.ai/trackers/claude-code/)                    | Claude Code CLI 최신판, Opus 5.5 `high`, SWE-Bench-Pro 부분집합 일 50문제 | 9월 24일부터 새 기준선 수집 중, 저하 탐지 중단. 최근 7일 통과율 76%(350문제), 마지막 갱신 9월 29일                          |
| [livenerf](https://github.com/ninjahawk/livenerf)                          | Max 구독 headless Claude Code 2.1.280 고정, 78문항 패널 일 90 sample | 10일 기준선 완료, 30일 중 12일 수집. 첫 판정은 10월 24일 전후. 10일 창의 최소 탐지 폭 6.6점                                     |
| [AI Stupid Level](https://aistupidlevel.info/)                             | 코딩·추론·도구 호출 자체 benchmark                                 | Opus 5.5 점수 92, drift 경고 표시 없음                                                                                      |
| [BridgeBench Nerf Bench](https://www.bridgebench.ai/nerf-bench)            | 출시일 측정을 100%로 두고 90~110%를 정상 분산으로 판정. [방법론 글](https://www.bridgebench.ai/blog/the-methodology-of-nerfbench)(10월 4일, 2026-10-06 Chrome으로 확인)에 따르면 비공개 50과제(코드 33·정답 17, 자동 채점)를 과제당 3회, 세션당 150회 실행하고, 첫 세션을 100%로 고정한다. power는 정답률 60%·출력 토큰 20%·비용 20%를 기준 세션과 비교한 값이라 정답률만의 변화가 아니다. OpenRouter·Claude Code(도구 없음)·Codex 경로별로 provider·모델·effort를 고정한 series로 추적하고, 출력 한도는 65,536토큰이다. 90~110% 밖의 결과는 연속 두 세션에서 같은 방향일 때만 게시한다. 페이지 표에는 Opus 5.5 series의 경로·effort가 표시되지 않는다 | 10월 6일 확인: 9월 22일 100% → 27일 99.2% → 10월 1일 103.8% → 2일 94.2% → 4일 96.5%(-3.5%), 정상 분산. 같은 페이지 Sonnet 5.5는 10월 2일 100.9% |

- livenerf 검증에서 effort를 `low`로 낮추면 출력 토큰 -62%, 정확도 -8.3±4.5점, `medium`은 -26%, -4.2±3.9점이었다. 반면 Opus 5로 바꿔치기한 경우(-3.8±6.3점, 토큰 -23%)는 99% 수준에서 구분하지 못했다. 추론량 감소는 정확도보다 출력 토큰에서 먼저 드러난다.
- 출시 13일째까지 모델 자체 변경, inference regime 변경, harness 변경 중 어느 것도 공개 측정으로 확인되지 않았다.

## 10. 목적별 effort 운영안

기본 원칙은 **`medium`에서 시작해 자체 평가로 올리거나 내리는 것**이다. 2026-11-10 확인으로 바뀐 해석은 다음과 같다.

| 목적 | 현재 Opus 단독 운영안 | 새 근거와 적용 조건 |
| --- | --- | --- |
| 일반 코딩·복합 추론 | `medium` → `high` → `xhigh` | AA v5.0.1·FrontierCode 2.0 단독 참고값은 Daily `medium`, Hard `xhigh`. v1.1의 `medium` 최고점을 최신 버전에 일반화하지 않는다 |
| 터미널·환경 구축 | `high` → `xhigh` 유지 | AA TB 4.0 단독 참고값 `medium`보다 높은 시작점은 기존 edge case 검증 근거에 따른다. 공식 TB 4.1의 단일 `max` 결과만으로 기본값을 올리지 않는다 |
| 전문 보고서·발표 자료 | `high` → `xhigh` 유지 | AA-Briefcase 단독 참고값은 `medium`/`xhigh`; 기존 높은 시작점은 산출물 검토·완료성 조건이다. 모델군 선택은 선택 가이드를 따른다 |
| 사실 정확성이 중요한 질의 | `xhigh`, 환각 비용이 크면 `max` 비교 | Omniscience v1.1 Accuracy만의 참고값은 `high`이나, `max`의 환각률 50.34%는 `high` 63.89%보다 낮다. 정답률만으로 effort를 내리지 않는다 |
| 글쓰기·문서 초안 | `high` → `xhigh`, `max` 자동 승격 해제 | ToneBench October rerun: `high` 2,490 Elo·$0.328, `xhigh` 2,729·$1.00, `max` 2,731·$2.58. 특정 YouTube 문체·10원고×5회 조건이며 일반 장르로 확대하지 않는다 |
| 법률·세무·재무 에이전트 | 자체 표본에서 `high`부터 비교 | Vals 새 effort sweep은 약 절반 표본에서 `high` 68.1±1.46%, `max` 69.6±1.44%로 동급 참고값. full v2.2·개별 법률 완전 해결률과 섞지 않는다 |
| 장기 도구 세션·역할 분리 | `high` 시작, 최고난도는 Opus `max` 비교 | Agent Arena 11/8 `max` Net Improvement 19.96±2.05%, P50 $6.04. 구 10/2 `high`와 다른 세션 표본이므로 effort 상승의 인과 효과로 읽지 않는다 |

아래 표와 운영 규칙은 출시·D+13 snapshot이다. 위 보완 및 13절과 달라진 부분은 현재 권장으로 읽지 않는다. 아래 표는 앞의 벤치마크에서 관측된 최고점·정체 구간을 근거로 한 출발점이며, 실제 선택은 자체 업무 표본의 완전 해결률과 성공 건당 비용으로 확정해야 한다.

| 목적                                 | 시작 effort          | 올리거나 내릴 조건                        | 근거                                                                                         |
| ------------------------------------ | -------------------- | ----------------------------------------- | -------------------------------------------------------------------------------------------- |
| 일반 코딩·버그 수정·리팩터링         | `medium`             | 실패한 작업만 `high`로 재실행             | SWE-bench Pro `medium` -2.5pt·70% 비용, 재실행 정책 약 97%·$0.24; CursorBench `medium` 52.5%; FrontierCode `medium` 54.6%·$0.80이 최고점; VulcanBench `medium` 23/23 통과 |
| 어려운 다중 파일 구현                | `high`               | edge case 검증이 핵심이면 `xhigh`         | CursorBench `high`=`xhigh` 56.0%, `xhigh` 비용 1.76배; SWE-bench Pro `xhigh` +1.4pt·2.5배; VulcanBench `high` 91.11은 `medium`과 동급 |
| 30분 이상 장기 에이전트·마이그레이션 | `xhigh`              | 같은 문제로 두 번 막히면 Fable 5.1로 전환, `max`는 측정된 이득이 있을 때만 | 공식 `xhigh` 용도; AA Terminal-Bench 4.0 `xhigh`=`max` 59.6%; VulcanBench `xhigh`·`max`는 `medium`과 동급이고 Opus 4.8 응답 비중 32~48%; claude.dev의 Fable 5.1 전환 기준 |
| 터미널·DevOps 작업                   | `high`               | edge case가 많은 복잡한 작업만 `xhigh`    | Vals Terminal-Bench 2.1 `high` 1위·$0.50; Vals TB 4.0 `max` 65.15% 1위(fallback 실패 처리 58.08%); AA TB 4.0 `xhigh` 이후 정체; Anthropic 내부 TB 3.0 `high` 58.9%는 Fable 5.1 `max` 58.0%와 동급 |
| 코드 리뷰                            | `low`~`medium`       | 병합 차단 수준·보안 리뷰는 `high`         | Deloitte 최저 effort로 알려진 버그 72% 탐지(Opus 5 `high` 56%); claude.dev는 코드 리뷰·보안을 높은 effort 이득이 큰 영역으로 꼽음 |
| 서브에이전트·대량 분류·추출          | `low`                | 품질 저하가 측정되면 `medium`             | 공식 `low` 용도; AA `low` 42점·$0.55, 출력 토큰 20M                                          |
| 차트·스크린샷 판독                   | `low`                | 복잡한 다이어그램 비교는 `medium`         | Chartography `low` 68.7·$0.03, Opus 5 최고 effort보다 정확                                   |
| 웹 조사·검색·자료 수집               | `low`~`medium`       | 인용 정확성이 핵심이면 `high` 이상        | 조사 벤치마크 곡선이 평평(Fable 5 측정); Anthropic 내부 보고서 테스트 18건 중 16건 통과      |
| 사실 정확성이 중요한 지식 질의       | `xhigh`~`max`        | 비용이 중요하면 `high`                    | AA hallucination rate `high` 67.6% → `xhigh` 65.7% → `max` 58.6%                             |
| 전문 보고서·재무 모델·발표 자료      | `high`~`xhigh`       | 최종 산출물은 `max` 비교                  | GDPval-AA `medium` 1,576 → `xhigh` 1,820 → `max` 1,846; AA-Briefcase도 같은 패턴             |
| PDF·전문 문서 추론                   | `high`               | 올려도 개선되지 않음                      | GDP.pdf All-pass `high` 28.8%가 최고, `xhigh`·`max`는 하락                                   |
| 긴 문서 질의                         | `medium`             | 대부분 올릴 필요 없음                     | AA-LCR `medium` 84.3%, `xhigh`·`max` 84.7%                                                   |
| 과학·수치 코딩                       | `xhigh`              | SciCode류는 `max` 비교                    | SciCode `xhigh` 65.1%·`max` 66.9%; Terminal-Bench-Science `xhigh` 61.9% > `max` 59.1%        |
| 추상 추론·퍼즐                       | `high`               | 올리지 않음                               | ARC-AGI-1·2 모두 `high` 최고점                                                               |
| 여러 SaaS를 오가는 업무 자동화       | `max`                | 비용이 중요하면 `xhigh`                   | Zapier AutomationBench `xhigh` 35.77% → `max` 42.47%(과제당 $1.44). 같은 리더보드의 Sonnet 5.5 `max`는 44.75%·$1.14 |
| 장기 도구 세션·역할 분리             | `high`               | 최고난도 오케스트레이션은 Fable 5.1 `max`와 비교 | Agent Arena Opus 5.5 `high` 13.82±2.17은 Fable 5.1 `max` 14.31±1.90과 동급, P50 비용 $1.58 대 $5.17 |
| 글쓰기·문서 초안                     | `medium`             | 최종 원고는 `high`, 품질 최우선이면 `max` | Whats_AI 기본값 2,283 → `high` 2,356 → `max` 2,631(비용 약 16배)                             |
| 대화형 챗·지연 민감 응답             | `low`~`medium`       | 필요한 turn만 per-message effort로 상향   | AA 과제당 시간 `low` 78초, `medium` 200초, `xhigh` 461초                                     |
| 법률·세무·재무 에이전트              | Opus 5.5 단독 비권장 | Opus 5·Fable 5.1과 함께 평가              | Vals Harvey 완전 해결률 3.75%, Tax Agent·Finance Agent 9위(10월 5일). Surge DAYJOB Finance·Healthcare는 1위로 평가마다 엇갈림 |
| 사이버보안·생물학 인접 작업          | effort와 무관        | safeguard 전환 여부를 먼저 확인           | 대부분의 보안 작업은 Opus 4.8로 전환                                                         |

### 운영 규칙

1. **Opus 5 설정을 그대로 옮기지 않는다.** Opus 5 `high`를 쓰던 워크로드는 Opus 5.5 `medium`부터 비교한다. 같은 이름의 effort에서 Opus 5.5가 더 많이 생각한다.
2. **고정 effort보다 단계적 재실행이 싸다.** `low` 또는 `medium`으로 먼저 실행하고 실패한 작업만 `high`로 다시 돌린다. 성공 판정을 자동화할 수 있는 작업에 특히 유리하다.
3. **`max`는 전역 기본값으로 쓰지 않는다.** `max` 이득이 측정된 평가는 SaaS 업무 자동화, 글쓰기, 사실성, HLE 정도다. Terminal-Bench(AA), CritPt, 긴 문서, ARC-AGI, PDF 추론, 코딩(FrontierCode·VulcanBench)에서는 이득이 없거나 오히려 낮았다. 독립 평가의 `max`는 fallback 비중도 가장 크다.
4. **`max_tokens`를 effort에 맞춘다.** `high` 이상은 64,000 이상, 장기 에이전트 코딩은 128,000을 둔다. `max`로 128,000을 추론만 하다 소진한 실패 사례도 있다.
5. **대화 중 effort 조정은 per-message 방식으로 한다.** 어려운 turn만 올리고 나머지는 `medium`으로 두면 cache를 유지하며 비용을 줄일 수 있다. Claude Code의 `/effort` 변경도 API key·구독에서는 cache를 유지하지만, Bedrock·Google Cloud·gateway에서는 cache를 지우므로 작업이 끊기는 지점에서 바꾼다.
6. **fallback과 거부를 기록한다.** 응답의 실제 `model`, `stop_reason`을 기록해야 effort 비교에서 fallback 결과가 섞였는지 확인할 수 있다.

## 11. 해석상 한계

아래는 출시·D+13 및 10월 6일까지의 확인 범위를 보존한 것이다. 이후 해소된 미게시·접근 제한은 12절, 새 버전·실행 조건은 13절을 따른다.

- Anthropic 벤치마크는 대부분 자사 측정이고, 고객 사례는 출시 페이지에 선별 수록된 것이다.
- 공식·AA 수치 모두 safeguard fallback이 섞여 있어, 전환된 작업의 결과는 Opus 5.5 자체 성능이 아니다.
- 사용자 반응은 출시 후 3일 이내의 초기 인상에 13일째 HN 반응을 더한 것이다. 성능 저하 우려는 MarginLab·livenerf가 기준선을 수집하는 단계라 아직 검증되지 않았다.
- 초판에서는 Reddit을 확인하지 못했고 X는 개별 게시물 요지만 확인했다. 갱신 이후 10월 5일에 Chrome으로 X 인기 게시물·Lobsters를, 10월 6일에 `agent-browser`로 Reddit 상위 글을 확인했다. 인기순 상위 표본이라 전체 반응 분포를 대표하지 않는다.
- effort별 결과를 공개한 독립 평가는 AA, CursorBench, FrontierCode, VulcanBench, ARC-AGI, Zapier, Whats_AI뿐이다. Vals AI와 AA Coding Agent Index는 단일 설정만 공개했고, SlopCodeBench·DeepSWE·Terminal-Bench 공식 리더보드에는 아직 결과가 없다.
- VulcanBench는 effort마다 23개 과제를 1회 실행했고, 구독 환경과 refusal fallback이 섞여 있다. 코드 품질 33%는 모델 판정이다. Fable 5.1과 Claude Code 버전이 달라 작은 차이는 harness 차이와 구분되지 않는다.
- Terminal-Bench 3.0 effort 곡선과 claude.dev의 비용·prompt-audit 수치는 Anthropic 내부 측정이다.
- Vals Index가 v2에서 v2.1로, Vals Terminal-Bench 4.0 점수가 61.62%에서 65.15%로 바뀌었다. 출시일 수치와 갱신 수치를 같은 비교에 섞지 않는다.
- 평가마다 fallback 처리 방식이 달라 순위가 뒤집힐 수 있다. Vals Terminal-Bench 2.1은 fallback 과제를 실패로 처리하면 1위에서 GPT-6 Astra 아래로 내려간다.
- CursorBench 4.0은 이전 문서의 CursorBench 3.2와 버전이 달라 모델 세대 간 점수를 직접 비교할 수 없다.
- SWE-bench Pro effort sweep, Chartography, Toolathlon은 Anthropic이 측정·공개한 수치다.
- Whats_AI 글쓰기 값은 원 게시물과 대조했지만(2026-10-06), 채점 원자료는 공개되지 않았다. Vals RSI Index 비교 모델 값은 원본 데이터와 직접 대조하지 못했다.

## 12. 갱신 대기 자료

2026-11-10에 원래 19개 행의 원출처를 다시 시도했다. `확인됨`은 새 수치 또는 기존 결과를 직접 확인했다는 뜻이고, `미게시`는 실제 표·데이터에 대상 값이 없음을 확인한 경우다. 접근 실패와 동적 수치 미확보를 미게시로 바꾸지 않는다. 과거 확인일은 이력으로 남겼다.

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| [VulcanBench effort 비교](https://www.vulcanbench.com/benchmarks/swe-v4-opus55-v315.html) | 장기 자율 코딩·대규모 저장소 | 확인됨. Opus v3.15 수치 동일. 새 Sonnet 비교는 이 Opus 측정을 재사용하며 재측정이 아니다 | 2026-10-05 → 2026-11-10 |
| [FrontierCode effort별 값](https://cognition.com/frontiercode) | 일반 코딩·디버깅·리팩터링 | 확인됨. 현 버전은 10/27 공개된 2.0·132과제. v1.1은 보존하고 AA 2.0 effort·비용을 13절에 추가 | 2026-10-05 → 2026-11-10 |
| [SlopCodeBench](https://www.scbench.ai/leaderboard) | 장기 자율 코딩·대규모 저장소 | 미게시. 표의 마지막 갱신은 2026-04-24이며 Opus 5.5 행 없음 | 2026-10-05 → 2026-11-10 |
| [DeepSWE](https://deepswe.datacurve.ai/) | 장기 자율 코딩·대규모 저장소 | 미게시. mini-swe-agent v1.1 표에 Opus 5까지만 있음. AA 구성 점수를 별도 직접 결과로 대체하지 않음 | 2026-10-05 → 2026-11-10 |
| [AA Coding Agent Index의 Opus 5.5 `xhigh` 이하 구성](https://artificialanalysis.ai/agents/coding-agents) | 장기 자율 코딩·대규모 저장소 | `max`만 확인됨. 지수 v2.0으로 구성 변경(FrontierCode v1.1·TB 4.0·SWE-Atlas-QnA-AA). 낮은 effort 미확보, v1.5와 분리 | 2026-10-05 → 2026-11-10 |
| [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/) | 장기 자율 코딩·대규모 저장소 | 해결: Opus 5.5 Mini-SWE-Agent `high`, Tasteful pass@1 39.3% 게시. 전체 effort·작업당 비용·CI는 미확보 | 2026-10-05 → 2026-11-10 |
| [Terminal-Bench 공식 리더보드](https://www.tbench.ai/leaderboard) | 터미널·환경 구축 | 해결: 실제 Chrome의 4.1 표에서 Opus `max` + Claude Code 65.8±3.1%(95% CI) 확인. $4.7k는 평가 전체 비용. TB 4.0과 분리 | 2026-10-05 → 2026-11-10 |
| [SWE-bench Verified](https://www.swebench.com/)·[LiveCodeBench](https://livecodebench.github.io/leaderboard.html)·[Aider](https://aider.chat/docs/leaderboards/)·[METR](https://metr.org/time-horizons/) | 일반 코딩·장기 자율 코딩 | Verified는 포화로 선택 근거 제외(본문 접근 확인). LCB 공개 JSON·Aider 표에 Opus 5.5 없음. METR은 9/8부터 적극 갱신 중단, 마지막 모델 추가는 5/8. 과거 “5/8 이후 미갱신”을 이 둘로 구분 | 2026-10-06 → 2026-11-10 |
| [OpenBench](https://minghinmatthewlam.github.io/openbench/)·[FrontierHarness](https://frontierharness.org/) | harness 비교 | 해당 없음 유지. 전자는 Claude 모델 없음(Claude harness와 구분), 후자는 같은 Kimi K3로 harness 비교 | 2026-10-05 → 2026-11-10 |
| [Vals AI effort별 결과](https://www.vals.ai/blogs/reasoning-effort) | 전 작업 유형 | 해결: 11/3 effort sweep의 Opus `low`·`high`·`max` 게시. 약 절반 표본·10/27 chart를 현 full Index v2.2와 분리해 13절에 추가 | 2026-10-05 → 2026-11-10 |
| [AA Intelligence Index](https://artificialanalysis.ai/models/claude-opus-5-5)·[GDPval-AA](https://artificialanalysis.ai/evaluations/gdpval-aa)·[AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) | 문서 산출물·복합 추론 | 해결: 기존 선택 가이드 3.5절의 AA v5.0.1·구성 평가 비용을 Opus 모든 effort 원값과 대조. GDPval-AA v2.1은 legacy이며 현재 지수 구성 밖 | 2026-10-05 → 2026-11-10 |
| [AA τ³-Banking](https://artificialanalysis.ai/evaluations/tau3-banking)·[GPQA](https://artificialanalysis.ai/evaluations/gpqa-diamond)·[AA-AnalystAgent](https://artificialanalysis.ai/evaluations/aa-analyst-agent) | 업무 자동화·복합 추론 | 기존 상태 재확인: τ³·GPQA는 Opus 전 effort null, AnalystAgent는 `max`만 pass^5 56.25%. 같은 값의 다른 지표(pass@1·pass@5)와 구분 | 2026-10-06 → 2026-11-10 |
| [ARC-AGI-3](https://arcprize.org/results/anthropic-claude-opus-5-5) | 복합 추론·설계 | 미게시. Opus scorecard의 모든 effort v3 열은 —, v1·v2 값 동일 | 2026-10-05 → 2026-11-10 |
| [Epoch AI](https://epoch.ai/models/claude-opus-5-5) | 복합 추론·설계 | 확인됨: 현 ECI 169·239개 중 4위. 옛 167·1위는 snapshot으로 보존, 모델 개선의 증거로 연결하지 않음 | 2026-10-05 → 2026-11-10 |
| [Agent Arena](https://arena.ai/leaderboard/agent) | 장기 도구 세션·역할 분리 | 확인됨(웹 원문 11/8): `max` 19.96±2.05%·14,358세션·P50 $6.04. 실제 Chrome은 Cloudflare 확인 후 응답 대기에 머무름. 옛 `high`와 다른 세션 표본 | 2026-10-05 → 2026-11-10 |
| [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench) | 글쓰기 | 미게시: 실제 Chrome 전체 표에서 Opus 5.5 없음. Fable 5·5.1과 Opus 5 행은 있음 | 2026-10-05 → 2026-11-10 |
| [Whats_AI 원본](https://x.com/Whats_AI/status/2102787126727156144)·[ToneBench](https://benchmark.towardsai.com/thinking/claude-code-claude-opus-5-5.html) | 글쓰기 | 옛 X 원글은 Chrome 403로 재대조 실패(10/6 대조 이력 유지). 새 공개 ToneBench October rerun 전체 곡선·CI·비용은 확인됨. 9월 Elo와 직접 비교 금지 | 2026-10-06 → 2026-11-10 |
| [MarginLab](https://marginlab.ai/trackers/claude-code/)·[livenerf](https://github.com/ninjahawk/livenerf)·[Nerf Bench](https://www.bridgebench.ai/nerf-bench) | 전 작업 유형 | 일부 해결: livenerf 11/9 완료 3개 창 모두 변화 없음. MarginLab은 여전히 9/29 기준선 수집 문구. Nerf Bench 웹 원문 최신 10/16 power 105.8% 정상 분산, 실제 Chrome은 Cloudflare 응답 대기 | 2026-10-06 → 2026-11-10 |
| [Reddit](https://www.reddit.com/r/ClaudeAI/comments/1wtlrnu/)·[GeekNews](https://news.hada.io/topic?id=34135)·[X](https://x.com/Whats_AI/status/2102787126727156144) 반응 | 사용자 반응 | 재확인 실패: 실제 Chrome에서 각각 humanity challenge·Forbidden·403. 같은 차단을 반복하지 않음. 10/5~6에 확인한 반응은 당시 표본으로 보존하며 새 여론으로 읽지 않음 | 기존 2026-10-06, 재시도 2026-11-10 |

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| ---- | ---- | ---- | ---- |
| 2026-09-30 | Sonnet 5.5 출시(2026-09-28) | Opus 5.5는 범용 Daily `medium`·Hard `xhigh`를 유지한다. 문서·보고서 산출물 Daily(Sonnet 5.5 `high`), 대량·자동 검증 처리 Daily(Sonnet 5.5 `low`), 업무 자동화 Hard(Sonnet 5.5 `max`)는 Sonnet 5.5로 옮겨졌다 | [[AI/claude/claude-sonnet-5.5\|Claude Sonnet 5.5 보고서]], [[AI/claude/claude-model-selection\|Claude 모델·effort 선택 가이드]] |
| 2026-10-05 | 선택 가이드 재계산(D+13 갱신 자료 반영) | 업무 자동화 Daily가 Opus 5.5 `xhigh`에서 Sonnet 5.5 `xhigh`로 옮겨졌다(AutomationBench 1.0.6에서 Opus 5.5 전 설정이 Sonnet 5.5에 지배당함). 장기 자율 코딩은 Daily `xhigh` → `high`, Hard `max` → `xhigh`로 낮췄다(VulcanBench에서 `xhigh`·`max`가 `high`에 지배당함). 범용 Daily `medium`·Hard `xhigh`는 유지 | [[AI/claude/claude-model-selection\|Claude 모델·effort 선택 가이드]] 1.1·3절 |
| 2026-10-21 | Sonnet 캐시 인하·Haiku 출시·현재 모델군 재계산 | 범용 Opus `medium`/`xhigh`는 유지. 코드 리뷰는 직접 MacroscopeBench를 반영해 Opus `medium`/`xhigh`/`max`, 장기 도구 세션 Hard는 최신 Agent Arena의 Opus `max`로 갱신. CursorBench에서 Sonnet `xhigh`가 Opus `medium`보다 싸져 일괄 Opus 전환 규칙을 해제 | [[AI/claude/claude-model-selection\|선택 가이드]], [[AI/claude/claude-haiku-5.5\|Haiku 보고서]] |
| 2026-11-10 | Fable·Mythos 5.2 출시·선택 가이드 재계산 | 범용 Daily medium은 유지하고 범용·복합 추론 Hard는 Fable 5.2 high, 사실 질의 Daily는 Fable 5.2 low로 바꿨다. 현재 AA-Briefcase의 비용·CI에 따라 문서 Hard는 Sonnet 5.5 xhigh로 조정했다. 터미널·장기 자율 코딩의 기존 시작점은 유지한다 | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.5절, [[AI/claude/claude-fable-5.2\|Fable 5.2 보고서]] |
| 2026-11-10 | 원래 대기 19개 행 재확인 | Senior SWE-Bench·공식 TB 4.1·Vals effort sweep 게시를 반영했다. 범용 `medium` 유지, 글쓰기 `medium`/`high` → `high`/`xhigh` 및 `max` 자동 승격 해제. 기존 Fable 출시 재계산은 유지 | 아래 현재 비교 단위·12절 접근 기록 |
| 2026-12-22 | Opus·Sonnet 5.6 출시(2026-12-21)·선택 가이드 재계산 | 범용·코딩·코드 리뷰·PDF·장기 도구 세션의 기본값을 5.6 세대로 옮겼다. 5.6의 직접 평가가 없는 글쓰기만 Opus 5.5 `high`/`xhigh`를 유지한다. 문서 산출물의 `xhigh`·`max`는 5.5가 5.6보다 높지만 비용이 낮은 Sonnet 5.5를 우선한다 | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.8절, [[AI/claude/claude-opus-5.6\|Opus 5.6 보고서]] |
| 2026-12-22 | ToneBench에 5.6 결과 등재 | 글쓰기 Daily·Hard를 Sonnet 5.6 `low`/Opus 5.6 `xhigh`로 옮겼다. 12월 22일 board에서 Opus 5.5 `high` 1,998·`xhigh` 2,070이 Sonnet 5.6 `low` 2,166보다 낮다. 고유 문체가 중요한 글의 비교 후보로 남는다 | [[AI/claude/claude-model-selection\|선택 가이드]] 1·3.9절 |

### 13.1 AA의 현재 비교 단위와 Opus 단독 effort

[AA 모델 페이지](https://artificialanalysis.ai/models/claude-opus-5-5)의 모든 effort 원값을 2026-11-10 대조했다. Index v5.0.1은 9개 구성 평가로 바뀌었으므로 4절 v4.3.2와 점수·비용 차이를 성능 변화로 읽지 않는다. Default Fallback·Normal API 조건이며 지수 비용은 가중 평균, 구성 평가 비용은 각각의 작업당 비용이다. 현 모델군 계산은 이미 [[AI/claude/claude-model-selection|선택 가이드]] 3.5절에 있고, 이 갱신에서는 그 수치와 대조했다.

| Effort | Index v5.0.1 / 작업당 비용 | FC 2.0 AA / 작업당 비용 | AA-Briefcase v1.1 Elo / 작업당 비용 |
| --- | ---: | ---: | ---: |
| `low` | 34.75 / $0.976 | 15.84% / $0.627 | 1,278.95 / $1.153 |
| `medium` | 48.21 / $2.451 | 33.08% / $1.709 | 1,620.14 / $4.398 |
| `high` | 51.84 / $3.465 | 35.93% / $2.488 | 1,682.43 / $6.271 |
| `xhigh` | 57.44 / $6.047 | 43.75% / $6.494 | 1,759.61 / $12.266 |
| `max` | 59.11 / $10.036 | 46.44% / $13.455 | 1,800.58 / $21.046 |

FC 2.0 AA는 Stirrup·132과제×3회, AA-Briefcase는 91과제·독립 실행이다. 공식 Cognition FC 2.0과 AA harness를 합치지 않는다. `frontier.py`의 Opus 단독 참고값(품질 하한 없음)은 Index·FC 2.0·AA-Briefcase 모두 Daily `medium`, Hard `xhigh`다. FC 2.0은 `medium` 이후에도 점수가 올라 옛 v1.1의 정점과 달라졌다. AA-Briefcase의 `high` 시작 운영은 비용 곡선의 `medium`보다 높은 기존 산출물 완료성 조건을 유지한 판단이다. AA-Briefcase 95% CI는 `medium` 1,611.01~1,629.32, `high` 1,673.72~1,691.89, `xhigh` 1,749.83~1,770.83, `max` 1,790.45~1,810.89다.

Omniscience v1.1은 정답률이 `low` 63.33% → `medium` 63.90% → `high` 64.83% → `xhigh` 65.53% → `max` 65.50%다. 환각률은 같은 순서로 66.27·66.85·63.89·64.99·50.34%다. 환각률은 정답이 아닌 문항 중 오답을 낸 비율(오답 / (오답 + 기권))이며 정답률과 다르다. 정답률만의 frontier는 `high`지만 환각의 비용이 큰 작업은 `max`까지 별도로 비교한다. 이전 Omniscience와 버전이 달라 4절의 58.6%와 성능 변동으로 연결하지 않는다.

### 13.2 새로 확보한 독립 평가

- [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/): Mini-SWE-Agent `high`의 Tasteful pass@1 39.3%. 비용·CI·다른 effort가 미확보라 시작 effort를 다시 결정할 근거로 쓰지 않는다.
- [공식 Terminal-Bench](https://www.tbench.ai/leaderboard): 실제 Chrome에서 4.1·Claude Code + Opus `max` 65.8±3.1%(95% CI), Sonnet `max` 63.9±3.0%를 확인했다. CI가 겹친다. Opus $4.7k는 평가 전체 비용이며 작업당 비용이 아니다. AA·Vals의 4.0과 분리하고 이 한 설정만으로 `max` 기본화를 권하지 않는다.
- [AA Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents): v2.0은 FrontierCode v1.1·TB 4.0·SWE-Atlas-QnA-AA를 각 3회 측정해 동등 가중한다. 페이지 원값에서 Claude Code 2.1.280 + Opus `max` 61.65점·작업당 $11.4227를 확인했으며 낮은 effort는 미확보다. 4절의 DeepSWE를 포함한 v1.5와 비교하지 않는다.
- [VulcanBench 새 비교](https://www.vulcanbench.com/benchmarks/swe-v4-sonnet55-vs-frontier.html)는 Opus v3.15·Claude Code 2.1.280 측정을 재사용했다. 새 Sonnet v3.23은 다른 Claude Code·judging session이므로 작은 차이를 모델 자체의 개선으로 읽지 않는다. Opus `medium` 시작을 바꿀 새 Opus 측정은 없다.
- [Epoch 모델 페이지](https://epoch.ai/models/claude-opus-5-5)는 현 ECI 169·239개 중 4위다. 4절 167·1위는 과거 확인값이고 지수 구성·모집단 변화와 구분해야 한다.

[Vals Index v2.2](https://www.vals.ai/benchmarks/vals_index)는 10/19 Finance·EMB·Code Migration·HLAB 버전을 바꾸고 Tax를 all-pass로 바꿨다. 11/9 표의 Opus `max`는 70.14±1.00%·작업당 $24.77, Sonnet은 70.85%·$16.18다. Opus HLAB-Vals-1.1은 9.17±2.37%, Tax all-pass는 44.54±3.58%다. 구 Harvey 3.75%·Tax 70.50%와 같은 평가로 연결하지 않는다.

[Vals의 11/3 effort sweep](https://www.vals.ai/blogs/reasoning-effort)은 10/27 chart의 고정 약 절반 표본이며 대부분 설정당 1회다. full v2.2와 구분한다. 비용은 8개 평가의 단순 평균이며 Code Migration은 토큰으로 추정했다.

| Effort | Vals Index 부분집합 | ±1 SE | 작업당 비용 |
| --- | ---: | ---: | ---: |
| `low` | 55.9% | 1.79 | $4.2576 |
| `high` | 68.1% | 1.46 | $10.7634 |
| `max` | 69.6% | 1.44 | $26.4926 |

단독 frontier 참고값은 Daily = Hard `high`다. `max`는 +1.5%p에 약 2.46배 비용이고 SE가 겹친다. 이는 이 부분집합의 참고값이며 개별 법률·세무 업무의 완전 해결률을 보장하지 않는다. fallback 세부율과 반복 수는 각 전체 leaderboard의 값을 부분집합에 복사하지 않았다.

### 13.3 글쓰기·장기 세션·성능 변동

[공개 ToneBench Opus curve](https://benchmark.towardsai.com/thinking/claude-code-claude-opus-5-5.html)는 October rerun의 November board다. 9월 Whats_AI Elo와 별도 비교 단위다. 10개 YouTube 원고를 설정마다 5회 생성하고 4개 judge가 채점했다. Claude Code 구독 실행을 API 정가로 환산한 원고당 비용이며 실제 구독 결제액이 아니다.

| Effort | Writing Elo | 95% CI | 원고당 비용 |
| --- | ---: | --- | ---: |
| `low` | 2,443 | 2,396~2,493 | $0.243 |
| `medium` | 2,463 | 2,415~2,512 | $0.310 |
| `high` | 2,490 | 2,437~2,534 | $0.328 |
| `xhigh` | 2,729 | 2,665~2,799 | $1.00 |
| `max` | 2,731 | 2,668~2,787 | $2.58 |

Opus 단독과 모델군 계산이 지지하는 시작점은 `high`, 상위 선택은 `xhigh`다. `max`는 +2 Elo에 약 2.58배 비용이고 CI가 겹쳐 자동 승격에서 뺀다. Louis-François Bouchard의 특정 교육 영상 문체이며 자체 계열 judge(Opus 5.5 `medium`)도 포함한다. 비공개 rubric·고정 10원고·자동 judge만의 결과이므로 일반 글쓰기 장르·사람의 선호 전체로 확대하지 않는다([방법론](https://benchmark.towardsai.com/methodology.html)).

[Agent Arena](https://arena.ai/leaderboard/agent)의 11/8 웹 원문은 Opus `max` Net Improvement 19.96±2.05%·14,358세션·P50 $6.04다. Sonnet `max` 15.99±2.84%·P50 $3.35와 CI가 겹친다. Net Improvement는 완전 해결률이 아니며 세션·작업 구성이 통제된 effort sweep도 아니다. 10/21에 이미 반영한 Opus `max` 상위 역할을 유지한다. 실제 Chrome은 Cloudflare 보안 확인 뒤 원문 응답을 받지 못했으며 웹 원문 확인 범위로 한정한다.

[livenerf](https://github.com/ninjahawk/livenerf)는 11/9에 47/60일을 수집했고 완료된 3개 10일 창 모두 사전등록 규칙상 변화가 없다. 3번째 창은 출시 기준선 대비 +2.8±2.3%p로, 3%p 이상 유의한 변화를 연속 두 창에서 요구하는 규칙을 충족하지 않았다. 고정 CLI 2.1.280·harness `461391b6fce64167`·일 90 samples이며 19일째 API credit 실행 등 공개 deviation이 있다. 이 고정 질문 패널을 코드 품질·구독 전체의 무변화로 일반화하지 않는다.

[MarginLab](https://marginlab.ai/trackers/claude-code/)은 아직 9/29 갱신 표시와 기준선 수집·판정 중단 문구다. [Nerf Bench](https://www.bridgebench.ai/nerf-bench)는 웹 원문 최신 10/16 Opus power 105.8%로 정상 분산 범위지만 11월 측정은 아니다. 실제 Chrome의 Cloudflare 응답 대기는 해결하지 못했다. 따라서 새 성능 저하를 확인한 근거는 없고, 모든 실행 경로의 무변화를 입증한 것도 아니다.

## 최종 평가

**현재 Opus 단독 운영은 범용 `medium`, 어려운 작업 `high`~`xhigh`를 유지하고, 글쓰기만 새 표본에서 `high` → `xhigh`로 조정한다.** `max` 이득은 작업별로 확인한다. 아래 모델 간 비교는 출시·D+13 평가이며 현재 모델군 선택은 선택 가이드를 따른다.

- Opus 5 대비: 성능, 비용, 속도, 토큰 효율이 모두 개선됐다. 같은 effort에서 작업당 비용은 대략 절반이다.
- Fable 5.1 대비: 벤치마크는 앞서지만 Anthropic도 실제 격차는 작다고 인정한다. 최고난도 오케스트레이션에서는 Fable을 선호하는 의견이 남아 있다.
- GPT-6 Astra 대비: 코딩·지식 업무 대부분에서 앞서거나 비용이 낮지만, Code Migration·IOI·Software Reverse Engineering·Terminal-Bench-Science·GDP.pdf와 일부 실사용 속도에서는 Astra가 우위다.
- Sonnet 5.5 대비: Vals Index v2.1과 Zapier AutomationBench에서는 Sonnet 5.5가 같거나 높은 점수를 더 싸게 낸다. 모델 선택은 [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]]를 따른다.
- 약점: 법률·세무·재무 에이전트 평가와 Toolathlon에서는 Opus 5보다 낮다. 해당 업무는 모델 교체 전에 반드시 자체 평가를 거쳐야 한다.
- effort: 범용 `medium` 시작을 유지한다. 옛 FrontierCode v1.1·VulcanBench의 정점을 현 2.0 전체로 확대하지 않는다. 코딩·전문 산출물은 `high`~`xhigh`를 비교하고, 글쓰기는 ToneBench 조건에서 `high` → `xhigh`로 조정한다. `max`의 근거는 업무 자동화·사실성 등 각 평가의 지표와 비용을 따로 확인한다.
- 주의점: 사이버보안·생물학 인접 업무는 safeguard 오차단과 모델 전환을 먼저 확인해야 한다. 기존 Opus 5용 프롬프트는 문체·effort 기본값 변경에 맞춰 다시 검증해야 한다.

관련 문서: [[AI/claude/claude-opus-5|Claude Opus 5]], [[AI/claude/claude-fable-5.1|Claude Fable 5.1 보고서]]
