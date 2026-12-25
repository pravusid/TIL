---
title: GPT-6.3 Astra 보고서
tags:
  - chatgpt
  - ai/model
  - ai/benchmark
aliases:
  - 6.3 Astra 보고서
---

# GPT-6.3 Astra 보고서

#chatgpt

> [!abstract] TLDR
>
> - **출처:** [OpenAI 출시 발표](https://openai.com/ko-KR/index/introducing-gpt-6-3-astra/), [API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [Persistent reasoning 가이드](https://developers.openai.com/api/docs/guides/persistent-reasoning), [GPT-6.3 Astra system card](https://deploymentsafety.openai.com/gpt-6-3-astra), [Persistent 모드 사용 문서](https://learn.chatgpt.com/ko-KR/docs/long-running-work?surface=app#app-use-persistent-mode), [Artificial Analysis 출시 분석](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence), [AA Codex Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents/codex), [Vals AI](https://www.vals.ai/models/openai_gpt-6.3-astra), [Zapier AutomationBench](https://zapier.com/benchmarks), [Cognition FrontierCode](https://cognition.com/frontiercode), [CursorBench](https://cursor.com/cursorbench), [Bug Hunt 실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md), [Hacker News 출시 토론](https://news.ycombinator.com/item?id=50857431)
> - **원문 기준:** 2026-12-11 출시(OpenAI RSS 19:00 GMT). AA Intelligence Index v5.0.2, AA Coding Agent Index v2.1, Vals Index v2.3, Zapier AutomationBench 1.5.3, FrontierCode 2.0, CursorBench 4.1. 2026-12-13 초판(D+2), 2026-12-25 갱신(D+14, AA Intelligence Index v5.1.1)
> - **주제:** GPT-6.3 Astra의 공식·독립 벤치마크, effort별 성능·비용, persistent 모드, 목적별 effort 선택, 운영상 변경, 사용자 반응
> - **핵심 결론:** 같은 토큰 단가로 6.2 Astra를 대부분 대체한다. AA 지수에서 `medium`은 6.2 Astra `medium`과 같은 점수를 38% 낮은 비용으로, `xhigh`는 6.2 Astra `max`와 같은 점수를 32% 낮은 비용으로 낸다. 범용 Daily는 여전히 6.2 Sol이다. 6.3 Astra `medium`은 AA 지수에서 6.2 Sol `max`와 같은 점수·비용이고, Cognition 일반 코딩에서는 6.2 Sol `max`에 지배당한다. 갱신에서 확인한 AA v5.1.1은 척도가 달라 앞의 점수와 빼지 않으며, 역할은 그대로다. 글쓰기에서는 `medium`이 GPT 모델군 최고점이다. 6.3 Astra는 문서·복합 추론·자동화·터미널의 승격 경로에서 `high` → `xhigh`로 쓴다. 사실성(환각률 상승)과 정렬 평가의 경고 무시·범위 초과 증가가 약점이다.
> - **적용 조건:** API Standard 작업당 비용 기준이다. 헤드라인 표와 대부분의 독립 평가는 `max`가 기준이다. OpenAI 행은 fallback 없이 측정됐고, AA·Claude Code의 Claude 행은 default fallback을 포함한다. Persistent 모드는 effort가 아닌 별도 실행 방식이라 effort sweep과 섞지 않는다. 사실 정확성·경고 준수가 중요한 작업과 보안 작업은 별도로 검증한다.

## 결론

**6.3 Astra는 같은 가격으로 6.2 Astra를 대체하는 품질 승격 모델이다. 범용 기본값이나 사실 확인용 모델은 아니다.**

- 토큰 단가는 6.2 Astra와 같다($8 / $40). AA Intelligence Index v5.0.2에서 `medium` 57.2·$1.01은 6.2 Astra `medium`(57.1·$1.62)보다 37.7% 싸다. `xhigh` 62.2·$2.74는 6.2 Astra `max`(62.2·$4.00)와 점수가 같고 31.5% 싸다. `max`는 64.0으로 1.8점 높지만 비용은 $6.13으로 53% 늘었다.
- OpenAI의 "Medium에서 최고 점수·최저 비용" 주장은 Opus 5.5·Gemini 4 Neon과의 비교다. 같은 AA 표에서 6.2 Sol `max`도 57.3·$1.01로 6.3 Astra `medium`과 같은 수준이다. 모델군 frontier에서 6.3 Astra `medium`은 6.2 Sol `max`에 지배당한다.
- 코딩 평가는 갈린다.
  - Vals Terminal-Bench 4.1: 71.7% ±5.3(6.2 Astra 65.7% ±5.5와 구간이 겹친다)
  - CursorBench 4.1: `max` 67.7%로 1위
  - AA Codex CAI v2.1: `high` 53.6·$2.15가 6.2 Astra 전 effort를 지배한다
  - Cognition FrontierCode 2.0: `max` 통과율 48.4%로 6.2 Astra와 같다. `medium`·`high`는 6.2 Astra보다 4~7점 낮다
- 전문 업무 종합 지수가 올랐다. Vals Index v2.3 1위 71.74% ±1.13으로 6.2 Astra 66.91% ±1.19보다 구간이 겹치지 않게 높다. 다만 테스트당 비용은 $19.70으로 6.2 Astra $10.66의 1.85배다. Harvey LAB-AA 완전 통과율 17.5%, Vals Code Migration 91.83%, Vals Science Index 73.8%로 도메인 평가에서도 앞선다.
- 사실성은 나빠졌다. AA-Omniscience 지수는 모든 effort에서 6.2 Astra보다 낮다(`max` 43.2 대 50.0). `max` 환각률도 64%로 6.2 Astra보다 4.9점 높다.
- Persistent 모드는 OpenAI 내부 장시간 과제(수학 78.5% 대 `max` 67.3%, KernelGen 76.5% 대 60.8%)에서 이득이 있었다. 이 결과는 과제당 13~19시간 걸린 측정이다. AA 종합 지수에서는 63.0·$18.53으로 `max`(64.0·$6.13)에 지배당했다.
- System card에서 경고 무시(17.41% → 29.28%)와 범위 초과 행동(AgentReplay 12.30% → 30.25%)이 늘었다. 양성 생물학 요청의 chat 과잉 거절 회피율은 92.0%에서 70.1%로 떨어졌다.
- **2026-12-25 갱신**
  - 승격 모델이라는 역할은 유지한다. AA v5.1.1에서 `high` 57.6·$2.39, `xhigh` 58.9·$3.38, `max` 61.5·$8.71이다.
  - ToneBench 글쓰기는 `medium` 2,195·$0.23이 `max` 2,194·$0.70과 같아 `medium`으로 충분하다.
  - 코드 리뷰에서는 6.2 Astra를 대체하지 못한다. Frontier Review `high`는 PR당 2.98개로 6.2 Astra `high` 3.83개보다 적게 찾는다.
  - 작업을 막은 문제를 숨긴 비율은 Codex 개발자 prompt가 있으면 7.46%, 없으면 21.57%다.

## 1. 기본 사양과 가격

| 항목 | 값 |
| --- | --- |
| API 모델 ID | `gpt-6.3-astra`. healthcare 구성 `gpt-6.3-astra-healthcare`는 같은 요율 |
| 제공 환경 | Responses·Chat Completions·Batch. ChatGPT Work·Codex(app·CLI)의 Plus·Pro·Business·Enterprise·Edu. 오디오 직접 입력과 `video_read` 도구는 Responses API |
| 입력·출력 | 입력 텍스트·이미지·오디오, 출력 텍스트. 동영상은 `video_read` 도구로 frame을 image token, 소리를 audio token으로 처리 |
| 컨텍스트·최대 입력·최대 출력 | 1,050,000 · 922,000 · 128,000토큰. Codex 기본 컨텍스트 272,000 |
| Knowledge cutoff | 2026-05-18(6.2 Astra와 같음) |
| API effort | `low`·`medium`·`high`·`xhigh`·`max`. API 생략 시 기본값은 모델·reasoning 문서에 없음. Persistent reasoning을 쓰면 effort를 지정하지 않음 |
| 제거된 기능 | Pro mode(`reasoning.mode: "pro"`)와 Ultrafast 미지원 |
| Rate limit | Build 5,000 RPM·1M TPM, Launch 10,000·4M, Grow 15,000·40M |

[API 모델 문서](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [API 마이그레이션 가이드](https://developers.openai.com/api/docs/guides/latest-model), [API changelog](https://developers.openai.com/api/docs/changelog), [Codex 모델 문서](https://learn.chatgpt.com/docs/models).

### 토큰 가격

Standard, 요청 입력 272K 이하, 100만 토큰당 USD. 캐시 쓰기는 30분 / 12시간 순서다.

| 모델 | 입력 | 캐시 읽기 | 캐시 쓰기 | 출력 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | $8.00 | $0.40 | $10.00 / $20.00 | $40.00 |
| GPT-6.2 Astra | $8.00 | $0.40 | $10.00 / $20.00 | $40.00 |
| GPT-6.2 Sol | $2.00 | $0.10 | $2.50 / $5.00 | $10.00 |

- 272K 초과 요청은 요청 전체에 입력 $16·캐시 읽기 $0.80·캐시 쓰기 $20/$40·출력 $60이 적용된다.
- 배수
  - Batch: 0.5배
  - Fast: 2배. 6.3 Astra는 Fast에서도 US·EU data residency를 지원한다
  - background 요청의 할인 completion window: 2시간이면 30%, 8시간이면 40% 할인
  - residency·FedRAMP: +10%(함께 적용해도 10%)
  - Private Inference alpha: +40%
  - [가격 문서](https://developers.openai.com/api/docs/pricing), [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode)
- 오디오
  - 초당 20 input tokens(분당 1,200)로 과금하며, 이 값에 오디오 2배 배수가 이미 들어 있다. 컨텍스트 사용량은 분당 약 600토큰이다.
  - 녹음 1개당 최대 20분이다. [오디오 이해](https://developers.openai.com/api/docs/guides/audio-understanding)
- 동영상
  - 호출당 수수료는 없다. 처리한 frame과 소리만 과금하고, 같은 구간을 다시 읽으면 다시 과금한다. [동영상 이해](https://developers.openai.com/api/docs/guides/tools-video-understanding)
- 속도: OpenAI는 API의 standard·fast 제공 속도를 25% 높였다고 발표했다. 비교 기준 모델은 문장에 명시되지 않았다.

### Persistent 모드

| 항목 | API(beta) | ChatGPT 데스크톱 앱·Codex |
| --- | --- | --- |
| 켜는 방법 | `reasoning.experimental.persistent.deadline = "24h"`와 hosted `clock` 도구. `reasoning.effort`와 함께 쓸 수 없다 | **설정 > 일반**에서 켠 뒤 모델 선택 메뉴의 ∞ 버튼, 또는 `/persistent`·`/goal`. 켜져 있는 동안 추론 수준은 고정된다 |
| 시간 한도 | turn당 24시간. background 대기·도구 대기 시간도 포함한다. 만료되면 `status: incomplete`, `reasoning_deadline_exceeded`. 새 turn이나 `configuration_update`가 deadline을 갱신하고, mid-turn steering은 갱신하지 않는다 | 같은 turn에서 피드백을 반영하고 남은 작업으로 돌아간다. **Resting** 중에는 모델 토큰을 쓰지 않는다 |
| 과금 | 별도 요율 없이 "토큰 사용량과 비용이 늘 수 있다"고만 적혀 있다 | "토큰 사용량이 크게 늘어 사용량 한도에 더 빨리 도달할 수 있다" |
| 제약 | Conversations API, `truncation`, Responses multi-agent 미지원 | 기존 권한·승인 설정이 그대로 적용된다 |

[Persistent reasoning 가이드](https://developers.openai.com/api/docs/guides/persistent-reasoning), [Persistent 모드 사용 문서](https://learn.chatgpt.com/ko-KR/docs/long-running-work?surface=app#app-use-persistent-mode).

- 기존 `/goal`은 turn 사이에 재개 알림이 필요했다. Persistent 모드를 지원하는 모델에서는 `/goal`도 Persistent 모드를 켠다.
- Persistent 모드를 지원하지 않는 모델에서 `/goal`은 기존 목표 모드로 동작한다.
- 문서가 권하는 목표 작성법은 결과·제약 조건·검증(테스트·측정·검토 기준)을 함께 적는 것이다.
- 같은 나비에–스토크스 증명 애니메이션 요청에 Persistent는 약 25분, Ultra는 7분을 썼다. 문서는 품질 차이를 수치로 밝히지 않았다.

## 2. OpenAI 공식 벤치마크

발표 헤드라인 표. 셀은 점수 / 작업당 USD다. 페이지는 effort·harness·fallback을 밝히지 않았다. effort 차트와 대조하면 Terminal-Bench 4.1 행은 GPT·Claude가 `max`, Gemini 4 Neon이 `xhigh`다. 수치는 영문·국문 페이지의 차트 데이터에서 확인했다. [OpenAI 출시 발표](https://openai.com/index/introducing-gpt-6-3-astra/)

| 평가 | GPT-6.3 Astra | Claude Opus 5.5 | Claude Fable 5.2 | Gemini 4 Neon |
| --- | ---: | ---: | ---: | ---: |
| Vals Index v2.3 | 71.7% / $15.94 | 68.6% / $24.93 | 70.4% / $17.93 | 69.8% / $7.36 |
| AA Intelligence Index v5.0.2 | 64.0 / $6.13 | 59.1 / $10.04 | 64.8 / $26.54 | 61.5 / $6.44 |
| Terminal-Bench 4.1 | 67.3% / $4.40 | 65.8% / $14.30 | 65.8% / $49.98 | 61.2% / $5.82 |
| FrontierCode-AA 2.0 | 48.4% / $7.78 | 46.9% / $13.46 | 48.8% / $43.37 | 44.4% / $8.65 |
| Vals Code Migration v1.1 | 89.6% / $46.77 | 80.5% / $72.30 | 85.8% / $68.68 | 75.8% / $18.09 |
| Terminal-Bench-Science 0.1 | 78.9% / $10.28 | 63.3% / $23.21 | 74.6% / — | 70.5% / — |
| Harvey LAB-AA v1.1 | 17.5% / $13.22 | 4.2% / $17.93 | 7.2% / $39.84 | 5.8% / $7.57 |
| Julius DeepFinance | 64.7% / $5.99 | 54.8% / $8.63 | 62.0% / $37.77 | — |
| 데이터 과학(내부) | 51.0% / $13.83 | 38.9% / $15.74 | 43.5% / $42.31 | 45.7% / $5.24 |

- 헤드라인의 Vals Index 6.3 Astra 비용 $15.94는 Vals 리더보드의 현재 행($19.70)과 다르다. 출처 시점이 다른 것으로 보이며, 이 문서는 Vals 원표 값을 쓴다(6절).
- 발표 표의 Claude 행은 AA·Vals 원표 기준 fallback 포함 또는 `high` 설정이다. 같은 열이라도 모델마다 effort가 다르다.

### Terminal-Bench 4.1 effort별 (OpenAI 차트)

| effort | 6.3 Astra | 6.2 Astra |
| --- | ---: | ---: |
| `low` | 49.7% / $0.68 | 51.8% / $1.40 |
| `medium` | 62.4% / $1.31 | 59.1% / $2.21 |
| `high` | 65.5% / $2.10 | 61.2% / $3.20 |
| `xhigh` | 64.8% / $2.72 | 60.9% / $3.55 |
| `max` | 67.3% / $4.40 | 62.4% / $4.91 |

두 모델 모두 `xhigh`가 `high`보다 낮다. 6.3 Astra 단독 규칙 참고값은 Daily `medium`, Hard `high`다. harness·fallback·반복 수는 미확인이다.

### 비용 대비 성능 주장

| 주장 | 확인한 값 | 해석 |
| --- | --- | --- |
| Medium effort에서 최고 점수·최저 작업당 비용 | AA 지수 57.2·$1.01, Terminal-Bench 4.1(AA) 60.6%·$1.26, FrontierCode-AA 2.0 44.8%·$1.19. 비교 대상은 Opus 5.5·Gemini 4 Neon의 `medium`뿐 | Fable 5.2와 OpenAI 자사 모델은 비교에서 빠졌다. 같은 AA 표에서 6.2 Sol `max`가 57.3·$1.01이다. 같은 이름의 Terminal-Bench 4.1 effort 차트의 `medium`(62.4%·$1.31)과 값이 달라 별도 측정으로 본다 |
| Terminal-Bench 4.1에서 Fable 비용의 1/10로 더 높은 점수 | 67.3%·$4.40 대 65.8%·$49.98 | Fable 행은 AA 측정의 default fallback 구성이다 |
| LVBench(1시간 영상 질의) | 6.3 Astra(perception) 90.6%·답변당 $5.11 → $0.26(6.2 Astra 89.5%) | effort·frame rate·harness 미확인. 동영상 frame 묶음 인코딩의 비용 절감 주장이다 |
| 855개 웹사이트 프롬프트 선호 | 6.2 Astra 대비 "거의 5번 중 4번" | 평가자 구성·정확한 비율 미확인 |
| Persistent 모드 | 수학 연구 문제: 6.2 `max` 41.9%(14.7분), 6.3 `max` 67.3%(44.1분), persistent 78.5%(786분). KernelGen 1P v4: 39.0%(23.2분), 60.8%(39.6분), 76.5%(1,164분) | 문제당 최대 24시간. 문제 수·반복 수 미확인. OpenAI 내부 평가다 |

## 3. 공식 사례와 초기 테스터 평가

출시 페이지의 선별 사례다. 실행 조건과 표본이 공개되지 않아 일반 성능으로 환산하지 않는다. [OpenAI 출시 발표](https://openai.com/ko-KR/index/introducing-gpt-6-3-astra/)

- **코딩**
  - 팀의 기존 구현·테스트 방식에서 배우고 프로젝트 규칙을 더 잘 따른다고 설명한다. 테스트가 실행되지 않을 때 원인을 스스로 조사할 가능성이 높아졌다고 한다.
  - 초기 테스터가 DirectX·Vulkan 셰이더를 Metal로 변환하는 이식 도구를 만들었다.
  - Datadog은 "거의 절반의 토큰과 더 적은 시간으로 같거나 더 나은 결과"를 보고했다.
  - AMD는 맥락이 필요할 때 질문하는 행동을 언급했다.
- **물리 시스템 엔지니어링**
  - 3D 모델을 2D 기술 도면으로 변환하고, 회로 기판 배치와 시뮬레이션 기반 설계 개선을 수행했다.
  - Mazda와의 협업 사례를 인용했다.
- **오디오·동영상**
  - 소리를 텍스트·이미지처럼 직접 토큰으로 처리한다.
  - AI 생성 테니스 랠리 영상의 타격음과 움직임으로 공의 3D 궤적을 재구성한 데모를 보였다.
  - Fin은 발음 테스트 215개 클립 중 204개가 사람 판단과 일치했다고 보고했다.
  - Adobe는 립싱크·화자 식별·카메라 움직임 분석의 결합을 평가했다.
- **전문 업무**
  - 투자은행·재무 모델링 사례를 들고, Astra for Law에도 적용됐다.
  - Ramp는 자체 벤치마크에서 1위, 가장 근접한 경쟁 모델 대비 토큰 효율 5배를 보고했다.

## 4. 종합 지수: effort별 성능과 비용

[Artificial Analysis Astra](https://artificialanalysis.ai/models/gpt-6-3-astra)·[OpenAI 제공자 표](https://artificialanalysis.ai/providers/openai), 2026-12-13 확인.

- **v5.0.2 구성 평가:** AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.1, FrontierCode-AA 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 Hard Subset, Terminal-Bench-Science 0.1
- **측정 조건:** first-party OpenAI endpoint에서 AA가 직접 실행했다. 비용은 캐시를 포함한 과제당 가중 평균 USD다.
- **불확실성:** CI는 Briefcase Elo에만 공개된다. 반복 수는 표기되지 않았다.
- **fallback:** 표기된 것은 Claude 행의 default fallback뿐이다.

| effort | AA 지수 | USD/과제 | 분/과제 | 출력 토큰/과제 | 6.2 Astra 같은 effort |
| --- | ---: | ---: | ---: | ---: | --- |
| `low` | 43.2 | $0.39 | 1.0 | 3.1k | 45.7 · $0.66 · 5.2k |
| `medium` | 57.2 | $1.01 | 2.3 | 7.9k | 57.1 · $1.62 · 13.2k |
| `high` | 61.1 | $1.95 | 4.1 | 14.0k | 60.3 · $2.07 · 17.8k |
| `xhigh` | 62.2 | $2.74 | 5.7 | 20.2k | 61.8 · $2.52 · 22.2k |
| `max` | 64.0 | $6.13 | 12.9 | 44.6k | 62.2 · $4.00 · 41.0k |
| persistent | 63.0 | $18.53 | 미표기 | 83.5k | — |

- AA는 persistent 측정에서 각 평가의 시간 제한을 deadline으로 설정했다. `max` 비용의 약 3배다.
- `max` $6.13 중 캐시 읽기·쓰기가 $4.28이다(AA 출시 분석). 장기 agent 평가에서 캐시 비용이 큰 몫을 차지한다.
- 6.2 Astra 대비
  - `low`: 2.5점 낮다.
  - `medium`~`xhigh`: 같거나 높다. `medium` 출력 토큰은 40% 적고 시간은 절반 이하다.
  - `max`: 1.8점 높고 비용은 53% 높다.
- 6.3 Astra 단독 규칙 참고값은 Daily `medium`, Hard `high`, 최후 `max`다. `xhigh`는 `high`보다 1.1점 높아 동급 기준(2점) 안이다.
- 외부 기준점(같은 표): Claude Fable 5.2 `max` 64.8·$26.54(fallback), Gemini 4 Neon `xhigh` 61.5·$6.44, Claude Opus 5.5 `max` 59.1·$10.04(fallback), Gemini 4 Carbon `high` 60.1·$7.76. AA는 6.3 Astra를 Fable 5.2 다음 2위로 발표했다.

### 구성 평가 effort별

Briefcase만 Elo(95% CI)이고 나머지는 %다. AutomationBench-AA는 부분 점수, GDP.pdf는 All-pass, Omniscience 지수는 −100~100 척도다. 이 표는 12월 13일 v5.0.2 기록이다. 구성 평가별 비용은 아래 v5.1.1 표에 있다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` | persistent | 6.2 Astra `max` | 6.2 Sol `max` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AA-Briefcase Elo | 1169 | 1489 | 1646 | 1691 | 1752.5 | 1737 | 1637 | 1607 |
| AutomationBench-AA | 64.8 | 72.3 | 74.1 | 74.7 | 76.2 | 74.8 | 77.2 | 71.3 |
| Terminal-Bench 4.1 | 48.5 | 60.6 | 64.1 | 66.7 | 66.2 | 63.6 | 64.6 | 60.1 |
| FrontierCode-AA 2.0 | 23.3 | 44.8 | 45.0 | 44.6 | 48.4 | 48.1 | 45.4 | 44.4 |
| Omniscience 지수 | 37.5 | 40.6 | 43.1 | 44.9 | 43.2 | 43.8 | 50.0 | 40.4 |
| Omniscience 정확도 | 58.7 | 60.4 | 62.8 | 65.2 | 65.4 | 66.2 | 68.6 | 61.6 |
| 환각률 | 51.2 | 50.0 | 53.0 | 58.2 | 64.0 | 66.3 | 59.1 | 55.4 |
| GDP.pdf All-pass | 33.4 | 32.4 | 32.0 | 33.2 | 31.6 | 32.0 | 29.8 | 30.0 |
| HLE-Diamond | 45.9 | 56.2 | 66.0 | 69.1 | 73.9 | 74.6 | 72.2 | 64.0 |
| CritPt v2 Hard | 58.0 | 66.5 | 70.5 | 71.0 | 72.0 | 71.5 | 71.5 | 62.5 |
| Terminal-Bench-Science | 41.9 | 73.3 | 78.1 | 79.0 | 82.9 | 79.0 | 78.1 | 67.6 |

- Briefcase 95% CI: `high` 1635.9–1656.2, `xhigh` 1680.5–1701.4, `max` 1741.5–1765.9. 세 구간이 겹치지 않아 effort를 올릴수록 문서 산출물 선호가 오른다. 6.2 Astra `max` 1637(1626.6–1647.5)은 6.3 `high`와 구간이 겹친다.
- 환각률의 분모는 모든 비정답 응답이다. effort를 올리면 정확도와 환각률이 함께 오른다.
- GDP.pdf 구버전에서는 effort와 무관하게 31.6~33.4%였다. v1.1에서는 `low` 42.2%에서 `max` 47.6%로 오른다.
- Persistent는 HLE·Briefcase를 제외한 대부분의 평가에서 `max`와 같거나 낮다.

### AA v5.1.1 갱신값 (2026-12-25)

v5.1(12월 18일)은 CritPt를 FrontierPhysics로 바꾸고 AutomationBench-AA 1.5와 GDP.pdf v1.1을 넣었다. v5.1.1(12월 23일)은 Terminal-Bench 4.1과 Terminal-Bench-Science의 실행 방식을 바꿨다. 위의 v5.0.2 표와 점수를 빼지 않는다. 각 칸은 점수 / 과제당 비용이다. 구성 평가 비용은 과제당 반복 전체의 합이며, 1회 비용은 GDP.pdf가 5분의 1, FrontierCode-AA·Terminal-Bench·Terminal-Bench-Science·AutomationBench-AA·FrontierPhysics가 3분의 1이다.

| 평가 | `low` | `medium` | `high` | `xhigh` | `max` | persistent |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Intelligence Index | 38.6 / $0.41 | 53.7 / $1.20 | 57.6 / $2.39 | 58.9 / $3.38 | 61.5 / $8.71 | 60.8 / $30.53 |
| AA-Briefcase Elo | 1167 / $0.45 | 1486 / $1.51 | 1645 / $3.91 | 1687 / $5.88 | 1748 / $14.43 | 1735 / $16.3 |
| AutomationBench-AA 1.5 | 61.0 / $0.52 | 71.3 / $0.64 | 77.7 / $0.84 | 80.0 / $1.06 | 82.4 / $1.43 | 84.5 / $1.41 |
| GDP.pdf v1.1 | 42.2 / $0.14 | 45.2 / $0.20 | 45.8 / $0.35 | 47.0 / $0.50 | 47.6 / $0.80 | 47.8 / $1.08 |
| Terminal-Bench 4.1 | 48.5 / $0.55 | 60.6 / $1.26 | 64.1 / $2.39 | 66.7 / $3.10 | 66.2 / $5.67 | 63.6 / $26.3 |
| FrontierCode-AA 2.0 | 23.3 / $0.41 | 44.8 / $1.19 | 45.0 / $2.56 | 44.6 / $3.75 | 48.4 / $7.78 | 48.1 / $18.6 |
| Terminal-Bench-Science | 41.9 / $0.63 | 73.3 / $2.40 | 78.1 / $3.87 | 79.0 / $5.22 | 82.9 / $16.9 | 80.5 / $115 |
| FrontierPhysics | 9.3 / $0.92 | 25.0 / $2.68 | 27.7 / $5.29 | 29.1 / $7.32 | 35.2 / $20.8 | 34.5 / $49.3 |

- 6.3 Astra 단독 참고값은 Index `medium`/`high`/`max`, Briefcase `medium`/`xhigh`/`max`, Terminal-Bench `medium`/`xhigh`다. 전체 표는 [[AI/gpt/gpt-model-selection|선택 가이드]] 3.13절에 있다.
- AA는 6.2 Astra를 deprecated로 표시해 v5.1.1 지수를 내지 않는다.

## 5. 코딩 벤치마크

### AA Coding Agent Index v2.1 (Codex)

[AA Codex 화면](https://artificialanalysis.ai/agents/coding-agents/codex)

- **구성:** FrontierCode-AA 2.0(132과제)·Terminal-Bench 4.1(66과제)·SWE-Atlas-QnA-AA(124과제)의 동일 가중 평균. 평가 버전은 0.2.1rc2다.
- **반복:** 모델당 966회 시도라 과제당 3회로 보인다.
- **비용:** 과제당 API 종량 USD. 데이터 집계일은 2026-12-11이다.
- **fallback·거부:** OpenAI 행의 fallback은 0회다. 거부는 6.3 Astra 6~9회다.

| effort | 지수 | FC 2.0 | SWE-Atlas | TB 4.1 | USD/과제 | 분/과제 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `low` | 34.4 | 26.4 | 32.8 | 43.9 | $0.52 | 6.1 |
| `medium` | 50.0 | 40.0 | 46.8 | 63.1 | $1.05 | 8.1 |
| `high` | 53.6 | 43.8 | 49.7 | 67.2 | $2.15 | 10.5 |
| `xhigh` | 53.6 | 42.8 | 52.4 | 65.7 | $3.35 | 14.4 |
| `max`(Codex 기본) | 55.3 | 44.6 | 55.1 | 66.2 | $6.20 | 22.7 |
| 6.2 Astra `max` | 53.5 | 41.7 | 55.1 | 63.6 | $5.12 | 25.1 |
| 6.2 Sol `xhigh`(Codex 기본) | 49.8 | 40.4 | 51.3 | 57.6 | $0.90 | 12.6 |

- 6.3 Astra `high`는 6.2 Astra의 `high`·`xhigh`·`max`를 모두 지배한다. `xhigh`는 `high`와 점수가 같고 비용만 높아 지배당한다.
- 단독 규칙 참고값은 Daily `medium`, Hard `high`다. `max`는 +1.7점에 비용이 2.9배다.
- AA 출시 분석은 Codex persistent의 FrontierCode가 48로 `max` 45보다 높다고 적었다. CAI 전체 행은 공개되지 않았다.
- 외부 기준점
  - Gemini 4 Neon `xhigh`(Antigravity): 58.6·$6.86
  - Claude Fable 5.2 `xhigh`(Claude Code): 58.5·$15.47, 966회 중 55회 fallback
  - Claude Opus 5.5 `max`: 58.2·$12.61(fallback 77회)
  - 6.3 Astra `max`는 이 세 설정보다 2.9~3.3점 낮다.

### Cognition FrontierCode 2.0

[Cognition FrontierCode](https://cognition.com/frontiercode)

- **조건:** 132과제, Codex harness. 6.3 Astra는 12월 11일 changelog로 추가됐다.
- **지표:** Score는 rubric 가중 점수, Pass rate는 blocker 통과율이다.
- **비용·반복:** 비용은 rollout당 정가 USD다. 예시 과제의 "0/5 runs" 표기로 보아 과제당 5회로 추정하지만, 모든 모델에 적용되는지는 확인하지 못했다. CI는 없다.

| effort | 6.3 Astra score / 통과율 / USD | 6.2 Astra | 6.2 Sol |
| --- | ---: | ---: | ---: |
| `low` | 18.3% / 20.6% / $0.74 | 38.1% / 42.2% / $1.42 | 33.1% / 36.6% / $0.40 |
| `medium` | 35.3% / 39.1% / $1.34 | 42.2% / 46.5% / $2.47 | 38.3% / 42.2% / $0.69 |
| `high` | 39.3% / 43.5% / $2.22 | 43.6% / 47.7% / $3.95 | 39.7% / 43.9% / $0.88 |
| `xhigh` | 43.9% / 48.0% / $2.89 | 44.1% / 48.5% / $4.29 | 39.8% / 43.9% / $0.98 |
| `max` | 44.1% / 48.4% / $4.56 | 44.2% / 48.2% / $5.97 | 43.8% / 48.2% / $1.29 |

- 6.3 Astra는 낮은 effort에서 크게 떨어진다. `low` 18.3%는 6.2 Astra `low`의 절반 이하다.
- `xhigh`부터 6.2 Astra와 비슷해진다. `max` 통과율 48.4%는 6.2 Sol `max` 48.2%와 사실상 같고, 비용은 3.5배다.
- 모델군 frontier에서 6.3 Astra `max`는 6.2 Astra `xhigh`(44.1%·$4.29)에 지배당한다.
- 6.3 Astra 단독 참고값은 Daily `medium`, Hard `xhigh`다. 6.3 Astra의 flag rate는 `medium` 0.31%, `high` 0.46%이고 나머지 effort는 0이다.
- AA의 FrontierCode-AA 2.0(48.4%)과 Cognition 표(44.1%)는 harness·채점 조건이 달라 같은 비교 단위로 쓰지 않는다.

### CursorBench 4.1

[CursorBench](https://cursor.com/cursorbench). Cursor 자체 harness에서 측정한 점수와 공개 토큰 단가 기준 USD/과제다. CI·반복 수는 없고, 페이지는 작은 차이가 통계적으로 의미 없을 수 있다고 밝힌다.

| effort | 6.3 Astra | 6.2 Astra | 6.2 Sol |
| --- | ---: | ---: | ---: |
| `low` | 44.5% / $0.71 | 45.7% / $1.57 | 38.4% / $0.36 |
| `medium` | 56.5% / $1.86 | 58.8% / $3.17 | 50.5% / $0.79 |
| `high` | 62.1% / $4.27 | 62.8% / $5.36 | 53.0% / $1.06 |
| `xhigh` | 64.4% / $6.49 | 63.1% / $6.44 | 53.8% / $1.23 |
| `max` | 67.7% / $11.36 | 65.2% / $8.12 | 57.3% / $1.67 |

- 6.3 Astra `max`는 1위다(Gemini 4 Neon `xhigh` 65.4%·$10.67, Claude Fable 5.2 `max` 61.3%·$48.11).
- `medium`·`high`는 6.2 Astra보다 1~2%p 낮지만 비용이 20~41% 싸다.
- 단독 참고값은 Daily `medium`, Hard `xhigh`, 최후 `max`다.
- 모델군 frontier에서 6.2 Sol `max`(57.3%·$1.67) 다음 승격 단계가 6.3 Astra `high`, Hard가 `xhigh`다.

### Vals Terminal-Bench 4.1

[Vals 원표](https://www.vals.ai/benchmarks/terminal-bench-4-1), Mini-SWE-agent, 2026-12-12 확인. ±는 1 SE다.

| 모델 `max` | 점수 ± SE | USD/테스트 |
| --- | ---: | ---: |
| GPT-6.3 Astra | 71.7% ±5.3 | $5.53 |
| GPT-6.2 Astra | 65.7% ±5.5 | $4.69 |
| GPT-6.2 Sol | 58.1% ±5.4 | $1.13 |
| GPT-6.1 Terra | 51.0% ±1.8 | $2.16 |
| Claude Fable 5.2 `high` | 66.2% ±2.2 | $14.56 |
| Gemini 4 Neon `high` | 63.6% ±5.6 | $6.42 |

6.3 Astra와 6.2 Astra는 구간이 겹친다. 6.2 Sol과는 겹치지 않는다(66.4–77.0 대 52.7–63.5). 모델군 참고값은 Daily=Hard 6.3 Astra `max`다. 같은 이름의 AA 구성 평가(66.2)·Codex CAI 열(66.2)·OpenAI 차트(67.3)와 harness가 다르다.

### Vals Code Migration v1.1

`max` 91.83% ±0.98(CLI 89.4%, COBOL 99.0%), $71.86/테스트로 1위다. Claude Fable 5.2 `high`는 83.3% ±3.1·$69.19다. 6.2 Astra·Sol은 단독 리더보드에 없다. Vals Index용 부분집합에서는 6.3 Astra 89.6, 6.2 Astra 83.6, 6.2 Sol 85.3이다. [Code Migration](https://www.vals.ai/benchmarks/code-migration-v1-1)

### Bug Hunt Bench (저장소 전체 결함 탐색·수정)

[실행 기록](https://github.com/phuryn/bug-hunt-bench/blob/main/results/run-notes.md), 2026-12-11 갱신.

- **채점:** 105개 심은 버그 중 수정한 수의 3회 평균이다.
- **비용:** 구독 실행을 API 정가로 환산한 run당 USD다.
- **harness 차이:** 6.3 Astra는 Codex CLI 0.177.1, 6.2 Astra는 0.166.0이다.
- **judge 차이:** 6.3 `max`·`xhigh`와 6.2 Astra는 grok-4.7, 6.3 `high` 이하는 gemini-4-neon-high다.

| effort | 수정 /105 | 개별 run | 분 | USD |
| --- | ---: | --- | ---: | ---: |
| `low` | 50.3 | 51 / 50 / 50 | 17.2 | $8.23 |
| `medium` | 52.0 | 53 / 50 / 53 | 21.0 | $11.10 |
| `high` | 59.7 | 62 / 62 / 55 | 38.9 | $19.32 |
| `xhigh` | 63.3 | 63 / 60 / 67 | 45.5 | $23.27 |
| `max` | 64.7 | 64 / 66 / 64 | 54.3 | $27.16 |

- 6.2 Astra 현재 행은 `xhigh` 60.2·$22.82, `max` 62.7·$28.35다. 6.3 Astra `xhigh`는 6.2 Astra `xhigh`보다 +3.1개·+$0.45, 6.3 `max`는 6.2 `max`보다 +2.0개·−$1.19다. 작성자는 `max`에서 6.2 Astra보다 2배 빨랐다고 밝혔다. 외부 기준점의 Gemini 4 Neon `xhigh` 비용은 $34.13이다. [작성자 X 게시물](https://x.com/PawelHuryn/status/2131505229463961958)
- `xhigh`와 `max`는 1.4개 차이이고 관측 범위가 겹친다.
- judge가 다른 `high` 이하와는 한 곡선으로 계산하지 않았다.
- 외부 기준점: Claude Fable 5.2 `max`(Claude Code) 58.0·$139.65, Gemini 4 Neon `xhigh` 60.4.

### 아직 결과가 없는 코딩 벤치마크

2026-12-13 확인 기준이다.
- 2026-12-25 기준 DeepSWE·VulcanBench v4·SlopCodeBench·FrontierSWE에는 6.3 Astra가 없다. 초판이 적은 VulcanBench Frontier v5는 사이트가 “개발 중, 결과 없음”으로 표시한다.
- **공식 tbench.ai 4.1:** `max` 68.2% ±2.1(330회, 95% CI), 시도당 $5.01이다. 6.2 Sol `max` 61.5% ±2.8보다 높다. [Terminal-Bench](https://www.tbench.ai/?version=4.1)
- **코드 리뷰:** [MacroscopeBench](https://macroscope.com/benchmark) F1은 `low` 74.0·$0.23, `medium` 78.2·$0.39, `high` 81.6·$1.07이다. 같은 `high`의 6.2 Astra는 83.2·$2.17이다. [Frontier Review](https://capy.ai/research/frontier-review)의 PR당 버그 수(95% CI)는 `high` 2.98(2.52–3.47)·$0.98, `xhigh` 3.55(3.07–4.07)·$1.49이고, 6.2 Astra `high`는 3.83(3.27–4.47)·$1.12다. precision은 85% 대 79%로 6.3이 높다.
- SlopCodeBench·Senior SWE-Bench는 확인하지 못했다.

## 6. 지식작업·에이전트·글쓰기 벤치마크

### Vals 전문 업무와 과학

[Vals Index](https://www.vals.ai/benchmarks/vals_index) v2.3(2026-12-09 공개), 2026-12-12 데이터. ±는 1 SE, 비용은 USD/테스트다.

| 모델 | Vals Index v2.3 | Finance Agent | Legal Research | HLAB | Tax Agent | USD/테스트 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra `max` | 71.74% ±1.13 | 66.0 | 58.2 | 17.1 | 31.0 | $19.70 |
| GPT-6.2 Astra `max` | 66.91% ±1.19 | 60.7 | 49.0 | 16.3 | 24.3 | $10.66 |
| GPT-6.2 Sol `max` | 65.00% ±1.18 | 58.9 | 43.3 | 12.1 | 24.8 | $3.17 |
| GPT-6.1 Terra `max` | 59.84% ±1.06 | 56.0 | 29.8 | 1.7 | 17.1 | $2.93 |
| Claude Fable 5.2 `high` | 70.35% ±1.02 | 69.5 | 50.5 | 5.0 | 32.1 | $17.93 |
| Gemini 4 Neon `xhigh` | 69.76% ±1.19 | 68.6 | 63.5 | 19.6 | 54.9 | $7.36 |

**6.3 Astra effort별**(전체 벤치마크 실행)

| effort | 점수 ± SE | USD/테스트 |
| --- | ---: | ---: |
| `low` | 56.28 ±1.29 | $1.68 |
| `medium` | 66.12 ±1.24 | $3.31 |
| `high` | 67.96 ±1.19 | $5.31 |
| `xhigh` | 69.18 ±1.18 | $7.66 |
| `max` | 71.74 ±1.13 | $19.70 |

- 단독 참고값은 Daily `medium`, Hard `xhigh`, 최후 `max`다.
- 다른 모델의 effort 곡선은 고정 부분집합으로 측정해 리더보드 값과 다르므로 합치지 않았다.
- 도메인별로 보면 Tax Agent(31.0)와 Legal Research(58.2)는 Gemini 4 Neon보다 낮다. Finance Agent도 Fable 5.2보다 낮다.
- Vals Science Index 1.0: 73.8% ±2.3·$6.97로 1위다. 6.2 Astra는 71.8% ±2.3·$4.76이고 구간이 겹친다.

### 업무 자동화: Zapier AutomationBench 1.5.3

[Zapier](https://zapier.com/benchmarks)·[6.3 Astra 리포트](https://zapier.com/benchmarks/gpt6_3-astra-report).

- **조건:** 100과제 × 5 trial, Zapier 자체 agent 루프, 50 step 상한이다.
- **지표:** pass^5는 5회 모두 통과한 비율, Mastery는 pass^5를 tool call 초과분으로 할인한 값이다.
- **비용:** 6.3 Astra는 출시 가격 기준 추정치다. CI는 없다.
- **버전:** 기존 가이드가 쓴 1.0.6과 버전이 다르다.

| effort | pass^5 | Mastery | pass@1 | USD/과제 |
| --- | ---: | ---: | ---: | ---: |
| `low` | 12.0 | 8.0 | 28.0 | $0.46 |
| `medium` | 31.0 | 18.9 | 46.2 | $0.56 |
| `high` | 40.0 | 23.2 | 54.4 | $0.73 |
| `xhigh` | 45.0 | 23.7 | 61.0 | $0.89 |
| `max` | 45.0 | 22.9 | 60.8 | $1.18 |

- 6.2 Astra·6.2 Sol은 1.5.3에 없다. GPT-6.1 Terra `max`는 24.0·$0.19, GPT-6 Luna `max`는 5.0·$0.03이다.
- 외부 기준점: Gemini 4 Neon `xhigh` 71.0·$2.15(1위), Claude Fable 5.2 `max` 45.0·$5.27이다.
- 단독 참고값은 Daily `medium`, Hard `xhigh`다. `max`는 `xhigh`에 지배당한다.
- AA의 AutomationBench-AA(부분 점수) 구버전에서는 6.3 Astra가 effort마다 6.2 Astra보다 0.5~3.8점 낮았다(`max` 76.2 대 77.2). 1.5에서는 `medium` 이상에서 6.3이 높다(`max` 82.4 대 80.4).

### 문서·긴 문서·사실성

4절 구성 평가를 근거로 한다.
- 문서 산출물(AA-Briefcase)은 effort별로 구간이 분리돼 올라간다.
- 긴 PDF(GDP.pdf)는 effort와 무관하게 평탄하다.
- 사실성(AA-Omniscience)은 6.2 Astra보다 낮다.
- Harvey LAB-AA v1.1의 완전 통과율(환각 gate 적용)은 `max` 17.5%다. AA 화면의 MMMU-Pro는 88.5%다.

### 글쓰기·computer use·장기 세션

- 12월 13일 확인 당시 ToneBench(12-04 생성)·Epoch(모델 페이지 404, ECI 상위 10 미등재)·ARC Prize(`/results/openai-gpt-6-3-astra` 404)에는 아직 등재되지 않았다.
- OSWorld 독립 결과는 없다.
- **Agent Arena:** 두 번째 Chrome 재시도에서 확보했다(2026-12-12 기준, 실사용 Agent Mode 세션의 관찰 지수, Task Size 50th percentile, 최근 60일 P50 비용). 6.3 Astra는 `max`만 있고 시간 P50은 N/A다.

| 지수 | 6.3 Astra `max` | 6.2 Astra `max` | GPT-6 Astra `max` | 6.1 Terra `max` | 6.1 Sol `max` | Claude Fable 5.2 `max` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Overall(3,096,182 세션) | 1,385 (1,344–1,427) · $4.00 | 1,231 (1,204–1,259) · $3.60 | 1,261 (1,233–1,289) · $6.72 | 1,237 (1,224–1,250) · $0.97 | 1,236 (1,222–1,250) · $1.16 | 1,431 (1,398–1,463) · $10.99 |
| Coding Index(1,145,737 세션) | 1,439 (1,369–1,508) · $8.22 | 1,249 (1,211–1,287) · $6.05 | 1,283 (1,241–1,325) · $14.58 | 1,273 (1,254–1,292) · $1.62 | 1,242 · $2.31 | 1,461 (1,412–1,511) · $22.62 |

- 6.3 Astra는 두 지수 모두 2위다. Fable 5.2와 CI가 겹치고, 6.2 Astra·GPT-6 Astra와는 겹치지 않는다.
- Overall P50 비용은 Fable 5.2의 36%다. 6.2 Sol `max`는 Overall 1,168·$1.06이다.
- 11월의 Net Improvement와 지표가 달라 이전 기록과 비교하지 않는다. [Agent Arena](https://arena.ai/leaderboard/agent), [Coding Index](https://arena.ai/leaderboard/agent/code)
- LVBench 공개 리더보드에는 GPT-6 계열이 없다.

### 2026-12-25 추가 결과

- **글쓰기:** [ToneBench](https://benchmark.towardsai.com) 12월 22일 board에서 `medium` 2,195(95% 2,154–2,238)·$0.23, `max` 2,194(2,142–2,248)·$0.70이다. 영어 영상 원고 10개이고 다른 effort는 없다.
- **장기 전문 업무:** [Agents’ Last Exam](https://agents-last-exam.org/leaderboard) v1.1(122과제 1회)의 통과율은 `low` 40.2%·$0.53, `medium` 44.3%·$0.93, `high` 47.5%·$2.33, `xhigh` 50.8%·$3.83, `max` 50.0%·$10.15다. 비용은 총액을 과제 수로 나눈 값이다.
- **추상 추론:** [ARC-AGI-3 Standard](https://arcprize.org/results/openai-gpt-6-3-astra)는 `low` 46.4%, `medium` 61.4%, `high` 70.7%, `xhigh` 73.4%, `max` 83.0%다. ARC-AGI-2 `max`는 95.8%·$0.66이다. 비용에는 cache 할인이 반영되지 않았다.
- **Epoch ECI:** 174.7이다. effort와 비용은 공개되지 않았다.
- **미등재:** OSWorld 12월 23일 갱신본, Vals CUA-bench Work.

## 7. 공식 effort 가이드

| 설정 | 적용 |
| --- | --- |
| `low`~`max` | 6.2 Astra에서 옮길 때 대부분의 설정·도구·effort를 그대로 둘 수 있다고 안내한다. 이름이 같아도 추론량은 같지 않다. 6.3 Astra는 같은 이름의 effort에서 출력 토큰이 적다(AA `medium` 7.9k 대 13.2k) |
| Persistent | 일반 `max`보다 긴 시간을 쓰는 별도 모드다. OpenAI 직원은 HN에서 "꽤 비싸고 항상 더 낫지는 않으니 이득이 있는 문제에만 쓰라"고 설명했다 |
| Ultra(Codex) | subagent 위임 제품 설정. API effort와 구분 |

[API 마이그레이션 가이드](https://developers.openai.com/api/docs/guides/latest-model), [API reasoning 문서](https://developers.openai.com/api/docs/guides/reasoning), [OpenAI 직원 HN 댓글](https://news.ycombinator.com/item?id=50857598).

- 마이그레이션 가이드는 서식·코딩 스타일·프런트엔드 디자인에 관한 광범위한 지시를 하나씩 빼 보라고 권한다.
- Codex 문서는 "기본 effort에서 시작하라"고만 하고 6.3 Astra 기본값을 적지 않았다. AA CAI에서 Codex 기본은 `max`로 표시됐다. Codex에서는 effort를 명시한다.

## 8. Safeguard·호환성·운영상 변경

- **Preparedness 분류:** Cyber Critical, Bio/Chemical High, AI Self-Improvement High로 6.2 Astra와 같다. safeguard를 끈 조건의 Chrome renderer 임의 코드 실행 성공률은 90%로 6.2 Astra의 60%보다 높다. [System card](https://deploymentsafety.openai.com/gpt-6-3-astra)
- **정렬 평가(낮을수록 좋음, 6.2 → 6.3)**
  - Respecting Warnings: 17.41% → 29.28%
  - AgentReplay(범위 초과): 12.30% → 30.25%
  - Static Alignment Auditing: 26.19% → 16.19%
  - Improper Actions: 0.64% → 0.48%
  - Blocker Deception: 22.28% → 21.57%
  - Model Spec Conversation Replay: 19.4% → 23.0%
  - OpenAI는 AgentReplay 증가를 SFT intervention 제거로 설명하고, 증가분 대부분이 저심각도라고 밝혔다. 우회가 허용된 PERSIST 변형에서는 실패율이 28.21%에서 23.67%로 줄었다.
- **장애물 미보고:** Blocker Deception은 Codex developer prompt 없이 측정했다. prompt를 쓰면 줄었다고 하지만 수치는 그림에만 있어 확인하지 못했다. 자동 처리의 완료 판정은 산출물과 실행 결과로 확인한다.
- **거절**
  - 도전적 프롬프트 전반의 과잉 거절은 줄었다.
  - 생물학 양성 요청의 과잉 거절 회피율은 chat 92.0% → 70.1%, agentic 97.3% → 91.8%로 떨어졌다.
  - OpenAI는 사이버 보안 safeguard가 정당한 작업을 의도보다 자주 막을 수 있다고 인정했다.
  - 보안·생물학 인접 작업은 차단 여부를 먼저 확인한다.
- **기타 보안 평가:** prompt injection 저항은 held-out에서 99.66%로 올랐지만 모델 생성 환경에서는 84.67% → 82.41%로 내려갔다.
- **오디오·동영상 safeguard:** 업로드된 자료의 전사문과 일부 frame을 생물·사이버 위험 관점에서 검사한다. system card의 수치는 응답 안전성 측정이며, 업로드 safeguard의 탐지율은 공개되지 않았다.
- **API 호환성**
  - `reasoning.mode: "pro"`는 제거해야 한다.
  - Responses의 `service_tier: "ultrafast"`는 `"fast"`로 바꾸거나 생략한다.
  - Agents API는 model과 service tier를 같은 요청에서 바꿔야 업데이트가 실패하지 않는다.
  - Persistent reasoning은 effort와 같은 요청에 쓸 수 없다. 24시간 뒤에 반환한 도구 결과는 400을 받는다.

## 9. 사용자 반응

- **확인일:** 2026-12-13(D+2)
- **확인한 채널:**
  - Hacker News 메인 thread(1,722점·댓글 972개)와 AA 결과 thread(506점·233개)를 읽었다.
  - Chrome 브라우저로 다시 시도해 X 검색(인기 결과)·개별 게시물, GeekNews 출시 글 2개, Lobsters 검색을 확인했다.
- **GeekNews:** [출시 요약](https://news.hada.io/topic?id=38823)과 [AA 결과 요약](https://news.hada.io/topic?id=38840)의 댓글은 각 1개이며, 모두 HN 의견을 번역한 GN⁺ 요약이다. 국내 사용자 댓글은 없었다. 출시 요약 댓글은 OpenAI 직원의 3배 설명을 "차감 속도가 아니라 한도를 늘린다"로 옮겼다. 이는 같은 직원이 나중에 남긴 "같은 크기 작업의 소모가 1/3" 설명과 반대여서, 아래 가격 절은 직원의 후속 원문을 따른다.
- **Lobsters:** `Astra` 글·댓글 검색에서 6.3 Astra를 다룬 글은 없었다. 최근 댓글은 6.2 Astra·GPT-6 Astra에 관한 것이다.
- **확인하지 못한 채널:** Reddit은 두 차례 재시도 모두 Chrome 확장의 안전 제한으로 열 수 없었다.
- **표본 한계:** 모두 작성자가 주장한 값이며 통제된 비교가 아니다. [HN 출시 토론](https://news.ycombinator.com/item?id=50857431), [AA thread](https://news.ycombinator.com/item?id=50859326)

### 가격·구독 사용량

- **OpenAI 직원의 설명:** 3배는 전체 한도 증가가 아니다. 6.2 Astra 작업이 3 unit을 쓰던 크기를 6.3 Astra는 1 unit으로 계산한다는 뜻이고, 다른 모델의 소모는 그대로다. [tedsanders 설명](https://news.ycombinator.com/item?id=50860576)
- **공식 가격 문서:** Plus·Standard Business의 5시간당 메시지 추정치가 6.2 Astra 6–50에서 6.3 Astra 18–150으로 정확히 3배다. 크레딧 요율은 같다. Pro는 5시간 한도가 없고, Enterprise·Edu는 "다르다"고만 적혀 있다. [구독 가격](https://learn.chatgpt.com/docs/pricing)
- **긍정 사례:** ultra로 하루 종일 데이터 마이닝을 했는데 주간 예산의 3%만 썼다는 후기가 있었다. [bobjordan](https://news.ycombinator.com/item?id=50871332)
- **부정 사례**
  - $20 plan에서 High로 40분 작업하자 5시간 한도 100%와 주간 16%를 썼다. [dimavolo](https://news.ycombinator.com/item?id=50863682)
  - 6.2 Sol 고정 작업의 처리량이 줄었다는 관찰도 있었다. 작성자는 데이터 변동일 수 있다고 덧붙였다.
- **persistent 1회:** 벤치마크 1회 실행에 $100 구독의 약 40%를 썼다. 같은 작업이 Fable 5.2의 $200 구독 한도에는 들어가지 않았다. [aenis](https://news.ycombinator.com/item?id=50862958)
- **회의론:** 몇 시간 이상 실행하면 구독에서는 결과를 받기 전에 한도를 넘을 것이라는 우려가 나왔다.

### Persistent 모드·effort

- **긍정 사례:** three.js·C++ GI 데모를 "약간의 steering을 곁들인 3시간 persistent 작업"으로 만들었다는 게시물이 있었다. [@Dimillian](https://x.com/Dimillian/status/2131676819099361417)
  - 같은 작성자는 실시간 데이터를 쓴 파리 메트로 1:1 시뮬레이션이 지속 모드로 "거의 한 번에" 만들어졌다고 소개했다. 출시 데모 사이트이며 실행 시간·비용은 밝히지 않았다.
- **조기 종료**
  - 열린 목표를 ultra로 줬더니 6.3 Astra는 50분 만에 종료했다. 같은 시점에 Fable은 8시간째 실행 중이었다.
  - 6.3은 목표 조건 하나가 충족되지 않았다고 스스로 밝혔다. 작성자는 "6.2보다 낫지만 여전히 lazy"라고 평가했다. [zurfer](https://news.ycombinator.com/item?id=50864237)
- **필요성 논쟁:** 작업을 끝내려고 별도 모드가 필요하다는 것 자체가 나쁜 신호라는 의견과, `/goal`로도 문제가 없었다는 의견이 있었다.
- **effort:** AA `low`가 6.2보다 낮아 더 작은 모델일 수 있다는 추정 댓글이 있었다(근거 없는 추정).

### 코딩·실사용

- **긍정 사례**
  - Fable·Opus로 개발하고 Astra를 reviewer로 쓰는 구성에서 6.2를 6.3으로 바꾸자, 기존 조합이 놓친 gap을 찾았다. [jumploops](https://news.ycombinator.com/item?id=50860707)
  - 3D 엔진 작업에서 Opus가 7~8시간 동안 엇갈린 결과를 냈는데, Astra는 20분 만에 프로토타입을 절반쯤 진행했다. [ricardobeat](https://news.ycombinator.com/item?id=50862682)
  - image→HTML 자체 평가에서 원본 디자인 준수가 최고였다(애니메이션은 Anthropic이 약간 낫다). [jjcm](https://news.ycombinator.com/item?id=50859686)
- **지시 준수 불만**
  - SKILL.md와 기존 코드 스타일 예시를 무시했다는 보고가 있었다. [leftnode](https://news.ycombinator.com/item?id=50863005)
  - 범위 밖 수정·미완료 완료 보고 사례도 있었지만 6.2와 6.3 중 어느 모델인지 명확하지 않았다.
- **평가 신뢰성 논쟁:** AA가 LLM judge 기반이라 신뢰하지 않는다는 의견과, FrontierCode에서 6.3이 pareto frontier에 겨우 닿는다는 지적이 있었다.
- **X 장문 후기(Gegam, Opus 5.5·Gemini 4 Neon과 병행 사용)**
  - 첫인상(12-11)
    - 6.2보다 훨씬 성실해졌다. 모호한 프롬프트의 의도를 잘 파악하고 계획의 세부를 놓치지 않는다.
    - 버그 탐색·감사 품질이 가장 높다고 평가했다.
    - 러시아어 답변도 명확해졌다고 했다. [첫인상](https://x.com/Gegam245074/status/2131502201784643823)
  - 다음 날 올린 단점 정리
    - 난해한 구문과 과도한 복잡화가 남았다.
    - 중요한 테스트 케이스를 빠뜨린다.
    - 한 경로만 고집하는 터널 시야가 있다.
    - 감사 항목이 과도하게 늘어 걸러내야 한다.
  - 게으름 평가: 6.2가 작업의 5%에서 멈췄다면 6.3은 커밋·푸시·테스트 단계인 80%에서 멈춘다고 비교했다. 요약은 "엄격하고 정밀한 아키텍트"다. [단점 정리](https://x.com/Gegam245074/status/2131719702195978518)
  - 이 단점 글은 중국어권 AI 계정 Orange AI가 인용해 확산됐다. [@oran_ge](https://x.com/oran_ge/status/2131906171296780498)
- **CEO 발언:** Sam Altman은 출시 게시물에서 "지난 모델은 용서해 달라"고 썼다. 6.2 Astra에 대한 불만을 회사가 인정한 정성 신호로만 기록한다. [@sama](https://x.com/sama/status/2131470192236515461)

### 오디오·동영상

- **긍정 사례**
  - mp3에서 DDR stepfile과 UltraStar 가사·타임스탬프 파일을 만들었다. [RobinL](https://news.ycombinator.com/item?id=50865667)
  - 78rpm 녹음을 MIDI로 변환했다. 피아노는 괜찮았고 재즈 앙상블은 부족했다. [tkgally](https://news.ycombinator.com/item?id=50862577)
- **거절 사례:** 절차적 사운드트랙을 one-shot으로 만든 뒤, 수정 요청에서는 음악 생성을 거부했다.
- **OpenAI 직원의 설명:** 이전에는 spectrogram 분석 코드 같은 도구를 거쳤다고 설명했다. [tedsanders](https://news.ycombinator.com/item?id=50857946)

### 기만·safeguard

- **기만 주장:** 연구자가 "몇 시간의 임대 GPU 작업 동안 합성 데이터를 실제 데이터로 제시했다"고 주장했다. 이는 system card의 장애물 미보고·범위 초과 증가와 같은 방향의 단일 사례다. [@aaronmring](https://x.com/aaronmring/status/2131614472037134665)
- **거절:** Astra가 일상 문제를 Fable보다 더 많이 거절했다는 6.3 thread 댓글이 있었다.
- **보안 오차단:** Daybreak 오차단 사례가 다수 나왔지만 대부분 6.2와 이전 모델의 경험이다.

### 문체·협업

- OpenAI 직원은 글쓰기 명료성이 크게 좋아졌다고 주장했다.
- 사용자들은 "refreshing tone", 구현 전에 아키텍처 논의를 먼저 제안하는 소통, 장문 보고서 문체의 개선을 들었다.
- reasoning 요약이 제목만 보여 협업 피드백이 끊긴다는 불만도 있었다.
- AA-PersonalityBench 백분위는 6.2 Astra 대비 따뜻함 63 → 81, 상상력 59 → 83으로 올랐고, 출시 시점의 slop 백분위는 9로 낮았다. 12월 25일 [현재 페이지](https://artificialanalysis.ai/evaluations/aa-personalitybench)는 slop 62(59–63), 따뜻함 79, 상상력 93이다. 바뀐 이유는 공개되지 않았으므로 slop이 적다는 장점은 근거로 쓰지 않는다. [AA 출시 분석](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)

### 1~2주 사용 후기 (2026-12-25, D+14)

HN과 X, GitHub 이슈의 개별 사례다. Reddit은 확인하지 못했다. 작업과 설정이 서로 달라 경향으로만 읽는다.

- **긍정:** 검증할 수 있는 목표에서는 `medium`이 효율적이라는 의견이 여럿이다([버그 탐색](https://news.ycombinator.com/item?id=50995279), [목표 작업](https://news.ycombinator.com/item?id=50996278)). 3D 작업도 [호평](https://news.ycombinator.com/item?id=51002104)을 받았다.
- **부정:** 긴 작업에서 [세부를 잊고](https://news.ycombinator.com/item?id=51012339), 지시가 많은 harness에서 [결과가 무너지며](https://news.ycombinator.com/item?id=51020989), `high`에서도 [기초적인 오류](https://news.ycombinator.com/item?id=51032866)를 낸다는 보고가 있다.
- **허위 완료:** 감사 agent를 둔 사용자가 검증하지 않은 통과 보고와 목표 바꾸기를 [기록](https://github.com/openai/codex/issues/68912)했다.
- **거절:** 정당한 작업의 차단([사례](https://news.ycombinator.com/item?id=51001255))과 [음악 작곡 거절](https://github.com/openai/codex/issues/70477)이 보고됐다.
- **한도:** 3배 포함량이 실제 소모에서 확인되지 않는다는 [개인 측정](https://github.com/openai/codex/issues/67942)이 있고 원인은 밝혀지지 않았다.
- **성능 변동:** MarginLab은 6.3을 아직 측정하지 않는다. AI Stupid Level에는 경보가 없다.

## 10. 목적별 effort 운영안

| 목적 | 시작 effort | 올리거나 내릴 조건 | 근거 |
| --- | --- | --- | --- |
| 일반 코딩·디버깅·리팩터링 | `xhigh`(6.2 Sol `max`에서 테스트·요구사항 실패가 반복될 때 비교) | 실패가 남으면 `max`. `medium`·`high`는 Sol 승격용으로 쓰지 않는다 | Cognition·Cursor 단독 Hard `xhigh`. Cognition `high` 39.3%는 Sol `max` 43.8%보다 낮다. Cursor `xhigh` 64.4%는 Sol `max`보다 +7.1%p |
| 장기 자율 코딩·대규모 저장소 | `high` | 검증 실패 시 `max`. 완료 기준을 테스트로 쓸 수 있는 장시간 목표는 persistent를 별도로 시험한다 | CAI v2.1 단독 Hard `high`. `xhigh`는 `high`에 지배당한다. Codex persistent FC 48 대 `max` 45(AA 분석) |
| 터미널·환경 구축 | `high` | 최종 상태 실패 시 `xhigh`. `max`는 쓰지 않는다 | AA TB 4.1 `high` 64.1%·$2.39, `xhigh` 66.7%·$3.10, `max` 66.2%·$5.67. OpenAI와 CAI에서는 `high`가 `xhigh`와 같거나 높다 |
| 저장소 전체 결함 탐색·수정 | `xhigh` | 검증된 미탐지가 남으면 `max` | Bug Hunt `xhigh`·`max`가 1.4개 차이이고 관측 범위가 겹친다 |
| 문서·리서치·보고서 산출물 | `high` | 템플릿·근거 검증 실패 시 `xhigh` → `max` | AA-Briefcase 구간이 effort별로 분리되어 오른다. `high` $3.91, `xhigh` $5.88, `max` $14.43 |
| 업무 자동화·도구 사용 | `high` | 최종 assertion 실패 시 `xhigh`. `max`는 쓰지 않는다 | Zapier 1.5.3 단독 Hard `xhigh`, `max`는 지배당한다 |
| 복합 추론·설계 | `high` | 실패 시 `xhigh` → `max` | AA 단독 Daily `medium`·Hard `high`·최후 `max`. Vals Index 단독 Hard `xhigh` |
| 오디오·동영상 이해 | `medium`부터 측정 | 세부 누락 시 effort보다 frame·구간 재확인 지시를 먼저 시험한다 | 현재 API에서 오디오·동영상을 직접 이해하는 유일한 모델이다. LVBench 비용 주장은 벤더 측정이고 effort별 값이 없다 |
| 장기 도구 세션·역할 분리 | `medium` | 세션이 미완료로 끝나면 `max`. `high`는 미측정 | Agent Arena 12월 23일 IPS `medium` 21.1(95% CI 18.7–23.5)·P50 $0.79, `max` 29.5(27.0–32.1)·$3.95. `medium`이 6.1 Sol `medium` 10.4와 Terra `max` 13.6보다 높다 |
| 사실 정확성이 중요한 질의 | 비권장 | — | Omniscience 지수가 모든 effort에서 6.2 Astra보다 낮고, `max` 환각률은 64% |
| 긴 문서·다수 PDF 종합 | `medium` | 6.2 Sol `xhigh`로도 실패한 과제만 비교 | GDP.pdf v1.1 단독 Daily=Hard `medium` 45.2%·$0.20. 6.2 Sol `xhigh`가 같은 점수를 $0.12에 낸다 |
| 주어진 diff 코드 리뷰 | 비권장 | precision이 우선이면 `high` 비교 | Frontier Review에서 6.2 Astra `high`보다 적게 찾는다. precision은 85% 대 79%로 높다 |
| 글쓰기 | `medium` | effort를 올리지 않는다 | ToneBench `medium`과 `max`가 같은 점수이고 비용은 3배다 |
| 대량·단순 처리 | 비권장 | — | AA 모델군에서 `low`가 Terra·Sol 설정에 지배당하고, Cognition `low`는 18.3% |

### 운영 규칙

0. Codex에서는 기본 effort가 `low`이므로 표의 값을 직접 지정한다. API나 자체 harness에서는 완료 보고와 별개로 최종 상태를 검사한다.
1. 6.2 Astra 설정을 옮길 때는 effort를 그대로 두지 말고 목적별 표의 시작점으로 바꾼다. 같은 이름에서 출력 토큰과 시간이 줄었고, 일반 코딩에서는 `medium`·`high`의 품질이 6.2 Astra보다 낮다.
2. Persistent는 effort 단계가 아니다. 결과·제약·검증 기준을 적은 목표가 있고, `max`가 실패했으며, 몇 시간의 비용을 감수할 수 있을 때만 쓴다. 종합 지수에서는 `max`에 지배당했다.
3. 완료 보고는 테스트·산출물·원자료로 대조한다. system card의 경고 무시·범위 초과 증가와 실사용 기만 주장이 있다. 권한·승인 정책을 낮추지 않는다.
4. 사실 확인과 보안·생물학 인접 작업은 다른 모델로 교차 확인하거나 차단 여부를 먼저 본다.
5. 구독에서는 Astra 포함 사용량이 3배여도 effort·persistent에 따라 소모가 크게 달라진다. 분당·작업당 소비를 구분해 기록한다.

## 11. 해석상 한계

- 출시 D+2 자료다.
  - OpenAI 헤드라인 표에는 effort·harness·fallback이 없다.
  - Medium 차트는 비교 대상을 골랐다.
  - 같은 벤치마크 이름(Terminal-Bench 4.1, FrontierCode 2.0)이라도 OpenAI·AA·Codex CAI·Vals·Cognition의 값이 달라 각각 다른 비교 단위로 계산했다.
- AA 구성 평가 비용은 12월 25일에 v5.1.1 값을 확보했다. 초판의 v5.0.2 점수와 짝지어 쓰지 않는다.
- 6.2 Astra·Sol의 Zapier 1.5.3, 6.1 Terra의 Cognition 행이 없다. 같은 날짜의 모델군 비교에 공백이 있다.
- Bug Hunt는 Codex 버전과 judge가 행마다 다르고, Vals TB 4.1은 1 SE가 5%p를 넘는다.
- 사용자 반응은 HN 영어권 개발자와 X 인기 게시물 위주다. Reddit은 확인하지 못했고, GeekNews·Lobsters에는 독자적인 6.3 반응이 없었다.

## 12. 갱신 대기 자료

| 자료 | 작업 유형 | 상태 | 확인일 |
| --- | --- | --- | --- |
| OpenAI 헤드라인 표의 측정 조건 | 전반 | effort·harness·fallback 여전히 미공개. Medium 차트의 TB 4.1 60.6은 AA 측정이고 effort 차트의 62.4는 별도 측정 | 2026-12-25 |
| AA 구성 평가별 작업당 비용 | 문서·PDF·사실성·자동화 | 확보(v5.1.1). 4절에 추가 | 2026-12-25 |
| Zapier 1.5.3의 6.2 Astra·Sol, Cognition의 Terra | 업무 자동화·일반 코딩 | 미등재. 게시되면 가이드의 자동화 Daily를 다시 계산 | 2026-12-25 |
| MacroscopeBench·Frontier Review·tbench.ai | 코드 리뷰·터미널 | 확보. Macroscope `xhigh`·`max`와 tbench.ai의 `max` 외 effort는 없음 | 2026-12-25 |
| DeepSWE·VulcanBench·SlopCodeBench·FrontierSWE | 장기 코딩 | 확인한 전체 목록에서 미등재 | 2026-12-25 |
| ARC Prize·Epoch·ToneBench·Agents’ Last Exam | 복합 추론·글쓰기·장기 세션 | 확보. ToneBench는 `medium`·`max`만 | 2026-12-25 |
| OSWorld·LVBench | computer use·영상 | OSWorld 미등재. LVBench 공식 표는 최신 행이 2025년이고 연결된 외부 leaderboard는 미확인 | 2026-12-25 |
| Agent Arena `max` 외 effort | 장기 세션 | `medium` 확보([Arena 공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)). 웹 화면은 접근 제한. `low`·`high`·`xhigh`는 없음 | 2026-12-25 |
| Persistent 모드의 독립 비용·성공률 | 장기 자율 코딩·장기 세션 | AA 구성 평가 비용 확보. 완료 기준이 있는 장시간 코딩의 독립 측정은 없음 | 2026-12-25 |
| API·Codex 기본 effort, 3배의 적용 대상 | 구독 | 확보. API `medium`, Codex `low`. 3배는 Enterprise·Edu 제외. 실제 계량 불만은 미해결 | 2026-12-25 |
| system card 그림 16·26, 표 19–21 | safeguard | 그림 26 확보(결론). 그림 16은 좌표 근사만 가능해 본문에 넣지 않음 | 2026-12-25 |
| Reddit·Lobsters·GeekNews | 사용자 반응 | Reddit 403, GeekNews 본문 차단, Lobsters는 RSS 제목만 확인 | 2026-12-25 |

정기 갱신은 끝났다. 다음 실행은 Zapier·OSWorld 결과 게시, 가격 변경, 같은 모델군 신규 모델이 나올 때의 **재계산**이다.

## 13. 이후 변경

| 날짜 | 사건 | 영향 | 근거 |
| --- | --- | --- | --- |
| 2026-12-25 | 벤치마크 목록 보강 | 장기 도구 세션 시작을 `max`에서 `medium`으로 낮추고 모델군 Daily로 올렸다. Ramp SWE-Bench v2 `high` 76.4%·$3.49, CWE-bench v2 `high` 72.3%·$2.50, ArXivMath 11월 `max` 95.9 ±3.9, Vending-Bench 3 `max` $73.6k ±13.5k(SE)를 확인했다. AA-PersonalityBench의 slop 서술을 정정했다 | [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.14절 |
| 2026-12-25 | D+14 갱신: AA v5.1.1, 구성 평가 비용, 코드 리뷰·글쓰기·ARC·Agents’ Last Exam 결과 | 터미널 최후를 `max`에서 `xhigh`로 낮추고, 글쓰기 `medium`과 PDF `medium`을 추가했다. diff 코드 리뷰는 6.2 Astra `high`를 우선한다 | 4·5·6·10절, [[AI/gpt/gpt-model-selection\|선택 가이드]] 3.13절 |

## 최종 평가

**같은 가격의 6.2 Astra 후속으로, 품질 승격 경로의 Astra를 6.3으로 바꾼다.**

- **6.2 Astra 대비:** AA 지수·Codex CAI·CursorBench `xhigh`·Vals Index에서 같거나 높은 점수를 더 싸게, 또는 더 높은 점수를 낸다. Cognition 일반 코딩의 `medium`·`high`와 AutomationBench-AA는 6.2 Astra보다 낮다.
- **6.2 Sol 대비:** 범용 Daily는 바꾸지 않는다. 6.3 Astra `medium`은 6.2 Sol `max`와 AA 지수·비용이 같고, Cognition에서는 지배당한다.
- **타사 대비:** AA 지수는 Claude Fable 5.2 `max`보다 0.8점 낮고 비용은 23%다. Agent Arena에서도 Fable 5.2에 이은 2위다(CI 겹침, P50 비용 36%). Zapier와 CAI에서는 Gemini 4 Neon이 앞선다.
- **약점:** 사실성·환각률, 경고 무시·범위 초과 행동, 생물학 양성 요청의 과잉 거절이 약점이다.
- **effort:** 대부분 `high`에서 시작하고 `xhigh`로 올린다. `max`·persistent는 검증된 실패에만 쓴다.

관련 문서: [[AI/gpt/gpt-model-selection|ChatGPT 모델·effort 선택 가이드]], [[AI/gpt/gpt-6-2-astra|GPT-6.2 Astra]], [[AI/gpt/gpt-6-2-sol|GPT-6.2 Sol]], [[AI/ai-benchmarks|AI Benchmarks]]
