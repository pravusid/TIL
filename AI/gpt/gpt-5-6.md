# GPT-5.6

#chatgpt

<https://openai.com/index/gpt-5-6/>

## 모델 등급: Sol / Terra / Luna

| 모델      | 포지션             | API 가격 입력/출력 | 적합한 작업                       |
| --------- | ------------------ | ------------------ | --------------------------------- |
| **Sol**   | 최고 성능형        | $5 / $30           | 고난도 코딩·연구·장기 에이전트    |
| **Terra** | 성능·비용 균형형   | $2.5 / $15         | 일반적인 프로덕션 에이전트        |
| **Luna**  | 속도·비용 최적화형 | $1 / $6            | 대량 처리·반복 작업·간단한 자동화 |

가격 단위는 100만 토큰이다. Terra는 GPT-5.5급 성능을 더 낮은 비용으로 제공하며, Luna는 제품군 중 가장 빠르고 저렴하다. `Sol`, `Terra`, `Luna`는 독립적으로 발전하는 성능 등급이다. 위 가격은 출시 시점 기준이며, 7월 30일부터 Terra는 20%, Luna는 80% 인하됐다(2.1절 참고).

## 추론 수준: `max`와 `ultra`

### `max`

기존 `xhigh`보다 더 많은 시간과 연산을 사용해 다음을 수행한다.

- 여러 해결책 탐색
- 가정과 결과 검증
- 접근법 수정
- 최종 답변 재검토

즉, **단일 모델이 하나의 문제를 깊게 추론하는 모드**다. 복잡한 버그 분석, 아키텍처 설계, 수학·과학 문제에 적합하다.

### `ultra`

기본적으로 **4개의 에이전트를 병렬 실행한 뒤 결과를 통합**한다. 토큰 사용량은 늘지만, 병렬화 가능한 작업의 품질을 높이고 완료 시간을 줄이는 데 초점을 둔다.

적합한 작업은 다음과 같다.

- 여러 출처를 동시에 조사하는 리서치
- 구현·테스트·보안 검토의 병렬 수행
- 여러 해결책의 독립 탐색과 비교
- 대규모 저장소의 영역별 분석

> **`max`** = 단일 모델의 심층 추론
> **`ultra`** = 다중 에이전트의 병렬 작업과 통합

`ultra`는 ChatGPT Work의 Pro·Enterprise와 Codex의 Plus 이상에서 제공된다.

## Programmatic Tool Calling

Programmatic Tool Calling은 모델이 **메모리 안에서 경량 프로그램을 실행해 여러 도구를 조정하는 기능**이다. Responses API에서 제공된다.

주요 기능은 다음과 같다.

- 여러 API와 도구의 호출 순서 제어
- 반복 호출과 조건 분기
- 중간 결과 필터링·집계
- 진행 상태에 따른 다음 행동 선택
- 필요한 데이터만 모델 문맥에 전달

### 기존 방식과의 차이

```text
기존 방식
모델 → 도구 호출 → 전체 결과 반환
     → 모델 판단 → 다음 도구 호출
```

```text
Programmatic Tool Calling
모델 → 프로그램 작성
     → 여러 도구 호출·필터링·집계
     → 정제된 결과만 반환
```

이를 통해 다음 효과를 기대할 수 있다.

- 토큰 사용량 감소
- 모델과 도구 사이의 왕복 횟수 감소
- 복잡한 도구 흐름의 안정성 향상
- 장기 작업에서 사용자 개입 감소

---

## 1. 요약 결론

### 1.1 작업 유형별 추천

| 작업 유형                                | 데일리 드라이버 | 어려운 작업용  | 핵심 근거                                                                       |
| ---------------------------------------- | --------------- | -------------- | ------------------------------------------------------------------------------- |
| 일반 코딩·리팩터링·디버깅                | **Sol Medium**  | **Sol High**   | CursorBench와 DeepSWE에서 Medium이 비용 변곡점, High가 현실적인 고난도 상한     |
| GitHub PR 리뷰·코드 리뷰 봇              | **Terra High**  | **Terra High** | 실사용 사례에서 약 40% 빠르고 품질 저하가 거의 없음; XHigh는 리뷰 개선이 미미함 |
| 대규모 저장소·장기 에이전트 코딩         | **Sol Medium**  | **Sol High**   | DeepSWE에서 High 이후 XHigh·Max의 추가 비용 대비 성공률 상승이 작음             |
| 간단한 코드 수정·테스트·대량 반복 코딩   | **Luna High**   | **Sol Medium** | 저비용 반복 실행은 Luna가 유리하고, 실패 항목만 Sol로 승격 가능                 |
| 문서·리서치·보고서·슬라이드·스프레드시트 | **Luna Max**    | **Sol XHigh**  | GDPval에서 Luna Max가 가장 강한 실무 가성비, 최고 품질 구간은 Sol XHigh         |
| 제품 기획·아키텍처·복합 분석             | **Sol Medium**  | **Sol XHigh**  | Intelligence Index에서 Sol이 범용 추론 우위, Max는 한계효율 낮음                |
| 요약·분류·변환·대량 콘텐츠 처리          | **Luna High**   | **Luna Max**   | 절대 비용이 낮고 High까지 효율이 좋으며 Max도 저렴함                            |
| 최고 품질의 최종 산출물                  | **Sol High**    | **Sol XHigh**  | XHigh가 실질적인 프리미엄 상한, Max는 비용 증가 대비 점수 상승이 작음           |
| 실패 비용이 매우 큰 1회성 작업           | —               | **Sol Max**    | 가성비보다는 절대 최고점이 중요한 예외적 상황                                   |

