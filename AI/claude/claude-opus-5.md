# Claude Opus 5

#claude

## 결론

Claude Opus 5의 성능 향상은 **실질적**이다. 특히 Opus 4.8 대비 에이전트형 코딩과 장시간 지식 작업에서 큰 폭으로 개선됐다.

다만 벤치마크를 종합하면 정확한 평가는 다음과 같다.

- **코딩:** Fable 5 Max에 거의 근접하면서 작업당 비용은 절반 수준이다.
- **전문 지식 작업:** GDPval-AA와 AA-Briefcase에서는 Fable 5를 명확하게 앞선다.
- **범용 성능:** Fable 5와 거의 동급이지만 완전히 대체하지는 못한다.
- **효율:** `high` 또는 `medium`이 가장 실용적이며, `max`는 비용과 지연시간이 크게 증가한다.
- **약점:** 사실성·환각, 사이버보안, 일부 법률 에이전트 작업, 기존 Claude Code 스킬과의 호환성에서 문제가 관찰된다.
- **중요한 특징:** Opus 5에서는 추론량을 늘린다고 항상 성능이 좋아지지 않는다. 여러 평가에서 `high`가 `xhigh`나 `max`보다 좋은 결과를 냈다.

즉, **“Fable 5급 성능을 절반 가격에 제공한다”는 주장은 코딩과 일부 지식 작업에서는 상당히 근거가 있지만, 모든 영역에서 Fable 5와 동급이라는 의미는 아니다.**

---

# 1. 핵심 벤치마크 수치

## 코딩·에이전트 작업

| 평가                                   |                Opus 5 |                                      비교 모델 | 해석                               |
| -------------------------------------- | --------------------: | ---------------------------------------------: | ---------------------------------- |
| CursorBench 3.2 Max                    | **70.0%, $8.23/작업** |                      Fable 5 Max 70.5%, $17.32 | 0.5%p 차이, 비용 약 52% 절감       |
| CursorBench 3.2 High                   |      **66.7%, $3.91** |                   GPT-5.6 Sol Max 67.2%, $5.69 | 0.5%p 차이, 비용 약 31% 절감       |
| CursorBench 3.2 Medium                 |      **64.3%, $3.29** |                      Opus 4.8 Max 62.3%, $5.77 | 더 높은 점수, 비용 약 43% 절감     |
| CursorBench 3.2 Low                    |      **62.8%, $2.55** |                      Opus 4.8 Max 62.3%, $5.77 | 사실상 동일 이상, 비용 약 56% 절감 |
| Vals Code Migration                    |             **57.5%** | Fable 55.1%, GPT-5.6 Sol 52.9%, Opus 4.8 47.2% | 전체 1위                           |
| Vals SWE-bench Verified                |             **97.0%** |                 Fable 95.0%, GPT-5.6 Sol 96.2% | 1위지만 포화 벤치마크에 가까움     |
| Vals Terminal-Bench 2.1                |            **84.64%** |                                       전체 2위 | fallback 실패 처리 시 81.27%       |
| Artificial Analysis Terminal-Bench 2.1 |               **89%** |                             GPT-5.6 Sol과 비슷 | 하네스 차이에 따라 수치 차이가 큼  |

CursorBench에서 Opus 5 Max는 Fable 5보다 0.5%p 낮지만 비용은 `$8.23` 대 `$17.32`로 약 52.5% 저렴하고, 토큰 사용량도 약 40% 적다. Cursor가 직접 “작은 점수 차이는 통계적으로 유의하지 않을 수 있다”고 명시했으므로 70.0%와 70.5%는 실질적으로 동급으로 보는 편이 타당하다. ([Cursor][1])

Opus 4.8과 비교하면 Max 기준 점수는 62.3%에서 70.0%로 **7.7%p 상승**했다. 다만 작업당 비용은 `$5.77`에서 `$8.23`으로 약 43% 증가했다. 따라서 Anthropic의 “Opus 4.8과 같은 가격”은 **토큰 단가가 같다는 뜻이지, 동일한 effort에서 작업당 비용이 같다는 뜻은 아니다.** Opus 5가 더 오래 작업하고 더 많은 단계를 수행할 수 있기 때문이다. ([Cursor][1])

반대로 실용적인 비교에서는 Opus 5 Medium이 중요하다. Opus 5 Medium은 Opus 4.8 Max보다 2.0%p 높으면서 작업당 비용은 약 43% 낮다. Opus 5 Low도 Opus 4.8 Max를 0.5%p 앞서면서 비용은 약 56% 낮다. 따라서 **4.8 Max를 그대로 5 Max로 교체하기보다, 5 Medium 또는 High로 전환하는 것이 비용 효율 측면에서 더 적절하다.** ([Cursor][1])

---

## 지식 작업·전문 업무

