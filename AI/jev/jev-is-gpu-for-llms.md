---
title: 기존 LLM이 CPU라면 Jev는 그 GPU 버전 같은 것
original_title: 既存の LLM が CPU なら、 Jev はその GPU 版みたいなやつ
source: 'https://zenn.dev/mizchi/articles/jev-is-gpu-for-llms'
author: mizchi
published: 2026-09-18
tags:
  - ai
  - jev
  - llm
  - structured-output
  - tool-call
---

# 기존 LLM이 CPU라면 Jev는 그 GPU 버전 같은 것

> [!abstract] TL;DR
>
> - **출처 URL:** [既存の LLM が CPU なら、 Jev はその GPU 版みたいなやつ](https://zenn.dev/mizchi/articles/jev-is-gpu-for-llms)
> - **원문 날짜·기준 버전:** Zenn 게시 **2026-09-18**(본문 수정 같은 날). TypeSafe AI의 Jev를 하룻밤 동안 실험한 시점 기준이며, 별도 model version은 명시되지 않았다.
> - **주제:** 자연어 대신 처음부터 구조화된 출력을 내도록 decoding 계층을 바꾼 Jev를 직접 실험한 결과와, 그 성격·적용처에 대한 저자의 해석.
> - **핵심 결론:** Jev는 기존 LLM을 대체하는 모델이 아니라 보조하는 모델이다. 사전에 준비한 선택지에 score를 매기는 방식이라 선택지 밖의 hallucination이 없고, 한 요청(약 500ms)에 최대 256개 선택지를 동시에 판정하며 매우 싸다(출력 무료). 기존 LLM이 CPU라면 Jev는 정확도는 낮지만 훨씬 빠른 GPU에 해당한다.
> - **적용 조건:** 깊은 추론이 아닌 대량·병렬의 분류·선택 판단(guardrail, skill·tool 선택, game·browser 조작의 행동 선택 등)에 적합하다. 선택지를 256개 이내로 줄이고, 잘못된 선택지를 걸러낼 harness를 둘 수 있다. 저자는 confidence가 0.4 이하일 때 다른 모델로 fallback하는 방식을 권한다. 일본에서 호출하면 약 120ms의 지역 지연이 더해진다.

> [!note] 확인 범위
> Zenn 원문 본문과 metadata, 원문 댓글 2건을 기준으로 정리했다. 저자가 링크한 실험 저장소 [mizchi/jev-playground](https://github.com/mizchi/jev-playground)의 상세 보고서([findings.md](https://github.com/mizchi/jev-playground/blob/claude/peaceful-albattani-4spokq/docs/findings.md), [practice.md](https://github.com/mizchi/jev-playground/blob/claude/peaceful-albattani-4spokq/docs/practice.md))와 TypeSafe AI 공식 문서의 내용은 확인하지 않았다. "250배 이상 빠르다", "400배 이상 싸다", "hallucination이 없다"는 원문이 인용한 문구이며, 저자는 여기에 자신의 실측·추정을 덧붙인다. 모델 세부 사항은 공개되지 않았고, 내부 구조에 대한 설명은 저자의 이해를 따른다.

## 실험 결과

저자는 Jev를 하룻밤 동안 두드려 본 소감을 적는다. 제목은 매우 대략적인 요약이라고 밝힌다. 실험 log는 [mizchi/jev-playground](https://github.com/mizchi/jev-playground)에 있다.

- 공식 cookbook의 조건을 바꾼 추가 실험
  - [Skill suggestion cookbook](https://docs.typesafe.ai/cookbooks/skill_suggestion)
- 체스 대국
  - 5판을 두어 Claude 5 Sonnet에게 전승했다.
- LoL을 최소화한 듯한 MOBA 게임을 실시간 조작
  - split push 같은 macro 전술과 tower dive 같은 micro 전술이 관찰되었다.
    - 한타에서 누가 탱커를 맡을지 판단할 때 협조하지 못하는 경우가 있었다(사람도 그런다).
- ESLint emulation
  - 구현 없이 rule 이름과 code만 주고 lint 결과를 답하게 해서 정답률 86%.
    - 자연어로 된 확률적 lint rule이라는 용도가 비교적 현실적이다.
- Playwright를 이용한 browser 자동 조작
  - 간단한 form을 만들고, 상품을 카트에 넣고, 구매하는 일련의 화면 조작을 시켰다.
    - 판단 자체는 빠르지만 단독으로는 error에서 복구하지 못했다. Claude에게 log를 감시하며 보조하게 하자 96% 이상의 정확도가 나왔다.

## 알게 된 것

- 정말 싸다.
  - MOBA풍 게임 한 판에 $0.0001.
    - 출력은 무료다.
- 모델 자체 성능이 아주 높은 것은 아니다.
  - 요청/응답 1회에 500ms 정도.
    - 진가는 병렬도다. 256개의 질문을 동시에 던지고 그 score를 동시에 받는다.
- confidence 값이 편리하다.
  - 0.96 이상이면 거의 확신하고 있다.
    - 0.4 이하는 틀렸을 가능성이 높다.
    - 즉 0.4 이하이면 다른 모델로 fallback하면 좋다.

Claude가 작성한 상세 보고서는 [findings.md](https://github.com/mizchi/jev-playground/blob/claude/peaceful-albattani-4spokq/docs/findings.md), 실제로 사용할 때 어떻게 설계할지를 Claude에게 정리시킨 문서는 [practice.md](https://github.com/mizchi/jev-playground/blob/claude/peaceful-albattani-4spokq/docs/practice.md)에 있다.

이제 "그래서 Jev는 결국 무엇인가"를 이야기한다.

## Jev의 전제: Tool Call 이야기

Tool Call이 없던 시절, agent를 만들 때 우리는 "당신의 답변은 주어진 jsonschema를 만족하는 JSON으로, markdown 안의 JSON code block 형태로 출력하라"는 지시를 주었다.

이를 일반화한 것이 LLM에 의한 도구 호출, 즉 Tool Call과 MCP다. 이로써 AI는 외부 세계와 연결될 수 있게 되었고, 이를 IDE와 연결한 것이 Cline이나 Claude Code 같은 coding agent다.

이 능력은 LLM의 세계 지식이라기보다 Tool Call 전용 사후 학습(post-training)으로 얻는 능력이다. jsonschema를 해석하는 능력, 그 schema를 만족하는 범위에서 하고 싶은 일을 JSON 구조로 표현하는 능력, 호출 결과가 자신의 의도에 맞는지 확인하는 능력이 필요하다.

## Jev가 달성한 것

Jev가 한 일은 "자연어의 연장선에서 JSON을 출력하지 말고, 자연어 생성을 거치지 않고 처음부터 JSON 같은 구조를 출력하도록 만들어 두면 되지 않나"라는 발상이다.

모델의 세부 사항은 공개되지 않았지만, 저자는 문장을 해석하는 능력은 기존 LLM과 같고 출력 부분(decoding 계층)을 구조화 데이터로 만들었다고 설명한다. 그런 뉘앙스로 TypeSafe AI라는 이름을 쓰는 것이라고 추측한다.

## Jev의 실제 성능

여기서부터는 저자의 실측과 추측이 포함된다.

### "기존보다 250배 이상 빠르다"의 정체

아마 이것은 Choice를 최대 256개까지 동시에 던질 수 있다는 뜻일 것이다. 이 용도라면 구조상 순차 처리 요청보다 250배 빠르다는 말이 거짓은 아니지만, 유리한 면으로만 승부하는 느낌이 있다.

256개의 선택지는 많아 보이지만, 19x19 = 361칸인 바둑판은 어느 정도 가지치기하지 않으면 던질 수 없다는 뜻이기도 하다. 설계 시 선택지를 좁히는 것이 중요해진다.

### "400배 이상 싸다"

깊은 추론에는 맞지 않고 기존과 같은 use case에 올라타지 않는다는 전제는 있지만, 이것은 어느 정도 사실이다.

특히 출력이 무료라는 점이 반갑다.

### "hallucination이 일어나지 않는다"

사전에 준비한 것에 score를 매기는 형식이므로, 준비하지 않은 선택지가 선택되는 일은 없다.

다만 사람이 준비한 잘못된 선택지에 높은 score를 주는 경우는 있다.

저자가 Playwright browser 자동 조작 실험을 했을 때, Jev는 누를 수 없는 버튼을 계속 눌렀다. Harness로 쓰던 Claude가 이를 알아채고 그 선택지 자체를 삭제해서 처리를 계속할 수 있었다.

체스를 두게 했을 때는 규칙상 합법수만 넘겼으므로 그 안으로 제약된다. 비교하자면 Sonnet은 한 판에 두 번 정도 규칙 위반 수를 고르려 했다.

### "빠르다", 다만 지리적 한계도 보인다

현재 저자 환경의 실측으로는 요청당 500~600ms이고, 가장 느릴 때는 1200ms 정도 걸린다.

500ms라고 가정하면 대략 2fps의 판단이 가능하다. 60FPS action game을 플레이시키기에는 부족하지만 RPG나 simulation이라면 현실적이다. Embedding이 아닌 한 자율주행은 어려울 것이다.

도중에 알게 된 사실로, Claude Code Web에서 시험하니 약 350ms 정도에 응답이 돌아왔다. 미국 서해안끼리 통신하기 때문으로 보인다.

일본에서 통신하면 120ms 정도의 지연이 더해진다. 이는 일본 region이 생기기 전까지는 해결할 수 없는 지연이다.

## Jev의 무엇이 game changer인가

Jev는 지금의 LLM을 대체하는 것이 아니다. 오히려 보조하는 것이다.

알기 쉬운 적용 예는 위험한 명령을 막는 guardrail 용도다. Shell 실행 전에 YES/NO를 판단하는 부분을 싸고 빠르게 만들 수 있다. 어떤 의미에서는 false positive가 허용되는 Bloom filter처럼 다루는 것이 가성비가 좋다고 저자는 본다. 관련 예시는 [LLM guardrails cookbook](https://docs.typesafe.ai/cookbooks/llm_guardrails)에 있다.

Demo를 보면 대량의 skill 중에서 적절한 skill을 고르는 일도 가능해 보인다. Sample에서 Hermes Agent는 186개의 tool을 갖고 있는데, 어느 것을 쓰면 좋을지 batch 하나로 scoring해서 높은 것을 고를 수 있다([Skill suggestion cookbook](https://docs.typesafe.ai/cookbooks/skill_suggestion)).

깊은 해석은 서툴다기보다 애초에 그렇게 만들어지지 않았다. 사전 조건인 State에 자신의 실행 log를 추가해서 유사 reasoning 같은 것을 하는 것은 불가능하지 않았다.

다만 현시점에서는 최적화되어 있지 않고, 이것으로 판단이 바뀌는 일은 별로 없었다.

이것은 처리 규모(order of magnitude)가 달라지면서 생기는 질적 변화다. Storage가 싸지고 회선 품질이 좋아져 YouTube가 보급된 것처럼, Web API에서 허용되는 수준인 500ms budget 안에서 동시에 256개의 판단을 할 수 있게 된 것이다.

## Jev로 무엇을 할 수 있게 되는가?

아직 잘 모른다. 기존 발상으로 생각하면 발목을 잡힐 것 같다고 저자는 말한다.

일단 다음 조건으로 생각해 보라고 제안한다.

- 500ms짜리 요청 하나로 256개의 LLM 답변을 얻을 수 있다.
- LLM을 chat assistant가 아니라 실시간 계산기로 쓸 수 있게 되었다.

이런 것은 지금까지 존재한 적이 없어서 새로운 발상이 필요하다. 500ms 지연은 어색함은 있지만 사람과의 실시간 대화에 쓸 수 있는 수준이다.

공식 roadmap에는 있지만 아직 image 입력은 할 수 없다. 만약 video streaming을 실시간으로 처리할 수 있게 되면, 거기서 세상이 한 번 바뀔 것 같다고 저자는 본다.

## Jev로 무엇이 바뀌는가

아마 Jev는 programmer, 또는 programmer처럼 workflow를 생각할 수 있는 사람에게 큰 의미가 있다.

지금까지 LLM을 사용한 programming은 자연어로 던진 답변을 자연어인 채로 억지로 운용해 왔다.

Jev는 처음부터 구조화해서 생각해야 하므로 programming과의 친화성이 높다.

- 사전 조건 설계
- 출력 구조 설계
- 그 병렬화 설계(New)

…뭐, 지금까지와 같지만, 이를 설계하는 비중이 커진다. "500ms에 256 병렬이 가능하다"는 점에 대해 깊이 생각해야 한다.

비유하자면 지금까지의 LLM을 CPU라고 할 때, Jev는 정확도는 떨어지지만 훨씬 빠른 GPU 같은 것이다.

또 구조가 단순하므로 대형 player들이 곧 모방할 것이다. 현재 TypeSafe AI의 최적화가 어느 정도인지는 지금 예측할 수 없지만, 아마 OpenAI/Anthropic에서도 2개월 뒤에는 비슷한 것이 출시되어 있을 것이라고 저자는 예상한다.

Embedding model로 쓸 수 있는지는 잘 모르겠다고 한다.

Architecture상으로는 embedding model에 적합하지만, 예를 들어 자율주행에서는 자연어를 거치지 않고 더 특정 목적에 최적화된 것을 쓰고, Jev는 LLM의 학습된 가중치를 사용하므로 decoding 계층의 크기는 작아지더라도 얼마나 소형화할 수 있을지는 예상하기 어렵다. 이는 앞으로의 조사를 기다리고 싶은 부분이다.

새로운 장난감이니 마음껏 부려 먹고 싶다고 저자는 글을 맺는다.

## 댓글

- **GitMeshi** · 2026-09-19 11:27 — confidence 0.4 이하에서 fallback하는 설계는 guardrail 용도에 효과가 있을 것 같다. Threshold를 어떻게 나눠 쓰느냐가 관건이 될 것 같다.
- **kanta13jp1** · 2026-09-21 13:18 — Jev를 CPU/GPU 비유로 정리한 설명과 검증 내용을 아래 글에서 출처 link와 함께 소개했다. 참고가 되는 실험을 공유해 주어 고맙다. [jev-is-gpu-for-llms-note](https://zenn.dev/kanta13jp1/articles/jev-is-gpu-for-llms-note)