#### 1.1.1 가격 변경 후 작업 유형별 추천

Luna −80%, Terra −20%, Sol 동결을 반영한 결과다. 코딩 계열 세 벤치마크(CursorBench·DeepSWE·FrontierCode 1.1)에서 **Luna Max가 Sol Medium을 지배**하게 되어 코딩 Daily driver가 바뀐다. 지식작업·복합 추론 추천은 유지된다.

| 작업 유형                                | 데일리 드라이버 | 어려운 작업용  | 변경       | 핵심 근거                                                                          |
| ---------------------------------------- | --------------- | -------------- | ---------- | ---------------------------------------------------------------------------------- |
| 일반 코딩·리팩터링·디버깅                | **Luna Max**    | **Sol High**   | Daily 변경 | 세 코딩 벤치마크 모두에서 Luna Max가 Sol Medium보다 싸고 점수가 같거나 높음        |
| GitHub PR 리뷰·코드 리뷰 봇              | **Terra High**  | **Terra High** | 유지       | 지연시간·처리량 근거이며 점수 근거가 아님. 가격 변동과 무관                        |
| 대규모 저장소·장기 에이전트 코딩         | **Luna Max**    | **Sol High**   | Daily 변경 | DeepSWE에서 Luna Max 67%/$0.61 vs Sol Medium 61%/$1.86                             |
| 간단한 코드 수정·테스트·대량 반복 코딩   | **Luna High**   | **Luna Max**   | Hard 변경  | Sol Medium은 Luna Max보다 낮아 승격이 역행. 잔여 실패만 Sol High로 올린다          |
| 문서·리서치·보고서·슬라이드·스프레드시트 | **Luna Max**    | **Sol XHigh**  | 유지       | GDPval frontier 유지. Luna Max 비용이 $0.51→$0.10으로 내려가 격차가 커짐           |
| 제품 기획·아키텍처·복합 분석             | **Sol Medium**  | **Sol XHigh**  | 유지       | Intelligence Index에서 Sol Medium 54 > Luna Max 51. 코딩 결과가 적용되지 않는 용도 |
| 요약·분류·변환·대량 콘텐츠 처리          | **Luna High**   | **Luna Max**   | 유지       | GDPval Luna High 1472/$0.04, Luna Max 1592/$0.10                                   |
| 최고 품질의 최종 산출물                  | **Sol High**    | **Sol XHigh**  | 유지       | GDPval Elo 1630·1702로 frontier 유지. 코딩 산출물이면 Sol High가 상한              |
| 실패 비용이 매우 큰 1회성 작업           | —               | **Sol Max**    | 근거 축소  | 코딩 벤치마크 한계 가성비 0.54. GDPval Elo 1748이 필요할 때만 정당화됨             |

변경의 배경:

- **Luna Max가 코딩 frontier의 저비용 구간을 장악했다.** CursorBench 61.1%/$0.37, DeepSWE 67%/$0.61, FrontierCode 40%/$0.50이다. 같은 벤치마크에서 Sol Medium은 60.0%/$1.83, 61%/$1.86, 40%/$3.05로 모두 더 비싸면서 점수가 같거나 낮다.
- **Sol Medium은 세 코딩 벤치마크 모두에서 Pareto frontier 밖으로 나갔다.** 남은 근거는 Intelligence Index 하나뿐이며, 그 용도가 "제품 기획·아키텍처·복합 분석" 행이다.
- **Sol High는 유지된다.** DeepSWE 69%/$3.47, FrontierCode 45%/$4.10으로 두 벤치마크 모두 frontier에 있다.
- **Sol XHigh·Max의 한계 가성비는 매우 낮다.** FrontierCode에서 High→XHigh 2.0, XHigh→Max 0.54다. 지식작업(GDPval)에서는 Sol XHigh가 여전히 유효하므로 용도별로 구분했다.
- **Terra는 Max만 frontier에 남는다.** Terra Low~High는 전 벤치마크에서 Luna Max에 지배당한다. Terra High 추천은 점수가 아니라 지연시간 근거이므로 별도로 유지한다.

FrontierCode 1.1 수치는 그래프에서 읽은 근사값이며, reasoning level 매핑은 곡선 순서로 추정했다.

Agent Arena형 장기 도구 세션은 코딩 벤치마크와 별도 작업군으로 분리한다. 비용 우선 후보는 **Luna XHigh**이고, 품질 우선 후보는 **Sol XHigh**다. 근거와 예외는 7.5절에서 설명한다.

### 1.2 가장 단순한 운영안

| 역할              | 권장 설정      |
| ----------------- | -------------- |
| 범용 Daily driver | **Sol Medium** |
| 범용 Hard driver  | **Sol XHigh**  |

### 1.3 가장 비용 효율적인 운영안

| 역할                      | 권장 설정     |
| ------------------------- | ------------- |
| 대량·간단 작업            | **Luna High** |
| 일반 지식작업             | **Luna Max**  |
| 어려운 코딩               | **Sol High**  |
| 어려운 지식작업·복합 추론 | **Sol XHigh** |
| 최후 에스컬레이션         | **Sol Max**   |

---

