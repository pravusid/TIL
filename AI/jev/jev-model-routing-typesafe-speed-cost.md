---
title: 모델 라우팅 classifier를 TypeSafe Jev로 바꾸면 얼마나 빠르고 싸지는가
original_title: モデルルーティングをTypeSafe(Jev)に置き換えたら、どれくらい速く・安くなるか試してみた
source: 'https://dev.classmethod.jp/articles/jev-for-llm-model-routing/'
author: 森永大志 (Classmethod Malaysia)
published: 2026-09-17
tags:
  - ai
  - jev
  - typesafe
  - llm-routing
  - nemo-switchyard
  - benchmark
---

# 모델 라우팅 classifier를 TypeSafe Jev로 바꾸면 얼마나 빠르고 싸지는가

> [!abstract] TL;DR
>
> - **출처 URL:** [モデルルーティングをTypeSafe(Jev)に置き換えたら、どれくらい速く・安くなるか試してみた](https://dev.classmethod.jp/articles/jev-for-llm-model-routing/) (DevelopersIO)
> - **원문 날짜·기준 버전:** 원문 페이지 표시 기준 **2026-09-17**. 모델은 `jev-latest`, API는 `POST https://api.typesafe.ai/v1/systemone`이며, 원문은 Jev가 2026년 9월 시점 waitlist 경유 early access 단계라 가격·동작이 바뀔 수 있다고 밝힌다.
> - **주제:** NVIDIA NeMo Switchyard `llm-routing`의 classifier(요청을 어느 tier 모델로 보낼지 판정하는 역할)를 text 생성을 하지 않는 구조화 판정 특화 모델 TypeSafe Jev의 `Choice` primitive로 대체했을 때의 latency·비용·분류 결과.
> - **핵심 결론:** 4개 tier × 10회, 총 40회 호출이 모두 성공하고 기대 tier와 10/10 일치했다. 중앙값 latency는 0.643~0.674초로 Gemini 3.5 Flash classifier(2.1초) 대비 약 3배, DeepSeek V4 Flash classifier(7.2초) 대비 약 10~11배 빨랐고, 호출당 비용은 $0.000025~0.000027였다. 다만 정확도는 다른 모델과 비슷하거나 약간 낮다는 벤치마크가 있어, 강점은 정확도가 아니라 속도·비용이다.
> - **적용 조건:** 수치는 TypeSafe API를 단독으로 직접 호출한 결과이며 Switchyard에 통합해 측정한 값이 아니다. tier별 대표 샘플 1개씩으로 반복 측정한 것이므로 경계 사례 정확도 벤치마크가 아니다. 정확도가 병목인 용도에는 별도 검증이 필요하다.

> [!note] 확인 범위
> 원문 본문과 페이지 metadata(작성자·표시 날짜)를 기준으로 정리했다. 1차 출처는 [TypeSafe 공식 문서 Introduction](https://docs.typesafe.ai/introduction)에서 Jev가 "TypeSafe의 flagship model이자 첫 System One model"이며 text 생성·parsing 없이 typed value와 확률 분포를 반환한다는 설명만 확인했다. 가격, latency 주장(70~500ms, 20~200배), 벤더·Every의 벤치마크 수치와 이전 글의 Switchyard 측정값은 원문 인용을 그대로 옮겼고 직접 재검증하지 않았다. DevelopersIO 페이지에서 커뮤니티 댓글은 확인되지 않았다.

저자는 Classmethod Malaysia의 森永(모리나가)다.

> [!warning] 원문 작성 시점의 이용 조건
> 2026년 9월의 Jev는 waitlist를 거치는 early access 단계였다. 저자는 가격과 동작이 앞으로 바뀔 수 있다고 경고한다.

## 배경

이전 글 [「NeMo Switchyardをファーストタッチで検証してみた」](https://dev.classmethod.jp/articles/nvidia-nemo-switchyard-first-touch/)에서 NVIDIA의 LLM 라우팅 기반 NeMo Switchyard의 `llm-routing` 방식을 검증했을 때, classifier(어느 모델로 보낼지 판정하는 역할)로 무엇을 쓰느냐에 따라 "빠르지만 비싸다"와 "싸지만 느리다" 사이의 trade-off로 고민했다는 결과가 보고되었다.

이 글은 "그 classifier 부분을 text 생성을 하지 않는 구조화 판정 특화 모델 [TypeSafe](https://docs.typesafe.ai/introduction)의 `Choice` primitive로 바꾸면 trade-off 자체를 해소할 수 있지 않을까"라는 가설을 실제 TypeSafe API를 호출해 확인한다.

## 이전 글의 모델 선택이 안고 있던 문제

이전 글에 따르면 NeMo Switchyard의 `llm-routing`은 최근 4턴의 대화를 요약하고, classifier 모델로 `simple` / `medium` / `complex` / `reasoning` 4단계로 분류한 뒤, 대응하는 tier(약한 모델~강한 모델)로 요청을 보낸다. 분류에 실패하면 기본 tier로 자동 fallback하는 fail-open 설계다.

classifier로 무엇을 쓰느냐에 따라 다음과 같은 결과가 보고되었다.

| classifier | latency(중앙값) | 비용 |
| --- | --- | --- |
| Gemini 3.5 Flash | 2.1초 | reasoning이 강제로 켜져 판정 1회 21,184 token 중 65%가 reasoning에 소비됨. weak 본체 대비 2배 이상, $0.70/session |
| DeepSeek V4 Flash | 7.2초 | reasoning token 0, 비용은 Gemini 대비 약 12분의 1 |

즉 reasoning을 허용하는 LLM을 쓰면 빠르지만 비용이 급증하고, reasoning을 끌 수 있는 LLM으로 바꾸면 비용은 내려가지만 latency가 크게 나빠지는, "같은 LLM 안에서의 양자택일"에서 벗어나지 못했다. classifier는 "4개 선택지 중 하나를 맞히는" 가벼운 작업일 뿐인데, LLM 본래의 text 생성·reasoning 구조에 끌려가는 것이 근본 원인이다.

## TypeSafe란 무엇인가

[TypeSafe](https://docs.typesafe.ai/introduction)는 구조화된 의사결정에 특화한 AI platform이다. flagship 모델 Jev는 "최초의 [System One Model](https://typesafe.ai/blog/introducing-system-one-models-and-jev)"로 자리매김하며, 공식 문서는 "unstructured state in, typed probabilistic decisions out"(구조화되지 않은 상태를 넣으면 type이 있는 확률적 판정이 나온다)이라고 설명한다.

일반 LLM처럼 문장을 생성한 뒤 parsing하는 것이 아니라, sampling 계층에서 직접 type이 있는 값과 확률 분포를 반환하는 것이 핵심이다. 제공되는 primitive는 3종류다.

- **Choice**: 선택지 목록에서 하나를 고른다(확률·신뢰도 포함).
- **Score**: rubric에 따라 spectrum 위의 점수로 매긴다.
- **Noul**: 어떤 문장이 참인지 거짓인지 0~1 값으로 판정한다.

`Choice`는 "입력을 받아 미리 정한 선택지 중 하나를 고르는" 작업 그 자체이므로, NeMo Switchyard의 "simple/medium/complex/reasoning 중 하나로 분류하는" classifier 역할을 설계상 거의 그대로 대체할 수 있는 형태다.

가격은 입력 token 100만 개당 $0.042이고 출력 token은 무료다. 공식 블로그는 end-to-end latency 70~500ms, 비교 대상 LLM 대비 20~200배 빠르다고 주장한다.

저자는 waitlist에 신청하자 곧바로 사용할 수 있게 되어 검증을 진행했다.

## 실제로 해 보기

### 검증 범위

이번에는 TypeSafe API를 직접 호출해 `Choice`로 4-tier 분류의 latency·비용·분류 결과를 단독으로 측정하는 데까지만 진행했다. NeMo Switchyard의 classifier로 Jev를 실제로 끼워 넣어 동작시키는 것(Switchyard 통합)은 이 글에서 다루지 않았다.

저자가 가볍게 조사한 바로는 Switchyard의 classifier는 OpenAI Chat Completions 등 정해진 형식을 말하는 `target`으로 구성하는 설계여서, TypeSafe의 `/v1/systemone`을 그대로 `base_url`로 지정해 연결할 수 없었다. 중간에 adapter를 두거나, Switchyard를 library로 포함해 라우팅 로직 안에서 직접 호출해야 하는데 예상보다 손이 많이 갈 것 같아 Switchyard 통합은 다음 글로 미뤘다. 따라서 **아래 latency·비용 수치는 TypeSafe를 단독으로 직접 호출했을 때의 실측값**이며, 실제로 Switchyard를 거칠 때의 latency와는 다르다(라우팅 계층이나 adapter의 overhead가 더해질 것이다).

### 검증 방침

NeMo Switchyard의 `llm-routing`을 흉내 내어 "최근 대화를 요약한 text"를 넘기고 `Choice`로 `simple` / `medium` / `complex` / `reasoning` 4개 tier로 분류하게 하는 요청을 실제 TypeSafe API(`POST https://api.typesafe.ai/v1/systemone`)로 보냈다.

각 tier마다 전형적인 대화 요약을 1건씩 준비하고, `criteria`는 NeMo Switchyard의 4분류에 그대로 대응시켰다.

```python
TIER_CRITERIA = {
    "simple": "単純な質問への一問一答、または短い確認応答で完結する。ツール実行や複数手順の計画は不要。",
    "medium": "説明や軽いアドバイスが必要だが、複数ステップの調査やツール連携は伴わない。",
    "complex": "複数のファイル・ログ・ツール実行結果を突き合わせるなど、複数ステップの調査や実行を要する。",
    "reasoning": "トレードオフの比較や設計判断など、深い論理展開・多制約の同時考慮が必要。",
}
```

각 criteria의 의미는 다음과 같다.

- `simple`: 단순한 질문에 대한 일문일답 또는 짧은 확인 응답으로 끝난다. tool 실행이나 여러 단계의 계획은 필요 없다.
- `medium`: 설명이나 가벼운 조언이 필요하지만 여러 단계의 조사나 tool 연계는 수반하지 않는다.
- `complex`: 여러 file·log·tool 실행 결과를 대조하는 등 여러 단계의 조사나 실행이 필요하다.
- `reasoning`: trade-off 비교나 설계 판단 등 깊은 논리 전개와 여러 제약의 동시 고려가 필요하다.

요청 자체는 매우 단순하다.

```python
payload = {
    "state": state_text,  # 直近の会話を要約したテキスト
    "model": "jev-latest",
    "questions": {
        "tier": {
            "type": "choice",
            "instructions": "この会話の直近のやり取りを踏まえて、次に必要な対応の難易度ティアを判定してください。",
            "criteria": TIER_CRITERIA,
        }
    },
}
```

`state`에는 최근 대화를 요약한 text를 넣고, `instructions`는 "이 대화의 최근 주고받은 내용을 바탕으로 다음에 필요한 대응의 난이도 tier를 판정하라"는 지시다.

4개 패턴(simple/medium/complex/reasoning 각각을 기대하는 대화 샘플)에 대해 각 10회씩, 총 40회 API를 호출하고 latency·분류 결과·신뢰도·비용을 기록했다.

### 결과

40회 호출이 모두 성공했고, 분류 결과는 4개 패턴 모두 10/10회 기대한 tier와 완전히 일치했다.

| tier | 중앙값 latency | 평균 latency | confidence | 호출당 비용 |
| --- | --- | --- | --- | --- |
| simple | 0.661초 | 0.685초 | 1.0 | $0.000025 |
| medium | 0.651초 | 0.690초 | 0.57~0.67 | $0.000025 |
| complex | 0.674초 | 0.678초 | 1.0 | $0.000026 |
| reasoning | 0.643초 | 0.652초 | 1.0 | $0.000027 |

이전 글의 classifier 실측값과 나란히 놓으면 다음과 같다.

| classifier | latency(중앙값) | 1회당 비용(대략) |
| --- | --- | --- |
| Gemini 3.5 Flash (NeMo Switchyard) | 2.1초 | $0.70/session |
| DeepSeek V4 Flash (NeMo Switchyard) | 7.2초 | $0.0004/session |
| TypeSafe Jev (이번 실측) | 0.64~0.67초 | $0.000025~0.000027/call |

latency(중앙값 기준 0.643~0.674초, 평균값까지 포함하면 0.652~0.690초)는 reasoning을 허용하는 Gemini 3.5 Flash classifier 대비 약 3배, reasoning을 끈 DeepSeek V4 Flash classifier 대비 약 10~11배 빠른 결과였다. 비용은 NeMo Switchyard 쪽이 "session 단위", 이번 실측이 "호출당"으로 단위가 달라 단순 비교할 수 없지만, 판정 1회에 드는 비용으로는 자릿수가 다르다는 점은 확인했다.

### 주의할 점

- **medium tier만 confidence가 낮다**: `simple`/`complex`/`reasoning`은 confidence 1.0으로 망설임 없이 분류되었지만 `medium`은 0.57~0.67로 다소 낮은 값이 반환되었다. 경계선 사례에서 판정이 흔들리기 쉽다는 점이 확률 분포로 솔직하게 드러나며, 저자는 이것이 LLM의 text 분류에는 잘 없는 장점이라고 본다. confidence에 threshold를 두고 "낮으면 안전한 쪽 tier로 fallback한다" 같은 운영을 하기 쉬워 보인다.
- **Switchyard에는 통합하지 않았다**: 이번 수치는 TypeSafe를 단독으로 직접 호출한 실측이다. 실제 NeMo Switchyard classifier로 동작시켰을 때의 latency가 아니므로 production 도입 수치로 그대로 쓰지 말아야 한다.
- **이번 검증은 분류 정확도의 망라적 벤치마크가 아니다**: tier마다 알기 쉬운 대화 샘플 1개씩을 준비한 것이라, 경계선 사례를 대량으로 준비한 정확도 검증이 아니다. 또 TypeSafe의 강점은 정확도 자체가 아니라 속도·비용이라는 점에도 주의해야 한다. 벤더가 직접 공개한 workflow 벤치마크에서도 Jev 76.0%, GPT-5.6 Luna 76.1%, DeepSeek V4 Flash 76.8%로 정확도 면에서 다른 모델을 뚜렷하게 앞서지 않는다. 제3자 독립 검증(Every)에서는 Jev 67.8%, 최고 비교 대상 74.1%로 차이가 조금 더 벌어진다. "속도·비용은 압도적이지만 정확도는 비슷하거나 약간 떨어진다"가 실태에 가까우므로, 정확도가 병목이 될 수 있는 용도에서는 별도로 제대로 검증하는 편이 좋다.

## 정리

이전 글의 `llm-routing`이 안고 있던 "classifier를 가볍게 하면 latency가 나빠지고, reasoning을 허용하면 비용이 급증한다"는 trade-off에 대해, text 생성을 하지 않는 구조화 판정 특화 모델 TypeSafe(Jev)의 `Choice` primitive로 대체하자 실측 기준으로 이전 글의 두 구성보다 빠르면서 비용도 크게 낮은 결과를 얻었다.

가설대로 Jev처럼 "reasoning token을 생성하지 않는 architecture"는 LLM 기반 classifier가 안고 있는 속도와 비용의 trade-off를 애초에 그 판 밖에서 해결하는 접근이라고 할 수 있다. 한편 TypeSafe 자체가 아직 early access 단계라는 점, 이번 검증이 TypeSafe 단독 벤치마크이지 실제 Switchyard에 통합한 수치가 아니라는 점, 정확도의 망라적 벤치마크도 아니라는 점은 감안해야 한다.

여러 모델의 라우팅 기반을 운영하면서 classifier의 속도·비용으로 고민한다면 선택지 중 하나로 알아 둘 만하다. 저자는 다음 글에서 NeMo Switchyard에 library로 통합해 Jev를 classifier로 동작시키는 데까지 진행할 예정이라고 밝힌다.
