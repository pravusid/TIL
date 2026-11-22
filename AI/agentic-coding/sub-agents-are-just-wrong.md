---
title: Sub-agent는 그냥 틀렸다
tags:
  - ai
  - agentic-coding
  - sub-agent
  - multi-agent
aliases:
  - Sub-agents are just wrong
---

# Sub-agent는 그냥 틀렸다

> [!tldr] TLDR
> - 출처: [Sub-agents are just wrong](https://polylane.com/blog/sub-agents-are-just-wrong/) (Aleksandr Diamond, Boris Tane · Polylane)
> - 원문 날짜·기준 버전: 2026-09-14 게시. 2026-08-14 ~ 2026-09-13 운영 지표 기준이며, 2026-09-03에 단일 agent로 전환했다. 사용 모델·harness 버전은 명시되지 않았다.
> - 주제: cloud 장애를 triage·조사하고 수정 pull request까지 여는 Polylane autofix agent를 multi sub-agent workflow에서 단일 agent로 바꾼 경험
> - 핵심 결론: sub-agent 사이의 handoff(요약 전달)는 context를 잃게 만들어 근본 원인 대신 증상을 고치는 PR, 반복 작업, 여러 trace에 흩어진 디버깅을 낳았다. 증거를 모은 agent가 직접 행동하도록 단일 agent로 바꾸자 PR 품질, 탐지→PR 시간(중앙값 2.2시간 → 35분), PR 비율(0.6% → 4.2%), PR당 비용($111 → 약 $18)이 모두 개선됐다.
> - 적용 조건: frontier model이 조사부터 수정까지 end-to-end로 수행할 수 있고, 하나의 run 안에서 증거 수집과 실행이 이어지는 작업에 해당한다. 비용 감소는 아키텍처 변경만의 효과가 아니라고 원문이 밝힌다.

Polylane의 autofix agent는 원래 각자 하나의 작업을 맡는 여러 sub-agent의 workflow로 만들어졌다.

- 수천 개의 alert와 signal을 분류하는 triage
- sub-agent를 운용하는 coordinator
- issue에 대해 가능한 모든 가설을 조사하는 최대 15개의 sub-agent
- 최종적으로 pull request를 제출하는 coding agent

```mermaid
graph TB
    S["Alert와 signal"] --> T["Triage agent"]
    T -->|"확인된 issue"| C["Coordinator agent"]
    C -->|"가설"| H["최대 15개의 가설 sub-agent"]
    H -->|"판정"| C
    C -->|"계획"| A["Coding agent"]
    A --> PR["Pull request"]
    style C fill:#fee2e2,stroke:#fca5a5,color:#7f1d1d
    style H fill:#fee2e2,stroke:#fca5a5,color:#7f1d1d
```

확인된 issue 하나가 조사와 수정을 위해 최대 18개의 agent와 sub-agent로 이어질 수 있었다. 지금은 같은 일을 단일 agent가 한다.

이 workflow는 당시 알고 있던 것에 기반한 합리적인 설계였다. 작은 prompt, 작은 tool set, 그리고 전문가들 사이에 결과를 전달하는 orchestrator. 하지만 비용이 극도로 컸고, 운영하고 추론하기도 어려웠다.

## Issue란 무엇인가?

Polylane은 연결된 모든 provider의 모든 cloud resource(Lambda function, Cloudflare Worker, Vercel project 등)에서 log, metric, trace를 수집한다. 각 resource마다 여러 기간(horizon)에 걸친 baseline을 저장해 데이터의 계절성을 포착한다. 그런 다음 cloud resource의 현재 상태를 평가하고 과거 데이터와 비교한다. Baseline을 벗어난 값은 issue로 기록된다.

Issue는 observability·error tracking 솔루션에서 받은 alert로도 생성될 수 있다.

```mermaid
graph TB
    R["Cloud resource"] -->|"telemetry"| B["Baseline과 비교"]
    A["Observability 또는<br/>error tracking provider의 alert"] --> I
    B -->|"baseline 이탈"| I["Issue"]
    B -->|"baseline 이내"| N["Issue 아님"]
    style I fill:#fee2e2,stroke:#fca5a5,color:#7f1d1d
```

## Issue를 어떻게 해결하는가?

Issue를 해결하려면 다음이 필요하다.

1. **Triage:** 데이터를 모아 issue를 확정하거나 기각한다.
2. **조사:** 여러 가설을 평가하고 근본 원인을 판단한다.
3. **Pull request를 열거나 escalate한다.** Issue를 해결하는 pull request를 작성하거나, 수정이 코드 변경이 아니면 engineer에게 escalate하거나, 발견 사항을 정리한 보고서를 작성하고 멈춘다.

대부분의 run은 pull request나 escalation 이전에 종료된다. Polylane이 issue를 false positive이거나 무해하다고 결론 내리기 때문이다.

```mermaid
graph TB
    I["Issue triage"] --> V["근본 원인 조사"]
    V -->|"기각, 병합, 재오픈"| E["보고 후 중단"]
    V -->|"확정"| X["Pull request 열기"]
    V -->|"확정, 코드 변경 없음"| Z["Engineer에게 escalate"]
    style V fill:#fef3c7,stroke:#fcd34d,color:#78350f
    style X fill:#d1fae5,stroke:#6ee7b7,color:#065f46
```

## Sub-agent 아키텍처

초기 아키텍처는 여러 sub-agent에 기반했다.

```mermaid
graph TB
    F["Finding"] --> T["Triage agent"]
    T -->|"확정"| C["Orchestrator agent"]
    C -->|"가설"| W["Fan-out workflow"]
    W --> H1["가설 agent 1"]
    W --> H2["가설 agent 2"]
    W --> H3["가설 agent ..."]
    W --> H15["가설 agent 15"]
    H1 --> AG["투표 및 요약"]
    H2 --> AG
    H3 --> AG
    H15 --> AG
    AG -->|"message로 전달된 요약"| C
    C -->|"확정된 가설"| AF["Coding agent"]
    AF --> PR["Pull request"]
    style C fill:#fee2e2,stroke:#fca5a5,color:#7f1d1d
    style AG fill:#fee2e2,stroke:#fca5a5,color:#7f1d1d
```

Orchestrator agent가 여러 sub-agent 사이의 작업을 조율했다. Sub-agent는 가설을 조사하도록 생성되었고, 서로 다른 출발점(예: log부터 보기, codebase부터 보기 등)에서 각 가설을 입증하거나 반증하려고 시도했다.

Sub-agent들의 발견 사항은 단순한 산술로 투표된 뒤, 다른 agent가 요약해 coordinator agent로 올려 보냈다.

각 가설의 판정은 여러 pass에 걸친 confidence 가중 투표였다.

```ts
const CONFIDENCE_RANK = { definitive: 4, strong: 3, moderate: 2, weak: 1, speculative: 0 };

function aggregatePassVerdicts(passes: PassResult[]): Verdict {
  const weights: Record<string, number> = {};
  const counts: Record<string, number> = {};
  for (const p of passes) {
    weights[p.verdict] = (weights[p.verdict] ?? 0) + CONFIDENCE_RANK[p.confidence];
    counts[p.verdict] = (counts[p.verdict] ?? 0) + 1;
  }
  const totalWeight = Object.values(weights).reduce((a, b) => a + b, 0);
  const [winner, winnerWeight] = Object.entries(weights).sort((a, b) => b[1] - a[1])[0];

  const countMajority = counts[winner] > passes.length / 2;
  const weightMajority = winnerWeight > totalWeight / 2;
  if (!countMajority && !weightMajority) {
    return { verdict: "inconclusive", confidence: "weak", summary: `No consensus across ${passes.length} passes.` };
  }

  const majority = passes.filter((p) => p.verdict === winner);
  const confidence = majority.reduce((min, p) => (CONFIDENCE_RANK[p.confidence] < CONFIDENCE_RANK[min] ? p.confidence : min), majority[0].confidence);
  const lead = majority.reduce((best, p) => (CONFIDENCE_RANK[p.confidence] > CONFIDENCE_RANK[best.confidence] ? p : best));
  return { verdict: winner, confidence, summary: lead.summary };
}
```

모든 가설을 조사한 뒤 근본 원인이 식별되면, coordinator는 engineer에게 escalate하거나 수정 계획을 작성했다. 이 계획은 coding sub-agent에게 넘겨져 수정을 구현하고 pull request를 제출했다.

이 아키텍처의 주된 문제는 sub-agent 사이의 context 손실이다. 각 agent는 요약을 통해 자기 context의 일부만 위아래로 전달했고, upstream과 downstream agent 모두 같은 작업을 반복해야 하는 일이 잦았다.

```mermaid
graph TB
    I["Issue"] --> O["Orchestrator<br/>issue를 brief로 분할"]
    O -->|"brief A"| A["Sub-agent A<br/>brief A 조사"]
    O -->|"brief B"| B["Sub-agent B<br/>brief B 조사"]
    A -.->|"요약 A"| M["이후의 Orchestrator<br/>요약으로 계획 작성"]
    B -.->|"요약 B"| M
    M -.->|"계획"| F["Coding agent<br/>수정 작성"]
    F --> PR["Pull request"]
    style I fill:none,stroke:none
    style PR fill:none,stroke:none
    style O stroke:#4C8C57,color:#3d7046
    style A stroke:#3b7dd8,color:#2b5fa8
    style B stroke:#7c5cd6,color:#5b3fb0
    style M stroke:#a07d1c,color:#7a5f14
    style F stroke:#6b7280,color:#4b5563
```

원문 diagram은 각 단계가 가진 context를 다음과 같이 표시한다.

- Orchestrator: issue, alert, 이력
- Sub-agent A: brief A와 그 증거
- Sub-agent B: brief B와 그 증거
- 이후의 Orchestrator: 이력과 두 요약, 증거 없음
- Coding agent: 계획뿐, 그 외에는 없음

게다가 수정을 작성하는 agent는 계획만 가지고 있었고, 원래 issue나 조사 과정에서 수집된 증거에 대한 context가 없었다. 그 결과 근본 원인보다 증상에 집중하는, 수준 이하의 pull request가 나왔다.

이 아키텍처를 선택한 주된 이유는, 2026년 3월에 처음 설계할 때 frontier model이 수정 작성을 포함한 조사를 항상 end-to-end로 수행할 수 있지는 않았고, 솔직히 우리의 harness도 그리 좋지 않았기 때문이다.

이 기반 위에 계속 쌓아 올리기가 점점 어려워졌다.

- **디버깅에 많은 trace가 필요했다.** End-to-end 조사를 추론하려면 여러 개, 때로는 수십 개의 trace를 살펴봐야 했다.
- **평가가 단계별이었다.** 각 sub-agent는 개별적으로 평가받아 통과할 수 있었지만 최종 결과는 나빴다. 실패가 handoff에 있었기 때문이다.

우리는 몇 달 동안 이 아키텍처를 반복 개선하며 각 agent를 개별적으로 향상시키고 prompt와 handoff를 조정했지만, 결과는 들인 노력에 미치지 못했다. 비용이 크고, 디버깅이 어렵고, pull request의 품질도 충분하지 않았다.

## 단일 agent

9월 3일, 우리는 sub-agent workflow를 triage부터 pull request까지 모든 것을 수행하는 단일 agent로 교체했다. 같은 agent가 증거를 수집하고, 모든 가설을 조사하고, pull request를 제출한다.

```mermaid
graph TB
    F["Issue"] --> A["단일 agent"]
    A --> I["Triage"]
    I --> B["조사"]
    B --> V["하나의 판정"]
    V -->|"확정"| X["Sandbox에서 clone, 수정, 검증"]
    X --> PR["Pull request 열기"]
    V -->|"기각, 병합, 재오픈"| E["보고 후 중단"]
    V -->|"확정, 코드 변경 없음"| Z["Engineer에게 escalate"]
    style A fill:#d1fae5,stroke:#6ee7b7,color:#065f46
    style PR fill:#d1fae5,stroke:#6ee7b7,color:#065f46
```

Triage agent, coordinator, 가설 agent, autofix agent를 삭제했고, 이들 사이에 결과를 전달하던 workflow와 pull request 앞에 있던 gate도 함께 삭제했다. 운영상의 이점은 즉각적이었다. 평가할 trace가 하나가 되었고, sub-agent 사이의 요약이 사라졌다.

더 중요한 것은 pull request의 품질이 좋아졌고, issue를 탐지한 시점부터 이를 수정하는 pull request를 여는 시점까지의 시간이 급격히 줄었다는 점이다. 전환 전후 한 달 동안 중앙값은 2.2시간에서 35분으로, p90은 9일에서 2시간 미만으로 줄었다. Pipeline에서는 finding이 각자 이전 단계를 기다리는 workflow 사슬 안에 보통 몇 시간씩 머물렀다. 단일 agent에서는 issue가 탐지된 지 몇 분 만에 pull request가 열린다.

또한 훨씬 더 많은 pull request를 연다. Sub-agent를 사용할 때는 탐지된 issue의 0.6%가 pull request로 이어졌다. 단일 agent에서는 4.2%이고 계속 오르고 있다. 차이는 failure mode에 있다. 여러 sub-agent로 이루어진 pipeline은 모든 handoff를 통과해야 한다. Triage는 finding을 승격시켜야 하고, coordinator는 가설을 만들어야 하고, fan-out은 판정에 도달해야 하는 식이다. 각 handoff가 잠재적인 failure mode다.

Pull request당 비용도 떨어졌다. 이제 모든 run이 더 강한 모델로 시작하므로, 기각된 finding 하나의 비용은 pipeline 때보다 크다. 하지만 pull request당 평균 비용은 단일 agent 도입 후 첫 9일 동안 $111에서 약 $18로 떨어졌다. 이 하락이 전적으로 아키텍처 변경의 결과는 아니다. Polylane의 모든 측면을 활발히 개선하고 있기 때문이다. 일부는 지속적으로 개선되는 시스템의 통상적인 변화다.

원문은 다음 세 지표를 chart(Figure 1~3)로 제시한다. 아래 표는 원문이 함께 제공한 UTC 일자별 원자료다.

- Figure 1: issue 탐지부터 pull request 오픈까지 걸린 시간(일별 중앙값, 중앙값~p90 범위)
- Figure 2: 탐지된 issue 중 pull request로 이어진 비율
- Figure 3: 오픈된 pull request당 모델 비용(log scale)

| 일자 | PR로 이어진 탐지 issue 비율 | 중앙값 | p90 | PR당 비용 |
| --- | --- | --- | --- | --- |
| 14 Aug | 1.9% | 2.3 h | 2.7 h | $144 |
| 15 Aug | 1.1% | 5.6 h | 5.9 h | $270 |
| 16 Aug | 2.3% | 1.2 h | 4.2 d | $121 |
| 17 Aug | 1.5% | 38 min | 4.5 d | $120 |
| 18 Aug | 0.9% | 20 min | 27 min | $57 |
| 19 Aug | 0.7% | 49 min | 12.2 h | $157 |
| 20 Aug | 0.7% | 1 h | 35.9 h | $202 |
| 21 Aug | 0.8% | 44.2 h | 4.2 d | $211 |
| 22 Aug | 0.8% | 7.7 d | 10.4 d | $563 |
| 23 Aug | 1.3% | 32 min | 35.3 h | $205 |
| 24 Aug | 0.6% | 2.5 d | 5.6 d | $90 |
| 25 Aug | 1.4% | 1.5 h | 13.4 h | $43 |
| 26 Aug | 0.3% | 1.5 h | 2.1 h | $45 |
| 27 Aug | 0.7% | 1.9 h | 2.5 h | $58 |
| 28 Aug | 1% | 11.7 d | 14.1 d | $49 |
| 29 Aug | 1.5% | 26.1 h | 10.4 d | $32 |
| 30 Aug | 0.5% | 2 d | 2.8 d | $51 |
| 31 Aug | 0.2% | 9 d | 10.4 d | $77 |
| 1 Sep | 0.1% | 4.2 d | 4.2 d | $169 |
| 2 Sep | 0.1% | 6.7 d | 6.7 d | $93 |
| 3 Sep · 단일 agent | 0.4% | 29 min | 2.6 d | $69 |
| 4 Sep | 2.4% | 23 min | 5.4 h | $25 |
| 5 Sep | 2.9% | 34 min | 3.4 d | $15 |
| 6 Sep | 1.4% | 34 min | 43.7 h | $23 |
| 7 Sep | 1.8% | 32 min | 4.5 h | $16 |
| 8 Sep | 4% | 41 min | 19.4 h | $26 |
| 9 Sep | 7.6% | 34 min | 1.2 h | $15 |
| 10 Sep | 5% | 34 min | 1.3 h | $17 |
| 11 Sep | 5.4% | 56 min | 2.1 h | $12 |
| 12 Sep | 9.1% | 35 min | 1.3 h | $3.46 |
| 13 Sep · 16:00까지 | 8.2% | 30 min | 55 min | $2.88 |

## Sub-agent를 만들지 마라

- **Handoff는 절약하는 것보다 잃는 것이 더 많다.** Agent 사이에 전달되는 모든 요약은 다음 agent가 결코 갖지 못할 context다. 증거를 수집한 agent가 그 증거에 따라 행동하는 agent여야 한다.
- **Agent가 아니라 run을 평가하라.** 실패가 agent 사이에 있기 때문에, agent별 평가는 시스템이 실패하는 동안에도 통과한다.
- **Run당 하나의 trace를 유지하라.** 수십 개의 trace에 흩어진 잘못된 결정은 설명하는 데 오후 한나절이 걸린다. 하나의 trace에서는 스크롤 한 번이면 된다.