| 평가                                   |                Opus 5 |                             주요 비교 | 해석                          |
| -------------------------------------- | --------------------: | ------------------------------------: | ----------------------------- |
| Artificial Analysis Intelligence Index |                **61** | Fable 60, GPT-5.6 Sol 59, Opus 4.8 56 | 사실상 Fable 동급             |
| GDPval-AA v2 Max                       |         **1,861 Elo** |                    Fable보다 +114 Elo | 명확한 1위                    |
| AA-Briefcase Max                       |         **1,720 Elo** |                           Fable 1,574 | +146 Elo                      |
| AA-Briefcase High                      | **1,606 Elo, $10.41** |                   Fable 1,574, $22.30 | 더 높은 점수, 절반 이하 비용  |
| Vals Index                             |      **74.82% ±1.35** |                          Fable 75.14% | 오차 범위 내 사실상 동급      |
| Vals Multimodal Index                  |            **73.90%** |                 Fable보다 0.26%p 낮음 | 사실상 동급                   |
| MMLU Pro                               |            **91.59%** |                          Fable 91.50% | 1위지만 벤치마크 포화         |
| HLE                                    |               **53%** |                          Fable과 비슷 | 최고 수준이나 독보적이지 않음 |

Artificial Analysis에서는 Opus 5 Max가 종합 Intelligence Index 61점으로 Fable 5 Max 60점, GPT-5.6 Sol Max 59점을 근소하게 앞섰다. 작업당 비용은 Opus 5가 `$2.03`, Fable 5가 `$2.75`로 Opus 5가 약 26% 저렴하다. 다만 Opus 4.8 Max의 `$1.80`보다는 비싸다. ([Artificial Analysis][2])

가장 강한 결과는 **AA-Briefcase**다. 이 벤치마크는 수천 개의 비공개 입력 파일을 바탕으로 보고서, 프레젠테이션, 스프레드시트 등을 작성하게 하고 정확성·분석 품질·표현 품질을 함께 평가한다. Opus 5 Max는 1,720 Elo로 Fable 5의 1,574 Elo보다 146점 높았다. 더 주목할 결과는 High 설정으로, 1,606 Elo를 기록해 Fable을 32점 앞서면서 비용은 `$10.41`로 Fable의 `$22.30`보다 절반 이하이다. ([Artificial Analysis][3])

하지만 최고 성능의 대가로 시간이 크게 증가한다. AA-Briefcase에서 Max, Xhigh, High는 각각 평균 36.2분, 34.3분, 25.7분이 걸렸으며 Max는 Opus 4.8 Max의 24.1분보다 약 50% 느렸다. 평균 턴 수도 Opus 5 Max 103회, Opus 4.8 Max 55회였다. 따라서 Opus 5의 성능 향상 중 일부는 **더 많은 추론과 반복 작업을 수행한 결과**다. ([Artificial Analysis][3])

---

# 2. Anthropic 공식 소개 페이지

Anthropic은 Opus 5를 “Fable 5의 프런티어급 지능에 근접하면서 가격은 절반”인 일상용 고성능 모델로 포지셔닝한다. 입력 토큰은 100만 개당 `$5`, 출력 토큰은 `$25`로 Opus 4.8과 동일하고, Fable 5의 절반 수준이다. Fast mode는 약 2.5배 빠르지만 기본 가격의 두 배다. ([Anthropic][4])

공식 발표에서 강조하는 결과는 다음과 같다.

- Frontier-Bench v0.1에서 모든 비교 모델을 앞섰고 Opus 4.8 성능의 두 배 이상
- CursorBench 3.2 Max에서 Fable 5보다 0.5%p 낮지만 작업당 비용은 절반
- ARC-AGI 3에서 차상위 모델보다 약 3배 높은 점수
- AutomationBench에서 같은 비용 기준 차상위 모델보다 약 1.5배 높은 통과율
- OSWorld 2.0에서 Fable 5 최고 점수를 약 3분의 1 수준의 비용으로 추월
- 생명과학 내부 평가에서 분광학 기반 분자구조 추론 +10.2%p, 단백질 변이·기능 예측 +7.7%p 개선 ([Anthropic][4])

다만 Frontier-Bench 결과는 **Anthropic 내부 실행 결과**다. mini-SWE-agent 하네스와 GKE 백엔드를 사용했고, 작업별 5회 실행 평균이며, Opus 5 또는 Fable 5가 안전 분류기에 의해 거절하면 Opus 4.8로 fallback했다. 따라서 이 결과는 순수한 Opus 5 단일 모델이라기보다 **Opus 5 + Anthropic 라우팅 시스템**의 성능으로 이해해야 한다. ([Anthropic][4])

공식 그래프는 비용 대비 성능 곡선을 제시한다는 점에서는 유용하지만, 모델 공급자가 직접 선택한 하네스·설정·비교군으로 실행한 출시 자료이므로 독립 검증보다 마케팅 자료에 가깝다. 그럼에도 CursorBench, Artificial Analysis, Vals 결과가 주요 방향성을 재현한다는 점에서 성능 향상 자체는 신뢰할 만하다. ([Anthropic][4])

---

# 3. Andrew Carr: “좋은 모델이지만 생각하게 하지 마라?”

Andrew Carr의 게시물 원문은 “Opus 5 is an incredible model, just don't let it think?”라는 한 문장과 이미지로 구성된다. 본문에는 벤치마크 이름, 샘플 수, 평가 방법, 정확한 조건이 제시되지 않는다. 따라서 이 게시물 자체는 정량적 벤치마크 근거라기보다 **추론량 증가가 성능 저하로 이어지는 현상을 보여주는 사례**로 봐야 한다. ([X (formerly Twitter)][5])

