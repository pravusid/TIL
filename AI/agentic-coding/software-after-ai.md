---
title: AI 이후의 소프트웨어 — 하네스 시대의 개막
original_title: Software After AI
source: https://tomtunguz.com/harnessing-ai/
related_sources:
  - https://news.hada.io/topic?id=30061
author: Tomasz Tunguz
published: 2026-05-27
created: 2026-09-26
tags:
  - ai
  - agentic-coding
  - harness-engineering
---

# AI 이후의 소프트웨어 — 하네스 시대의 개막

> [!abstract] TL;DR
>
> - **출처 URL:** [원문](https://tomtunguz.com/harnessing-ai/), [GeekNews](https://news.hada.io/topic?id=30061)
> - **원문 날짜·기준 버전:** **2026-05-27** 공개 글이다. 특정 모델·하네스 버전은 명시하지 않는다.
> - **주제:** SaaS 이후 소프트웨어의 경쟁력이 LLM을 둘러싼 AI agent 하네스(harness)로 옮겨간다는 주장과 하네스의 7가지 구성요소.
> - **핵심 결론:** AI는 강력하지만 길들여지지 않은 야생마와 같고, 이를 길들이는 것이 하네스다. 모든 기업이 같은 모델에 접근할 수 있으면 하네스를 가장 잘 설계·운용하는 쪽("best riders")이 이긴다.
> - **적용 조건:** 원문도 모든 카테고리에 적용되지는 않는다고 밝힌다. 주요 AI lab이 우선시하는 시장은 lab의 실행 속도와 모델 직접 통제가 유리하고, 그 밖의 수천 개 개별 시장이 스타트업의 기회로 남는다.

> [!note] 확인 범위
> 원문 본문을 번역·정리했다. 커뮤니티 의견은 GeekNews 댓글 9개(2026-09-26 기준)를 모두 정리했다. GeekNews 게시물에 Hacker News 의견은 포함되지 않았다.

## 소프트웨어 시대의 끝은 하네스 시대의 시작이다

AI는 고정된 workflow를 가진 SaaS와 관리형 데이터베이스를 지능(intelligence)으로 대체했다. AI는 머스탱처럼 강력하지만 야생적이며, 그 힘을 활용하려면 길들임(domestication)이 필요하다. 원문은 이 길들임을 LLM을 중심에 두고 7개 구성요소를 방사형으로 배치한 구조로 설명한다.

![LLM을 중심으로 context & memory, tools & action, orchestration & loop, state & persistence, sandbox & compute, observability & governance, cost & workflow optimization이 방사형으로 배치된 AI agent 하네스 구성도](imgs/software-after-ai-harness-components.webp)

## AI agent 하네스의 7가지 구성요소

1. **Context & memory:** 범용 모델에는 용도별 맞춤 검색(bespoke retrieval)이 필요하다. 영상의학 전문의에게 맞는 context를 가져오는 시스템과 법무 보조원에게 맞는 시스템은 같지 않다.
   - 경우에 따라 필요한 것이 다르다. 45초 전에 agent가 하던 일을 기억하는 단기 memory, 영상의학·영상 생성용 대규모 이미지 검색, 10억 개 문서에 대한 keyword 검색 등은 정확도를 위해 use case별로 맞춤 구현된다.
   - 검색 옆에는 각 비즈니스가 실제로 운영되는 방식을 담은 "레시피북"인 context database가 있다. 사람들이 머릿속에 담아 출근하는 표준 운영 절차(SOP)가 그 레시피이며, 이를 처음 포착하고 사람과 프로세스의 변화에 맞춰 발전시키는 것이 context database의 본질이다.
2. **Tools & action:** 도구는 agent가 외부 세계에 영향을 주는 수단이다. Context database의 레시피가 무엇을 할지 설명한다면 도구는 그것을 실제로 수행하는 재료와 조리 기구다.
   - 현대 하네스는 registry로 도구를 노출하고, 모델이 넘긴 인자를 검증하고, 호출을 dispatch하고, 민감한 행동은 승인 gate 뒤에 두고, 결과를 파싱해 agent loop로 되돌린다.
   - MCP가 이를 잇는 결합 조직(connective tissue)으로 자리 잡았다. 하네스의 품질은 얼마나 많은 도구를 안전하게 노출하고 그 실패를 얼마나 깔끔하게 처리하는지에 달려 있다.
3. **Orchestration & loop:** Agentic loop는 생각(think) → 행동(act) → 관찰(observe) → 반복(repeat)이다. 계획, 작업 분해, sub-agent, 재시도, 중단 조건이 작업 수행 방식을 정한다.
   - 사람들은 소프트웨어가 쓸수록 나아지기를 기대한다. 각 실행에서 배우는 closed loop pattern이 vendor 간 차이를 만들 것이다.
4. **State & persistence:** 많은 사람이 한 시스템에서 일하는 대기업에서는 시스템이 회복 탄력적이어야 한다. 10단계 작업의 7단계에서 하네스가 죽으면 0단계가 아니라 8단계부터 재개해야 한다. 파일 시스템, checkpoint, session thread, artifact storage가 작업 손실을 막는 수단이다.
5. **Sandbox & compute:** 각 agent에는 작업할 sandbox가 필요하다. 격리된 Unix workspace, 통제된 network egress, 모델 밖에 보관되는 credential이 sandbox를 안전하고 기밀성 있고 대규모에서도 빠르게 만든다.
6. **Observability & governance:** 보이지 않는 것은 신뢰할 수 없다. 모든 단계의 tracing, 모든 tool call의 logging, regression test로서의 eval 실행, 가장 위험도가 높은 결정에 대한 human-in-the-loop가 demo를 production system으로 바꾼다. Guardrail은 정책을 강제하고, eval은 고객보다 먼저 regression을 잡는다.
7. **Cost & workflow optimization:** 일곱 번째 분야는 아키텍처적 판단력이다. 무엇을 결정적으로, 무엇을 비결정적으로 처리할지, 단계마다 최신·중형·소형·fine-tuned 중 어떤 모델이 맞는지, 어떤 지식을 skill에 두고 어떤 지식을 memory에 둘지 판단한다.

## 새로운 경쟁 구도

그 결과 소프트웨어에 새로운 경쟁 구도가 생긴다. 다만 모든 카테고리에서 통하지는 않는다. 주요 AI lab이 우선시하는 시장은 lab의 빠른 실행력과 모델 직접 통제에서 이익을 얻는다. 그래도 스타트업에게는 수천 개의 개별 시장이 남는다.

모든 회사가 같은 모델에 접근할 수 있게 되면 어떻게 될까? 가장 잘 타는 사람(best riders)이 이긴다.

## 커뮤니티 의견

### 모델이 발전하면 하네스는 제약이 된다는 쪽

- **하네스 설정을 모두 제거:** 하네스는 모델이 발전할수록 모델 성능을 제약하는 요인이 되고, 어설픈 하네스 설정은 오히려 더 나쁜 결과물을 만든다는 의견. 4.7 이하 모델용 하네스 설정은 4.8에서 의미가 없고 GPT 5.5에서도 걸리적거리기만 한다고 했다.
- **orchestration은 모델이 흡수:** 모델이 지능과 별개로 orchestration·도구 사용 능력도 함께 키우고 있으며, 하네스의 핵심이던 orchestration까지 모델이 지원하게 됐다는 주장. Opus 4.8에 추가된 ultracode effort가 이전 개발자 수제 하네스가 하던 일을 더 잘 해결하므로, 기존 하네스에서 orchestration 부분은 삭제하는 편이 낫다고 봤다. "사제 orchestration과 정품 orchestration 중 무엇을 쓰겠느냐"는 반문도 덧붙였다.

### 하네스는 계속 관리할 영역이라는 쪽

- **본문의 구성요소는 지능으로 해결되지 않음:** 본문이 말하는 하네스 구성요소는 LLM 지능이 높아진다고 해결될 내용이 아니라는 반론. 하네스 정의가 불명확하던 시절의 하네스라면 몰라도, 본문이 정의한 하네스는 앞으로도 지속 관리해야 할 영역이라고 봤다. 모델 변화에 맞춰 함께 대응 개발해야 한다는 동조 댓글도 있었다.
- **품질과 비용을 함께 개선:** OpenAI가 공식 사이트에 내부에서 하네스를 어떻게 쓰는지 경험과 팁을 공개했을 만큼 OpenAI조차 내부 프로젝트에 하네스를 쓴다는 의견. 하네스는 최종 구현 품질에 직접 영향을 주고, 같은 품질의 결과물에 드는 token을 절반까지 줄일 수 있어 쓰지 않을 이유가 없다고 했다.

### 절충: 지울 층과 남길 층을 나눈다

- **orchestration은 걷어내고 context 층은 남김:** 4.7용 수제 orchestration이나 장황한 planning 강제는 4.8에서 방해가 되어 제거했다는 경험. 다만 수십만 줄을 수년간 유지보수한 codebase에서는 하네스의 진짜 가치가 orchestration이 아니라 ultracode가 대체하지 못하는 층(지식 그래프, 도메인 convention, 검증 invariant)에 있어 이 context 층은 남기고, 정말 독립적인 구간만 workflow로 병렬화했다고 했다.
- **codebase의 나이와 결합도에 따라 갈림:** 신규 프로젝트라면 하네스 없이 ultracode가 맞으므로, 결국 "지운다 vs 남긴다"가 아니라 codebase의 나이와 결합도에 따라 갈리는 문제라는 결론. 하네스 제거를 주장한 작성자도 orchestration을 뺀 나머지는 여전히 가치 있다고 동의했다.

### 사용 사례

- **가벼운 도구와 직접 만든 skill:** 가벼운 pi를 agent 도구로 애용하고, Claude Code·Gemini도 연결하려고 pi-shell-acp를 만들어 쓴다는 사례. 여러 skill을 직접 만들어 쓸수록 자신에게 맞춘 구성이 좋았고, Claude Code·Codex를 직접 쓸 때는 YOLO 모드에서 built-in 도구를 pi 수준으로 모두 끄고 새 기능도 바로 끈다고 했다.
