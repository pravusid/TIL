# OpenAI Codex 팀이 Codex로 제품을 만드는 방식

> [!abstract] TL;DR
>
> - **출처 URL:** [How OpenAI's Codex Team Builds with Codex (43 Min) | Alex & Romain](https://www.youtube.com/watch?v=9qXc-THAvc0) (Peter Yang, Behind the Craft)
> - **원문 날짜·기준 버전:** 2026-04-05 공개 영상. 인터뷰 시점 기준 model은 GPT-5.4와 Codex Spark다.
> - **주제:** Codex product lead(Alex Embiricos)와 developer experience 담당자(Romain Huet)가 설명한 Codex 팀의 명세·계획 방식, 제품 설계 원칙, 직무 역할 변화.
> - **핵심 결론:** coding을 agent에 위임하면서 병목은 code 생성에서 "무엇을 만들지 합의하는 일"과 "품질을 보장하는 일"로 옮겨 갔다. Codex 팀은 긴 spec과 중기 roadmap 없이 짧은 bullet, 8주 이내의 단기 목표, 장기 방향만으로 움직인다.
> - **적용 조건:** 팀원이 곧 핵심 사용자인 developer tool 팀의 사례다. 사용자 영역을 engineer가 직관적으로 알기 어려운 제품에서는 사용자 조사에 더 많은 시간이 필요할 수 있다고 인터뷰에서도 언급한다.
> - **확인 범위:** 사용자가 제공한 자동 생성 transcript를 기준으로 정리했다. 고유명사·도구 이름에 오인식이 있을 수 있으며, 영상 화면의 demo는 확인하지 못했다. sponsor 광고와 OpenClaw 관련 잡담은 제외했다.

## 명세와 계획

- spec은 거의 쓰지 않는다. 결정은 구현에 가장 가까운 사람이 내리고, 한 사람 머리에 담기 어렵거나 여러 사람이 조율해야 할 때만 10개 안팎의 bullet로 짧게 쓴다.
- 변경 규모에 따라 방식을 나눈다. 단순 변경은 바로 요청하고, 중간 규모는 plan을 요청한다. 방향이 모호할 때는 plan mode에서 Codex와 탐색해 mental model을 만들고, 복잡한 변경은 그 생각을 engineer에게 넘긴다. PM이 장기 유지보수 책임을 질 system을 직접 소유하지 않기 위해서다.
- 계획은 최대 8주의 단기 목표와 model이 더 똑똑해질 1년 뒤의 장기 방향만 세운다. 중기 roadmap은 model 발전 속도 때문에 세우지 않는다.
- Codex app도 spec 없이 시작했다. "왜 app이 필요한가"만 문서로 남겼다. hack week에서 나온 여러 prototype과 "특정 workspace에 묶이지 않고 여러 agent에 위임하는 interface"라는 장기 방향이 출발점이었다.

## 제품 설계 원칙

- core primitive는 신중하게 정의하고 제품은 model 앞에서 최대한 드러나지 않게 해, model이 좋아질수록 더 많은 일을 하게 한다.
- harness를 open source로 두고 power user의 실험(예: sub agent)에서 먼저 배운 뒤, 그 사용법을 일반 사용자에게 단순하게 제공한다.
- app, IDE extension, CLI는 같은 open source Rust core harness를 공유한다.
- delegation 방향의 전환점은 model이 긴 작업을 안정적으로 끝낼 수 있게 된 시점이었다. 그 전에는 interactive coding(CLI·IDE)에 집중했다.

## 역할 변화

- 작은 변경은 담당자에게 우선순위를 요청하기보다 직접 검증한 PR을 보내는 편이 빠르다. PM은 Slack feedback 요약, Linear 등록, 품질 상태 파악에도 Codex를 쓴다.
- designer가 6개월 전 engineer보다 많은 code를 쓸 만큼 직무 경계가 흐려졌다. 병목은 code 생성이 아니라 "무엇을 만들지 합의했는가"와 "품질을 어떻게 보장하는가"로 이동했다.
- PM은 leadership 직무가 아니라 빈틈을 메우는 직무로 본다. 각 문제 영역에는 책임지는 사람이 필요하지만 그 사람이 PM일 필요는 없다.
- 채용에서는 이력서보다 agency와 실제로 만든 결과물을 본다.