이 주장은 뒤에서 살펴볼 Vals의 정식 실험과 방향이 일치한다. 즉 Opus 5는 `low → medium → high`까지 성능이 좋아지지만, `xhigh`와 `max`에서는 구현이 과도하게 복잡해지면서 오히려 실패 가능성이 늘어날 수 있다. Andrew Carr의 게시물은 이 현상을 빠르게 요약한 커뮤니티 관찰이지, 독립된 벤치마크로 간주해서는 안 된다. ([LinkedIn][6])

---

# 4. Dex Horthy: SlopCodeBench 최종 결과

Dex Horthy의 스레드는 처음에는 Opus 5를 **SlopCodeBench**에서 실행하는 중간 진행 보고였지만, 후속 업데이트에서 최종 결과까지 공개됐다. Opus 5는 Opus 4.8과 Sonnet 5를 상대로 가장 적은 결함을 남겨 최종 승리했지만, Dex는 세 모델 모두 결과가 그다지 좋지 않았다고 평가했다. ([X (formerly Twitter)][7]) ([X (formerly Twitter)][15])

SlopCodeBench는 일반적인 일회성 코딩 벤치마크와 다르다. 하나의 문제에 요구사항을 계속 추가하면서 에이전트가 자신의 기존 코드를 반복 수정하도록 하고 다음을 측정한다.

- 개별 체크포인트의 정확성
- 반복 변경 과정에서의 코드 품질 침식
- 중복·불필요한 분기·과도한 구조
- 장기 변경 후에도 기존 기능을 유지하는지

Dex의 최종 실행은 `circuit_eval`, `database_migration`, `dynamic_config_service_api` 세 문제, 총 51개 체크포인트로 구성됐다. 인프라 실패는 없었고 세 모델의 정체성도 모두 검증됐다. 최종 체크포인트 종료 시점의 **미해결 결함 수**는 다음과 같다. 낮을수록 좋다.

| 문제 | Opus 5 | Opus 4.8 | Sonnet 5 |
| --- | ---: | ---: | ---: |
| `circuit_eval` | **2** | 12 | 7 |
| `database_migration` | **11** | 15 | 26 |
| `dynamic_config_service_api` | **9** | 14 | 37 |
| **합계** | **22** | 41 | 70 |

비용과 시간에서는 Opus 5가 가장 불리했다.

| 모델 | 총 비용 | 체크포인트당 비용 | 에이전트 시간 |
| --- | ---: | ---: | ---: |
| Opus 5 | $120.64 | $7.10 | 5시간 35분 |
| Opus 4.8 | $58.83 | $3.46 | 3시간 08분 |
| Sonnet 5 | $46.70 | $2.75 | 2시간 44분 |

세 실행을 병렬로 돌린 총비용은 `$226.17`, wall-clock time은 6시간 07분이었다. Opus 5는 Sonnet 5보다 비용이 약 2.6배, 에이전트 시간이 약 2배였지만 미해결 결함은 70개에서 22개로 줄였다. Opus 4.8과 비교해도 비용은 약 2배인 대신 결함은 41개에서 22개로 감소했다. ([X (formerly Twitter)][15])

현재 공개 페이지는 36개 문제, 196개 체크포인트, 19개 모델을 포함하며, 기존 상위 결과는 GPT-5.5/Codex 28.1%, GPT-5.3-Codex 26.0%, GPT-5.4/Codex 25.5%, Opus 4.6/Claude Code 20.9% 순이다. ([ScBench][8]) Dex의 결과는 이 전체 리더보드 점수가 아니라 세 문제를 대상으로 한 별도 비교 실행이므로, CursorBench의 70.0% 같은 비율과 직접 비교하면 안 된다.

이 벤치마크는 Opus 5에서 특히 중요하다. CursorBench는 단일 세션의 기능 구현·리팩터링 능력을 주로 측정하지만, SlopCodeBench는 모델이 반복적인 요구사항 변경을 거친 후에도 구조적 품질을 유지하는지를 본다. 이번 표본에서는 Opus 5가 장기 수정 과정의 결함 누적을 가장 잘 억제했지만, 비용과 실행 시간이 크게 증가했고 세 모델 모두 완성도가 높지 않았다는 점을 함께 봐야 한다. ([ScBench][8])

---

# 5. Allie K. Miller: High에서 Medium으로 낮춰야 했다

Allie K. Miller는 사전 접근 기간 동안 Opus 5가 매우 빠르고 강력하지만 “매우 적극적이고 eager하다”고 평가했다. 복잡한 작업에서 평소 사용하던 `high` reasoning을 `medium`으로 낮춰야 했으며, reasoning level이 결과에 큰 영향을 준다고 밝혔다. ([X (formerly Twitter)][9])

이것은 벤치마크 수치라기보다 사용자 경험에 대한 정성 평가지만, 중요한 의미가 있다.

Opus 5는 추가 추론 예산을 단순히 더 정확하게 검토하는 데만 쓰지 않고, 작업 범위를 넓히거나 더 복잡한 구현을 시도할 수 있다. 이 경우 모델이 요청하지 않은 구조 변경, 과도한 추상화, 추가 작업을 수행해 오히려 실패면을 늘릴 수 있다. 따라서 Opus 5에서 effort는 기존 Claude 모델의 “품질 단계”라기보다 **에이전트 자율성과 작업량을 조절하는 제어 변수**에 가깝다.