## 2. 분석 방법

인접한 추론 수준으로 한 단계 올렸을 때의 **한계 가성비**를 계산했다.

```text
한계 가성비 = 점수 증가량(ΔScore) / 비용 증가량(ΔCost)
```

- CursorBench·DeepSWE: 추가 비용 1달러당 점수 또는 Pass@1 상승폭
- GDPval-AA v2: 추가 비용 1달러당 Elo 상승폭
- Intelligence Index: 추가 비용 1달러당 지수 상승폭

한계 가성비가 최대인 단계는 수학적 효율이 가장 높은 지점이다. 그러나 실제 운영에서는 절대 성능, 실패 비용, 검증 가능성, 재시도 전략을 함께 고려하여 **실사용 권장 수준**을 별도로 정했다.

### 2.1 GPT-5.6 API 가격 변동

OpenAI 발표에 따르면 7월 30일부터 GPT-5.6 Terra 가격은 20%, Luna 가격은 80% 인하됐다.

| 모델  | 기존 입력 / 1M tokens | 신규 입력 / 1M tokens | 기존 출력 / 1M tokens | 신규 출력 / 1M tokens | 변동 |
| ----- | --------------------: | --------------------: | --------------------: | --------------------: | ---: |
| Terra |                 $2.50 |                 $2.00 |                $15.00 |                $12.00 | -20% |
| Luna  |                 $1.00 |                 $0.20 |                 $6.00 |                 $1.20 | -80% |

기존 가격은 OpenAI가 공개한 인하율을 신규 가격에 역산한 값이다. 단위는 1M tokens이며 API 가격 기준이다. 아래 벤치마크의 `평균 비용/작업`은 기존 비용에 같은 인하율을 적용한 신규 추정치다. 입력·출력 token mix와 작업 조건은 가격 변경 전과 같다고 가정했다.

출처: [OpenAI — Advancing the price-performance frontier with GPT-5.6](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)

`평균 비용/작업`은 표시 단위로 반올림했으며, 한계 가성비는 반올림 전 비용으로 계산했다.

---

## 3. CursorBench 3.2

코드 편집·저장소 작업 중심의 코딩 벤치마크로 해석한다.

### 3.1 전체 점수와 비용

| 모델  | 수준   |  점수 | 평균 비용/작업 (기존 → 신규) |
| ----- | ------ | ----: | ---------------------------: |
| Sol   | Low    | 52.6% |                        $0.95 |
| Sol   | Medium | 60.0% |                        $1.83 |
| Sol   | High   | 63.5% |                        $2.62 |
| Sol   | XHigh  | 64.5% |                        $3.67 |
| Sol   | Max    | 67.2% |                        $5.22 |
| Terra | Low    | 46.9% |                $0.50 → $0.40 |
| Terra | Medium | 50.3% |                $0.58 → $0.46 |
| Terra | High   | 54.2% |                $0.84 → $0.67 |
| Terra | XHigh  | 59.2% |                $1.36 → $1.09 |
| Terra | Max    | 64.9% |                $2.73 → $2.18 |
| Luna  | Low    | 37.6% |                $0.15 → $0.03 |
| Luna  | Medium | 47.7% |                $0.37 → $0.07 |
| Luna  | High   | 56.8% |                $0.77 → $0.15 |
| Luna  | XHigh  | 57.7% |                $1.07 → $0.21 |
| Luna  | Max    | 61.1% |                $1.85 → $0.37 |

### 3.2 한계 가성비

| 모델  | Low→Medium | Medium→High | High→XHigh | XHigh→Max |
| ----- | ---------: | ----------: | ---------: | --------: |
| Sol   |   **8.41** |        4.43 |       0.95 |      1.74 |
| Terra |  **53.12** |       18.75 |      12.02 |      5.20 |
| Luna  | **229.55** |      113.75 |      15.00 |     21.79 |

단위: 점수 %p / 추가 $1

### 3.3 해석

- **Sol:** Medium에서 가장 효율적이며, High 이후 한계효율이 급격히 감소한다.
- **Terra:** 수학적 최고는 Medium이지만 High~XHigh까지도 상대적으로 완만하게 효율이 감소한다.
- **Luna:** Medium이 최고 효율이지만 High까지 효율이 매우 높고, XHigh에서 급락한다.

### 3.4 CursorBench 추천

| 모델  | 수학적 최고 가성비 | 실사용 추천         |
| ----- | ------------------ | ------------------- |
| Sol   | Medium             | **Medium**          |
| Terra | Medium             | **High 또는 XHigh** |
| Luna  | Medium             | **High**            |

---

## 4. DeepSWE v1.1

장기 소프트웨어 엔지니어링 과제를 수행하는 자율 코딩 에이전트 성능으로 해석한다.

### 4.1 전체 점수와 비용

| 모델  | 수준   | Pass@1 | 평균 비용/작업 (기존 → 신규) |
| ----- | ------ | -----: | ---------------------------: |
| Sol   | Low    |    45% |                        $1.07 |
| Sol   | Medium |    61% |                        $1.86 |
| Sol   | High   |    69% |                        $3.47 |
| Sol   | XHigh  |    71% |                        $4.70 |
| Sol   | Max    |    73% |                        $8.39 |
| Terra | Low    |    24% |                $0.43 → $0.34 |
| Terra | Medium |    35% |                $0.58 → $0.46 |
| Terra | High   |    54% |                $1.13 → $0.90 |
| Terra | XHigh  |    60% |                $2.13 → $1.70 |
| Terra | Max    |    70% |                $4.95 → $3.96 |
| Luna  | Low    |     2% |                $0.07 → $0.01 |
| Luna  | Medium |    11% |                $0.22 → $0.04 |
| Luna  | High   |    44% |                $0.78 → $0.16 |
| Luna  | XHigh  |    57% |                $1.54 → $0.31 |
| Luna  | Max    |    67% |                $3.03 → $0.61 |

