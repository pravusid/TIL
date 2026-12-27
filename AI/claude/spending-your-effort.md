# Claude Code에서 effort를 어디에 쓸 것인가

> [!abstract] TLDR
> - **출처:** Thariq Shihipar, [Using Claude Code: Spending your effort](https://claude.dev/blog/spending-your-effort/) (claude.dev, 2026-09-25)
> - **기준 버전:** Opus 5.5와 Fable 5.1. 비교 대상으로 Opus 5와 Fable 5가 나온다. Claude Code 버전은 원문에 없다.
> - **주제:** effort의 의미와 Claude Code에서 작업별로 effort를 고르는 기준
> - **핵심 결론:** effort는 Claude가 검증과 edge case 테스트를 얼마나 하고, 스스로 얼마나 판단할지를 조절한다. 숨은 edge case가 많은 작업에서는 높은 effort가 효과적이지만, 접근 방식 자체가 틀린 실패는 고치지 못한다. 저자는 새 기능을 만들 때 인터뷰로 spec을 채우고, `low`로 구현하고, 검토한 뒤, `high`로 검증한다.
> - **적용 조건:** 저자의 소규모 빌드 실험과 Terminal-Bench 3.0 내부 실행(과제당 5회)에 근거한다. 인터넷 접근과 safeguard 조건이 달라 과제별 수치를 공개 리더보드나 출시 글과 직접 비교할 수 없다.
> - **확인 범위:** 본문, 각주, 그림의 수치를 확인했다. 그림은 표로 재구성했다. 빌드 결과물은 effort별 화면 하나씩만 보았고, 모든 화면과 동작을 확인하지는 않았다. FIG B는 `low`와 `max`만 옮겼다.

최신 Claude 모델은 Claude Code에서 [prompt cache를 깨지 않고](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/) effort를 바꿀 수 있다. 저자는 이를 큰 장점으로 꼽으면서, 사용자들에게서 [effort가 정확히 무엇인지](https://claude.com/blog/claude-model-and-effort-level-in-claude-code), 언제 어떤 단계를 써야 하는지, 애초에 왜 필요한지 많은 질문을 받았다고 한다. 답을 찾으려고 평가 결과를 분석하고 일상적인 작업으로 직접 실험했다.

저자가 얻은 결론은 effort가 Claude의 검증·edge case 테스트 양과 자체 판단의 양을 조절하는 좋은 수단이라는 것이다. 하드웨어, 코드 리뷰, 보안처럼 검증과 edge case 테스트가 특히 유용한 분야에서 추가 effort의 결과가 더 좋았다.

## Effort란 무엇인가

effort는 작업에 compute를 얼마나 쓰길 원하는지 모델에 대략 알려 주는 값이다. 사용자가 작업의 난도를 어떻게 보는지와도 어느 정도 관련된다.

저자는 사람에게 시간을 정해 일을 맡기는 상황에 빗댄다.

- **12시간 내내 하라고 할 때:** 맡은 사람은 아주 열심히 해내길 바란다고 받아들인다.
- **같은 일을 1시간 안에 하라고 할 때:** 그 시간에 요구를 충족하는 최선의 결과를 내고, 이후 함께 고쳐 나갈 것으로 예상한다.
- **1시간으로 부족할 때:** 최소 3시간은 필요하다고 이의를 제기하고, 3시간을 들여 결과를 낼 수도 있다.

effort도 마찬가지다. Claude는 어느 단계에서든 작업을 합리적으로 수행하려 하지만, effort가 높을수록 판단과 검증을 위해 독자적으로 더 많이 행동한다.

## Effort 곡선

저자는 Fable 5.1과 Opus 5.5의 effort 곡선이 지금까지 나온 것 중 가장 좋다고 평가한다. 단계를 올릴 때마다 벤치마크 점수와 토큰 사용량이 함께 늘어난다.

다음은 Terminal-Bench 3.0의 effort별 통과율과 시도당 토큰 중앙값이다(FIG A). 원문이 글로 밝힌 값은 Opus 5.5의 `low` 36.6%·`high` 58.9%·`max` 65.7%, Fable 5.1의 `max` 58.0%, Fable 5의 `xhigh`·`max` 43.4%다. **나머지 통과율과 모든 토큰 수는 차트의 점 좌표에서 환산한 근삿값이다.**

| 모델 | `low` | `medium` | `high` | `xhigh` | `max` |
|---|---:|---:|---:|---:|---:|
| Opus 5.5 | 36.6% / 43k | 54.6% / 78k | 58.9% / 103k | 62.6% / 180k | 65.7% / 276k |
| Fable 5.1 | 32.0% / 64k | 40.0% / 88k | 46.3% / 119k | 54.0% / 175k | 58.0% / 206k |
| Opus 5 | 26.9% / 75k | 37.7% / 116k | 43.4% / 160k | 46.9% / 202k | 50.6% / 249k |
| Fable 5 | 22.6% / 61k | 33.4% / 88k | 36.6% / 111k | 43.4% / 143k | 43.4% / 170k |

- Opus 5.5는 모든 단계에서 가장 높고, Fable 5.1은 모든 단계에서 Opus 5와 Fable 5보다 높다.
- Opus 5.5 `high`는 Fable 5.1 `max`와 비슷한 점수를 절반의 토큰으로 낸다.
- Fable 5는 `xhigh`에서 `max`로 올려도 점수가 늘지 않는다.
- 모든 모델에 같은 70개 과제를 썼고 GPU 과제 4개는 뺐다. Opus 5.5는 약 3주 늦게, 응답을 128k 토큰으로 제한하고 GitHub·PyPI 접근을 막은 상태로 실행했다. Opus 5의 `max`는 effort-120 실행 결과다.

## Effort를 바꿔 가며 만들어 보기

저자는 모델을 이해하는 가장 좋은 방법은 실험이라고 본다. Opus 5.5에 같은 작업을 여러 effort로 맡겼고, 다양한 작업 가운데 이해하기 쉬운 간단한 예시를 골라 소개한다.

### 요구사항이 부족한 빌드 작업

“build a personal fitness and workout tracker app”이라고만 요청하면, effort에 따라 앱의 완성도가 크게 달라진다. effort가 높을수록 Claude가 대신 내리는 선택도 많아진다.

| Effort | 소요 시간 | 저자의 설명과 공개된 화면에서 보이는 내용 |
|---|---:|---|
| `low` | 1.5분 | 기록과 단순한 그래프 중심. 세트 입력, 주간 볼륨 막대그래프, 개인 기록 |
| `medium` | 4분 | 운동 종류별 입력, RPE, 주간 목표, 단위 전환, 종류별로 쌓은 12주 그래프 |
| `high` | 11분 | 주간 목표 링과 요일별 현황, 근력·유산소 구분, 종목별 개인 기록과 추정 1RM |
| `max` | 67분 | Today·History·Progress·Routines 화면 구분, 추천 루틴, 바벨 모양의 주간 진행 표시. 저자는 heat chart도 있다고 설명 |

반복해서 고쳐 나갈 단순한 출발점이 필요하면 `low`로 충분하다. `max`는 Claude가 한 번에 낼 수 있는 최선의 결과를 원할 때 쓴다.

### 요구사항이 어느 정도 있는 디자인 작업

요구사항은 꽤 정해졌지만 Claude와 방향을 탐색하고 싶은 경우로, 저자는 Claude Code의 `/config` 메뉴를 다시 디자인해 달라고 했다. 모든 결과가 하위 메뉴와 더 나은 검색이라는 거의 같은 아이디어를 냈다.

| Effort | 소요 시간 | 저자의 설명과 공개된 화면에서 보이는 내용 |
|---|---:|---|
| `low` | 1분 | 아이디어는 전달하지만 Claude Code와 별로 닮지 않은 인터랙티브 스케치. 6개 탭과 검색창 |
| `medium` | 원문에 없음 | 터미널 창 안의 `/config` 화면. 검색 결과마다 소속 범주 표시 |
| `high` | 원문에 없음 | 자주 쓰는 설정, 범주별 하위 메뉴, 기본값에서 바뀐 항목, `settings.json` 열기 |
| `max` | 28분 | Claude Code와 매우 비슷한 목업과 여러 흐름의 walkthrough. 대화 화면 아래에서 설정을 검색하는 장면 포함 |

반복하면서 피드백을 주는 것이 목적이면 `low`가 훨씬 빠르고, `max`는 처음부터 더 다듬어진 결과를 준다. 저자는 이 작업에서는 `low`로 Claude의 구상을 파악하는 편을 선호하는 것 같다고 말한다.

### 요구사항이 자세한 빌드 작업

이번에는 Claude가 피트니스 앱에 관해 저자를 깊이 인터뷰하게 한 뒤, 그 spec을 여러 모델과 effort에 맡겼다. spec이 자세하자 모델들의 결과가 훨씬 비슷해졌다. 디자인과 구현은 대체로 유사했고 세부만 달랐다. `max`에서는 Claude가 시간을 들여 일부 세부를 단순화했다.

| Effort | 소요 시간 | 공개된 화면에서 보이는 첫 화면의 차이 |
|---|---:|---|
| `low` | 16분 | 주간 목표, 체중, 음식 기록, 하단의 운동 시작 버튼 |
| `medium` | 22분 | 운동 템플릿을 첫 화면에 배치, 체중 증감 버튼 |
| `high` | 33분 | 요일별 현황, 체중·음식 기록, 별도 패널에서 템플릿 선택 |
| `max` | 79분 | 시작 템플릿·직접 만들기·샘플 데이터로 나눈 첫 사용 안내, 체중·수면 카드 |

네 화면 모두 휴대전화 크기에 주간 목표 4회와 운동 시작 기능을 갖췄다.

### 실험에서 얻은 결론

일반적인 software engineering, 특히 새 기능 개발에서는 사용자가 과정에 얼마나 참여할지에 따라 effort를 고른다. `low`는 출발점을 빨리 내놓는다. effort가 높으면 더 많은 일을 끝내지만 Claude가 사용자를 대신해 더 많은 가정을 한다.

저자가 특히 효과를 본 기능 개발 순서는 다음과 같다.

1. Claude에게 spec을 주고, 빠진 세부사항을 인터뷰해 달라고 한다.
2. `low`로 구현한다.
3. 핵심을 제대로 이해했는지 검토하고, 필요하면 `low`로 반복해 고친다.
4. `high`로 검증하고 테스트한다.

## 어려운 작업에서 effort가 결과에 미치는 영향

앞의 예시는 Claude가 충분히 완수할 수 있는 작업이다. effort가 성공과 실패를 가르는 어려운 문제를 보려고 저자는 커뮤니티가 과제를 제공하는 벤치마크인 Terminal-Bench 3.0을 분석했다. 누구나 과제를 기여할 수 있고, 과제는 보안, 하드웨어, ML, 과학, 소프트웨어, 운영, 미디어로 나뉜다. [전체 과제](https://github.com/harbor-framework/terminal-bench/releases/tag/v3.0.0)도 공개돼 있다.

저자는 많은 과제의 범위와 야심에 놀랐으며, 자신이 평소 만나는 작업보다 훨씬 복잡하다고 말한다.

| 분야 | 과제 | 내용 |
|---|---|---|
| Hardware | `retro-console-soc` | 작은 FPGA에 들어가고 테스트 ROM을 렌더링하는 8-bit 게임 콘솔을 Verilog로 제작 |
| Science | `takens-embedding-lean` | Takens의 embedding theorem을 Lean 4로 형식 증명 |
| ML | `mp-checkpoint-consolidation` | mixture-of-experts checkpoint의 shard 16개를 기준 logits를 재현하는 파일 하나로 병합 |
| Operations | `intrastat-meldung` | 회사의 월말 EU 무역 통계 신고를 처음부터 끝까지 수행 |
| Media | `layout-config-recreation` | 포스터 이미지를 편집 가능한 레이아웃 파일로 재구성 |

### 높은 effort는 edge case가 많을 때 도움이 된다

저자가 결과를 읽고 얻은 가장 큰 결론은 **높은 effort가 숨은 edge case가 많은 작업에 가장 적합하다**는 것이다.

대표 사례인 `html-js-filter`는 페이지에 JavaScript를 몰래 넣는 모든 방법을 제거하는 HTML sanitizer를 요구한다. Fable 5.1은 `low`에서 5회 중 1회, `xhigh`에서 5회 모두 통과했다.

- **낮은 effort(보통 약 2분):** 매번 필터를 거의 한 번에 작성하고, 직접 만든 페이지 하나로만 테스트했다.
- **높은 effort(약 33분):** 저자가 추적한 실행에서 Claude는 초안을 공격자 관점에서 검토하고, 설치된 parser의 소스를 읽어 버그를 찾았다. 정상 입력이 그대로 출력될 때까지 여러 테스트 케이스를 돌리고, 표준 XSS test suite를 실행한 뒤, 무작위 문서를 만드는 fuzzer까지 작성했다.

HTML sanitizer처럼 edge case가 많은 작업이면 추가 effort를 들일 가치가 충분하다. 성능 최적화나 보안 리뷰처럼 production 요구 수준이 높은 복잡한 작업에서도 [철저함에 토큰을 더 쓰는 것](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/)이 합리적이다. 다만 모든 작업에 이 정도가 필요하지는 않다.

실패 원인을 보면 effort의 한계도 드러난다. effort를 올리면 대체로 edge case를 놓친 실패는 줄지만, 모델이 잘못된 접근을 택한 문제는 해결되지 않는다. 다음은 `low` → `max`의 시도 수다(FIG B). 실패 유형은 모델 judge가 분류한 근사치다.

| 결과 | Fable 5.1 | Opus 5 | Fable 5 |
|---|---:|---:|---:|
| **통과** | 140 → 214 | 108 → 193 | 80 → 161 |
| **case를 놓침(소계)** | **59 → 24** | **63 → 24** | **86 → 32** |
| 자기 환경에서만 작동 | 2 → 1 | 3 → 0 | 2 → 1 |
| 예시에 과적합 | 7 → 3 | 12 → 1 | 15 → 11 |
| 근접했지만 정확하지 않음 | 10 → 6 | 10 → 6 | 10 → 9 |
| 자체 테스트가 놓친 버그 | 40 → 14 | 38 → 17 | 59 → 11 |
| **잘못된 판단(소계)** | **133 → 107** | **140 → 118** | **150 → 139** |
| 요구사항을 잘못 읽음 | 45 → 26 | 53 → 37 | 51 → 38 |
| 틀렸거나 불완전한 수정 | 31 → 10 | 36 → 13 | 39 → 20 |
| 도메인 규칙을 틀림 | 32 → 24 | 23 → 23 | 29 → 27 |
| 여러 해석 중 틀린 쪽을 선택 | 25 → 47 | 28 → 45 | 31 → 54 |
| **기타 실패** | 38 → 25 | 58 → 35 | 52 → 37 |
| 전체 시도 | 370 → 370 | 369 → 370 | 368 → 369 |
| 시도당 토큰 중앙값 | 73k → 222k | 76k → 308k | 62k → 194k |

FIG B에는 Opus 5.5가 없다. FIG A와 시도당 토큰 중앙값도 다르므로 두 그림의 수치를 섞어 비교하지 않는다.

### Effort가 도움이 되는 문제 영역

effort의 효과는 분야마다 달랐다. 다음은 낮은 effort → 높은 effort의 통과율이다(FIG C). 분야별 과제 수가 적어 낮은 effort는 가장 낮은 두 설정을, 높은 effort는 가장 높은 세 설정을 합쳤다.

| 분야(과제 수) | Fable 5.1 | Opus 5 | Fable 5 |
|---|---:|---:|---:|
| Security (7) | 64% → 87% | 53% → 82% | 33% → 57% |
| Hardware (5) | 34% → 75% | 42% → 68% | 30% → 61% |
| ML (13) | 54% → 73% | 41% → 64% | 27% → 43% |
| Science (15) | 41% → 61% | 24% → 45% | 32% → 38% |
| Software (20) | 43% → 56% | 38% → 50% | 22% → 48% |
| Media (4) | 18% → 30% | 10% → 25% | 28% → 25% |
| Operations (10) | 12% → 22% | 2% → 13% | 3% → 11% |

원문 차트는 Operations에 “Rulebook-style work stays low”라는 설명을 붙였다. 규정집을 따르는 유형의 작업은 effort를 올려도 통과율이 낮게 머문다는 뜻이다.

차트에서 분야를 펼치면 Fable 5.1의 과제별 통과율이 나온다. 낮은 effort는 `low`·`medium`의 10회, 높은 effort는 `xhigh`·`120`·`max`의 15회를 합친 값이다. 분야 평균이 올라도 일부 과제는 그대로이거나 오히려 떨어졌다.

| 분야 | 크게 오른 과제 | 떨어진 과제 | 양쪽 모두 0%인 과제 수 |
|---|---|---|---:|
| Security | HTML에서 JavaScript 제거 20% → 93%, known-plaintext 암호 복원 40% → 100% | UEFI firmware boot marker 제거 90% → 47% | 0 |
| Hardware | PNG 도면으로 STEP 모델 제작 10% → 93%, roller-chain spring clip 20% → 80% | 없음 | 1 |
| ML | 목표 loss까지 JAX transformer 훈련 0% → 60%, AMC 시험 평가 harness 20% → 67% | LaTeX 수학 답안 채점기 70% → 67% | 1 |
| Science | 단백질 GSEA 10% → 67%, ROY polymorph 각도 적합 20% → 67% | 없음 | 3 |
| Software | UAutomizer verifier의 soundness 버그 10% → 73%, MVCC LSM 버그 50% → 93% | key-value server 무중단 교체 100% → 60%, Kafka worker cold start 40% → 27%, Reed-Solomon 도구 100% → 93% | 4 |
| Media | 디자인을 layer config로 복원 70% → 100% | 없음 | 1 |
| Operations | Odoo 주문 계획 10% → 47%, 전기·수도 요금 처리 30% → 60% | 없음 | 5 |

저자는 Opus 5.5가 `low`에서는 실패하고 높은 effort에서는 성공한 사례도 골랐다. 성공한 이유는 대부분 edge case를 테스트하고 처리했기 때문이다.

| 과제 | 요구사항 | 통과 횟수 |
|---|---|---:|
| `mvcc-lsm-compaction` | crash report를 보고 compaction을 깨뜨리지 않으면서 storage engine 버그 수정 | `low` 0/5 → `xhigh` 4/5 |
| `cli-2ph-simplex` | Python으로 CLI 선형계획 solver 작성 | `low` 0/5 → `high` 5/5 |
| `gsea-proteomics` | proteomics 데이터를 GSEA로 분석해 8개 처리 중 목표 조직과 닮은 것을 찾기 | `low` 0/5 → `high` 4/5 |

**`mvcc-lsm-compaction`**

- **`low`(시도당 약 1분):** 빌드하거나 재현 코드를 실행하기 전에 코드부터 수정했다. 새 테스트가 원래 버그를 잡아낼 수 있었는지도 확인하지 않았다.
- **`xhigh`(약 11분):** 먼저 crash를 재현했다. compaction을 전혀 하지 않는 기준 구현과 비교하는 무작위 테스트를 작성하고, 절반만 고친 코드에서 테스트가 실패하는지도 확인했다.

**`cli-2ph-simplex`**

- **`low`:** solver를 한 번에 작성하고 작은 문제 몇 개로 확인한 뒤 약 10k 토큰에서 멈췄다. 마지막 메시지에서 큰 문제에는 느릴 수 있다고 경고했지만 확인하지는 않았다.
- **`high`:** 무작위 문제를 별도의 brute-force solver와 비교했다. 이어 더 큰 문제의 시간을 재다가 지나치게 오래 걸리거나 crash가 나는 경우를 발견하고 탐색 방식을 다시 만들었다.

**`gsea-proteomics`**

- **`low`:** 그럴듯한 데이터 전처리 방법 하나를 골라 그대로 분석하고 결과를 보고했다.
- **`high`:** 두 가지 전처리를 시도하다가 유의한 처리 목록이 달라지는 것을 발견했다. 원인을 파고든 뒤 올바른 방법을 골랐다.

마지막 사례에서 사용자가 과정에 참여했다면 Claude가 문제 설정 방법을 물었을 수도 있다. 사용자가 없는 상황에서는 높은 effort가 더 낫다는 것이 저자의 해석이다.

### Claude Code에서 effort 단계를 고르는 기준

저자의 경험칙은 다음과 같다.

| Effort | 사용할 때 | 예시 |
|---|---|---|
| `low` | 사용자가 참여하면서 빠른 응답을 원할 때 | brainstorming, 스케치, 쉬운 변경 |
| `medium` | 대부분의 일상적인 software engineering | 새 기능 구현 |
| `high` | 검증이 중요하거나 edge case가 있을 때 | brownfield 코드베이스의 버그 수정 |
| `max` | Claude가 완전히 자율적으로 어려운 문제를 풀길 원할 때 | 앱의 end-to-end 구축과 검증, 핵심 소프트웨어의 보안 취약점 탐색 |

새 기능 구현의 기본값으로는 `medium`을 들지만, 앞의 인터뷰 기반 순서에서는 구현에 `low`, 검증에 `high`를 쓴다. 저자는 Opus 5.5와 Fable 5.1에서 작업에 따라, 또는 대화 도중에도 `/effort`로 단계를 바꿔 보라고 권한다.

### 수치를 읽을 때의 주의점

원문 각주는 벤치마크 수치에 다음 조건이 있다고 밝힌다.

- Anthropic 내부에서 과제당 5회 실행한 결과다.
- Fable 5.1은 production safety intervention을 끄고 실행했다. 실제 Claude 제품에서는 Fable 5.1의 safeguard가 일부 보안 요청을 Opus로 넘긴다.
- 보안 과제는 인터넷 접근 없이 실행했다. 따라서 과제별 횟수가 공개 리더보드나 출시 글과 일치하지 않는다.
- 자세히 설명한 사례는 개별 실행에서 가져왔고, 일부는 중간 effort 설정에서 나온 것이다.

## 관련 문서

- [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]]
- [[AI/claude/claude-opus-5.5|Claude Opus 5.5]]
- [[AI/agentic-coding/claude-model-and-effort-level-in-claude-code|Claude Code에서 Model과 Effort 구분하기]]
