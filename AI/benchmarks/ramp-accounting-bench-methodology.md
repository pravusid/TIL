---
title: Ramp Accounting Bench 평가 방법론
source: https://labs.ramp.com/ramp-accounting-bench
tags:
  - ai
  - ai-benchmark
  - accounting
  - tool-use
---

# Ramp Accounting Bench 평가 방법론

> [!abstract] TL;DR
> - **출처**: [Ramp Accounting Bench][1]의 About·Explore·Head to head와 공식 페이지가 배포하는 [결과 데이터 bundle][2]·[비교 데이터 bundle][3]. APEX-Accounting과의 구분에는 [Mercor 발표][4]와 [공개 dev set][5]을 사용했다.
> - **원문 날짜·기준 버전**: 2026-09-30 조회. 현재 페이지는 137개 task·22개 world·24개 모델을 표시한다. 결과 bundle의 버전 표기는 `Benchmark 137`이며, 별도 방법론의 버전 번호·개정일은 확인하지 못했다.
> - **주제**: 회계 agent의 실행 환경, rubric 채점, 반복 성공률, 비용·행동 분석, 공개 범위와 재현 조건.
> - **핵심 결론**: 동일한 환경에서 task마다 3회 독립 실행하고, 고정된 GPT-5.6 Luna judge가 최종 응답과 생성 파일을 rubric으로 채점한다. Mean@3는 부분 점수의 평균, Pass@3는 3회 중 한 번이라도 완전 해결한 task의 비율, Pass³는 3회 모두 완전 해결한 task의 비율이다. 공개된 24개 모델의 rollout 점수를 재계산해 이 집계를 확인했다.
> - **적용 조건**: 장부·증빙을 종합하고 도구를 사용하는 회계 업무의 모델 비교에 참고한다. 전체 입력 dataset·rubric·eval 실행 코드는 확보하지 못했으므로, 아래 검증은 공개 결과의 집계 재계산이며 agent 실행·채점의 독립 재현은 아니다.

## 1. 평가 데이터와 과제 구성

Ramp는 실제 고객 장부를 그대로 제공하는 대신 가상 기업을 `world`로 구성한다. agent는 기업별 QuickBooks 장부, 은행 명세서, invoice, 계약서, 내부 memo, reconciliation workbook에서 근거를 찾는다. 요구 산출물에는 정확한 답변, 파일 수정, 새 artifact 생성이 포함된다. ([About][1])

Head to head의 task 분류와 공개 데이터는 다음 구성을 보여 준다. `Other`는 원본 분류의 `Flex` 13개와 `Additional` 1개를 합친 표시다. ([Head to head][6], [비교 데이터][3])

| 분류 | task 수 | 업무에서 검토하는 대상 |
| --- | ---: | --- |
| Reconciliation | 35 | 서로 다른 장부·증빙의 잔액과 거래 차이 |
| Schedules & Accruals | 48 | 보조 명세, 발생액, 기간별 인식 |
| Data Entry | 25 | 거래·분개 등 회계 기록의 입력 |
| Variance Analysis | 15 | 기간·예산 대비 차이와 원인 |
| Other | 14 | 네 주요 분류 밖의 과제 |
| 합계 | 137 | |

공개 taxonomy에는 `Very Hard` 100개, `Extreme` 37개가 들어 있다. 이는 제작자가 붙인 label이다. 난이도를 정한 절차나 후보 task에서 137개를 선별한 기준은 확인하지 못했다. world별 task 수, 기업·산업별 비중, 입력 파일 수와 길이의 전체 분포도 공개 화면에서 확인되지 않는다. ([비교 데이터][3])

## 2. 실행 환경과 동일 조건

### 반복 실행

모델마다 137개 task를 각각 3회 시도하므로 모델당 **411개 rollout**이다. 현재 24개 모델 기준 총 실행 수는 **9,864개**다. Explore는 모든 모델에 같은 task, source material, 실행 지시, 환경, timeout policy, rubric을 제공하고 reasoning effort를 `high`로 설정한다고 설명한다. ([Explore][7])