### 4.2 한계 가성비

| 모델  | Low→Medium | Medium→High | High→XHigh | XHigh→Max |
| ----- | ---------: | ----------: | ---------: | --------: |
| Sol   |  **20.25** |        4.97 |       1.63 |      0.54 |
| Terra |  **91.67** |       43.18 |       7.50 |      4.43 |
| Luna  | **300.00** |      294.64 |      85.53 |     33.56 |

단위: Pass@1 %p / 추가 $1

### 4.3 해석

#### Sol

- Low→Medium이 가장 효율적이다.
- Medium→High에서 성공률이 8%p 상승하지만 비용은 $1.61 증가한다.
- High→XHigh, XHigh→Max는 각각 2%p만 상승한다.
- **일반 코딩은 Medium, 어려운 코딩은 High**가 가장 현실적이다.

#### Terra

- Medium이 수학적 최고 효율이다.
- Medium→High도 34.55%p/$로 충분히 효율적이다.
- High 이후 한계효율이 크게 떨어진다.
- Terra를 사용해야 한다면 **High**가 적절하다.

#### Luna

- Medium과 High의 한계효율 차이가 거의 없다.
- Medium 11%에서 High 44%로 상승하므로 실사용에서는 High까지 올리는 편이 합리적이다.
- XHigh도 중간 품질 구간에서 활용 가능하지만 자율 코딩 Daily driver로는 성공률이 낮다.

### 4.4 DeepSWE 추천

| 모델  | 수학적 최고 가성비 | 실사용 추천                        |
| ----- | ------------------ | ---------------------------------- |
| Sol   | Medium             | **Medium**, 어려운 작업은 **High** |
| Terra | Medium             | **High**                           |
| Luna  | Medium             | **High**                           |

### 4.5 목표 성공률별 선택

| 목표 Pass@1 | 권장 설정  | 기존 비용 → 신규 비용 |
| ----------- | ---------- | --------------------: |
| 약 40%      | Luna High  |         $0.78 → $0.16 |
| 약 50%      | Terra High |         $1.13 → $0.90 |
| 약 55%      | Luna XHigh |         $1.54 → $0.31 |
| 약 60%      | Sol Medium |                 $1.86 |
| 약 65%      | Luna Max   |         $3.03 → $0.61 |
| 약 69%      | Sol High   |                 $3.47 |
| 약 71%      | Sol XHigh  |                 $4.70 |
| 최고 점수   | Sol Max    |                 $8.39 |

---

## 5. GDPval-AA v2

문서·슬라이드·스프레드시트·다이어그램 등 실제 지식작업 결과물을 평가한다. 인간 전문가 결과물은 Elo 1,000에 고정되어 있다.

### 5.1 전체 점수와 비용

| 모델  | 수준          |  Elo | 평균 비용/작업 (기존 → 신규) |
| ----- | ------------- | ---: | ---------------------------: |
| Sol   | Non-reasoning | 1384 |                        $0.32 |
| Sol   | Low           | 1445 |                        $0.33 |
| Sol   | Medium        | 1562 |                        $0.74 |
| Sol   | High          | 1630 |                        $1.37 |
| Sol   | XHigh         | 1702 |                        $2.11 |
| Sol   | Max           | 1748 |                        $3.49 |
| Terra | Non-reasoning | 1239 |                $0.16 → $0.13 |
| Terra | Low           | 1249 |                $0.11 → $0.09 |
| Terra | Medium        | 1404 |                $0.23 → $0.18 |
| Terra | High          | 1513 |                $0.61 → $0.49 |
| Terra | XHigh         | 1572 |                $0.92 → $0.74 |
| Terra | Max           | 1593 |                $1.44 → $1.15 |
| Luna  | Non-reasoning | 1068 |                $0.04 → $0.01 |
| Luna  | Low           | 1146 |                $0.04 → $0.01 |
| Luna  | Medium        | 1273 |                $0.07 → $0.01 |
| Luna  | High          | 1472 |                $0.21 → $0.04 |
| Luna  | XHigh         | 1539 |                $0.33 → $0.07 |
| Luna  | Max           | 1592 |                $0.51 → $0.10 |

### 5.2 한계 가성비

| 모델  |   Low→Medium | Medium→High | High→XHigh | XHigh→Max |
| ----- | -----------: | ----------: | ---------: | --------: |
| Sol   |   **285.37** |      107.94 |      97.30 |     33.33 |
| Terra |  **1614.58** |      358.55 |     237.90 |     50.48 |
| Luna  | **21166.67** |     7107.14 |    2791.67 |   1472.22 |

단위: Elo / 추가 $1

### 5.3 모델별 해석

#### Sol

- Medium이 첫 번째 가성비 변곡점이다.
- High와 XHigh의 한계효율은 비슷하며, 높은 품질이 필요하면 XHigh까지 합리적이다.
- Max는 XHigh보다 $1.38 비싸지만 Elo는 46만 증가한다.