---

# 6. Dan Shipper / Every: 벤치마크보다 워크플로 호환성 문제

Dan Shipper와 Every 팀은 Opus 5를 코딩, 글쓰기, 지식 작업, 내부 에이전트에서 일주일간 테스트한 뒤 “뛰어난 순간이 있지만 실제 사용에서는 답답하다”고 평가했다. 구체적으로는 다음 문제가 보고됐다.

- 기존 지시와 논쟁하거나 이를 그대로 따르지 않음
- 작업이 끝나기 전에 종료
- 기존 skills와 plugins, 특히 Compound Engineering 워크플로와 충돌
- 이전 모델에 맞춰 작성한 프롬프트와 자동화가 그대로 작동하지 않음 ([X (formerly Twitter)][10])

이는 Opus 5가 능력이 부족하다는 의미라기보다 **행동 정책이 Opus 4.8과 달라졌다는 의미**에 가깝다. Anthropic 공식 사례에서는 모델이 사용자의 설계에 반대하면서 대안을 제안한 행동을 “판단력”으로 소개한다. 같은 행동이 잘 설계된 인터랙티브 세션에서는 장점이지만, 절차를 엄격히 따라야 하는 에이전트 파이프라인에서는 지시 불이행으로 평가될 수 있다. ([Anthropic][4])

따라서 Opus 5로 모델을 교체할 때는 단순한 drop-in replacement로 취급하면 위험하다. 기존 스킬이 다음과 같은 전제를 갖고 있다면 재검증이 필요하다.

- 반드시 정해진 순서로 명령을 실행
- 중간 판단 없이 도구를 호출
- 완료 조건을 모델이 스스로 해석
- 장문의 계획과 규칙을 한 번에 전달
- 모델이 프롬프트보다 “더 나은 방식”을 선택하지 않을 것이라고 가정

Dan Shipper의 평가는 표준화된 벤치마크가 아니므로 성능 순위를 판단하는 자료로 쓸 수는 없다. 하지만 **기존 에이전트 워크플로의 마이그레이션 비용**을 보여준다는 점에서는 공식 벤치마크보다 실무적으로 중요할 수 있다.

---

# 7. Artificial Analysis: 가장 강한 지식 작업 결과

Artificial Analysis의 X 게시물은 Opus 5가 AA-Briefcase에서 Fable 5를 약 150 Elo 앞섰다는 상세 평가를 요약한 것이다. 주요 결과는 다음과 같다.

### Intelligence Index

- Opus 5 Max: 61
- Fable 5 Max: 60
- GPT-5.6 Sol Max: 59
- Kimi K3: 57
- Opus 4.8 Max: 56 ([Artificial Analysis][2])

### GDPval-AA v2

- Opus 5 Max: 1,861 Elo
- Fable 5 대비 +114 Elo
- 평가 effort에 따라 407 Elo 차이
- Low와 Max의 출력 토큰 사용량 차이는 약 8배 ([Artificial Analysis][2])

### AA-Briefcase

- Max: 1,720 Elo, `$17.79`
- Xhigh: 1,693 Elo, `$14.26`
- High: 1,606 Elo, `$10.41`
- Medium: 1,470 Elo
- Low: 1,223 Elo
- Fable 5: 1,574 Elo, `$22.30` ([Artificial Analysis][3])

Opus 5의 향상은 표현 품질보다 **객관적 요구사항 충족과 분석 품질**에서 크게 나타났다. Max의 분석 품질은 2,016 Elo로 Fable보다 약 300점 높았지만, 프레젠테이션 품질은 1,628 Elo로 GPT-5.6 Sol Max의 1,666보다 약 40점 낮았다. 즉 복잡한 보고서의 논리와 분석에서는 매우 강하지만, 최종 산출물의 시각적 완성도까지 압도적인 것은 아니다. ([Artificial Analysis][3])

중요한 약점도 발견됐다. AA-Omniscience에서 Opus 4.8보다 정확도가 7%p 높아졌지만, 불확실한 질문에 답을 시도하는 빈도가 증가하면서 환각률이 14%p 상승해 **50%**에 도달했다. Opus 5의 적극성이 생산성과 벤치마크 점수에는 유리할 수 있지만, 사실성이 중요한 업무에서는 오히려 위험할 수 있다. ([Artificial Analysis][2])

Artificial Analysis는 제3자 평가기관이지만 이번 평가는 Anthropic의 출시 전 평가를 지원하면서 수행됐다. 또한 AA-Briefcase는 비공개 데이터셋이고 Elo 산정에 모델 기반 평가가 포함된다. 따라서 Anthropic 자체 평가보다는 독립성이 높지만, 완전히 독립적이고 재현 가능한 공개 벤치마크로 보기는 어렵다. ([Artificial Analysis][2])

---

# 8. Vals AI: 폭넓게 강하지만 명확한 실패 영역도 존재

Vals는 Opus 5를 27개 리더보드에서 평가했다.