`high`라는 공통 label이 공급자마다 같은 계산량을 뜻하지는 않는다. 모델별 API parameter, sampling 설정, context 한도, 최대 step·token·시간, timeout 처리와 재실행 정책은 별도로 확인하지 못했다. 따라서 비용·token·turn도 함께 비교해야 한다.

### Harness와 도구

기본 구조는 **ReAct loop → MCP gateway → 격리된 world sandbox**다. system prompt는 Mercor Archipelago를 본떠 만들었다고 설명한다. 이 설명만으로 공개 Archipelago의 특정 commit을 그대로 실행했다고 판단할 수는 없다. ([About][1])

| 도구 영역 | 개수 |
| --- | ---: |
| QuickBooks | 41 |
| Spreadsheet | 32 |
| Email | 7 |
| Filesystem | 6 |
| PDF | 5 |
| Code execution | 1 |
| 합계 | 92 |

agent는 업무에 필요한 도구를 직접 선택한다. 공개 예제에는 `toolbelt_list_tools`, `toolbelt_add_tool`, `toolbelt_remove_tool`이 등장한다. 이 예제는 도구 목록을 찾고 필요한 도구를 활성화하는 흐름을 보여 준다. 92개 domain tool 전체가 처음부터 context에 들어가는지, meta-tool을 포함한 전체 도구 수가 얼마인지는 확인되지 않는다. ([공개 예제][8])

## 3. Rubric과 judge

평가자는 task마다 rubric을 작성하고, **고정된 GPT-5.6 Luna judge**가 최종 응답과 생성 파일을 기준별로 판정한다. 공개 예제는 4개 기준 각각의 Pass 여부와 판정 근거를 보여 준다. ([Grading·공개 예제][1])

공개 결과에서 rollout 점수는 0~1이고 완전 해결은 점수 1에 대응한다. 다만 기준별 판정을 rollout 점수로 만드는 실제 grader는 확보하지 못했다. 전체 rubric의 가중치·수치 허용 오차·예외 규칙을 예제 한 개에서 일반화하지 않는다.

다음 조건도 확인되지 않는다.

- judge prompt, API의 정확한 model snapshot, sampling 설정과 반복 채점 횟수
- judge에게 제공하는 정답·근거 파일·agent trajectory의 범위
- 전문가와 judge의 일치율, 이견 처리, 자기 선호 편향 검증
- 실패한 도구 호출·timeout·빈 응답·부분 생성 파일의 채점 방식
- 최종 응답이 맞지만 불필요한 상태 변경을 만든 경우의 처리

최종 답과 파일을 채점한다는 설명은 중간 행동 전체의 적절성을 보증하지 않는다. 예를 들어 장부에 잘못 기록했다가 응답만 바로잡는 행동을 어떤 기준으로 검출하는지는 전체 rubric과 실행 환경을 봐야 판단할 수 있다.

## 4. 점수 집계: Mean@3, Pass@3, Pass³

`N = 137`, task `t`의 시도 `a`에서 받은 점수를 `r[t,a]`라 하고, `r[t,a] = 1`이면 완전 해결로 표시한다. 다음 식은 공식 지표 설명을 수식으로 표현하고 공개 결과 데이터로 대조한 것이다. ([지표 label][2], [rollout 점수][3])

| 지표·데이터 필드 | 집계 | 해석 |
| --- | --- | --- |
| Mean@3 · `meanCriteriaAt3` | 모든 `3N`개 rollout 점수의 평균 | 부분 점수를 포함한 산출물 품질 |
| Pass@3 · `passAt3` | 3회 중 점수 1이 한 번 이상인 task 수 / `N` | 재시도를 허용했을 때의 완전 해결 범위 |
| Pass³ · `passPower3` | 3회 모두 점수 1인 task 수 / `N` | 같은 업무를 반복해도 완전 해결하는 정도 |
| Attempt-one solve rate · `passAt1` | 첫 번째 시도가 점수 1인 task 수 / `N` | 첫 시도에서 완전 해결한 비율 |
| Retry uplift · `retryUplift` | `passAt3 - passAt1` | 세 번 시도로 늘어난 해결 범위 |
| Inconsistent-solve rate · `inconsistencyRate` | `passAt3 - passPower3` | 세 번 중 한 번 또는 두 번만 완전 해결한 task 비율 |