#### Terra

- Medium이 수학적 최고지만 High까지는 충분히 효율적이다.
- 모델 내부 추천은 High다.
- 전체 패밀리 비교에서는 거의 모든 수준이 Luna 또는 Sol에 의해 비용·점수 양쪽에서 지배된다.

#### Luna

- Medium이 수학적 최고 효율이다.
- Medium→High도 1421.43 Elo/$로 매우 높다.
- High 이후 효율은 떨어지지만 절대 비용이 낮다.
- **Luna Max는 Sol Medium보다 저렴하면서 Elo가 높다.**

### 5.4 전체 Pareto frontier

| 설정          |      Elo | 기존 비용 → 신규 비용 |
| ------------- | -------: | --------------------: |
| Luna Low      |     1146 |         $0.04 → $0.01 |
| Luna Medium   |     1273 |         $0.07 → $0.01 |
| Luna High     |     1472 |         $0.21 → $0.04 |
| Luna XHigh    |     1539 |         $0.33 → $0.07 |
| **Luna Max**  | **1592** |     **$0.51 → $0.10** |
| **Sol High**  | **1630** |             **$1.37** |
| **Sol XHigh** | **1702** |             **$2.11** |
| Sol Max       |     1748 |                 $3.49 |

### 5.5 GDPval 추천

| 운영 목적            | 권장 설정     |
| -------------------- | ------------- |
| 저비용 대량 지식작업 | Luna High     |
| 일반 지식작업 기본값 | **Luna Max**  |
| 1600 Elo 이상        | **Sol High**  |
| 1700 Elo 이상        | **Sol XHigh** |
| 절대 최고 품질       | Sol Max       |

---

## 6. Artificial Analysis Intelligence Index

지식·추론·수학·코딩·에이전트 작업을 합성한 범용 종합 지수다. 아래 비용은 제공된 그래프를 기준으로 읽은 근사값이며, 센트 단위 반올림 오차가 있을 수 있다.

### 6.1 전체 점수와 비용

| 모델  | 수준   | Intelligence Index | 평균 비용/작업 (기존 → 신규) |
| ----- | ------ | -----------------: | ---------------------------: |
| Sol   | Low    |                 49 |                     약 $0.20 |
| Sol   | Medium |                 54 |                     약 $0.31 |
| Sol   | High   |                 56 |                     약 $0.45 |
| Sol   | XHigh  |                 58 |                     약 $0.68 |
| Sol   | Max    |                 59 |                     약 $1.04 |
| Terra | Low    |                 41 |          약 $0.10 → 약 $0.08 |
| Terra | Medium |                 46 |          약 $0.13 → 약 $0.10 |
| Terra | High   |                 49 |          약 $0.24 → 약 $0.19 |
| Terra | XHigh  |                 52 |          약 $0.33 → 약 $0.26 |
| Terra | Max    |                 55 |          약 $0.55 → 약 $0.44 |
| Luna  | Low    |                 33 |          약 $0.04 → 약 $0.01 |
| Luna  | Medium |                 38 |          약 $0.05 → 약 $0.01 |
| Luna  | High   |                 46 |          약 $0.09 → 약 $0.02 |
| Luna  | XHigh  |                 49 |          약 $0.14 → 약 $0.03 |
| Luna  | Max    |                 51 |          약 $0.21 → 약 $0.04 |

### 6.2 한계 가성비

| 모델  | Low→Medium | Medium→High | High→XHigh | XHigh→Max |
| ----- | ---------: | ----------: | ---------: | --------: |
| Sol   |   **45.5** |        14.3 |        8.7 |       2.8 |
| Terra |  **208.3** |        34.1 |       41.7 |      17.1 |
| Luna  | **2500.0** |      1000.0 |      300.0 |     142.9 |

단위: Intelligence Index / 추가 $1

### 6.3 해석

- **Luna:** High가 효율 변곡점이며 Max도 절대 비용이 매우 낮다.
- **Terra:** 모델 내부에서는 XHigh까지 고려 가능하지만 전체 패밀리에서는 다른 설정에 의해 지배된다.
- **Sol:** Medium이 명확한 첫 번째 변곡점이며, XHigh가 프리미엄 품질의 실질적 상한이다.

### 6.4 전체 Pareto frontier

| 설정           |   지수 | 기존 비용 → 신규 비용 |
| -------------- | -----: | --------------------: |
| Luna Low       |     33 |         $0.04 → $0.01 |
| Luna Medium    |     38 |         $0.05 → $0.01 |
| Luna High      |     46 |         $0.09 → $0.02 |
| Luna XHigh     |     49 |         $0.14 → $0.03 |
| **Luna Max**   | **51** |     **$0.21 → $0.04** |
| **Sol Medium** | **54** |             **$0.31** |
| **Sol High**   | **56** |             **$0.45** |
| **Sol XHigh**  | **58** |             **$0.68** |
| Sol Max        |     59 |                 $1.04 |

결과적으로 범용 지수에서는 다음 구조가 가장 단순하다.

```text
저비용·중간 성능: Luna
54점 이상 고성능: Sol
Terra: Pareto frontier에서 제외
```

---

## 7. 벤치마크 통합 해석

### 7.1 코딩 작업

#### Daily driver: Sol Medium