- Vals Index: 74.82% ±1.35, 40개 모델 중 2위
- Multimodal Index: 73.90%, 29개 모델 중 2위
- 14개 벤치마크에서 1위
- Fable 5와의 종합 점수 차이는 0.33%p
- Code Migration, Finance Agent, Legal Research, MMLU Pro, MMMU, ProofBench 등에서 1위 ([Vals AI][11])

종합 점수만 보면 Opus 5와 Fable 5의 차이는 오차 범위 안이다. 하지만 세부 영역별 편차가 크다.

### 강한 영역

- Code Migration: 57.5%, Fable 55.1%, Opus 4.8 47.2%
- CorpFin v2: 73.19%, 1위
- Finance Agent v2: 58.63%, 1위
- Legal Research Bench: 55.29%, 1위
- MMLU Pro: 91.59%, 1위
- MMMU: 89.88%, 1위
- ProofBench: 78.00%, 1위 ([Vals AI][11])

Code Migration에서는 Opus 5가 전체 1위지만 세부적으로는 Fable 5가 CLI 마이그레이션에서 60.1% 대 53.3%로 앞섰다. Opus 5의 전체 우위에는 여러 모델이 70%로 공동 1위를 기록한 COBOL→Java 결과가 포함된다. 즉 “코드 마이그레이션 전체 1위”가 모든 종류의 마이그레이션에서 최고라는 뜻은 아니다. ([Vals AI][12])

### 약한 영역

- CyberBench: 40.68%, 20개 모델 중 18위
- Harvey Legal Agent: 완전 해결률 6.67%, 27개 모델 중 7위
- GPQA Diamond: 93.43%, 126개 모델 중 4위 ([Vals AI][11])

Harvey Legal Agent에서는 Opus 5의 개별 기준 충족률이 87.7%였지만 모든 기준을 충족한 완전 해결률은 6.7%에 그쳤다. Opus 4.8은 각각 87.9%, 9.6%였으므로 이 벤치마크에서는 **Opus 5가 전작보다 낮다.** 많은 요구사항을 대부분 충족하지만 마지막 몇 개 조건을 놓치는 행동이 완전 해결률을 크게 떨어뜨린 것으로 볼 수 있다. ([Vals AI][13])

MMLU Pro 91.59%는 1위이지만 Fable 5의 91.50%와 차이가 0.09%p에 불과하다. Vals도 이 벤치마크가 대부분 포화돼 향후 모델 비교 효용이 감소한다고 명시한다. 따라서 “MMLU Pro 1위”는 실질적인 세대 차이를 의미하지 않는다. ([Vals AI][14])

---

## Vals의 effort 실험: High가 최적점

Vals는 Vibe Code Bench에서 다섯 effort 단계를 별도로 비교했다.

- Low → Medium → High까지 성능 상승
- Xhigh와 Max에서는 High보다 소폭 하락
- Xhigh와 Max의 비용은 크게 증가
- 차이는 오차 범위 안이므로 통계적으로 확정적이지 않음
- 실행 사례에서는 Xhigh와 Max가 더 복잡한 구현을 만들고 실패면을 늘리는 경향
- Terminal-Bench에서도 Max가 High보다 비싸면서 성능은 낮음 ([LinkedIn][6])

Terminal-Bench는 시간 제한이 있기 때문에 Max가 한 번의 추론에 너무 오래 소비하면 실제 구현·테스트·재시도 시간이 줄어든다. 이는 “추론 능력” 자체가 떨어지는 것이 아니라, 제한된 시간과 토큰 안에서 **생각과 실행의 배분이 나빠지는 현상**이다. ([LinkedIn][6])

이 결과는 Andrew Carr, Allie Miller, Dan Shipper의 정성 평가와 모두 일치한다. Opus 5에서 높은 effort는 단순한 품질 향상 옵션이 아니라 복잡성, 자율성, 실행 시간까지 증가시키므로 기본값으로 Max를 사용하는 것은 적절하지 않다.

---

# 9. CursorBench 3.2 상세 평가

CursorBench는 실제 Cursor 엔지니어링 세션에서 추출한 모호한 다중 파일 작업을 평가한다. 3.2 버전에는 다음 유형이 포함된다.

- 코드 편집·리팩터링·버그 수정
- 코드베이스 이해
- 버그 탐색
- 계획 수립
- 코드 리뷰
- instruction following
- 고급 도구 사용 ([Cursor][1])

Opus 5의 effort별 결과는 다음과 같다.

| Effort |  점수 | 작업당 비용 |   토큰 | 단계 |               |
| ------ | ----: | ----------: | -----: | ---: | ------------- |
| Max    | 70.0% |       $8.23 | 61,838 |   78 |               |
| Xhigh  | 69.3% |       $7.35 | 54,239 |   72 |               |
| High   | 66.7% |       $3.91 | 27,932 |   48 |               |
| Medium | 64.3% |       $3.29 | 23,612 |   44 |               |
| Low    | 62.8% |       $2.55 | 18,529 |   37 | ([Cursor][1]) |

여기서는 effort가 높아질수록 점수가 단조롭게 증가했다. 다만 High→Xhigh에서 점수는 2.6%p 증가하지만 비용은 약 88% 증가하고, Xhigh→Max에서는 0.7%p를 위해 비용이 약 12% 증가한다. 따라서 비용 대비 성능은 High 또는 Xhigh가 더 좋고, Max는 최고 점수가 반드시 필요한 경우에만 합리적이다.

