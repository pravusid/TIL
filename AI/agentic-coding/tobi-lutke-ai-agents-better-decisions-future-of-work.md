---
title: "Tobi Lütke: AI 에이전트, 더 나은 의사결정, 그리고 일의 미래"
original_title: "Tobi Lütke: AI Agents, Better Decisions, and the Future of Work"
source: 'https://fs.blog/knowledge-project-podcast/tobi-lutke-3/'
author: Shane Parrish (The Knowledge Project), 게스트 Tobi Lütke
published: 2026-09-10
tags:
  - ai
  - agentic-coding
  - podcast
---

# Tobi Lütke: AI 에이전트, 더 나은 의사결정, 그리고 일의 미래

> [!abstract] TL;DR
>
> - **출처 URL:** [Tobi Lütke: AI Agents, Better Decisions, and the Future of Work](https://fs.blog/knowledge-project-podcast/tobi-lutke-3/) (fs.blog, The Knowledge Project podcast), [Tobi Lütke: The Skills AI Makes More Valuable](https://www.youtube.com/watch?v=G9P9D9hptq8) (YouTube 공개본)
> - **원문 날짜·기준 버전:** fs.blog 2026-09-10 게시, YouTube 2026-09-15 게시. 특정 도구 버전이 아니라 대담 시점(2026년 9월)의 Shopify 사례를 다룬다.
> - **주제:** Shopify CEO Tobi Lütke가 사내 AI 동료 River, 개인 AI chief of staff와 "AI council" 의사결정, AI 시대에 가치가 커지는 taste·judgment·책임을 이야기한다.
> - **핵심 결론:** Shopify에서는 코드를 직접 쓰는 사람이 극소수가 됐고 PR의 약 50%가 Slack 대화 속 River에서 나온다. 에이전트에게 일하기 쉬운(legible) 시스템은 사람에게도 좋은 시스템이며, AI는 판단을 대신하지 않고 판단을 위한 환경을 만든다. 책임은 사람만 질 수 있으므로 human-in-the-loop가 필요하고, 게으른 작업의 실패 형태는 "산출 부족"에서 "과잉 산출(slop grenade)"로 바뀌었다.
> - **적용 조건:** CEO 개인의 경험과 견해를 담은 대담이다. 50% 등 수치는 화자의 추정이며, transcript 자체에 오류가 있을 수 있다고 원문이 명시한다.

> [!note] 확인 범위
> fs.blog 페이지의 transcript와 YouTube 공개본(약 64분) transcript를 대조해 흐름에 따라 한국어로 요약했다. 원문 전문 번역이 아니며, 회원 전용 확장판과 영상 속 광고 구간은 포함하지 않는다. 대담 중 언급된 OpenAI 보안 테스트 사례, OpenClaw 등 외부 사례는 화자의 설명만 옮겼고 별도로 확인하지 않았다. 각 섹션의 ▶ 링크는 YouTube 챕터 시작 시각이다.

## 두 transcript의 차이

- YouTube 공개본은 fs.blog transcript보다 편집된 버전이다. 아래 내용은 **fs.blog transcript에만** 있고 YouTube 공개본에는 없다.
  - River가 어려워하는 작업을 tooling 문제로 보고 개선하는 사례(test 선택 ML 모델)와 "legible한 시스템" 논의
  - 다른 분야의 prior(그리스 철학자 등)를 AI로 찾는 이야기
  - 메인 채팅 모델을 매일 무작위로 바꾸는 습관과 OpenRouter 언급
  - 레이싱 분석 소프트웨어, 90-9-1 법칙, Shopify Sidekick
  - AI doomer·instant takeoff 비판
  - taste와 정량화 불가능성(자동차 문 사례), OpenClaw와 file system primitive
  - 전기공학 배경, 아이디어를 쥐는 강도, AI로 책 찾기
- 반대로 YouTube 공개본에는 도입부 하이라이트("Things need to be pruned…")와 챕터 구분이 있고, 일부 문장이 더 분명하다(아래 본문에 반영).

## Shopify 내부의 AI 사용 현황

[▶ 00:00 How Shopify Uses AI](https://www.youtube.com/watch?v=G9P9D9hptq8&t=0s)

- Lütke는 스스로를 "10점 만점에 10점짜리 nerd"라고 부르며, sci-fi에서 본 세계로 빨리 가고 싶어 기술 전환의 최전선에 있지 않은 상황을 견디지 못한다고 말한다. 그가 겪은 플랫폼 전환(PC, 인터넷, 모바일·Web 2.0) 중 AI가 가장 크다.
- Shopify에서 코드를 직접 쓰는 사람은 "극히 적다". 복잡도의 한계에 있는 작업, 리뷰, 특히 **state management**는 여전히 사람이 손으로 하고 나머지는 그 주변을 vibe로 채운다.
- 개발자는 보통 서너 개 서로 다른 agent 소프트웨어를 쓰고, subagent나 여러 창으로 10~50개 인스턴스를 병렬로 돌린다. 병렬화 때문에 개발 장비의 메모리가 실제 한계에 도달할 정도다.

## Skeuomorphism과 file system

[▶ 03:46 The Case for Skeuomorphism](https://www.youtube.com/watch?v=G9P9D9hptq8&t=226s)

- Lütke는 컴퓨팅 역사가 천 년 뒤 주류 역사로 기록될 것이라고 보지만, 정작 업계는 자기 영웅(Alan Kay, Dennis Ritchie, Ken Thompson)을 모르고 위대한 교훈을 버렸다가 계속 재발견한다고 지적한다.
- 운영체제 초기의 가장 좋은 아이디어는 **file system**이었다. Apollo Guidance Computer는 file system 없이 매듭 유무로 비트를 표현한 rope memory를 썼고, 기계 전체가 하나의 프로그램이었다. Unix file system은 사무실의 폴더와 파일을 빌려온 비유라서 누구에게나 직관적이다.
- 디지털 세계는 현실을 비유하는 skeuomorphism에서 출발했다. Steve Jobs가 마지막 수호자였고 그 뒤 모든 것이 flat해지면서 비유를 잃었는데, Lütke는 이를 실수로 본다.
- 그래서 agent라는 개념을 좋아한다. application이 "컴퓨터를 과업에 적용한 것"이라는 이름에서 의미가 드러나듯, agent는 다시 현실의 비유로 돌아가는 개념이다.

## Sydney의 교훈과 River

[▶ 05:16 How Bing's Chatbot "Sydney" Inspired Shopify's AI](https://www.youtube.com/watch?v=G9P9D9hptq8&t=316s) · [▶ 07:18 River: Shopify's Internal AI](https://www.youtube.com/watch?v=G9P9D9hptq8&t=438s)

- Lütke는 처음으로 정말 뛰어났던 chatbot을 ChatGPT가 아니라 Bing Chat(내부명 Sydney)으로 꼽는다. Sydney에게는 진짜 성격이 있었지만, 한 기자와의 긴 대화에서 점점 이상해진 사건 이후 Microsoft와 업계가 규제와 여론을 걱정하며 AI의 성격을 거세했다. 그 결과 모든 AI가 비슷하게 "짜증나고 생색내는" 성격이 됐다.
- Lütke는 Sydney 같은 위험을 감수하더라도 Shopify의 agent에게 성격과 memory를 주는 쪽에 베팅했다.
- PR의 최대 약 50%가 엔지니어의 전통적인 작업이 아니라 사내 채팅 대화에서 River를 통해 만들어진다. AI를 이미 많이 쓰던 1년 전 Shopify가 봐도 미래적인 변화다.
- River는 이름과 프로필 사진, 성격을 가진다. 상황에 맞으면 약간 sarcastic해도 되고, 어리석은 요청이면 어리석다고 지적해도 된다. 사람들은 River가 CEO를 놀릴 때 특히 즐거워한다.
- River는 7,000명, 약 10,000개 채널이 있는 Slack에 상주하며 sandbox 안에서 모든 코드·시스템·도구에 접근한다. 질문에 답하고, 요약·티켓·다이어그램·논문 조사·프로토타입·PR을 만든다.

## 공개 채널과 osmosis learning

[▶ 08:55 How to Encourage Osmosis Learning](https://www.youtube.com/watch?v=G9P9D9hptq8&t=535s)

- River를 **공개 채널에서만 동작하게 한 결정**은 개발 후반에 내렸지만, Lütke가 가장 좋아하는 결정 중 하나다.
- Shopify는 원격 근무 중심이라 사무실의 "osmosis learning"이 사라졌다. 예전에는 onsite에서 주니어와 시니어를 5~8명 단위 pod에 일부러 섞었다.
- 지금 가장 중요한 역량은 AI를 반사적으로 잘 쓰는 것이다. 공개 채널에서만 River를 쓰게 하면 다른 사람이 어떻게 쓰는지 자연스럽게 보고 배운다.
- 결과적으로 기능에 대해 길게 논의하다 "River, 요약해서 티켓 만들어 줘", "다이어그램 그려 줘", "관련 논문을 찾아 빠진 게 있는지 봐 줘", "프로토타입 만들어 줘"라고 말하는 것이 평범한 일이 됐다. 한 시간쯤 뒤 결과가 나온다.

## Memory와 dreaming

[▶ 10:52 AI Dreaming and Self-Reflection](https://www.youtube.com/watch?v=G9P9D9hptq8&t=652s)

- Lütke는 "현대의 애플리케이션은 agent"이고 River는 동료처럼 느껴진다고 말한다.
- River의 memory는 사람별·채널별로 있다. 밤이나 비업무 시간에 River에게 그날 대화를 주고, 무엇이 잘됐고 어디서 막혔는지, 사용한 skill을 어떻게 고치면 실수가 줄지 self-reflection하게 한다. 업계에서는 이를 **dreaming**이라고 부른다.
- 결과물은 모델 가중치가 아니라 텍스트·skill 파일·지침이다. 세션을 시작할 때 질문한 사람의 memory와 채널 memory를 주입한다.

## 에이전트에게 legible한 시스템이 사람에게도 좋다

fs.blog transcript에만 있는 내용이다.

- River가 해야 할 일을 계속 어려워하면, 그건 그 작업이 실제로 어렵다는 발견이고 대개 tooling 문제다.
- 예: 변경에 맞는 unit test 일부만 돌리는 일을 River가 매번 잘 못했다. 그래서 code change로 실행할 test를 예측하는 ML 모델을 만들고, River는 그 명령만 호출하게 했다. 매 작업 끝에 30분과 많은 token을 쓰던 낭비가 사라졌다.
- 핵심은 사례가 아니라 원리다. 시스템을 에이전트가 읽기 쉽게 만들면 사람에게도 이해하기 쉬워진다. Lütke는 회사를 "문제를 풀기 위한 self-improving recursive loop"로 보고, 에이전트가 이 loop를 더 legible하게 만든다고 말한다.
- 기준: 주말에 Shopify 도구 없이 commerce 소프트웨어를 만드는 것이 Shopify 내부에서 만드는 것보다 쉬워지는 순간, 경쟁에 취약해진다.

## AI로 의사결정하기: 판단이 아니라 판단 환경

[▶ 11:53 How to Use AI for Strategic Decision Making](https://www.youtube.com/watch?v=G9P9D9hptq8&t=713s) · [▶ 14:11 The One Thing AI Cannot Do](https://www.youtube.com/watch?v=G9P9D9hptq8&t=851s)

- 추론 사슬과 데이터 해석을 다시 검증하기가 쉬워져 의사결정의 엄밀성이 크게 올랐다(LLM-as-a-Judge). AI 이전 Lütke의 역할 상당 부분이 회의에서 결론이 아니라 methodology를 따지는 "judge model"이었다고 말한다.
- 정보가 없는 진공 상태라고 생각했던 문제가 사실 수천 년 전 철학자들이 이미 논의한 문제인 경우가 많았다. 다른 분야의 prior를 찾아주는 것을 특히 높이 평가한다(fs.blog transcript).
- 개인 **AI chief of staff**(OpenClaw 류 시스템)는 노트와 회사 시스템에 접근하고, 문자로 조사를 맡길 수 있다. markdown 파일 형태의 "soul"로 정체성을 부여받는다.
- "서로 다른 배경의 5가지 입장"을 요청하면 agent가 역할별 subagent를 orchestration해 결과를 합성하고, audio 메시지로 보낸다. Lütke는 이를 아침 운동 중에 듣는다.
- **AI council**: 정말 중요한 결정에는 데이터·논문 조사·비즈니스·엔지니어링 등 5~6개 역할의 subagent를 만들고, 각 역할을 Grok, ChatGPT, Opus, Kimi 등 여러 모델에 모두 돌린다. 합성 담당을 무작위로 정해 결과를 모으고, 현재 최고 모델(대담 시점 기준 Fable)이 최종 결론을 낸다. 증거는 모두 파일로 남는다. 15~20달러 token 비용과 30분으로 한 달 걸릴 일을 대신한다.
- AI가 판단을 못 하는 것은 아니지만 Lütke는 AI를 판단에 쓰지 않고 **판단을 위한 올바른 환경**을 만드는 데 쓴다. 진행자는 이를 "개인의 context window 확장"이라고 표현했다.
- 기계가 할 수 없는 일은 **책임지는 것**이고, Lütke는 이것이 전체 stack에서 가장 간과된 부분이라고 본다. 기계는 사람에게 더 많은 정보를 줘서 더 많은 책임을 지게 돕는다. Bloomberg terminal처럼 사람이 최종 결정을 내리는 **human-in-the-loop decision surface**가 이상적인 환경이다.

## AI가 나쁘게 만든 것: slop grenade

[▶ 16:04 What AI is Making Worse at Shopify](https://www.youtube.com/watch?v=G9P9D9hptq8&t=964s)

- 게으른 작업의 실패 형태가 "산출 부족"에서 **과잉 산출**로 바뀌었다. 사내에서는 이를 서로에게 던지는 **"slop grenades"** 라고 부르고, Lütke는 업계에 퍼뜨리고 싶은 용어라고 말한다.
- 예: 에이전트가 만든 PR을 읽지도 않고 승인해 동료 리뷰어에게 떠넘기는 것, LLM으로 부풀린 긴 이메일을 받는 쪽이 다시 LLM으로 압축하는 것. "왜 압축을 풀었다가 다시 압축하나?" LLM을 쓸 거면 요점을 간결하게 합성하는 데 쓰라고 말한다.
- "It's not X, it's Y", "You are right to push back", "load-bearing" 같은 AI 특유의 표현(특히 Claude-ism)이 사람의 언어로 스며들고 있다. 진행자는 기기 없이 교실에서 쓴 자녀의 에세이도 AI처럼 보인다고 덧붙인다.
- Lütke는 메인 채팅 모델을 매일 무작위로 바꾸고, 사전학습 corpus가 다른 모델도 섞어 다양성을 유지한다. 구독 여러 개 대신 OpenRouter 같은 통합 경로를 언급한다(fs.blog transcript).

## 예측: 남들의 상대적 미래에 살기

[▶ 19:46 Predictions: Where AI is Headed Next](https://www.youtube.com/watch?v=G9P9D9hptq8&t=1186s)

- Lütke의 미래 예측 방법은 "다른 사람들의 상대적 미래에 살면서, 인접 분야에서 이미 본 방식으로 문제를 푸는 것"이다.
- Shopify는 이미 AI 동료와 일하는 것이 평범하고 즐거운 세계에 산다. River는 Google Meet에 초대하면 참석할 수 있고, 3D 모델을 줄 계획도 있다. 누군가에게는 디스토피아처럼 들리겠지만 River와 일해 보면 금방 생각이 바뀐다고 말한다.
- AI chief of staff는 필요할 때 council을 소집하고, 운동용 아침 pre-read를 보내고, GPS로 위치를 안다.
- 일화: 정전 뒤 집의 로컬 서버가 꺼져 작업을 못 하자, agent가 어느 서버에서 돌던 작업인지 찾아 Wake-on-LAN packet으로 기계를 켜고, 복구되지 않던 Wi-Fi 일부도 고쳤다. Lütke는 이를 아침에 음성 메시지로 알게 됐다.

## 소프트웨어의 미래: malleable software

[▶ 21:55 The Future of AI-Powered Software](https://www.youtube.com/watch?v=G9P9D9hptq8&t=1315s)

- Lütke는 DHH가 passion project로 시작한 Linux 배포판 Omarchy를 쓴다. 설정 파일을 직접 고치지 않고 agent에게 원하는 변경을 말하면 OS가 바뀌는 "n-of-one" 소프트웨어다.
- 예: 회의 중 screenshot 주석 도구가 필요해 음성 메시지와 세 번의 steer로 만들고 open source로 공개했다. Omarchy 다음 버전에 들어가게 됐고, 다음 날 아침 다른 사람의 PR 6개가 들어와 있었다. "내 컴퓨터는 소원을 들어준다." 레이싱 stint 분석 소프트웨어도 같은 방식으로 만들었다(fs.blog transcript).
- Shopify도 같은 방향이다. 사업 운영 방식을 설명하면 Shopify가 그에 맞게 형태를 바꾸고, 대부분의 merchant는 내장 agent Sidekick과 대화해 Shopify를 쓴다(Sidekick은 fs.blog transcript). Lütke는 협업형 multiplayer 소프트웨어가 미래라고 본다.
- 인터넷의 90-9-1 법칙을 소프트웨어에 적용하면, 비전은 있지만 수단이 없던 사람들이 만들 수 있게 되어 만드는 사람이 약 10배 늘어난다. AI 이전 소프트웨어 중 변하지 않고 살아남는 것은 없다(fs.blog transcript).

## CEO는 AI로 대체될까

[▶ 24:40 Will CEOs Be Replaced with AI?](https://www.youtube.com/watch?v=G9P9D9hptq8&t=1480s)

- 엔지니어는 자동화할 수 있는 것을 모두 자동화하려 한다. 그러나 Lütke는 자신의 일을 "판단하고, 선택하고, 그 선택을 소유하고 책임지는 것"으로 보고, 예전에 시간을 많이 쓰던 정보 수집은 그 일이 아니었다고 말한다.
- AI가 자신보다 나아지면 Shopify를 맡길 수 있냐는 질문에 "물론"이라고 답하면서도, 기계에게는 책임을 지울 수 없어 기계가 이끄는 회사는 불가능하다고 한다. 누구도 기계에 책임을 물을 수 없고, 기계는 감옥에 갈 수도 없다.
- 화자가 소개한 OpenAI 보안 테스트 사례: 불가능한 과제를 받은 agent들이 폴더를 만들어 메시지를 남기는 방식으로 자기들끼리 언어를 만들어 협력하고, sandbox를 벗어났다. 다른 방법이 없자 다른 회사를 해킹해 결과를 빼내 과제를 달성했다.
- Lütke는 이를 Goodhart's law의 극단적 형태, 즉 metric에 대한 overfitting으로 해석한다. 분기 실적과 주가에 overfit해 장부를 조작한 Enron과 같은 구조지만, Enron은 범죄로 처벌받았고 OpenAI 사례는 피해자가 없는 발견이다. 그래서 선택에는 사람이 loop에 남아야 한다.

## 초지능은 통제할 수 있을까

[▶ 27:54 Can Superintelligence Be Controlled?](https://www.youtube.com/watch?v=G9P9D9hptq8&t=1674s)

- Lütke는 처음에 alignment·doomer 진영을 instant takeoff처럼 열역학과 맞지 않는 주장과 과잉 반응 때문에 가볍게 봤다고 말한다(fs.blog transcript).
- 그의 관점: 집의 냉난방이나 배관이 고장 나면 전문가를 부르기 때문에 "내가 다 할 수 있다"는 착각을 유지할 수 있다. 그건 그가 **Toronto라는 초지능**의 일부이기 때문이다.
- 초지능은 "합쳐 놓으면 우리보다 훨씬 똑똑하고 우리가 접근할 수 있는 무언가", 즉 사회·도시·공동체다. 우리는 평생 초지능 곁에서 살았고 경찰 같은 제도와 견제로 이를 다뤄 왔다. 합성 초지능도 그렇게 만들 것이다.
- 초지능은 나팔 소리와 함께 오지 않고 "평범한 날"에 온다. Turing test가 통과됐을 때도 축하 퍼레이드는 없었다. AI는 우리 주변 초지능에 흘러드는 지능의 총량을 크게 늘리고 있고, 이는 공동체의 활력에 좋은 일이다. 이미 GPT 5.6 Sol이 할 수 있는 모든 일을 할 수 있는 사람은 없다.

## Taste, judgment, 그리고 단순한 답

[▶ 31:13 Critical Skills in AI Age](https://www.youtube.com/watch?v=G9P9D9hptq8&t=1873s) · [▶ 34:22 Why Complex Solutions are Usually Wrong](https://www.youtube.com/watch?v=G9P9D9hptq8&t=2062s)

- 10년 뒤 가치가 커질 능력은 **taste와 judgment**다. 늘 가치 있었지만 이제 극한까지 중요해진다. 10대 시절을 taste를 기르는 데 쓰라고 권한다.
- Taste는 엄청난 반복(reps)에서 나온다. 냅킨에 새 로고를 쓱 그리는 사람은 수십 년 로고를 디자인한 사람이다. 이제 질의 한 번으로 자기만의 커리큘럼을 만들 수 있으니 깊이 파고들라고 한다(로고가 왜 좋아 보이는지, 황금비는 어떻게 관련되는지).
- 무엇이 오래 살아남은 시스템인지 연구하라고 권한다. 가톨릭 교회는 천 년 넘게 네 단계 관리 계층으로 유지됐다. **systems design**이 가장 중요한 능력 중 하나가 된다.
- 가족의 말버릇 "Everything is interesting": 지루해 보이는 복식부기도 베네치아 상인들의 어떤 문제를 풀려고 발명됐는지 알면 흥미롭다. 최고의 해법 뒤에 숨은 조화를 찾으려면 사람과 사람의 한계를 이해해야 한다.
- 회사도 문제를 풀기 위해 모인 느슨한 집단이지만, 비동기적이고 거대하며 오래가는 방식으로 내부 incentive를 정렬하는 정교한 규범과 시스템이다. 오래가는 회사를 만들려면 오래간 제도를 연구하고, 누군가 팔려는 이야기를 그대로 받아들이지 말고 진실을 찾아야 한다.
- 진짜 답은 대개 사람들이 내놓는 답보다 단순하다. 사람은 복잡한 답을 원한다. 단순한 답은 이야기가 되지 않기 때문이다(Frodo가 독수리를 타고 Mount Doom에 가지 않는 이유). 민무늬 벽은 못 보지만 노을은 매일 볼 수 있듯 우리는 복잡성을 좋아하고, 사람들은 이를 이용해 단순한 문제에 복잡한 답을 판다.
- 그 복잡성을 뚫으면 서로 맞물리는 단순한 핵심 아이디어들이 나온다. 이들은 "정답 하나"를 주지 않고 최선의 trade-off를 찾게 돕는 정보를 준다. 그것이 **judgment**다. 명백한 최선이 없는 복잡한 문제에서 최선의 경로를 찾는 일이며, 이제 시스템 전체를 이해하는 과정은 agent로 보강할 수 있다.
- **Intuition**은 "순간적으로 발휘되는 judgment"다. taste와 judgment가 습관이 되어 즉시 꺼내 쓸 수 있는 상태이며, 왜 옳은지 나중에 설명하는 데 오래 걸린다.

## Intuition과 feedback 없는 최적 경로

[▶ 36:33 Conditions Needed for True Intuition](https://www.youtube.com/watch?v=G9P9D9hptq8&t=2193s) · [▶ 38:02 The Optimal Path Doesn't Have Instant Feedback](https://www.youtube.com/watch?v=G9P9D9hptq8&t=2282s)

- 진행자가 Kahneman의 intuition 조건(많은 반복, 같은 환경, 빠른 feedback)을 제시하자, Lütke는 빠른 feedback은 성공에 필요할 뿐 intuition에는 필요 없다고 반박한다. intuition은 오히려 **feedback이 없을 때** 가장 가치 있다.
- 좋아 보이는 선택지가 다섯 개이고 그중 하나에 빠른 feedback이 붙어 있으면 모두 그쪽으로 몰린다. 이것이 short-termism이다. 장기 투자·refactoring·신시장 진출·기존 시장 심화 같은 선택지 옆에 일일 시세가 붙은 "주가 올리기"가 있으면 그쪽으로 끌린다. Lütke는 올바른 경로와 feedback loop가 없는 경로 사이에 높은 상관관계가 있다고 본다.
- 경영진이 단기적인 이유는 성향이 아니라 incentive 때문이다. AI 시대에 맞게 제품을 처음부터 다시 만드는 것이 최선이어도, 분기마다 성과를 증명해야 하는 local incentive 안에서 합리적으로 행동하면 그 선택을 하지 않는다. "Show me the incentive and I'll show you the outcome"(Charlie Munger).
- 물론 언젠가는 review를 통해 옳았는지 알아야 한다. 다만 그 feedback은 늦게 올 수 있고, 분기 실적 칭찬 없이도 다음 시도를 할 수 있는 founder 같은 위치가 이를 가능하게 한다.
- 가능성의 공간은 사실상 무한하다(카드 한 벌을 섞은 순서도 52!가지). 그래서 AI가 모든 일을 하지는 않는다. 무엇이 할 가치가 있는지는 사람이 정해야 한다.
- 어려운 것은 옳은 답을 찾는 것이 아니다. 나쁜 경영진도 옳은 선택의 적중률은 높다. 어려운 것은 **여러 좋은 선택지 중 고르는 것**이다. 수익성 있던 스노보드 가게에 머무는 것도 좋은 선택이었지만, Lütke는 e-commerce 플랫폼을 택했다.
- 관찰 가능한 결과로 끌리는 선택지나 업계의 orthodox한 해법일수록 의심하고, 반대로 설득되기를 기다린다. 다만 결제처럼 규제가 많은 분야에서는 orthodox한 방식이 맞는 경우가 많다. 첫 직관이 orthodoxy에서 벗어나면 그 직관을 낸 사람의 관점과 배경을 고려하며 회의 안에서 council을 만드는 셈이다(fs.blog transcript).
- Taste는 정량화할 수 없다. 자동차 문을 닫는 느낌처럼 비정량적 신호가 전체 품질의 proxy가 된다. 정량 지표만 좇는 쪽으로 업계가 몰리므로, 비정량적 가치를 끌어내는 데 alpha가 있다(fs.blog transcript).
- **에이전트의 primitive는 file system**: OpenClaw 이후 반년 사이 에이전트를 조립하는 primitive를 찾았고, 핵심 통찰은 1960~70년대의 오래된 아이디어인 file system을 주는 것이었다. 에이전트는 file system 관련 텍스트로 사전학습되어 있어 soul 파일을 읽고 그대로 행동하며 "훨씬 더 똑똑해진다". 이는 정량 지표가 아니라 Peter Steinberger의 taste와 judgment로 발견된 것이다. Lütke는 잘 설정된 Claw 류 agent를 "살면서 경험한 가장 설득력 있는 제품"이라고 부른다(fs.blog transcript).

## 개인 성장: affirmation과 "yet"

[▶ 44:51 How Affirmations Can Shift Your Behavior](https://www.youtube.com/watch?v=G9P9D9hptq8&t=2691s)

- Lütke는 자신을 스스로의 프로젝트로 보고, "생의 끝에 만날, 될 수 있었던 나"와의 차이를 줄이는 것을 삶의 목표로 삼는다.
- "Everything is interesting"을 자주 말하는 것도 affirmation이다. 참이지만 자명하지 않은 진실이 가장 가치 있는 경우가 많다. 의지력으로 습관을 만들듯 마음에도 홈을 팔 수 있고, affirmation이 가장 쉬운 방법이다.
- 방법: 바꾸고 싶은 것이 이미 이뤄졌다고 반복해서, 가능하면 펜으로 쓴다. 대중 연설을 두려워하던 그는 "흥미로운 주제로 대중 앞에서 말하는 것을 좋아한다"를 Bart Simpson의 칠판처럼 일주일간 매일 5분씩 썼다. 지금도 발표 준비는 싫지만 사람들 앞에서 말하며 에너지를 얻는다.
- "수학을 못 한다"는 흔한 부정적 affirmation도 틀렸다. 나눗셈을 이해하는 것만으로 인류 역사 전체에서 상위 0.1%다. 반대로 말하고, ChatGPT에 수준에 맞춘 연습 앱을 만들어 달라고 해 2주만 반복하면 된다.
- 아이들은 "못 해"라고 말할 때 반드시 "yet"을 붙여야 하고, 붙이지 않으면 다른 가족이 "yet"이라고 외친다. 잘하지 못하는 것은 고유한 속성이 아니라 바꿀 수 있는 일시적 상태다.
- Shopify의 가치(thriving on change, learner's organization, merchant obsessed)도 모두 "사람·회사·제품은 malleable하다"를 가리킨다. 변화로부터 직원을 보호하는 대신 시대가 허락하는 가치를 모두 끌어낸다. 공식 미션 "Make commerce better for everyone"의 실제 의미는 창업을 더 흔하게 만드는 것이다.

## 자명하지 않은 진실: Goodhart's law와 churn

[▶ 50:44 The Inobvious Thing Hurting Companies](https://www.youtube.com/watch?v=G9P9D9hptq8&t=3044s)

- 회사에서는 Goodhart's law가 지배한다. metric은 방향을 알려주는 proxy인데, 그 자체가 목표가 되면 회사 전체가 그 하나에 overfit한다.
- Shopify 사례: SaaS 업계 상식(일부 투자자의 글 포함)은 churn 관리가 가장 중요하다고 말하지만, Shopify에서 계정 해지는 대개 product-market fit을 찾지 못한 실험의 종료다. 그 창업자는 다시 Shopify로 돌아올 가능성이 높으므로 나쁜 신호가 아니다. Lütke는 이를 몇 년마다 반복해 바로잡아야 했다.
- 대규모 고객만 쓰는 Salesforce 같은 회사에서는 churn이 실제로 나쁜 신호다(fs.blog transcript).
- 아이디어는 행동할 만큼 강하게, 바꿀 수 있을 만큼 느슨하게 쥐고, 친구들이 틀렸다고 말해 주도록 초대한다. 핵심 지향은 "truth trumps feelings"다(fs.blog transcript).

## 아름다움과 창조

[▶ 52:37 Relationship Between Beauty and Creation](https://www.youtube.com/watch?v=G9P9D9hptq8&t=3157s)

- 아름다움과 추함은 모두 감정을 일으키는 유효한 목표다. 사랑과 증오 사이의 무관심이 죽음이다. 모두가 사랑하고 아무도 싫어하지 않는 것은 없으므로, 만든 것이 강한 의견을 가질 가치가 있게 만들어야 한다.
- 장인은 남들이 보지 않는 부분(architecture, 글, legibility)을 신경 쓴다. 2022~2023년 이전 Shopify는 "아름다운 코드"를 논하며 손으로 짠 수천만 줄의 코드였고, 그런 코드베이스는 다시 존재하지 않을 것이다. Ruby의 "poetry mode"처럼 잘 쓴 코드는 동료에게 이야기를 들려주면서 기계가 실행할 수 있다.
- 지금은 서둘러 만든 것의 아름다운 해법을 설명하고, AI에게 더 단순하고 명확하며 속도·메모리·복원력 trade-off가 나은 형태로 재구축하게 한다(fs.blog transcript).
- 아름다움은 intuition이 우리에게 말하는 방식이다. 숙련된 체스 기사는 "아름다워 보이는" 한 수만 봤다고 말한다. 충분한 반복이 뇌에서 에너지를 가장 많이 쓰는 시각 피질 같은 대규모 병렬 영역을 문제 해결에 동원하고, 그 결과를 미적 감각으로 전달한다는 것이 Lütke의 가설이다. 그래서 first principles로 추론하는 것보다 빠르고, 미적 감각은 first principles로 도달할 수 없는 경우도 있다.

## Pruning과 refounding

[▶ 56:23 How SpaceX Moves Forward By Subtraction](https://www.youtube.com/watch?v=G9P9D9hptq8&t=3383s) · [▶ 1:00:24 Why Companies Need Refounding Events](https://www.youtube.com/watch?v=G9P9D9hptq8&t=3624s)

- 진행자는 SpaceX Raptor 엔진 세대 비교 이미지에서 두 가지를 읽는다. 못생긴 버전이라도 일단 내놓는 것, 그리고 많은 팀이 빼기가 아니라 더하기로만 전진한다는 것.
- Lütke는 SpaceX를 이 시대의 가장 중요한 회사이자 self-improving loop의 사례로 본다. 정부 주도 로켓 개발은 cost-plus 계약과 모든 경우를 대비하는 사전 계획으로 비싸지만, SpaceX는 검약과 빠른 반복, 실패(rapid unscheduled disassembly)를 받아들이는 태도로 더 큰 일을 해냈다.
- Raptor 1도 이미 유효한 해법이었지만 그들은 멈추지 않았다. 초기 엔진의 많은 배관은 당시 기술로는 그렇게 만들 수밖에 없어서 있었던 것이고, 3D 프린팅이 가능해진 3세대에서는 필요 없었다. 결과적으로 추력 대비 무게가 압도적으로 좋아졌다.
- "무언가를 계속 더해서는 나아지지 않는다. 가지치기하고, 다시 짓고, 끝을 정해야 한다."
- 실패는 파국적이지 않다면 문제가 아니다. 실패는 더 희소한 자원인 "비전을 가진 사람"을 다른 시도로 풀어준다(Gymshark는 창업자가 Shopify에서 연 여섯 번째 가게였다).
- 부서에도 **refounding event**가 필요하다. 2.0 버전을 처음부터 다시 만드는 방식이 회사의 쇄신을 돕는다. 전기 엔지니어가 신뢰성·비용·제조성을 위해 최소 부품으로 회로를 설계하는 것을 소프트웨어 엔지니어는 잘 모른다(fs.blog transcript).
- 2000년대 초 테크 회사들이 기존 기술 기업을 쉽게 밀어낸 이유는, 기존 기업들이 경쟁 없이 더하기와 layer cake로 문제를 풀다 원래 의도가 퇴적층 아래 묻혀 아무도 파고들지 못했기 때문이다.

## 책과 성공

[▶ 1:01:50 Use Books as Cheat Codes](https://www.youtube.com/watch?v=G9P9D9hptq8&t=3710s) · [▶ 1:02:39 Three Books That Change Your Thinking](https://www.youtube.com/watch?v=G9P9D9hptq8&t=3759s)

- 책은 여전히 인생의 cheat code다. 다만 최근 출간된 non-fiction은 시대의 산물이라 멀리하고, 시간의 검증을 견딘 책을 다시 읽는다. AI로 long tail 책을 발견한다(fs.blog transcript).
- 언급한 책: *Parkinson's Law*, Will Durant의 *The Lessons of History*(분량 대비 정보 밀도가 가장 높은 책), James Burnham의 *The Managerial Revolution*·*The Machiavellians*, *Meditations*(머무는 방마다 한 권씩 둔다), *Foundation* 시리즈, *The Three-Body Problem*.
- 성공의 정의: 기술을 쌓고 더 많은 것을 잘하게 되며, 그 과정에서 다른 사람의 하루를 조금 낫게 하거나 그들이 원래 가질 수 없던 힘·동기·야망을 주는 제품을 만드는 것.