- CursorBench에서 Medium이 Sol의 가장 효율적인 상승 지점이다.
- DeepSWE에서 61% Pass@1을 기록한다.
- High 대비 비용 절감폭이 크면서 실사용 성공률이 충분하다.

#### Hard driver: Sol High

- DeepSWE에서 69% Pass@1이다.
- XHigh는 71%로 2%p만 높지만 비용은 $1.23 증가한다.
- Max는 73%지만 비용이 $8.39로 크게 증가한다.

#### 저비용 코딩: Luna High

적합한 작업:

- 작은 범위의 CRUD 수정
- 테스트·타입·주석 생성
- 단순 리팩터링
- 반복적인 코드 변환
- 검증 가능한 대량 작업

DeepSWE Pass@1 44%이므로 장기 자율 코딩의 단일 기본 모델로는 부족하다. 실패 항목을 Sol로 승격하는 구조가 적절하다.

#### GitHub PR 리뷰·코드 리뷰 봇: Terra High

벤치마크와 별개로 Peter Steinberger(@steipete)는 GitHub 리뷰 봇 `clawsweeper`를 5.6 Terra High로 전환한 실사용 결과를 공유했다.

- 전체적으로 약 **40% 빠르며**, 품질 저하는 거의 없었다.
- 5.5보다 모든 측면에서 나았고, 비용도 크게 낮았다.
- XHigh도 시험했지만 속도 이점이 사라졌고, 리뷰 평가에서 눈에 띄는 개선은 없었다.

따라서 지연시간·처리량·비용이 중요한 GitHub PR 리뷰 자동화에서는 **Terra High를 우선 기본값으로 검증**하고, 리뷰 품질 개선이 확인되지 않는 한 XHigh로 자동 승격하지 않는 편이 합리적이다. 이 사례를 모든 코딩 작업에 일반화하지는 않는다.

#### Trevin Chow의 adversarial code review 후속 결과

- **비교 기준:** 토큰 수가 아니라 탐지율·API 비용·wall-clock time. Luna의 토큰당 API 단가는 Sol의 약 1/5.
- **High → Medium reasoning:** 같은 버그 탐지, 토큰 30~70%↓·지연시간 약 30%↓. High-tier 추가 이득은 미미.
- **Luna XHigh vs Sol Medium:** JavaScript 92% 동률(약 70% API 비용↓), Python 100% 동률, Go 100% 동률.
- Trevin은 Sol Medium 대비 약 **30% 비용 절감**을 이유로 Luna XHigh를 adversarial 리뷰에 사용.
- **Terra High:** JavaScript 78%, Python 100%, Go 67%; API 가격은 미공개.
- **시간 trade-off:** JavaScript에서 Luna XHigh는 Sol Medium과 탐지율이 같지만 wall-clock time은 약 54%↑.
- **적용:** 일반·반복 PR 리뷰는 Terra High, adversarial·고위험 리뷰는 Luna XHigh와 Sol Medium을 별도 비교 검증.

### 7.2 지식작업

#### Daily driver: Luna Max

GDPval-AA v2:

| 설정       |      Elo | 기존 비용 → 신규 비용 |
| ---------- | -------: | --------------------: |
| Luna Max   | **1592** |     **$0.51 → $0.10** |
| Sol Medium |     1562 |                 $0.74 |

지식작업에서는 Luna Max가 Sol Medium보다 저렴하고 점수도 높다.

적합한 작업:

- 리서치·자료 종합
- 문서·보고서 작성
- 슬라이드 초안
- 스프레드시트 분석
- 정책·계약 비교
- 구조화된 결과물 생성

#### Hard driver: Sol XHigh

- GDPval Elo 1702
- 높은 품질을 확보하면서 Max의 급격한 한계효율 저하를 피한다.
- 복잡한 자료 간 모순 해결, 경영진용 최종 문서, 고위험 의사결정 자료에 적합하다.

### 7.3 복합 추론·기획·아키텍처

#### Daily driver: Sol Medium

Intelligence Index에서 Sol Medium은 54로 Luna Max의 51보다 높다. 수학·코딩·추론·지식작업이 혼합된 문제에서는 Sol Medium이 안정적인 기본값이다.

#### Hard driver: Sol XHigh

- Intelligence Index 58
- Max는 59로 1점만 높지만 비용은 약 53% 증가한다.
- 시스템 아키텍처, 복합 장애 분석, 여러 제약을 포함한 전략 설계에 적합하다.

### 7.4 대량 반복 작업

#### Daily driver: Luna High

- 비용이 낮고 High까지 효율이 좋다.
- 작업 결과를 자동 검증할 수 있는 경우 특히 유리하다.

#### Hard driver: Luna Max

- 일부 어려운 항목만 Luna Max로 재시도한다.
- 여전히 실패하면 Sol Medium 또는 Sol High로 승격한다.

### 7.5 Agent Arena: 장기 에이전트 작업의 test-time scaling

Agent Arena는 전 세계 커뮤니티의 수백만 실제 장기 에이전트 세션으로 모델을 평가한다. 모델은 웹 검색, 파일시스템, 터미널을 사용해 복잡한 workflow를 수행할 수 있다. Leaderboard는 causal tracing으로 평균 모델 대비 결과 성능을 측정한다.

GPT-5.6 Terra XHigh와 Luna XHigh가 Sol과 함께 Agent Arena에 추가됐다. Terra·Luna XHigh는 리더보드에서 #15·#17을 기록했다. 게시물 본문은 두 순위와 모델의 대응 관계를 명시하지 않는다.