CursorBench는 실무 코딩과 상당히 가깝지만 한계도 있다.

1. 과제가 비공개라 외부에서 완전히 재현할 수 없다.
2. Cursor의 자체 에이전트 하네스 안에서 실행된다.
3. 단일 세션 작업이므로 장기적인 코드 품질 침식은 측정하지 않는다.
4. 평가 버전이 바뀌면 점수를 직접 비교하기 어렵다.
5. Cursor 스스로 작은 점수 차이가 통계적으로 유의하지 않을 수 있다고 경고한다. ([Cursor][1])

그럼에도 제공된 링크 중 **실제 소프트웨어 개발 성능을 판단하는 가장 설득력 있는 정량 자료**는 CursorBench다. 점수뿐 아니라 비용, 토큰, 실행 단계가 함께 공개돼 있어 모델의 실질적 효율을 비교할 수 있기 때문이다.

---

# 10. 벤치마크 해석 시 핵심 주의사항

## ① Fallback이 포함된 결과

Anthropic, Artificial Analysis, Vals 평가 중 일부는 Opus 5가 안전 정책에 의해 거절하면 Opus 4.8로 작업을 넘긴다. Vals에서 fallback 결과를 모두 실패로 처리하면 다음처럼 점수가 바뀐다.

- Terminal-Bench: 84.64% → 81.27%
- Vals Index: 74.82% → 74.47%
- Multimodal Index: 73.90% → 73.58%
- MMLU Pro: 91.591% → 91.582% ([Vals AI][11])

종합 점수 영향은 작지만 Terminal-Bench에서는 3.37%p나 차이가 난다. 따라서 fallback이 포함된 평가는 “Opus 5 모델 자체”보다 **실제 Anthropic 서비스 구성의 성능**을 나타낸다.

## ② 하네스에 따른 성능 차이

같은 Terminal-Bench 2.1에서도 Artificial Analysis는 89%, Vals는 84.64%, fallback 실패 처리 시 81.27%를 보고했다. 최대 7.7%p 차이다. 모델 버전이 같더라도 도구, 프롬프트, 시간 제한, effort, 재시도 정책에 따라 점수가 크게 바뀔 수 있다는 증거다. ([Artificial Analysis][2])

## ③ 비공개 데이터와 재현성의 교환관계

CursorBench, AA-Briefcase, Vals의 주요 산업 벤치마크는 비공개 데이터로 오염 가능성을 낮춘다. 반면 외부 연구자가 동일한 실험을 재현하거나 문제의 난이도와 채점 품질을 감사하기 어렵다. 특히 Elo나 LLM judge 기반 평가는 채점 모델과 루브릭에 따라 결과가 달라질 수 있다. ([Artificial Analysis][3])

## ④ 최고 점수보다 성공 작업당 비용이 중요

단순 토큰 가격보다 다음 지표가 실무에 더 적절하다.

- 완전 해결률
- 성공한 작업 1건당 평균 비용
- P50/P95 지연시간
- 평균 도구 호출 및 반복 횟수
- 사람이 수정해야 하는 비율
- 기존 기능 회귀율
- 불필요한 코드 변경량
- 동일 작업 반복 실행 시 분산

Opus 5는 낮은 effort에서도 Opus 4.8 Max에 근접하거나 앞서므로, 무조건 Max로 실행하는 것보다 작업 유형별 effort routing을 구성하는 편이 유리하다.

---

# 11. VulcanBench: Opus 5는 Low에서 가장 높은 점수를 냈다

VulcanBench의 Technical Report No. 10은 23개의 실제 오픈소스 작업을 대상으로 Claude Opus 5의 `low`, `medium`, `high` effort를 비교했다. 2026년 7월 26일 공개된 이 보고서는 69회 실행에 총 `$81.76`을 사용했고, 숨겨진 테스트를 이용해 결과를 결정적으로 채점했다. 결론은 일반적인 “추론을 많이 할수록 성능이 좋아진다”는 가정과 달랐다. **`low`가 20/23으로 가장 높은 점수를 냈고, 비용도 가장 낮았다.** ([VulcanBench][16])

| Effort | 점수 | 오답 | Timeout | 총 비용 | 작업당 토큰 | 작업당 시간 | 해결 작업당 비용 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `low` | **20/23 (87.0%)** | 3 | 0 | `$14.07` | 53K | 5.2분 | **$0.70** |
| `medium` | 19/23 (82.6%) | 3 | 1 | `$24.09` | 93K | 7.6분 | `$1.27` |
| `high` | 18/23 (78.3%) | 1 | 4 | `$43.60` | 157K | 13.6분 | `$2.42` |

`high`는 완성된 오답이 3개에서 1개로 줄었지만, 실행을 끝내지 못한 Timeout이 0개에서 4개로 늘었다. 따라서 높은 effort가 일부 오답을 줄이는 대신, 더 많은 토큰과 시간을 사용하다가 작업을 완료하지 못하는 현상이 관찰됐다. `networkx-leiden-communities`는 `low`에서 11.6분 만에 해결했지만 `high`에서는 60분 제한으로 종료됐다. `flask-teardown-robust`는 `low`와 `medium`에서 통과했지만 `high`에서는 부분 점수 0.67에 그쳤다.