Mean@3는 다음과 같다.

$$
\operatorname{Mean@3} = \frac{1}{3N}\sum_{t=1}^{N}\sum_{a=1}^{3}r_{t,a}
$$

표시를 %로 바꾸려면 각 비율에 100을 곱한다. `retryUplift`의 차이는 percentage point로 읽는다.

### 공개 데이터 재계산으로 확인한 범위

비교 bundle에는 모델마다 411개 `distributions.score`와 task별 `meanScore`·`passed`가 있다. 24개 모델 모두에서 아래 관계가 반올림 오차 범위인 `0.000002` 이내로 일치했다. ([비교 데이터][3])

1. 411개 점수의 평균 = `meanCriteriaAt3`
2. 점수 배열을 task 순서대로 3개씩 묶은 평균 = 해당 task의 `meanScore`
3. 각 묶음에 1이 하나라도 있는 task 비율 = `passAt3`
4. 각 묶음이 모두 1인 task 비율 = `passPower3`
5. 각 묶음의 첫 점수가 1인 task 비율 = `passAt1`

따라서 이 페이지의 `passAt1`은 **411개 rollout 전체의 평균 성공률이 아니라 첫 시도의 task 성공률**이다. 다른 benchmark의 Pass@1과 이름만 보고 동일한 추정량으로 비교하지 않는다.

task마다 시도 수가 같으므로 Mean@3는 task별 `meanScore`를 평균해도 같다. 다만 이것이 모든 task의 rubric criterion을 한꺼번에 합쳐 구한 통과율이라는 뜻은 아니다. criterion 수가 다른 task도 task 평균에서는 같은 비중을 갖는다.

### 실제 결과에서 드러나는 차이

아래 값은 2026-09-30 조회한 공개 데이터 기준이며, 시도별 결과를 다시 집계했다. ([비교 데이터][3])

| 모델 | Mean@3 | 첫 시도 완전 해결 | 3회 중 한 번 이상 | 3회 모두 |
| --- | ---: | ---: | ---: | ---: |
| Claude Fable 5.1 | 49.7% | 17/137, 12.4% | 27/137, 19.7% | 9/137, 6.6% |
| GPT-6 Astra | 48.7% | 16/137, 11.7% | 26/137, 19.0% | 11/137, 8.0% |
| GLM-5.3 | 43.1% | 16/137, 11.7% | 29/137, 21.2% | 4/137, 2.9% |

이 표에서는 Fable의 부분 점수, GLM의 해결 범위, Astra의 반복 성공률이 각각 높다. **Mean@3 49.7%를 task 절반의 완전 해결로 해석하면 안 된다.**

Pass@3에는 올바른 결과를 선택할 수 있다는 조건이 숨어 있다. 세 번 실행해 한 번만 맞더라도 실제 서비스가 그 답을 판별하지 못하면 이 해결률을 그대로 얻지 못한다. Pass³도 세 번의 관측 결과이므로 배포 이후 항상 성공할 확률을 보증하지 않는다.

task 하나는 성공률 약 **0.73 percentage point**에 해당한다. Fable과 Astra의 Pass@3 차이는 task 한 개다. 신뢰구간·유의성 검정이 없는 상태에서 작은 순위 차이를 안정적인 우위로 읽기는 어렵다.

## 5. 비용·token·turn의 분모

Explore의 비용·token·turn은 모두 **rollout당** 값이다. 한 task를 세 번 시도하는 전체 비용과 구분해야 한다. 공개 데이터는 다음 비용 필드를 제공한다. ([Explore][7], [결과 데이터][2])

| 필드 | 집계 의미 |
| --- | --- |
| `meanCost` | 411개 rollout 비용의 평균 |
| `totalCost` | 137개 task를 각 3회 실행한 비용 합계 |
| `costPerTask` | `totalCost / 137`, 즉 세 번 시도의 task당 평균 비용 |
| `costPerPass` | `totalCost / Pass@3로 완전 해결한 task 수` |