첨부 그래프의 `Net Improvement vs Baseline` 표기값은 다음과 같다. 비용 축은 P50 cost per agent session이다.

| 모델 패밀리 | Low  | Medium | XHigh  |
| ----------- | ----: | -----: | ------: |
| Sol         | +2.2% | +8.6%  | +10.1%  |
| Terra       | +1.2% | +3.1%  | +4.0%   |
| Luna        | -3.9% |  0.0%  | +3.3%   |

게시물 본문은 Low에서 Terra가 평탄하고 Luna가 기준선보다 −5.1% 낮다고 설명한다. 첨부 그래프는 같은 지점을 각각 +1.2%와 −3.9%로 표시한다. 위 표는 그래프의 표시값을 사용했다.

- 모든 모델 패밀리에서 Low→Medium 구간의 상승폭이 가장 크다.
- 지연시간을 제외하면 게시물은 Luna XHigh(+3.3%)가 Terra Medium(+3.1%)과 Terra Low(+1.2%)보다 비용 효율 frontier에서 앞선다고 해석한다.
- Terra XHigh는 +4.0%이고 Sol XHigh는 +10.1%다. 두 모델은 더 높은 결과를 목표로 할 때 비용·지연시간과 함께 검증한다.
- Luna의 곡선은 reasoning effort 증가에 따른 상승폭이 크다. 작은 모델에서도 test-time scaling이 효과적이라는 의미다.

따라서 Agent Arena형 장기 도구 세션에서는 비용 우선 후보로 **Luna XHigh**를 둔다. 최고 결과가 우선이면 **Sol XHigh**를 둔다. 이 지표는 DeepSWE Pass@1과 직접 합산하지 않는다.

---

## 8. 권장 라우팅 정책

### 8.1 코딩 라우팅

```text
작은 수정·반복 작업
  → Luna High

일반 GitHub PR 리뷰·코드 리뷰 봇
  → Terra High

Adversarial·고위험 코드 리뷰
  → Luna XHigh (Sol Medium과 탐지율·비용 비교)

일반 개발·리팩터링·디버깅
  → Sol Medium

저장소 전체 변경·복잡한 버그·다단계 테스트
  → Sol High

High 실패 + 실패 비용 큼
  → Sol XHigh

절대 최고 성공률이 필요함
  → Sol Max
```

### 8.2 지식작업 라우팅

```text
대량 요약·분류·초안
  → Luna High

일반 보고서·리서치·슬라이드·스프레드시트
  → Luna Max

복잡한 모순 해결·고품질 최종 산출물
  → Sol XHigh

최고 품질이 비용보다 중요함
  → Sol Max
```

### 8.3 자동 승격 조건 예시

다음 중 하나에 해당하면 상위 driver로 승격한다.

- 테스트 실패 또는 빌드 실패
- 요구사항 누락
- 인용·근거 부족
- 출력 형식 검증 실패
- 도구 호출 실패
- 상호 모순된 결론
- 낮은 자체 확신도
- 사람이 재작업해야 하는 수준의 품질 저하

### 8.4 Agent Arena 라우팅

```text
비용 우선 장기 도구 사용·웹 검색·터미널 작업
  → Luna XHigh

최고 결과가 우선인 장기 에이전트 작업
  → Sol XHigh

Terra XHigh도 후보로 비교
  → 지연시간·비용·결과 품질을 함께 측정
```

---

## 9. Terra의 위치

CursorBench·DeepSWE·GDPval·Intelligence Index 네 벤치마크만 보면 Terra는 전체 모델군의 기본 driver로 추천하기 어렵다.

- GDPval에서 거의 전 구간이 Luna 또는 Sol에 의해 지배된다.
- Intelligence Index에서도 Terra 전체가 Pareto frontier 밖이다.
- 코딩 벤치마크만으로는 Terra High의 실사용 가치를 충분히 포착하지 못한다.

### 9.1 GitHub 리뷰 작업에 대한 보정

Peter Steinberger의 실사용 보고에 따르면 `clawsweeper`를 5.6 Terra High로 바꾼 뒤 전체 처리 시간이 약 **40% 단축**됐고, 품질 저하는 거의 없었다. 5.5보다 전반적으로 나았으며 비용도 크게 낮았다. 반면 XHigh는 속도 이점을 상쇄했고 리뷰 평가에서 눈에 띄는 차이를 만들지 못했다.

따라서 Terra를 일괄적으로 제외해서는 안 된다.

- **일반 GitHub PR 리뷰·코드 리뷰 봇:** Terra High를 우선 검증
- **Adversarial·고위험 코드 리뷰:** Luna XHigh를 Sol Medium과 함께 탐지율·API 비용·지연시간 기준으로 검증
- **일반 코딩·장기 자율 코딩:** 기존 벤치마크 기반의 Sol Medium/High 유지
- **리뷰 작업의 Terra XHigh:** 품질 개선이 실제로 확인될 때만 사용

즉, 전체 모델 라우팅은 여전히 Luna + Sol 중심이 단순하지만, **일반 코드 리뷰는 Terra High, adversarial 코드 리뷰는 Luna XHigh를 우선 후보로 분리**하는 편이 실사용 데이터와 벤치마크를 함께 설명한다.

### 9.2 Agent Arena에 대한 보정

