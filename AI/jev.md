# Jev

#jev

TypeSafe AI의 System One Model Jev에 대한 개요다. 세부 내용은 `AI/jev/`에서 관리한다.

## Jev란?

Jev는 TypeSafe AI가 2026-09-15에 공개한 첫 **System One Model**이다. 텍스트를 생성하지 않는다. 비정형 state와 typed question을 받아, 개발자가 미리 정의한 선택지에 대한 **calibrated probability**를 한 번의 병렬 query로 돌려준다("unstructured state in, typed probabilistic decisions out").

- **용도:** 분류·routing·scoring·guardrail·skill 선택처럼 "smart `if` statement"에 해당하는 좁은 판단
- **question primitive:**
  - `Noul`: 참/거짓 확률
  - `Choice`: 선택지 중 하나와 confidence
  - `Score`: rubric 기준 점수와 confidence
- **특성:**
  - TypeSafe가 제시한 end-to-end 응답 시간은 70~500ms(대부분 약 100ms)이며, 입력 1M token당 $0.042 수준이다.
  - 선택지 밖의 값을 출력하지 않으므로 형식 hallucination이 없다.
  - confidence가 낮으면 일반 LLM으로 fallback하도록 구성할 수 있다.
- **한계:** 텍스트만 입력받아 이미지·오디오·비디오를 직접 처리하지 못한다. 산술·날짜 계산·텍스트 생성에는 쓰지 않는다. 일반 LLM을 대체하지 않고 보조한다.
- **이름:** 경제학자 William Stanley Jevons(Jevons paradox)에서 따왔다.

성능·비용 수치는 대부분 TypeSafe 자체 평가이고, 외부 실험에서는 정확도가 비슷하거나 약간 낮다는 결과도 있다.

## 공식 자료

- [[AI/jev/jev-introducing-system-one-models-and-jev|System One Models와 Jev 소개]] — 발표 글, RLCD 학습, 병렬 sampling, calibrated probability, 자체 workflow eval에서 193.6배 빠르고 444.6배 저렴했다는 주장(실제 이득의 상단 추정)
- [[AI/jev/jev-skill-suggestion|TypeSafe Jev로 agent의 skill 선택 보조하기]] — skill 182개 roster에서 `Choice` ranking과 `Noul` gate로 skill 선택, `<skill_relevance>` 주입으로 prefix caching 유지, wrong load를 16.8%에서 7.3%로 줄임

## 가이드·실험

- [[AI/jev/jev-deep-dive-typesafe-system-one-model|TypeSafe의 System One 모델 Jev 심층 분석]] — question type, confidence gating, speculative fan-out, 한계와 비용, JS·Python·Vercel AI SDK 예제
- [[AI/jev/jev-is-gpu-for-llms|기존 LLM이 CPU라면 Jev는 그 GPU 버전 같은 것]] — 256개 선택지 병렬 scoring, confidence 0.4 이하 fallback, guardrail·skill 선택 용도
- [[AI/jev/jev-model-routing-typesafe-speed-cost|모델 라우팅 classifier를 TypeSafe Jev로 바꾸면 얼마나 빠르고 싸지는가]] — NeMo Switchyard classifier를 `Choice`로 교체, 중앙값 latency 약 0.65초, 호출당 약 $0.000026
- [[AI/jev/jev-can-llms-do-what-typesafe-jev-does|TypeSafe의 Jev에 제대로 놀라기 — 그거 LLM으로도 되지 않나요?]] — 일반 LLM도 first-token logit·batch·KV Cache 재사용으로 유사한 판단 가능, calibrated probability 주장의 한계

## 활용 사례

- [[AI/jev/jev-review|Jev Review — TypeSafe Jev로 만든 단계형 코드 리뷰 workflow]] — `noul` risk matrix로 diff를 screening하고, threshold를 넘은 signal만 `choice`/`score`로 좁혀 severity와 reviewer routing까지 판단