Fable 5.1의 공개 수치로 계산하면 다음과 같다. ([비교 데이터][3])

- rollout당 평균: 약 **$3.48**
- 411회 전체 비용: 약 **$1,429.32**
- 세 번 시도의 task당 평균 비용: 약 **$10.43**
- Pass@3로 해결한 task 27개당 비용: 약 **$52.94**

`costPerPass`는 성공한 시도에만 든 비용이 아니다. 실패한 task와 나머지 시도에 쓴 비용도 포함한다. 사람이 정답을 선택·수정하는 비용이나 production 운영 비용을 포함하는지는 확인되지 않는다.

24개 모델 모두에서 rollout 비용 배열의 합과 `totalCost`가 `$0.002` 이내로 일치했다. 공개 데이터에서 비용 집계를 검증할 수는 있지만, 공급자 단가의 기준일·cache 할인·reasoning token·도구 실행료·judge 비용 포함 여부까지 확인한 것은 아니다. ([비교 데이터][3])

token은 provider가 보고한 rollout 단위 input·output 사용량이고, 공개 비교 데이터에는 cache read·write token 배열도 있다. 이 수치를 한 번의 context 길이와 동일하게 해석하지 않는다. 반복 모델 호출이 많은 agent에서는 rollout 전체 사용량이 context window보다 커질 수 있다. `meanTurns`는 시도당 assistant turn 수이며 tool call 수와 별도 지표다. ([지표 label][2], [비교 데이터][3])

## 6. Head to head의 진단 방법

### Task 결과의 교집합

두 모델이 모두 완전 해결한 task, 한쪽만 해결한 task, 양쪽 모두 해결하지 못한 task를 비교한다. 여기서 해결은 task별 Pass@3다. 기본 비교인 Astra와 Fable 5.1은 각각 **양쪽 11개·Astra만 15개·Fable만 16개·양쪽 실패 95개**이며 합계는 137개다. ([Head to head][6], [비교 데이터][3])

이 교집합은 모델들의 강점이 얼마나 겹치는지 보여 준다. 두 모델의 정답 합집합을 production routing 성능으로 읽으려면 실행 전에 적절한 모델을 고르거나 실행 후 정답을 판별하는 별도 방법이 필요하다.

### Task category별 reward

category에 속한 task의 `meanScore`를 평균한다. task 수는 분모에 포함되며 네 주요 category 밖의 14개도 `Other`로 표시한다. 원본 metadata의 `excludedCount: 14`를 보고 전체 평가에서 14개가 빠졌다고 판단하면 안 된다. 렌더링 코드는 `Flex`와 `Additional`을 `Other`로 묶고, 화면에 137개 모두를 표시한다. ([비교 데이터·표시 코드][3])

### Resource 분포

화면은 episode cost, assistant turns, input tokens, output tokens를 **Gaussian kernel density estimate**로 표현하고 median을 선으로 표시한다. 두 모델의 값을 합친 x축을 p99에서 잘라 보여 준다. 따라서 곡선은 관측값을 평활화한 분포이며 신뢰구간이 아니다. 긴 꼬리의 극단적인 실행을 전부 보여 주지도 않는다. ([Head to head][6], [분포 표시 코드][2])

### Turn 분류

모델의 전체 assistant turn을 다음 다섯 영역으로 나눠 비중을 보여 준다. ([Head to head][6])

- Plan & tool discovery
- Evidence & interpretation
- Accounting & calculation
- Production & quality
- Final response

공개 데이터의 분모는 모델별 전체 turn 수다. 오래 실행한 rollout이 더 많은 turn을 기여하므로, task마다 같은 비중으로 계산한 평균 행동 비율과는 다르다. 분류자의 prompt·사람 검증·분류 정확도는 확인되지 않는다. ([비교 데이터][3])

### 실패 원인 분류