Agent Arena에서는 Terra XHigh가 +4.0%의 순개선을 보이며, Terra를 모든 장기 에이전트 작업에서 제외할 근거는 부족하다. 다만 이 수치는 평균 모델 대비 `Net Improvement`이며, 기존 네 벤치마크의 점수·Pass@1과 동일한 척도가 아니다. Terra XHigh는 Agent Arena형 작업에서 비용·지연시간·결과 품질을 별도로 측정한 뒤 채택한다.

---

## 10. 최종 권장안

### 10.1 작업 유형별 최종 선택

| 작업 유형                        | Daily driver   | Hard driver    |
| -------------------------------- | -------------- | -------------- |
| 일반 코딩                        | **Sol Medium** | **Sol High**   |
| 일반 GitHub PR 리뷰·코드 리뷰 봇 | **Terra High** | **Terra High** |
| Adversarial·고위험 코드 리뷰     | **Luna XHigh** | **Sol Medium** |
| 장기 자율 코딩                   | **Sol Medium** | **Sol High**   |
| 장기 도구 사용 에이전트 세션     | **Luna XHigh** | **Sol XHigh**  |
| 간단·대량 코딩                   | **Luna High**  | **Sol Medium** |
| 일반 지식작업                    | **Luna Max**   | **Sol XHigh**  |
| 복합 추론·아키텍처               | **Sol Medium** | **Sol XHigh**  |
| 요약·분류·변환                   | **Luna High**  | **Luna Max**   |
| 최고 품질 최종물                 | **Sol High**   | **Sol XHigh**  |
| 마지막 에스컬레이션              | —              | **Sol Max**    |

### 10.2 운영 원칙

1. **코딩 기본값은 Sol Medium**
2. **어려운 코딩은 Sol High**
3. **일반 GitHub PR 리뷰·코드 리뷰 봇은 Terra High를 우선 검증**
4. **Adversarial·고위험 코드 리뷰는 Luna XHigh를 Sol Medium과 비교 검증**
5. **지식작업 기본값은 Luna Max**
6. **복합 추론과 어려운 지식작업은 Sol XHigh**
7. **저비용 대량 처리는 Luna High**
8. **Sol Max는 최후의 에스컬레이션 전용**
9. **Terra XHigh는 리뷰 품질 개선 또는 Agent Arena형 작업의 우위가 확인될 때만 사용**
10. **Agent Arena형 장기 도구 세션은 비용 우선 Luna XHigh, 품질 우선 Sol XHigh를 후보로 검증**

---

## 11. 주의사항

- 벤치마크별 작업 유형과 평가 방식이 다르므로 점수를 직접 합산해서는 안 된다.
- GDPval과 Intelligence Index는 일부 평가 요소가 중복될 수 있다.
- 오차막대가 겹치는 작은 점수 차이는 확정적인 우열로 해석하기 어렵다.
- Intelligence Index 비용은 제공된 산점도에서 읽은 근사값이므로 소수점 단위 오차가 있을 수 있다.
- API 기존 가격은 OpenAI가 공개한 인하율로 역산했고, 벤치마크의 신규 비용은 해당 인하율을 적용한 추정치다.
- 실제 비용은 프롬프트 길이, 출력 길이, 캐시 적중률, 도구 호출, 재시도 횟수에 따라 달라진다.
- Agent Arena의 `Net Improvement`는 평균 모델 대비 causal tracing 결과이므로 CursorBench·DeepSWE의 점수·Pass@1과 직접 비교할 수 없다.
- Terra High의 약 40% 속도 향상과 품질 저하가 거의 없다는 평가는 단일 GitHub 리뷰 봇의 실사용 사례이므로 모든 작업에 일반화해서는 안 된다.
- Trevin의 adversarial 리뷰 결과도 JavaScript·Python·Go를 대상으로 한 소규모 blind-judged 측정이므로, 실제 사내 리뷰 샘플로 재검증해야 한다.
- 최종 모델 라우팅은 사내 작업 50~200개로 별도 검증하는 것이 바람직하다.

---

## 12. 출처

- Cursor Evals: <https://cursor.com/ko/evals>
- DeepSWE: <https://deepswe.datacurve.ai/>
- Artificial Analysis GDPval-AA: <https://artificialanalysis.ai/evaluations/gdpval-aa>
- Artificial Analysis 모델·Intelligence Index: <https://artificialanalysis.ai/>
- Peter Steinberger의 5.6 Terra High 실사용 의견: <https://x.com/steipete/status/2078236791329657017>
- Trevin Chow의 GPT-5.6 adversarial code review 후속 측정: <https://x.com/trevin/status/2079392990293069991?s=20>
- OpenAI GPT-5.6 Terra·Luna 가격 인하: <https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/>
- Arena.ai의 GPT-5.6 Agent Arena test-time scaling 분석: <https://x.com/arena/status/2081848778324320354>


## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-10-27 | GPT-6.1 Terra 출시(10월 26일) | GPT-5.6 Terra 후속 추가. 입력 $2 → $1, 출력 $12 → $5이며, 현재 모델·effort 선택은 별도 가이드를 따른다. 본문의 GPT-5.6 출시·가격 인하 시점 결과는 보존한다 | [[AI/gpt/gpt-6-1-terra\|Terra 6.1 보고서]], [[AI/gpt/gpt-model-selection\|선택 가이드]] |