`high`에서 `low`보다 실제로 해결된 유일한 작업은 `itertools-strip-prefix`였다. 이 작업 하나를 추가로 해결하기 위해 전체 비용이 `$29.53` 증가했다. `low`에서 해결했지만 `high`에서 Timeout으로 바뀐 두 작업에 실행 시간 제한이 없었다면 `high`도 20/23으로 `low`와 동률이 될 수 있었지만, 보고서 계산상 비용은 `low`의 약 3.1배였다. 세 설정에서 결과가 바뀐 작업은 7개였고, 16개 작업은 모든 설정에서 통과했다.

![VulcanBench의 Opus 5 effort 비교](imgs/claude-opus-5-vulcanbench-effort.webp)

이 보고서에는 하네스 수정도 포함된다. 최초 실행은 thinking 토큰도 포함하는 고정 16K 출력 제한 때문에 `high`에서 응답이 잘리는 문제가 있었다. 보고서의 최종 실행에서는 effort에 따라 제한을 32K에서 128K로 늘리고, 잘린 응답을 조용히 실패로 처리하지 않도록 수정했다. 따라서 이 결과는 수정된 하네스에서 나온 결과지만, 이전 VulcanBench Reports 07과 08은 같은 문제의 영향을 받았을 가능성이 있다. ([VulcanBench][16])

평가 대상은 Python, Rust, TypeScript, JavaScript, Go의 실제 병합 PR에서 가져온 v3 작업이다. 각 작업은 네트워크가 차단된 Docker sandbox에서 한 번만 실행했고, 작업 크기에 따라 45분 또는 60분의 wall-clock 제한을 적용했다. 한 번의 실행만 비교했으므로 1개 작업 차이는 통계적 변동일 수 있다. 특히 `high`의 5개 실패 중 4개가 Timeout이므로, 더 긴 시간으로 재실행해야 모델의 한계와 시간 예산의 영향을 분리할 수 있다.

이 결과는 CursorBench와 Vals의 결과를 보완한다. CursorBench와 Vals에서는 `high` 이상에서 점수가 좋아지는 경향이 있었지만, VulcanBench의 숨겨진 테스트 기반 장시간 코드 작업에서는 `low`가 더 높은 점수를 냈다. 따라서 **effort와 품질의 관계는 모델 고유의 단조 함수가 아니다.** 작업의 크기, 하네스의 시간 제한, 도구 호출 방식에 따라 높은 effort가 품질 향상 대신 Timeout과 비용 증가로 나타날 수 있다.

# 12. Whats_AI: 글쓰기 벤치마크에서 Fable 5 Xhigh가 Max와 같은 점수를 냈다

Whats_AI는 2026년 7월 13일 아직 공개 전인 글쓰기 벤치마크의 초기 결과를 게시했다. 이 벤치마크는 점수(`/100`)와 작업당 API 비용을 함께 표시한다. 게시물의 핵심 주장은 **Claude Fable 5의 `xhigh`가 `max`와 같은 89.0점을 절반 수준의 비용으로 냈다**는 것이다. ([Whats_AI][17])

![Whats_AI가 공개한 글쓰기 벤치마크 초기 결과](imgs/claude-opus-5-whats-ai-writing-benchmark.webp)

| 모델·설정 | 점수 | 작업당 API 비용 |
| --- | ---: | ---: |
| Claude Fable 5 `high` | 88.4 | `$0.344` |
| Claude Fable 5 `xhigh` | **89.0** | `$0.688` |
| Claude Fable 5 `max` | **89.0** | `$1.26` |
| GPT-5.6 Sol `high` | 87.2 | `$0.155` |
| GPT-5.6 Sol `xhigh` | 86.5 | `$0.307` |
| GPT-5.6 Terra `none` | 85.7 | `$0.051` |
| GPT-5.6 Terra `xhigh` | 86.2 | `$0.094` |

게시물과 그래프에서 읽을 수 있는 주요 패턴은 세 가지다.

1. Fable 5는 `high`에서 `xhigh`로 올릴 때 88.4점에서 89.0점으로 상승하지만, `max`에서는 같은 89.0점에 머문다. 따라서 `max`는 `xhigh`보다 약 83% 비싸지만 추가 점수를 만들지 못했다.
2. GPT-5.6 Sol은 `high`에서 87.2점으로 정점에 도달한 뒤 `xhigh`에서 86.5점으로 하락했다. 비용은 `$0.155`에서 `$0.307`로 거의 두 배가 됐다.
3. GPT-5.6 Terra는 reasoning을 끈 `none`에서 85.7점을 `$0.051`에 기록했다. `xhigh`는 86.2점으로 소폭 높았지만 비용은 `$0.094`였다. Whats_AI는 `Fable xhigh`와 `Terra none`이 글쓰기 품질과 비용을 함께 고려한 Pareto frontier를 주도한다고 해석했다.

