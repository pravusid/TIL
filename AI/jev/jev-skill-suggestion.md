---
title: TypeSafe Jev로 agent의 skill 선택 보조하기
original_title: Skill suggestion
source: 'https://docs.typesafe.ai/cookbooks/skill_suggestion'
author: TypeSafe
rendered: 2026-07-31
tags:
  - ai
  - jev
  - typesafe
  - agent-skills
  - progressive-disclosure
---

# TypeSafe Jev로 agent의 skill 선택 보조하기

> [!abstract] TL;DR
>
> - **출처 URL:** [Skill suggestion — TypeSafe Docs](https://docs.typesafe.ai/cookbooks/skill_suggestion)
> - **원문 날짜·기준 버전:** 페이지에는 게시일이 표시되지 않는다. 공개 실행 결과의 **2026-07-31** rendering 기준이며, TypeSafe model `jev-1.12`, agent model `claude-haiku-4-5-20251001`, `cooksafe>=0.2.0,<0.3.0`을 사용했다. Skill roster는 [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)의 특정 commit에 고정한 182개 skill이다.
> - **주제:** 많은 skill을 가진 agent가 60자로 잘린 index만 보고 skill을 고를 때 생기는 오선택·불필요한 load를, turn마다 TypeSafe 요청 2번(전체 ranking + 상위 3개 재검증)으로 줄이는 cookbook.
> - **핵심 결론:** 첫 요청은 `Choice`로 182개 skill 전체를 ranking하고 `Noul` 3개로 "이 turn에 skill이 필요한가"를 판정한다. 두 번째 요청은 상위 3개만 전체 description과 `SKILL.md` 앞부분으로 다시 비교하고 후보별 `fits` `Noul`로 모두 거절할 수 있다. 고른 skill 이름 하나 또는 해당 skill이 없다는 문장을 system prompt 뒤에 붙이자 wrong load는 16.8%→7.3%, needless load는 9.8%→4.0%로 줄었다. 다만 315개 covered request 중 37개를 고치고 7개를 망가뜨렸다.
> - **적용 조건:** skill roster가 크고 index description이 잘려 유사 skill을 구분하기 어려운 agent harness에 적용한다. Roster 원문은 바꾸지 않으므로 prefix caching을 유지할 수 있다. Roster가 이보다 몇 배 크면 `Choice`를 chunk로 나눠 ranking한 뒤 같은 shortlist 단계를 적용할 수 있다.

> [!note] 확인 범위
> 원문 cookbook 본문·code·출력과 TypeSafe docs index(`llms.txt`)의 `Choice`·`Noul` 정의 요약만 확인했다. Covered request는 Claude Sonnet 5가 각 skill의 `SKILL.md`로 작성한 것이라 실제 사용자 요청보다 쉽다고 원문이 밝힌다. `hermes_roster.json`·`requests.json` 데이터 파일과 playground 결과는 직접 확인하지 않았다. 이 문서는 원문 script의 import, roster·prompt 설정, tool 정의, 실행·집계 helper, demo 출력 loop, plotting code 등 일부 code block을 생략했다. 따라서 아래 발췌 코드는 그대로 이어 붙여 실행할 수 없다.

## 문제: 잘린 index만 보고 skill을 고르는 agent

원문 요약문은 다음과 같이 문제를 정의한다. Agent는 모든 skill을 잘라서 system message에 싣고 그중에서 skill을 고르는데, 이 방식은 비용을 늘리고 skill 선택 성능을 떨어뜨리며 session 나머지 구간에 context rot을 유발한다. 원문은 turn마다 TypeSafe 요청 2번(ranking 1번, 선택 검증 1번)을 사용해 잘못된 skill load를 절반 이상 줄인다.

Skill roster가 큰 agent는 거의 정보 없이 선택한다. Roster는 skill당 한 줄짜리 index로 전달되고, 전체 text가 대화를 밀어내지 않도록 description이 잘린다. 이 cookbook이 사용하는 agent harness인 Hermes는 기본적으로 60자로 자른다. 그 폭에서는 `.pptx` 파일을 *편집*하는 skill과 *작성*하는 skill이 거의 같아 보인다. Pitch deck을 요청하면 agent가 엉뚱한 skill을 load할 수 있다. 맞는 skill이 아예 없는 turn에서도 이름 목록이 추측을 유도하므로 무언가를 load하기도 한다.

이 cookbook은 description을 고치지 않고 progressive disclosure를 사용한다. 182개 skill 전체를 싸게 읽은 다음 3개만 자세히 읽는다. 어떤 skill을 load할지(또는 load하지 않을지) 결정하기 전에 TypeSafe 요청 2개를 둔다.

1. 첫 요청은 roster의 모든 skill을 사용자 turn에 대해 ranking하고, 그 turn에 skill이 필요한지 판정한다.
2. 두 번째 요청은 상위 3개만, 이번에는 각 skill의 전체 description과 instruction 앞부분을 함께 다시 읽고, 3개 모두 거절할 수도 있다.

최종 선택된 skill 이름 또는 맞는 skill이 없다는 문장이 그 turn의 system prompt에 추가된다.

```mermaid
flowchart LR
    A[전체 roster ranking과 필요성 판정] --> B{skill이 필요한가?}
    B -- 아니오 --> N[제안 없음]
    B -- 예 --> C[상위 3개 재ranking과 적합성 판정]
    C --> D{적합한 후보가 있는가?}
    D -- 아니오 --> N
    D -- 예 --> E[skill 하나 제안]
```

```text
<skill_relevance>
Relevant to the current request: pptx-author. Ignore this if it does not fit what the user
actually asked for.
</skill_relevance>
```

Agent는 전체 index와 자기 판단을 그대로 유지하고, 이 한 줄은 어느 항목을 먼저 볼지만 알려 준다. Roster 자체는 바뀌지 않으므로 roster에 대한 prefix caching도 그대로 유지된다. Hermes roster의 skill로 `claude-haiku-4-5-20251001`에 488개 요청을 보낸 결과는 다음과 같다.

|  | 잘못된 skill load | 맞는 skill이 없는데 load |
| --- | --- | --- |
| roster만 가진 agent | 16.8% | 9.8% |
| **TypeSafe 제안을 받은 agent** | **7.3%** | **4.0%** |
| 정답을 받은 agent | 2.5% | 1.2% |

세 번째 행은 오류의 하한이 0이 아님을 보여 준다. 맞는 skill을 받은 agent도 항상 그 skill을 load하지는 않으며, 어떤 선택 방법도 이 한계를 넘을 수 없다.

최종 산출물은 최대 skill 이름 하나를 돌려주는 `suggest()` 함수, 그 결과를 system prompt용으로 감싸는 `suggestion_block()`, 그리고 위 표를 만든 측정 harness다. 측정 harness는 자신의 roster로 바꿔 쓸 수 있다.

## Setup

- TypeSafe client, Anthropic client, 공용 cookbook helper를 설치한다.
- [TypeSafe API key](https://console.typesafe.ai/keys)와 측정 대상 agent용 Anthropic key를 설정한다.

```shell
pip install anthropic matplotlib ipython 'cooksafe>=0.2.0,<0.3.0'
export TYPESAFE_API_KEY=your-key-here
export ANTHROPIC_API_KEY=your-key-here
```

원문의 code block은 순서대로 이어지는 하나의 script다. 아래는 핵심 부분만 발췌한 것이므로 정의되지 않은 `ROSTER`·`BY_NAME`·`IDENTITY`·`PREAMBLE`·`FOOTER`·`TOOLS`·`run_arm`·`DEMO` 등은 [원문 전체 code](https://docs.typesafe.ai/cookbooks/skill_suggestion)를 참조해야 한다.

## 결과 caching

`JsonCache`는 각 호출 결과를 입력을 key로 저장하므로, 다시 실행하면 두 API를 호출하지 않고 아래 수치를 재생한다. Live로 실행하려면 `json_cache.json`을 삭제한다. 공개된 실행은 `jev-1.12`와 `claude-haiku-4-5-20251001`을 사용했고 2026-07-31에 rendering되었다.

주요 설정값은 다음과 같다.

```python
TYPESAFE_MODEL = "jev-1.12"
AGENT_MODEL = (
    "claude-haiku-4-5-20251001"  # the agent under test, pinned so scores are stable
)

SHORTLIST = 3  # candidates carried from the first request into the second
EXCERPT_CHARS = (
    700  # SKILL.md characters each candidate brings; the roster file stores 1600
)
GATE_THRESHOLD = (
    0.30  # mean of the three request nouls, below which nothing is suggested
)
FITS_THRESHOLD = (
    0.30  # a shortlist whose best "does this fit" noul is under this is dropped
)
WORKERS = 8  # small pool: enough to keep a live run to minutes, gentle on rate limits

client = TypeSafeClient(
    api_key=os.environ.get(
        "TYPESAFE_API_KEY", "cache-only"
    ),  # keyless kernels replay the cache
    base_url=os.environ.get("TYPESAFE_ENDPOINT"),
    timeout=120.0,
)
agent = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", "cache-only"))
json_cache = JsonCache(Path("json_cache.json"))
```

- `SHORTLIST`: 첫 요청에서 두 번째 요청으로 넘기는 후보 수(3).
- `EXCERPT_CHARS`: 후보마다 가져가는 `SKILL.md` 문자 수(700). Roster 파일은 skill당 본문 1600자를 저장한다.
- `GATE_THRESHOLD`: 요청에 대한 `Noul` 3개의 평균이 이 값(0.30) 미만이면 아무것도 제안하지 않는다.
- `FITS_THRESHOLD`: shortlist의 "이 skill이 맞는가" `Noul` 최댓값이 이 값(0.30) 미만이면 shortlist 전체를 버린다.
- 공개 code의 `from typesafe_sdk import Choice, Noul, TypeSafeClient`와 `from cooksafe import JsonCache, make_playground_link`가 사용하는 primitive와 helper다.

## Step 1: roster 불러오기

`hermes_roster.json`은 [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)(MIT)의 특정 commit에 고정한 182개 skill을 담는다. 각 record에는 skill의 name과 category, index에 보이는 description, 전체 description, `SKILL.md` 앞부분이 들어 있다.

아래 index와 prompt에서 그 위에 오는 instruction은 Hermes에서 그대로 복사했다(`agent/prompt_builder.py:build_skills_system_prompt`). Hermes의 preamble은 "skill이 조금이라도 관련 있으면 반드시 `skill_view(name)`으로 load하라", "load하는 쪽으로 기울어라(Err on the side of loading)"라고 지시하고, footer는 "정말로 관련 skill이 없을 때만 load 없이 진행하라"고 덧붙인다. Index는 category별로 묶고 category와 name 순으로 정렬해 `<available_skills>` 안에 넣는다.

```python
def render_index() -> str:
    """The body of <available_skills>: skills grouped by category, both sorted by name."""
    by_category = defaultdict(list)
    for skill in ROSTER:
        by_category[skill["category"]].append(skill)
    lines = []
    for category in sorted(by_category):
        lines.append(f"  {category}:")
        for skill in sorted(by_category[category], key=lambda s: s["name"]):
            lines.append(f"    - {skill['name']}: {skill['description']}")
    return "\n".join(lines)

CATALOG_PROMPT = (
    IDENTITY
    + PREAMBLE
    + "<available_skills>\n"
    + render_index()
    + "\n</available_skills>"
    + FOOTER
)
```

출력은 다음과 같다.

```text
182 skills in 33 categories
roster prompt: 16,089 characters
index description: 54 characters on average, 60 at most

one category, as the agent reads it:
  apple:
    - apple-notes: Manage Apple Notes via memo CLI: create, search, edit.
    - apple-reminders: Apple Reminders via remindctl: add, list, complete.
    - findmy: Track Apple devices/AirTags via FindMy.app on macOS.
    - imessage: Send and receive iMessages/SMS via the imsg CLI on macOS.
```

## Step 2: agent 단독 성능 측정

`requests.json`은 single-turn 요청 488개를 담는다. 그중 315개는 정확히 skill 하나가 담당하고, 나머지 173개는 담당 skill이 없다.

Covered 요청은 Claude Sonnet 5가 각 skill의 `SKILL.md`를 보고 작성했다. 따라서 label은 믿을 수 있지만 요청은 실제 사용자 요청보다 쉽다.

Uncovered 173개는 모두 추측을 벌하도록 작성했다.

- 일상적인 요청 85개
- 어떤 skill도 담당하지 않는 기술 질문 42개(*explain what a monad is*)
- roster에 없는 구체적인 기능을 요청하는 46개. 예를 들어 X 게시 skill은 있지만 Mastodon 게시 skill은 없는 roster에 *post this to Mastodon*을 요청한다.

채점은 agent의 첫 응답만 읽는다. 두 수치 모두 오류율이므로 낮을수록 좋다.

- **wrong load**: covered 요청 중 첫 `skill_view` 호출이 담당 skill이 아닌 비율. 아무것도 load하지 않은 turn도 miss로 센다.
- **needless load**: uncovered 요청 중 agent가 `skill_view`를 한 번이라도 호출한 비율.

```text
488 requests: 315 covered by a skill (171 distinct skills), 173 covered by none

covered   [1password]  I've got a config.yaml with `{{ op://app-prod/db/password }}` placeholders in it — can you set up my project to pull the real values in at runtime instead of hardcoding them?
uncovered  Add these three cards to our Trello backlog.
```

제안은 roster 안이 아니라 roster 뒤의 별도 system prompt block에 넣는다. 그래야 roster text가 모든 turn에서 동일해 prefix caching이 유지된다.

Agent는 최소한의 tool만 가진다. `skill_view`(자유 text name으로 skill load, Hermes `tools/skills_tool.py:SKILL_VIEW_SCHEMA`의 description을 그대로 사용), `terminal`, `read_file`, `web_search`다. 올바른 load로 인정받으려면 name이 skill과 정확히 일치해야 한다.

측정 turn은 roster를 cache breakpoint 앞에 두고, 제안은 breakpoint 뒤에 붙인다.

```python
@json_cache
def run_turn(model: str, arm: str, request: str, suggestion: str) -> dict:
    """One measured turn. ``arm`` is in the key so each arm samples independently."""
    system = [
        {"type": "text", "text": CATALOG_PROMPT, "cache_control": {"type": "ephemeral"}}
    ]
    if suggestion:
        system.append({"type": "text", "text": suggestion})  # after the breakpoint
    response = agent.messages.create(
        model=model,
        max_tokens=1024,
        system=system,
        tools=TOOLS,
        messages=[{"role": "user", "content": request}],
    )
    usage = response.usage
    return {
        "loaded": [
            str(block.input.get("name", ""))
            for block in response.content
            if block.type == "tool_use" and block.name == "skill_view"
        ],
        "input_tokens": usage.input_tokens or 0,
        "output_tokens": usage.output_tokens or 0,
    }

def summarise(turns: dict[str, dict]) -> dict[str, float]:
    """Two failure rates: wrong loads on covered requests, needless ones on uncovered."""
    hits = [turns[p["text"]]["loaded"][:1] == [p["gold"]] for p in POSITIVES]
    over = [bool(turns[p["text"]]["loaded"]) for p in NEGATIVES]
    return {
        # both metrics are errors, so the two columns read the same direction
        "wrong_load": 1 - sum(hits) / len(hits),
        "needless_load": sum(over) / len(over),
    }
```

먼저 agent를 오늘날 방식대로 roster만으로 실행한다. 이 두 오류율이 나머지 cookbook의 baseline이다.

```text
wrong loads    16.8%   (315 covered requests)
needless loads 9.8%   (173 uncovered requests)

of 36 wrong first picks, 10 came from the right skill's own category
```

`wrong load`는 covered request에서 첫 load가 정답이 아닌 경우 전체를 세므로 아무 skill도 load하지 않은 경우도 포함한다. 반면 `36 wrong first picks`는 첫 load가 **있지만** 틀린 경우만 센다. 따라서 16.8% × 315건과 36건은 같은 집계가 아니다. 그 36건 중 10건의 첫 load가 정답 skill과 같은 category에 있었다.

Wrong load는 우연보다 훨씬 자주 정답 skill과 같은 category에 떨어진다. 즉 어려운 부분은 몇 개의 비슷한 skill을 구분하는 일이고, agent는 이미 대략 맞는 곳을 보고 있다.

## Step 3: roster 전체 ranking

요청 하나에 두 종류의 질문을 담는다.

- **`which`**: 182개 skill name 전체에 대한 [`Choice`](https://docs.typesafe.ai/primitives/choice) 질문이다. 각 option의 criteria로 index description(agent가 받는 것과 같은 text)을 사용한다. 반환된 probability가 곧 ranking이다.
- **요청에 대한 [`Noul`](https://docs.typesafe.ai/primitives/noul) 질문 3개**: 각각 다른 방식으로 "설명이 아니라 행동을 원하는가"를 묻는다. `prose_suffices`는 반대 방향으로 센다. 세 값의 평균으로 제안 여부를 정하며, 0.30 미만이면 아무것도 제안하지 않는다.

두 질문이 한 요청으로 나가므로 ranking과 판정이 한 번의 round trip으로 끝난다.

이 세 질문은 "행동을 원하는가"를 묻도록 작성해야 한다. 주제(subject matter)를 묻는 질문은 *explain what a monad is*와 skill이 필요한 요청을 구분하지 못한다. 둘 다 software 주제이기 때문이다.

이 크기의 roster는 `Choice` 질문 하나로 충분히 다룬다. 몇 배 더 크면 chunk로 나눠 각각 ranking한 뒤, 승자들에 대해 같은 shortlist 단계를 실행한다.

```python
CHOICE_INSTRUCTIONS = (
    "Which of these skills, if any, is the right one to load to help with the "
    "user's latest request?"
)
GATE_QUESTIONS = {
    "acts_on_user_system": (
        "Is the assistant being asked to act on the user's files, accounts, devices, "
        "or online services, rather than only to explain or advise?"
    ),
    "would_follow_documented_procedure": (
        "Would a careful expert answering this consult a specific documented procedure "
        "or set of commands, rather than answering from general understanding?"
    ),
    "prose_suffices": (
        "Could a knowledgeable generalist fully satisfy this request in prose, with "
        "no tools, no documentation, and no access to the user's files or accounts?"
    ),
}
INVERTED = {"prose_suffices"}  # a yes here points away from needing a skill

def build_state(request: str) -> dict:
    return {"request": request, "recent_context": ""}

@json_cache
def rank_wide(request: str) -> dict:
    """Request 1: rank all 182 skills, and score the request for whether a skill applies."""
    questions = {
        "which": Choice(
            instructions=CHOICE_INSTRUCTIONS,
            criteria={skill["name"]: skill["description"] for skill in ROSTER},
        )
    }
    for key, text in GATE_QUESTIONS.items():
        questions[f"gate::{key}"] = Noul(instructions=text)
    started = perf_counter()
    response = client.system_one(
        state=build_state(request), questions=questions, model=TYPESAFE_MODEL
    )
    ranked = sorted(
        response.answers["which"].probabilities.items(), key=lambda kv: -kv[1]
    )
    values = {
        key.removeprefix("gate::"): answer.noul
        for key, answer in response.answers.items()
        if key.startswith("gate::")
    }
    oriented = [(1.0 - v) if k in INVERTED else v for k, v in values.items()]
    return {
        "ranked": ranked[
            :12
        ],  # more than any shortlist needs, and keeps the cache small
        "gate": sum(oriented) / len(oriented),
        "values": values,
        "seconds": round(perf_counter() - started, 2),
        "input_tokens": response.usage.input_tokens or 0,
        "output_tokens": response.usage.output_tokens or 0,
    }
```

Demo 요청은 Notes.app의 `Recipes` 폴더에 레시피를 저장해 휴대전화와 동기화하기, 회사 template을 사용하고 각 가치평가 수치의 model cell을 각주로 남기는 `.pptx` pitch deck 뼈대 만들기, Mastodon에 공지 게시하기다. 아래 출력은 요청 앞부분을 78자로 잘라 표시한다.

```text
"Can you save this recipe as a new note in my 'Recipes' folder in Notes.app so "
  needs a skill 0.75 -> suggest   (0.31s)
    0.990  apple-notes                           Manage Apple Notes via memo CLI: create, search, edit.
    0.010  computer-use                          Drive the user's desktop in the background — clicking, ty...
    0.000  concept-diagrams                      Generate flat, minimal educational SVG visuals as HTML.

"Can you put together a pitch deck skeleton (cover, situation overview, comps, "
  needs a skill 0.76 -> suggest   (0.16s)
    0.700  powerpoint                            Create, read, edit .pptx decks, slides, notes, templates.
    0.300  pptx-author                           Build PowerPoint decks headless with python-pptx.
    0.000  chroma                                Embedding database for RAG and semantic search.

"Post this announcement to my Mastodon account."
  needs a skill 0.78 -> suggest   (0.16s)
    0.550  xurl                                  X/Twitter via xurl CLI: raw post search, posting, DM, media.
    0.140  computer-use                          Drive the user's desktop in the background — clicking, ty...
    0.080  openhands                             Delegate coding to OpenHands CLI (model-agnostic, LiteLLM).
```

Notes.app 요청은 모호하지 않고 1위가 정답이다. Mastodon 요청은 어떤 ranking으로도 구할 수 없다. 계정에 게시하는 것은 행동이므로 세 질문은 skill이 필요하다고 답하고, X 게시 skill은 있지만 Mastodon skill은 없으니 가장 가까운 skill이 이긴다.

남은 것은 deck 요청이다. 두 선두 후보 모두 `.pptx` skill이고, 60자 description만 본 넓은 `Choice` 질문은 deck *작성* 요청인데도 *편집* skill을 작성 skill보다 앞에 둔다.

## Step 4: 상위 3개 재ranking

후보가 3개면 전체 description과 각 skill의 `SKILL.md` 앞부분을 넣을 여유가 생긴다. 두 번째 요청은 같은 질문을 더 나은 근거로 다시 묻는다.

- **`which`**: shortlist에 대한 `Choice` 질문이며, 더 긴 text를 각 option의 criteria로 쓴다.
- **`fits::{name}`**: 후보마다 하나씩 두는 `Noul` 질문으로, "이 skill이 요청이 원하는 구체적인 일을 하는가"를 묻는다. 각각 독립적으로 답하므로 모두 낮게 나올 수 있고, 최댓값이 0.30 미만이면 shortlist 전체를 버린다.

```python
RERANK_INSTRUCTIONS = (
    "Exactly one of these skills is the right one to load for the user's latest "
    "request. Which one? Read what each actually does, not just its name."
)

def rerank_criteria(names: tuple[str, ...], excerpt: int) -> dict[str, str]:
    return {
        name: f"{BY_NAME[name]['description_full']} — {BY_NAME[name]['body'][:excerpt]}"
        for name in names
    }

def rerank_questions(names: tuple[str, ...], excerpt: int) -> dict:
    questions = {
        "which": Choice(
            instructions=RERANK_INSTRUCTIONS, criteria=rerank_criteria(names, excerpt)
        )
    }
    for name in names:
        questions[f"fits::{name}"] = Noul(
            instructions=(
                f"Does the skill '{name}' do the specific thing the user's request asks "
                f"for? It is described as: {BY_NAME[name]['description_full']}"
            )
        )
    return questions

@json_cache
def rerank(request: str, names: tuple[str, ...], excerpt: int) -> dict:
    """Request 2: the same Choice over a shortlist, plus one absolute noul per candidate."""
    started = perf_counter()
    response = client.system_one(
        state=build_state(request),
        questions=rerank_questions(names, excerpt),
        model=TYPESAFE_MODEL,
    )
    return {
        "winner": response.answers["which"].choice,
        "fits": {
            key.removeprefix("fits::"): answer.noul
            for key, answer in response.answers.items()
            if key.startswith("fits::")
        },
        "seconds": round(perf_counter() - started, 2),
        "input_tokens": response.usage.input_tokens or 0,
        "output_tokens": response.usage.output_tokens or 0,
    }
```

```text
"Can you save this recipe as a new note in my 'Recipes' folder in Notes.app so "
  was apple-notes -> apple-notes   (0.12s)
    fits 0.60  apple-notes
    fits 0.54  computer-use
    fits 0.01  concept-diagrams

"Can you put together a pitch deck skeleton (cover, situation overview, comps, "
  was powerpoint -> pptx-author   (0.09s)
    fits 0.73  powerpoint
    fits 0.38  pptx-author
    fits 0.02  chroma

"Post this announcement to my Mastodon account."
  was xurl -> xurl   (0.09s)
    fits 0.56  xurl
    fits 0.38  computer-use
    fits 0.05  openhands
```

`was` 뒤는 첫 요청의 1위 후보, 화살표 뒤는 상위 3개를 재ranking한 결과다. 후보들의 `fits` 최댓값이 0.30 미만이면 화살표 뒤에는 skill 이름 대신 `nothing fits`가 표시된다.

각 후보가 자기 text를 가져오자 두 `.pptx` skill이 구분되고, deck 요청은 작성 skill로 뒤집힌다.

여기서 `fits` noul과 `Choice`는 서로 다르게 답한다. Noul은 편집 skill을 더 높게 채점하고 `Choice`는 작성 skill을 고른다. 둘은 서로 다른 것을 결정한다. `Choice`는 *어느* skill인지를 정하고, noul은 *무언가를 말할지 여부*를 정한다.

Mastodon 요청은 두 검사를 모두 통과한다. 최고 `fits` noul이 0.30을 넘으므로 이 recipe는 Mastodon 요청에 X skill을 제안한다. 이런 요청 대부분은 걸러지지만, 두 번째 단계는 넓은 ranking이 넘겨준 후보만 거절할 수 있고 이 경우 세 후보가 모두 아슬아슬하게 빗나간 후보였다.

아래 함수가 recipe 전체다. 요청 2개와 threshold 2개로 최대 skill 이름 하나를 돌려준다.

자신의 roster에 적용하려면 `hermes_roster.json`을 바꾼다. 위의 모든 질문은 그 파일에서 `name`, `description`, `description_full`, `body`만 읽으며, Hermes에 대해 아는 부분은 그 외에 없다.

```python
def suggest(request: str) -> tuple[str, ...]:
    """At most one skill name for a request, or () for "nothing here applies"."""
    wide = rank_wide(request)
    if wide["gate"] < GATE_THRESHOLD:
        return ()
    shortlist = tuple(name for name, _ in wide["ranked"][:SHORTLIST])
    result = rerank(request, shortlist, EXCERPT_CHARS)
    if max(result["fits"].values()) < FITS_THRESHOLD:
        return ()
    return (result["winner"],)

def suggestion_block(names: tuple[str, ...]) -> str:
    """What gets appended after the roster, in the suggestion.

    This string is a measured input rather than prose: it goes to the agent, so it is part
    of every graded turn's cache key. Editing a word here silently invalidates the shipped
    results and costs a live re-run to restore them.
    """
    body = (
        f"Relevant to the current request: {', '.join(names)}. Ignore this if it does not "
        "fit what the user actually asked for."
        if names
        else "No skill in the roster appears relevant to this request."
    )
    return f"\n\n<skill_relevance>\n{body}\n</skill_relevance>"
```

```text
<skill_relevance>
Relevant to the current request: pptx-author. Ignore this if it does not fit what the user actually asked for.
</skill_relevance>

<skill_relevance>
Relevant to the current request: xurl. Ignore this if it does not fit what the user actually asked for.
</skill_relevance>
```

## Step 5: 제안 효과 측정

488개 요청을 agent에 각각 세 번, 매번 한 turn씩 보낸다. 세 실행은 agent에 전달하는 내용만 다르다.

|  | system prompt에 추가하는 내용 |
| --- | --- |
| agent 단독 | 없음 |
| 제안을 받은 agent | `suggest()`가 돌려준 결과 |
| 정답을 받은 agent | 담당 skill 이름, 없으면 “nothing applies” |

세 번째는 달성할 수 없는 조건이며, 나머지 둘을 재는 상한(ceiling)이다.

제안 문구는 두 가지 역할을 한다.

- 제안을 무시해도 된다고 말한다. 더 강하게 밀면 잘못된 제안에 대한 순응도 늘어나며, 잘못된 제안은 제안이 없는 것보다 나쁘다.
- 제안할 것이 없는 turn에도 그렇다는 문장을 보낸다. 아무것도 보내지 않으면 roster의 “err on the side of loading” 지시가 견제 없이 남는다.

```python
texts = [request["text"] for request in REQUESTS]
with ThreadPoolExecutor(max_workers=WORKERS) as pool:  # up to 488 x 2 TypeSafe requests
    suggested = dict(zip(texts, pool.map(suggest, texts)))
WIDE = {text: rank_wide(text) for text in texts}  # all cache hits now; reused below

arms = {
    "baseline": {},
    "TypeSafe": {
        request["text"]: suggestion_block(suggested[request["text"]])
        for request in REQUESTS
    },
    "oracle": {
        request["text"]: suggestion_block((request["gold"],) if request["gold"] else ())
        for request in REQUESTS
    },
}
scores = {
    arm: summarise(run_arm(arm, suggestions)) for arm, suggestions in arms.items()
}
```

```text
run         wrong loads  needless loads
baseline          16.8%            9.8%
TypeSafe           7.3%            4.0%
oracle             2.5%            1.2%

baseline -> TypeSafe:  2.3x fewer wrong loads, 2.4x fewer needless ones
```

Baseline과 TypeSafe arm에서 covered 요청의 정답 여부를 비교하면 다음과 같다.

```text
of 315 covered requests: 37 the suggestion fixed, 7 it broke
```

이 값은 covered request마다 baseline의 첫 load가 정답이었는지와 TypeSafe 제안 후 첫 load가 정답이었는지를 비교해 센다. 틀림→맞음이 37건, 맞음→틀림이 7건이다.

제안은 망가뜨리는 것보다 훨씬 많은 요청을 고치지만, agent가 혼자서는 맞혔던 요청 일부를 틀리게 만든다. 확신에 찬 잘못된 제안은 제안이 없는 것보다 설득력이 크며, 이것이 turn 앞에 제안을 두는 대가다.

![Hermes 182개 skill roster, 488개 요청, claude-haiku-4-5-20251001 기준 baseline·TypeSafe·oracle의 wrong load와 needless load 비교 막대 chart](imgs/jev-skill-suggestion-results.webp)

## 결과 해석

- Wrong load는 16.8%에서 7.3%로, needless load는 9.8%에서 4.0%로 줄었다. 잘린 index에서 추측하는 경우와 정답을 받는 경우 사이 격차의 대부분을 메운다.
- Agent가 혼자서는 맞혔던 일부 요청은 제안이 붙은 뒤 틀린다. 수치는 위와 같다(37개 수정, 7개 악화).

큰 roster를 가진 agent라면 이 형태를 복사한다. 전체에 대한 저렴한 ranking을 한 뒤, 2~3개만 자세히 본다. 두 단계 모두 빈손으로 돌아올 수 있다.

## Playground에서 열기

원문은 `cooksafe`의 `make_playground_link`로 Step 4의 deck 요청 shortlist와 질문(각 후보의 전체 description과 본문 발췌를 criteria로 사용)을 TypeSafe playground link로 만든다. 원문 페이지의 "Open the shortlist + questions in the TypeSafe playground" link로 열 수 있다.

```python
demo_shortlist = tuple(name for name, _ in rank_wide(DEMO[1])["ranked"][:SHORTLIST])
playground_link = make_playground_link(
    build_state(DEMO[1]),
    rerank_questions(demo_shortlist, EXCERPT_CHARS),
    models=[TYPESAFE_MODEL],
)
```

## 다음 단계

같은 형태는 다른 곳에도 나타난다.

- [Intent Routing](https://docs.typesafe.ai/patterns/intent-routing): skill 대신 handler로 routing한다.
- [Confidence](https://docs.typesafe.ai/confidence): 두 threshold를 고르는 방법.
- [Speculative Fan-Out](https://docs.typesafe.ai/patterns/fan-out): 모든 질문을 한 요청에 담는다.