실패한 rollout에서 **가장 먼저 나타난 root-cause failure**를 Evidence gathering, Data interpretation, Accounting judgment, Calculation & reconciliation, Prompt following, Other로 분류한다. 분모는 전체 task가 아니라 **실패한 시도 수**다. 같은 task의 세 번 실패가 각각 기여할 수 있다. ([Head to head][6], [비교 데이터][3])

따라서 이 비율은 한 실행에서 발생한 모든 오류의 빈도가 아니다. 앞선 근거 수집 실패가 뒤의 회계 판단 오류로 이어져도 첫 원인만 대표할 수 있다. 코드에서 `UNDETERMINED`와 `EXECUTION_FAILURE`는 화면의 `Other`로 합쳐지므로, `Other`를 회계 업무의 기타 실수만으로 해석하지 않는다. 실패 taxonomy의 제작·검증 절차는 확인되지 않는다. ([비교 데이터·표시 코드][3])

## 7. 공개 예제로 보는 채점 경계

공식 페이지는 법률 회사의 FY2024 대손충당금을 계산하고 기록 잔액과 비교해 수정 분개를 제안하는 GPT-5.6 Sol의 실행을 보여 준다. **12 turn·72초·4/4 기준 통과**라는 결과다. 전체 raw trace 대신 선택한 요청 필드와 결과 요약을 제공한다. ([공개 예제][8])

중요한 검토 지점은 두 가지다.

1. QuickBooks 조회가 빈 결과여도 다른 장부·재무제표 export에 기록 잔액이 있으므로 0으로 간주하지 않는다.
2. 작업용 spreadsheet의 계산율을 그대로 믿지 않고 기업의 회계 정책과 대조한다. 연체 31~60일 구간에 쓰인 12.5%가 정책의 15%와 다르다.

공개된 결과는 다음 네 rubric에 대응한다. ([공개 예제][8])

| 기준 | 요구한 최종 산출물 |
| --- | --- |
| 필요한 충당금 | USD 222,011.31 |
| 기록액과 차이 | USD 881.70 증가 |
| 수정 분개 | 6990 Bad Debt Expense 차변·1110 Allowance for Doubtful Accounts 대변, 각각 USD 881.70 |
| 분개 수 제한 | 두 줄로 구성된 분개 한 개만 제안 |

이 예제에서 agent는 분개를 **제안만 했고 저장하지 않았다**. 따라서 이 성공은 QuickBooks에 올바르게 posting했다는 검증이 아니다. `Data Entry` 같은 다른 task가 실제 상태 변경을 어떻게 평가하는지는 전체 rubric과 환경을 확보해야 확인할 수 있다.

또한 업무 근거를 추가하지 않는 tool 제거 turn이 실행 과정에 포함돼도 최종 기준은 모두 통과했다. 이는 적어도 이 예제의 4개 기준이 최종 답의 정확성·출력 범위에 집중한다는 뜻이다. 실행 효율은 점수와 함께 비용·turn으로 별도 관찰한다.

## 8. 공개 범위와 독립 재현의 한계

**결과 데이터 일부는 공개돼 있다.** 공식 페이지의 JavaScript에는 다음 자료가 포함돼 있으며, 이는 단순 leaderboard screenshot보다 넓은 공개 범위다. ([결과 데이터][2], [비교 데이터][3])

| 공개 자료 | 확인 가능한 것 |
| --- | --- |
| 모델별 aggregate metrics | reward, 성공률, 비용, 시간, tool call, turn, token 통계 |
| Rollout별 수치 배열 | 점수·비용·turn·tool call·token 등 분포와 집계 재계산 |
| 익명 task ID별 모델 결과 | task별 평균 점수와 Pass@3 여부, 모델 간 결과 교집합 |
| Task taxonomy | category·subcategory·난이도 label |
| 행동·실패 분류 집계 | turn 분류와 실패 원인 비중 |
| 예제 한 개 | 과제 설명, 실행 요약, 최종 답, 4개 rubric 판정 |