이 게시물은 Opus 5가 아니라 **Fable 5와 GPT-5.6 변형 모델**을 평가한다. 또한 “upcoming writing benchmark”의 초기 결과이며 작업 수, 세부 루브릭, 신뢰구간, 평가 하네스가 공개되지 않았다. 따라서 VulcanBench나 CursorBench와 점수를 직접 비교할 수 없다. 다만 이 결과는 **글쓰기·voice & tone 작업에서도 reasoning effort를 최대로 올린다고 품질이 항상 증가하지는 않는다**는 사례를 추가한다. Terra에서 `none`이 좋은 이유는 게시물만으로 설명할 수 없으므로, 원인에 대한 해석은 가설로 남겨야 한다.

# 최종 평가

## Opus 4.8 대비

**명확한 세대 개선**이다.

- CursorBench에서 동일 effort 기준 약 8~10%p 개선
- Medium 또는 Low만으로 4.8 Max를 능가하거나 대등
- 지식 작업과 장시간 에이전트 작업에서 특히 큰 향상
- 대신 높은 effort에서는 더 많은 단계와 시간을 사용
- 기존 프롬프트·스킬과의 행동 호환성은 재검증 필요

## Fable 5 대비

**대부분의 실무 작업에서는 가장 경제적인 대안**이다.

- 코딩: 거의 동급, 비용 절반
- 분석·지식 작업: 일부 평가에서는 Fable보다 우수
- 사실 지식, 최고난도 자율 작업, 특정 세부 영역에서는 Fable 우위 가능
- Fable의 “최고 성능”을 완전히 대체한다기보다 80~95% 이상의 사용 사례를 더 낮은 비용으로 처리하는 포지션

## 권장 effort

- **Medium:** 일반 코딩, 코드 리뷰, 조사, 일상 에이전트 작업
- **High:** 복잡한 버그 수정, 다중 파일 기능 구현, 전문 분석 작업의 기본값
- **Xhigh:** High에서 실패한 고난도 작업의 재시도
- **Max:** 최고 품질의 전문 보고서·장기 분석처럼 비용과 시간이 부차적인 작업
- **Low:** 대량 분류, 간단한 수정, 비용 민감형 작업

CursorBench와 Vals만 보면 **High를 기본값으로 두고 Medium 또는 Xhigh로 라우팅하는 구성이 합리적**이다. 그러나 VulcanBench에서는 `low`가 가장 높은 점수를 냈으므로 모든 작업에 High를 고정할 근거는 부족하다. 일반 코딩과 시간 제한이 있는 작업은 `medium` 또는 `low`부터 시작하고, 복잡한 장기 작업은 `high`를 선택한 뒤 실패 원인이 Timeout인지 확인하는 방식이 더 안전하다. Max를 전역 기본값으로 설정할 근거는 여전히 부족하다.

Dex Horthy의 최종 실행에서는 Opus 5가 가장 적은 미해결 결함으로 승리했다. 다만 세 문제에 한정된 비교이고 비용·시간이 가장 컸으므로, 장기 코드 품질의 일반적 우위로 확대 해석하기보다 **결함 억제 성능과 비용 사이의 trade-off를 보여주는 결과**로 보는 것이 적절하다.

[1]: https://cursor.com/ko/cursorbench 'https://cursor.com/ko/cursorbench'
[2]: https://artificialanalysis.ai/articles/opus-5 'https://artificialanalysis.ai/articles/opus-5'
[3]: https://artificialanalysis.ai/articles/claude-opus-5-leader-agentic-knowledge-work 'https://artificialanalysis.ai/articles/claude-opus-5-leader-agentic-knowledge-work'
[4]: https://www.anthropic.com/news/claude-opus-5 'https://www.anthropic.com/news/claude-opus-5'
[5]: https://x.com/andrew_n_carr/status/2080727000004878593 'https://x.com/andrew_n_carr/status/2080727000004878593'
[6]: https://www.linkedin.com/posts/vals-ai_which-reasoning-level-should-you-use-on-opus-activity-7486584843099598848-2rwP 'https://www.linkedin.com/posts/vals-ai_which-reasoning-level-should-you-use-on-opus-activity-7486584843099598848-2rwP'
[7]: https://x.com/dexhorthy/status/2080734551912202354 'https://x.com/dexhorthy/status/2080734551912202354'
[8]: https://www.scbench.ai/ 'https://www.scbench.ai/'
[9]: https://x.com/alliekmiller/status/2080744408593391866 'https://x.com/alliekmiller/status/2080744408593391866'
[10]: https://x.com/danshipper/status/2080700057892815114 'https://x.com/danshipper/status/2080700057892815114'
[11]: https://www.vals.ai/home 'https://www.vals.ai/home'
[12]: https://www.vals.ai/benchmarks/code-migration 'https://www.vals.ai/benchmarks/code-migration'
[13]: https://www.vals.ai/benchmarks/hlab 'https://www.vals.ai/benchmarks/hlab'
[14]: https://vals.ai/benchmarks/mmlu_pro 'https://vals.ai/benchmarks/mmlu_pro'
[15]: https://x.com/dexhorthy/status/2080822483889119241 'https://x.com/dexhorthy/status/2080822483889119241'
[16]: https://www.vulcanbench.com/benchmarks/10-opus5-effort.html 'VulcanBench Technical Report No. 10'
[17]: https://x.com/Whats_AI/status/2076711362667888761 'Whats_AI 글쓰기 벤치마크 초기 결과'
