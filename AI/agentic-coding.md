# Agentic Coding

- <https://en.wikipedia.org/wiki/Vibe_coding>
- [[agents]]
- [[mcp]]
- [[skills]]

## 실천방법

> 제작사별 모델마다 프롬프팅 방식에 차이가 있고, 신규모델이 나올 때마다 달라지므로 Learn & Unlearn 중요

- [[#AGENTS.md|커스텀 룰]] 사용
  - 커스텀 룰은 지속적으로 개선
  - 하위 디렉토리에서 추가 규칙이 필요하다면 디렉토리별 커스텀 룰 사용
  - 그러나 코딩 에이전트들은 커스텀 룰을 제대로 따르지 않는 경우도 많기 때문에 중요한 지시사항이라면 프롬프트에 포함
- 한 세션을 불필요하게 길게 유지하지 않음
- 명확한 요구사항 전달, 활용할 기존 코드베이스 참조 제공
  - > Claude Code의 성공률은 특히 첫 시도에서 더 구체적인 지침을 제공할 때 크게 향상됩니다
- 작업을 시작하기 전 모델에게 아이디어를 구상하거나 계획을 세우도록 요청 (plan mode)
  - 아이디어, 계획을 피드백 하면서 방향을 맞춤
  - 계획을 세우기에 context 불충분 한 경우 재질문 하도록 프롬프트 (대부분의 agent plan mode 내장기능임)
  - 계획의 적용범위가 부족하다고 생각될 때는 "추가로 고려해야 할 사항"이 있는지 역질문
  - 계획은 대형 모델(claude opus ...)로 진행하고, 코드 작성은 일반 모델(claude sonnet ...)으로 진행하는 것도 방법
  - 계획이 어느정도 정리되면 파일로 저장하도록 요청하고 본격적인 실행 전 다듬는 작업 진행
  - 에이전트가 Todo 대신 Task를 관리하도록 바뀌고 있음
    - [TODOs Are Done](https://ampcode.com/news/todos-are-done)
    - [We’re turning Todos into Tasks in Claude Code](https://x.com/trq212/status/2014480496013803643)
- 계획을 세웠다면 프롬프트에서 지시를 정확히 수행하도록 요구 (PLAN-TASK file/context 제공)
- 실행 중 원하는 코드 방향이 아니면 계획단계로 돌아 가는 것이 나을 수도 있음 (계획-실행-반복수정실행 사이의 컨텍스트 불일치로 전체 품질 저하)
- 분리할 수 있는 작업이면서 결과만 사용해도 품질 저하가 적은 경우 subagent 사용해서 작업 분리 (context 관리)
- feedback loop (검증 조건, 빌드/테스트가 작동할 때 까지 코드를 수정해줘)
- 각 단계가 끝날 때 커밋 요청, git-hooks를 섞어 쓰면 타입오류, lint, 테스트 ... 적용할 수 있음
- 여러 모델을 섞어 구현-리뷰 교차실행
- 모델별로 차이는 있으나 context window 사용량이 40~50% 초과할 때부터 품질 저하 발생할 수 있음 (opus-4.5, gpt-5.2 이후 모델은 품질 저하 개선됨)
- AI에게는 오히려 코드 중간중간의 주석이 도움이 될 때가 있음 (why, what, how 모두)

## Prompt/Context Engineering

### claude

refs

- [[AI/agentic-coding/claude-best-practices-for-prompt-engineering|claude-best-practices-for-prompt-engineering]]
- [[AI/agentic-coding/claude-model-and-effort-level-in-claude-code|Claude Code에서 Model과 Effort 구분하기]]
- <https://docs.anthropic.com/ko/docs/build-with-claude/prompt-engineering/overview>
- <https://claude.com/resources/tutorials/get-the-most-from-claude-opus-4-6>
- [Claude Code 구축에서 얻은 교훈: 프롬프트 캐싱이 전부임 (x.com/trq212)](https://news.hada.io/topic?id=26835)
- <https://claude.com/blog/best-practices-for-using-claude-opus-4-7-with-claude-code>
- <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices>
- [[AI/agentic-coding/the-new-rules-of-context-engineering-for-claude-5-generation-models|the-new-rules-of-context-engineering-for-claude-5-generation-models]]
- [[AI/agentic-coding/claude-code-prompt-caching|Claude Code 프롬프트 캐싱]]
- [[AI/agentic-coding/claude-api-prompt-caching|Claude API 프롬프트 캐싱]]
- [[AI/agentic-coding/claude-change-effort-mid-conversation|Claude 대화 중 Effort 변경과 프롬프트 캐싱]]
- [[AI/agentic-coding/maximizing-the-value-of-your-claude-code-sessions|Claude Code 세션의 토큰 효율 극대화]]
- [[AI/agentic-coding/rethinking-claude-code-best-practices|장시간 실행하는 Claude Code 세션의 권한과 검증 설계]]
- [[AI/agentic-coding/getting-the-most-out-of-opus-5-6|Opus 5.6에 큰 작업을 맡기고 검증량 조절하기]]

### codex

refs

- <https://developers.openai.com/api/docs/guides/latest-model>
- <https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide>
- [[AI/agentic-coding/gpt-5.5-프롬프트-가이드|gpt-5.5-프롬프트-가이드]]
- [[AI/agentic-coding/openai-api-prompt-caching|OpenAI API 프롬프트 캐싱]]
- [[AI/agentic-coding/openai-change-reasoning-mid-conversation|OpenAI 대화 중 Reasoning Effort 변경과 프롬프트 캐싱]]

### AGENTS.md

- <https://agents.md/>
- [Improve your AI code output with AGENTS.md](https://www.builder.io/blog/agents-md)
- <https://www.claude.com/blog/using-claude-md-files>
- <https://www.humanlayer.dev/blog/writing-a-good-claude-md>
- <https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/>
- [Stop Using /init for AGENTS.md](https://news.hada.io/topic?id=26972)
- [[AI/agentic-coding/your-agentsmd-is-a-neural-net|AGENTS.md는 신경망처럼 훈련해야 한다]]

> 커스텀 룰, 프로젝트 메모리

목적:

- 지속적인 컨텍스트 제공: 코드베이스 구조, 코딩 표준, 선호 워크플로우를 모델에게 알려줌
- 반복 작업 감소, 컨텍스트 절약: 모든 대화의 시작마다 프로젝트 기본 정보를 설명하지 않아도 됨 또는 불필요한 탐색을 방지한다 (탐색을 위한 도구 출력도 모두 컨텍스트에 포함됨)

### 문서 관리

- [[AI/agentic-coding/openai-harness-engineering|하네스 엔지니어링: 에이전트 우선 개발 환경 설계]]
- [세션 기록을 기억하는건 에이전트에 유용하지 않음 (12gramsofcarbon.com)](https://news.hada.io/topic?id=31112)
- [[AI/agentic-coding/ai-agent-artifact-lifecycle|AI 에이전트 산출물의 문서 수명주기]]
- [[AI/agentic-coding/deepseek-harness-document-management|DeepSeek Harness의 문서 관리 방식]]

### Articles

- <https://github.com/davidkimai/Context-Engineering>
- [The Prompt Engineering Playbook for Programmers](https://addyo.substack.com/p/the-prompt-engineering-playbook-for)
- [바이브 코딩에는 컨텍스트 엔지니어링이 필요하다](https://blogbyash.com/translation/vibe-coding-needs-context-engineering/)
- <https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html>
- <https://www.dbreunig.com/2025/06/26/how-to-fix-your-context.html>
- [컨텍스트 변질: 입력 토큰이 많아질수록 LLM 성능이 어떻게 변하는가 (research.trychroma.com)](https://news.hada.io/topic?id=22013)
- [복잡한 코드베이스에서 AI를 제대로 작동하게 만드는 법; "research, plan, implement" workflow](https://news.hada.io/topic?id=23257)
  - [No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer](https://www.youtube.com/watch?v=rmvDxxNubIg)
  - <https://github.com/ai-that-works/ai-that-works/tree/main/2025-08-05-advanced-context-engineering-for-coding-agents>
- <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- <https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering>
- [[AI/agentic-coding/prewalk|Prewalk: 계획이 아니라 궤적을 넘기기]]
- [[AI/agentic-coding/how-coding-agents-read-your-code|코딩 에이전트는 코드를 어떻게 읽는가]]
- [[AI/agentic-coding/prompt-caching-in-agents|에이전트에서 프롬프트 캐싱이 작동하는 방식]]
- [[AI/agentic-coding/claude-code-plan-mode|Claude Code의 plan 모드를 더 이상 사용하지 않는 방법]]
- [[AI/agentic-coding/how-compaction-works-in-pi|Pi의 Compaction 작동 방식]]
- [[AI/agentic-coding/claude-code-large-codebases|대규모 코드베이스에서 Claude Code를 운영하는 방법]]
- [[AI/agentic-coding/how-to-work-and-compound-with-ai|AI와 일하고 성과를 축적하는 방법]]
- [[AI/agentic-coding/why-senior-developers-fail-to-communicate-their-expertise|시니어 개발자가 전문성을 전달하지 못하는 이유]]

## Spec-Driven Development

- <https://github.com/github/spec-kit>
- <https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html>
  - <https://news.hada.io/topic?id=23776>
- [스펙 주도 개발(SDD): 워터폴의 귀환](https://news.hada.io/topic?id=24400)
- <https://developers.googleblog.com/conductor-introducing-context-driven-development-for-gemini-cli/>
- [AI 에이전트를 위한 좋은 스펙 작성법](https://news.hada.io/topic?id=25949)
- [충분히 상세한 명세는 코드다 (haskellforall.com)](https://news.hada.io/topic?id=27662)

## Harnesses

- [[Tools/agents/what-is-a-harness|Agent harness란 무엇인가]]
- [[Tools/agents/durable-agentharness-design|Durable AgentHarness 설계]]
- [[AI/agentic-coding/software-after-ai|AI 이후의 소프트웨어: 하네스 시대의 개막]]

## Long running agents

- <https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents>
- <https://www.anthropic.com/engineering/building-c-compiler>
- <https://developers.openai.com/blog/skills-shell-tips>
- <https://developers.openai.com/blog/run-long-horizon-tasks-with-codex>
- <https://www.anthropic.com/engineering/harness-design-long-running-apps>
- <https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex>

### Agentic Engineering

- <https://zed.dev/agentic-engineering>
- <https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/>
- <https://github.com/openai/symphony>
- [멀티 에이전트 오케스트레이션은 왜 잘 안 되는가?](https://shalomeir.substack.com/p/multi-agent-orchestration-problems)
- [[AI/agentic-coding/how-openai-codex-team-builds-with-codex|OpenAI Codex 팀이 Codex로 제품을 만드는 방식]]
- [[AI/agentic-coding/why-harness-engineering-is-so-hard|하니스 엔지니어링이 어려운 이유]]
- [[AI/agentic-coding/software-engineering-at-the-tipping-point|전환점에 선 소프트웨어 엔지니어링]]
- [[AI/agentic-coding/design-centered-ai-coding-development-process|설계를 중심으로 한 최근 AI 코딩 개발 프로세스]]
- [[AI/agentic-coding/agentic-coding-bet-on-primitives|에이전틱 코딩 시대에는 primitive에 베팅하라]]
- [[AI/agentic-coding/sub-agents-are-just-wrong|Sub-agent는 그냥 틀렸다]]
- [[AI/agentic-coding/tobi-lutke-ai-agents-better-decisions-future-of-work|Tobi Lütke: AI 에이전트, 더 나은 의사결정, 그리고 일의 미래]]
- [[AI/agentic-coding/complete-guide-to-pstack|pstack 완전 가이드와 코딩은 죽었다 — lauren(@poteto)]]
- [[AI/agentic-coding/building-agents-when-to-fold-subagents-into-your-main-agent-loop|Subagent를 main agent loop로 통합해야 할 때]]

### Loop Engineering

- [에이전트 루프 설계하기 (simonwillison.net)](https://news.hada.io/topic?id=23470)
- <https://ghuntley.com/ralph/>
- [test-coverage-ralph.sh](https://gist.github.com/mattpocock/aaab9c629c733b75398aee9d839d6d5f)
- [[AI/agentic-coding/the-coming-loop|다가오는 루프]]
- [[AI/agentic-coding/the-art-of-loop-engineering|루프 엔지니어링의 미학]]
- [[AI/agentic-coding/getting-started-with-loops|루프 시작하기]]
- [[AI/agentic-coding/the-human-in-the-loop-is-tired|루프 안의 인간은 지쳤다]]
- [[AI/agentic-coding/closing-the-verification-loop|Verification loop 닫기]]
- [[AI/agentic-coding/building-verification-loops-in-claude-code-with-skills|Claude Code skill로 verification loop 만들기]]
- [[AI/agentic-coding/ai-written-unit-tests-debate|AI가 작성하는 unit test 논쟁과 테스트케이스 작성 원칙]]

### 이해(인지) 부채, Code Review

- [이해 부채: LLM이 만든 코드가 남기는 시한폭탄 (codemanship.wordpress.com)](https://news.hada.io/topic?id=23384)
- [AI 시대에 코드 리뷰, 어떻게 해야할까?](https://flowkater.io/posts/2026-03-08-ai-code-review/)
- [코드 리뷰를 없애는 방법 (latent.space)](https://news.hada.io/topic?id=27546)
- [모든 리뷰 단계는 속도를 10배 느리게 만든다 (apenwarr.ca)](https://news.hada.io/topic?id=27608)
- [에이전틱 코드 리뷰 (substack.com/addyo)](https://news.hada.io/topic?id=30571)
- <https://www.geoffreylitt.com/2026/07/02/understanding-is-the-new-bottleneck.html>
- [[AI/agentic-coding/why-software-factories-fail|소프트웨어 팩토리가 실패하는 이유: 하니스만으로는 부족하다]]
- [[AI/agentic-coding/code-review-suggestions|코드리뷰를 위한 제안들]]

### Dark Factory

- [소프트웨어 팩토리와 에이전트 시대의 도래 (factory.strongdm.ai)](https://news.hada.io/topic?id=26493)
- [[AI/agentic-coding/autonomous-software-loop|사람은 첫 삽만 뜬다: 테스트까지 스스로 하는 소프트웨어 루프]]
- [[AI/agentic-coding/solo-software-factory-without-reading-code|코드를 읽지 않고 혼자 25만 줄을 운영하는 소프트웨어 팩토리]]

## Series of articles

### <https://simonwillison.net/tags/ai-assisted-programming/>

### <https://github.com/humanlayer/12-factor-agents>

### [AI 지원 프로그래밍](https://wiki.g15e.com/pages/AI-aided%20programming)

- [AI 지원 프로그래밍을 위한 새 실천법](https://wiki.g15e.com/pages/New%20practices%20for%20AI-aided%20programming)
- [AI 시대의 소스코드 품질](https://wiki.g15e.com/pages/Source%20code%20quality%20in%20the%20AI%20era)
- [에이전트 기반 코딩](https://wiki.g15e.com/pages/Agentic%20coding)

## Refs

- [무신사 X GitHub Copilot은 정말로 우리의 생산성을 높였을까?](https://medium.com/musinsa-tech/de149ad7b7f6)
- [나만의 Visual Studio Code Copilot 지침 만들고 활용하기](https://d2.naver.com/helloworld/6615449)
- [LLM이 실제로 프로그래머의 생산성을 얼마나 향상시키고 있을까?](https://news.hada.io/topic?id=19672)
- [AI Blindspots – AI 코딩 중에 발견한 LLM의 맹점들](https://news.hada.io/topic?id=19859)
- [에이전틱 코딩에서 개발자 역량의 역할](https://news.hada.io/topic?id=20006)
- [Cloudflare가 Claude와 함께 OAuth를 빌드하고 모든 프롬프트를 공개함](https://news.hada.io/topic?id=21256)
- [Here’s how I use LLMs to help me write code](https://simonwillison.net/2025/Mar/11/using-llms-for-code/)
- [Accelerating Large-Scale Test Migration with LLMs](https://medium.com/airbnb-engineering/accelerating-large-scale-test-migration-with-llms-9565c208023b)
- [AI 시대의 새로운 개발자 패턴들](https://news.hada.io/topic?id=21115)
- [에이전트와 함께 프로그래밍하는 방법](https://news.hada.io/topic?id=21418)
  - > LLM 기반 코드 생성 도구에 대한 흔한 비판 중 하나는 코드 생성 자체는 전체 소프트웨어 비용에서 극히 일부에 불과하다는 것임 (...) 그러나 대규모 유지보수 경험만을 전체 산업의 본질로 확대 해석하면 안 됨
  - > LLM 기반 에이전트는 주석과 설명을 코드 작성에 적극적으로 반영함
- [에이전틱 코딩 추천사항](https://news.hada.io/topic?id=21435)
- [TDD, AI Agents and Coding - 켄트백](https://news.hada.io/topic?id=21446)
- [생성형 AI 코딩 툴과 에이전트가 나에게 효과 없는 이유](https://news.hada.io/topic?id=21514)
- [AI가 오픈소스 개발자를 느리게 만든다. Peter Naur가 그 이유를 알려줄 수 있다](https://news.hada.io/topic?id=21996)
- [코딩 에이전트 체크리스트: Claude Code ver](https://speakerdeck.com/nacyot/koding-eijeonteu-cekeuriseuteu-claude-code-ver)
- [AI로 개발을 어떻게 가속화하는가](https://drive.google.com/file/d/1SJ7-1YXo4r4pkHDuMdKLR9NtgbUsSRoZ/view)
- [AI 시대의 지식 노동](https://wiki.g15e.com/pages/Knowledge%20work%20in%20the%20AI%20era)
- [나날이 발전하고픈 개발를 위한 AI 활용법](https://drive.google.com/file/d/1h99VB5Ra5nn78ZpcXzvN8HyJbSmcX-Qn/view?ref=stdy.blog)
- [Claude Code 6주 사용기](https://news.hada.io/topic?id=22375)
  - <https://blog.puzzmo.com/posts/2025/07/30/six-weeks-of-claude-code/>
  - > 과거에는 수주~수개월이 걸렸던 마이그레이션, 리팩토링, 기술 부채 해소 작업을 Claude Code 도입 이후 6주 만에 모두 병행·완료
  - > 기존의 "기술 부채는 일정 확보→대규모 투입" 공식이 깨지고, 즉석에서 시작→진행→완료까지 ‘즉각성’ 이 구현됨
  - > 실패 비용이 극적으로 낮아져, 실험-학습-결정의 사이클이 대폭 가속
- [Claude Code로 좋은 결과 얻기](https://news.hada.io/topic?id=22425)
- [AI에 대한 열풍 속에서 소프트웨어 엔지니어들은 어떻게 생각하고 있나요?](https://news.hada.io/topic?id=22489)
- [GenAI를 통한 소프트웨어 엔지니어링](https://news.hada.io/topic?id=22583)
- [프롬프팅 101](https://www.youtube.com/watch?v=ysPbXH0LpIE)
- [코딩을 위한 효과적인 하위 에이전트를 활성화하는 방법](https://www.youtube.com/watch?v=jxDy33IqtjI)
- [AI가 이 코드의 작동 방식을 깊이 이해하고 있다](https://news.hada.io/topic?id=24637)
- [Claude Code의 모든 기능 활용법](https://news.hada.io/topic?id=24099)
- [AI를 활용한 프로그래밍 역량을 높이는 방법](https://news.hada.io/topic?id=25060)
- [Claude Code를 활용한 예측 가능한 바이브 코딩 전략](https://helloworld.kurly.com/blog/vibe-coding-with-claude-code/)
- [My Current AI Dev Workflow | Peter Steinberger](https://steipete.me/posts/2025/optimal-ai-development-workflow)
- [Just Talk To It - the no-bs Way of Agentic Engineering | Peter Steinberger](https://steipete.me/posts/just-talk-to-it)
- [Shipping at Inference-Speed | Peter Steinberger](https://steipete.me/posts/2025/shipping-at-inference-speed)
- [Peter Steinberger — You Can Just Do Things](https://www.youtube.com/watch?v=68BS5GCRcBo)
- <https://sankalp.bearblog.dev/my-experience-with-claude-code-20-and-how-to-get-better-at-using-coding-agents/>
- <https://every.to/chain-of-thought/compound-engineering-how-every-codes-with-agents>
- [OMS에서 Claude AI를 활용하여 변화된 업무 방식](https://helloworld.kurly.com/blog/oms-claude-ai-workflow/)
- [AI에 반대하는 분위기에 휩쓸리지 마세요](https://news.hada.io/topic?id=25750)
- [Agent Psychosis: Are We Going Insane?](https://lucumr.pocoo.org/2026/1/18/agent-psychosis/)
- [Andrej Karpathy의 최근 몇 주간 Claude 코딩 경험에 대한 단상](https://news.hada.io/topic?id=26183)
- <https://code.claude.com/docs/en/best-practices>
- <https://boristane.com/blog/how-i-use-claude-code/>
- <https://lucumr.pocoo.org/2026/2/13/the-final-bottleneck/>
- [2026년 AI와 UX에 대한 18가지 예측 (uxtigers.com)](https://news.hada.io/topic?id=26528)
- [Compound Engineering : AI 네이티브 엔지니어링 철학 (every.to)](https://news.hada.io/topic?id=26560)
- [GPT-5.4 also has a 1M context window, but their evals show that needle-in-a-haystack (MRCR v2) scores 97% at 16-32K tokens, drops to 57% at 256-512K, and just 36% at 512K-1M.](https://x.com/cline/status/2029642984351010874)
- [에이전틱 엔지니어링 시대의 생존 스킬 9가지](https://flowkater.io/posts/2026-03-01-agentic-engineering-9-skills/)
- [코드 작성 속도가 문제라고 생각했다면, 더 큰 문제가 있는 것이다 (andrewmurphy.io)](https://news.hada.io/topic?id=27624)
- [우리, 프로그래머들 — .md로 코딩하는 시대](https://velog.io/@teo/we-programmer)
- [속도를 늦춰야 하는 이유 (mariozechner.at)](https://news.hada.io/topic?id=27861)
- [A new era for software testing](https://antirez.com/news/168)
- [AI시대 나의 전문성을 재설계하는 법](https://drive.google.com/file/d/19rY4idXdBoFyqqzu0ImZe45C31ETb7rC/view)

## Archive

- [[AI/agentic-coding/vibe-coding-manual|Vibe Coding 매뉴얼: AI 지원 개발을 위한 템플릿]]
- [[AI/agentic-coding/cursor-tips|Cursor 사용 방법 (+ 최고의 팁)]]
- [[AI/agentic-coding/how-seasoned-developers-can-achieve-great-results-with-ai-coding-agents|AI 시대의 시니어 개발자 역량 : 더 나은 결과를 위한 경험 활용]]
- [[AI/agentic-coding/vibe-coding-is-not-an-excuse-for-low-quality-work|Vibe 코딩은 저품질 작업에 대한 변명이 될 수 없어요]]
- [[AI/agentic-coding/claude-code-best-practices|Claude Code: Best practices for agentic coding - anthropic]]
- [[AI/agentic-coding/vibe-coding-bible|바이브 코딩 바이블: AI 에이전트 시대의 새로운 코딩 패러다임]]
- [[AI/agentic-coding/why-agents-are-bad-pair-programmers|에이전트 기반 AI는 왜 좋은 페어 프로그래머가 아닌가]]
- [[AI/agentic-coding/augmented-coding-beyond-the-vibes|Augmented Coding: Beyond the Vibes - kent beck]]