반면 전체 137개 task의 prompt·정답·rubric, 22개 world의 입력 파일과 초기 회계 시스템 snapshot, 전체 agent trajectory, 해당 평가의 runner·grader는 확보하지 못했다. 공개 frontend 코드는 **결과 표시 코드**이며 eval 실행 코드와 구분해야 한다.

공개 결과 배열로 지표 집계를 확인하는 것과, 새로운 모델을 같은 조건에서 실행하고 다시 채점하는 것은 다른 검증이다. 현재 확보한 자료로는 전자를 수행했으며 후자를 수행하지 않았다.

일반화에도 다음 제한이 있다.

- 137개 고난도 합성 task의 해결률은 회계 업무 전체의 자동화율이 아니다.
- 같은 world의 task는 공통 자료·업무 맥락을 공유할 수 있다. 불확실성을 추정할 때 task 간 독립성을 무조건 가정하기 어렵다.
- 화면에는 결과의 신뢰구간과 유의성 검정이 없다. 반복 3회와 유한 task에서 작은 차이를 신중하게 읽어야 한다.
- LLM judge 검증 자료를 확보하지 못했으므로 판정 오류·편향이 점수에 미치는 정도를 정량화할 수 없다.
- 실제 제품의 통제·승인·감사·사용자 질의·운영 장애 대응은 별도 평가가 필요하다.

## 9. APEX-Accounting과 구분할 조건

Mercor가 공개한 **APEX-Accounting은 160개 task·10개 world·task당 8회 실행**을 사용하며, 1개 world·10개 task의 dev set을 공개한다. 그 비공개 평가 dataset과 공개 dev set은 현재 Ramp Accounting Bench의 137개 task를 내려받는 경로가 아니다. ([Mercor 발표][4], [dev set][5])

APEX의 전문가 수·judge 일치율·최대 step·token·예산·harness 실험을 Ramp Accounting Bench의 설정으로 옮기지 않는다. 페이지 bundle에 `APEX Accounting`이라는 내부 이름이 남아 있지만, 내부 이름만으로 dataset의 동일성이나 선별 관계가 입증되지는 않는다. ([결과 데이터][2])

현재 Ramp Accounting Bench의 설정을 인용할 때는 **137 task·22 world·3회·GPT-5.6 Luna judge**와 확인 날짜를 함께 기록한다. 동일한 `Mean Criteria@3` 이름도 입력 dataset·judge·harness가 다르면 점수 자체를 직접 비교할 근거가 되지 않는다.

## 출처

모든 출처는 2026-09-30에 확인했다. JavaScript bundle URL은 조회 당시 페이지가 제공한 파일이며, 사이트 갱신 시 파일명이 바뀔 수 있다.

- [Ramp Accounting Bench][1]: About의 데이터·harness·judge 설명, [Explore][7]의 실행 조건, [Head to head][6]의 진단 방법, [공개 예제][8]의 실행·채점 과정.
- [공식 결과 데이터 bundle][2]: 모델별 aggregate metrics, 지표 label과 결과 표시 코드.
- [공식 비교 데이터 bundle][3]: rollout별 수치 배열, 익명 task별 결과, task taxonomy, 행동·실패 분류 집계. 본문의 집계 재계산에 사용했다.
- [Mercor의 APEX-Accounting 발표][4]: Ramp Accounting Bench와 구분해야 하는 APEX의 데이터 규모·반복 횟수·공개 범위.
- [APEX-Accounting 공개 dev set][5]: 공개 예제와 비공개 채점용 dataset의 경계.

[1]: https://labs.ramp.com/ramp-accounting-bench
[2]: https://labs.ramp.com/assets/UnsettledAccountingBench-_IHqeKkp.js
[3]: https://labs.ramp.com/assets/HeadToHeadPage-DQc-MwQI.js
[4]: https://www.mercor.com/blog/introducing-the-ai-productivity-index-for-accounting/
[5]: https://huggingface.co/datasets/mercor/apex-accounting
[6]: https://labs.ramp.com/ramp-accounting-bench#head-to-head
[7]: https://labs.ramp.com/ramp-accounting-bench#explore
[8]: https://labs.ramp.com/ramp-accounting-bench#task-example
