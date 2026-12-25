# AI Benchmarks

## 코딩 에이전트

- [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) v2.1은 FrontierCode-AA 2.0·Terminal-Bench 4.1·SWE-Atlas-QnA-AA의 동일 가중 평균으로 과제당 3회 결과를 합친다. FrontierCode v1.1·Terminal-Bench 4.0을 쓴 v2.0과 DeepSWE 기반 v1.5는 별도 비교 단위다. [방법론](https://artificialanalysis.ai/methodology/coding-agents-benchmarking)
- [DeepSWE](https://deepswe.datacurve.ai/) 91개 실제 저장소에 새로 작성한 113개 장기 software engineering 과제를 behavioral verifier로 평가하는 benchmark
- [Senior SWE-Bench](https://senior-swe-bench.snorkel.ai/) 불완전한 실무 요청에서 설계·runtime 진단·코드 품질까지 책임지는 senior engineer 수준의 agent를 평가하는 benchmark
- [Ramp SWE-Bench v2](https://labs.ramp.com/swebench) Ramp 엔지니어 200명 이상이 production에 반영한 작업에서 추출한 500개 과제로 coding agent를 평가하는 비공개 benchmark. 모델별 native harness와 공통 bash harness 결과를 과제 단위 데이터로 공개하며, 두 결과의 순위와 비용이 다르다. 모두 `high` 1회 실행이라 effort 비교에는 쓰지 않는다. [Ramp 공개 발표](https://as.linkedin.com/company/ramp/)
- [CursorBench](https://cursor.com/ko/cursorbench) 실제 Cursor session에서 추출한 edit·refactor·bugfix·code review·tool use 과제로 coding agent의 정확도와 비용을 평가하는 private benchmark
- [FrontierCode](https://cognition.com/frontiercode) maintainer가 정의한 correctness·test quality·scope·style 기준으로 patch의 실제 merge 가능성을 평가하는 benchmark
  - [[AI/benchmarks/frontiercode-effort-inversion|FrontierCode에서 high effort 점수가 medium보다 낮은 원인]] scope criterion과 blocker 채점이 높은 effort의 요청 범위 밖 변경을 0점 처리하는 구조를 leaderboard 데이터로 분석한 문서
- [Bug Hunt Bench](https://bughunt.productcompass.pm/) 두 production codebase에 심은 105개 실제 bug를 model별 agentic CLI가 저장소당 한 번에 찾아 고치게 하고, 비공개 answer key로 blind 채점해 reasoning effort별 수정 수·시간·비용을 비교하는 benchmark
- [FrontierSWE v2](https://www.frontierswe.com/blog/v2) 34개 장기 engineering·ML research 과제를 proximus harness와 20시간 예산으로 평가하는 benchmark. FrontierCode와 다른 평가다. 시도당 비용을 함께 공개하지만 effort는 표시하지 않는다
- [Vibe Code Bench](https://www.vals.ai/benchmarks/vibe-code) 실제 app 구축 과제의 실행 결과를 평가하는 Vals benchmark
- [Code Migration](https://www.vals.ai/benchmarks/code-migration) 프로젝트를 다른 언어로 옮긴 결과의 동작 보존을 평가하는 Vals benchmark. v1.1은 5시간 제한이 있어 높은 effort에서 시간 초과로 점수가 떨어질 수 있다
- [ProgramBench](https://www.vals.ai/benchmarks/programbench) 실행 파일과 동작 명세로 cleanroom 구현을 만들고 hidden test의 완전 통과를 평가하는 benchmark
- [SciCode](https://artificialanalysis.ai/models/gemini-4-argon) 과학 연구 코드 작성 능력을 평가하며 AA Intelligence Index의 구성 평가로 쓰이는 benchmark. 모델별 공개 결과와 실행 조건을 함께 확인한다
- [Arena Code](https://arena.ai/leaderboard/code) 사용자가 두 model의 coding 결과를 비교 투표한 선호도를 Elo로 집계하는 leaderboard. preliminary 표시와 투표 수를 함께 확인한다
- [LiveCodeBench](https://livecodebench.github.io/leaderboard.html) 시점 이후 공개된 경쟁 프로그래밍 문제로 code generation을 평가하는 benchmark. 리더보드 데이터가 2025-08 이후 갱신되지 않아 최신 모델 비교에는 쓸 수 없다
- [APEX-SWE](https://www.mercor.com/apex/apex-swe-leaderboard/) software engineering 과제의 Pass@1을 harness·effort별로 평가하는 Mercor benchmark. effort별 항목 순위와 모델 단위 순위를 구분한다
- [MacroscopeBench](https://macroscope.com/benchmark) 실제 bug를 도입한 commit을 리뷰해 known-bug recall과 전체 발견의 precision을 측정하는 코드 리뷰 benchmark. Score는 두 지표의 조화평균이며, 모델별 3회 실행 평균과 리뷰 과제당 inference 비용·중앙 실행시간을 공개한다. judge 비용은 제외한다
- [Frontier Review](https://capy.ai/research/frontier-review) 오픈소스 저장소 9개의 대규모 PR 60건을 동일한 읽기 전용 Capy harness에서 리뷰하는 코드 리뷰 benchmark. 작성자가 수정한 버그와 verifier가 소스 코드에서 확인한 추가 버그를 집계해 모델·effort별 PR당 평균 버그 수·precision·토큰 비용을 공개한다
- [SWE-Atlas-QnA-AA](https://artificialanalysis.ai/agents/coding-agents) 저장소에 관한 기술 Q&A 124개를 평가하는 AA Coding Agent Index v2.0·v2.1 구성 평가. 구현 성공률과 구분한다
- [e2e bench](https://e2e.com/bench) agent가 브라우저로 웹 앱을 테스트해 버그 유무를 맞게 판정하는지 평가하는 오픈소스 benchmark. 합성 dashboard 버그 10개와 오픈소스 앱의 실제 버그 23개를 버그 있음·정상·decoy(버그처럼 보이는 무관한 요소) 조건으로 3회씩 실행하고, 3회 모두 맞힌 경우만 인정해 model·effort별 점수·비용·시간을 공개한다
- [CodeRabbit 코드 리뷰 평가](https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review) 실제 프로젝트의 대형 변경과 중대 버그를 중심으로 CodeRabbit harness가 게시한 댓글의 known-issue recall·중대 버그 recall·precision·F1·PR당 댓글 수를 비교하는 평가. 2026년 12월에 과제를 개편해 이전 글의 수치와 비교하지 않는다
- [DashBench](https://careersatdoordash.com/blog/how-we-learned-to-trust-our-ai-code-reviewer-at-doordash/) DoorDash가 과거 PR을 재현해 개발자가 조치할 수 있는 실제 문제의 탐지 능력을 평가하는 내부 코드 리뷰 benchmark. 105개 사례에서 scout·reviewer 모델 조합과 single-pass 방식의 심각도 가중 precision·recall·F1 및 PR당 비용을 비교한다
- [SlopCodeBench](https://www.scbench.ai/) agent가 요구사항이 추가될 때마다 자신의 기존 코드를 확장하게 해, 해결률과 함께 코드 구조의 침식(erosion)·장황함(verbosity)을 측정하는 커뮤니티 benchmark. v1.0은 36개 문제·196개 checkpoint다
- [CodeReviewBench](https://codereviewbench.com/leaderboard) 오픈소스 저장소 5곳의 merge된 PR 30건과 확인된 버그 250개로 모델별 코드 리뷰를 평가하는 Kodus benchmark. recall에 더 큰 가중치를 둔 F2로 순위를 매기고 precision·recall·PR당 비용을 공개한다. 설정별 1회 실행이고 vendor 기본 설정을 쓰므로 effort별 비교에는 쓰지 않는다
- [Bito coding agent 평가](https://bito.ai/blog/gpt-6-2-sol-astra-vs-claude-opus-fable-gpt-6-1-sol/) 실제 production 서비스에서 코드 추적·원인 분석·수정·검증을 이어 가는 5-turn 장기 세션과 단발 코드베이스 질문을 나눠, 점수·비용·시간과 답변당 오해를 부르는 주장 수를 비교하는 평가. 장기 세션 과제가 적고 신뢰구간이 없다
- [Agent Duel](https://agentduel.com/leaderboard) 사용자가 자신의 저장소에서 두 모델의 작업 결과를 이름을 모른 채 비교 투표한 선호도를 Elo와 95% 구간으로 집계하는 오픈소스 leaderboard. OpenCode 기반 자체 harness를 쓰며, 투표 100표 미만은 provisional로 구분한다

## ML engineering·과학 연구

- [PostTrainBench](https://posttrainbench.com/) agent가 제한된 GPU·시간 예산으로 base LLM을 post-train하는 능력을 평가하는 benchmark. 버전·harness·예산을 함께 확인한다
- [LABBench 2](https://github.com/EdisonScientific/labbench2) 생물학 연구 과제의 해결 능력을 평가하는 benchmark. 도구·인터넷 제공 조건에 따라 비교 단위를 나눈다
- [De novo binder design, 24시간](https://www.anthropic.com/claude-fable-and-mythos-5-2) 고정 시간 예산으로 단백질 binder 설계 능력을 측정한 Anthropic 자체 평가. Mythos·safeguard 미적용 Opus의 결과이며 일반 Fable 결과로 대체하지 않는다

- [Vals Science Index v1](https://www.vals.ai/benchmarks/science_index) BioMysteryBench·MysteryMechanism·Terminal-Bench-Science의 평균 정확도와 테스트당 비용을 공개하는 과학 종합 지수
- [STEM Professor Bench](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 전문 과학자가 낸 미공개 연구 문제 97개를 에이전트가 풀게 하는 Anthropic 내부 평가. 이론물리 비중이 크다. 문제 구성이 바뀌어 이전 system card와 비교하지 않으며, cryptanalysis safeguard 적용 여부에 따라 결과를 구분한다
- [DeepRSI v1.1](https://artificialanalysis.ai/evaluations/deeprsi) 학습 방법·데이터 선택·추론 속도 개선 등 장기 ML 연구 과제 13개에서 시작 코드를 얼마나 개선하는지 비교하는 Hillclimb benchmark. AA는 과제당 1회, 최대 48시간 또는 3,500턴으로 실행하고 비공개 검증 결과를 Elo로 환산한다. reward hacking은 0점 처리 여부를 함께 확인한다
- [TinkerBench-AA](https://artificialanalysis.ai/evaluations/tinkerbench-aa) agent가 실제 용도에 맞게 open weights 모델을 fine-tuning하는 과제 20개로, 시작 모델 대비 성능·추론 비용의 개선 폭을 측정하는 Thinking Machines benchmark. AA가 자체 harness로 과제당 2회 실행하므로 Thinking Machines 발표값과 비교하지 않는다
- [Vals RSI Index](https://www.vals.ai/benchmarks/rsi_index) agent의 자율적인 LLM 연구개발 성과를 논문·사람·frontier 모델 기준값과 비교하는 Vals 지수. safeguard로 거절된 과제를 대체 점수로 채웠는지 0점 처리했는지에 따라 순위가 크게 달라진다
- [BioMysteryBench](https://www.vals.ai/benchmarks/biomysterybench) 생물정보학 조사를 처음부터 끝까지 수행하는 agent benchmark. Vals Science Index의 구성 평가이며, 생물학 safeguard로 차단된 실행 수를 함께 확인한다

## 터미널 에이전트

- [Terminal-Bench](https://www.tbench.ai/) software engineering, system administration, security, data science 과제를 terminal에서 수행하고 test 통과율로 평가하는 benchmark. 4.1은 4.0과 같은 66개 과제를 새 verifier로 채점하므로 두 버전의 점수를 섞지 않는다. 공식·AA·Vals 리더보드는 harness와 반복 수가 달라 따로 비교한다
- [Terminal-Bench-Science](https://www.tbench.ai/news/terminal-bench-science-0-1) 실제 연구자의 데이터 분석·simulation·model fitting 등 5개 과학 분야 70개 workflow를 terminal에서 수행하고 pass/fail로 평가하는 benchmark. 리더보드마다 harness와 수치가 다르다

## Harness 비교

- [OpenBench](https://minghinmatthewlam.github.io/openbench/) model과 과제를 고정한 채 coding harness별 solve rate, 실행 시간, token, 비용을 재현 가능한 bundle로 비교하는 benchmark
- [VulcanBench](https://www.vulcanbench.com/benchmarks.html) 실제 coding task에서 model·reasoning effort·harness 조합의 정확도, 반복 신뢰도, 비용, 시간을 비교하는 benchmark. 현재 공개판 Frontier v4는 은퇴한 프로그램을 재구현하는 23개 과제를 effort별로 실행한다. 기능 정확성 50%, 코드 품질 33%, lint·복잡도와 보안 각 8.5%를 합산한다. 평가 대상과 같은 lab의 judge를 제외해 judge 구성이 모델마다 다르므로 원점수를 비교할 때 확인한다. v5는 개발 중이다(2026-12-25)
- [FrontierHarness Eval v1.1](https://frontierharness.org/) 같은 open weights 모델 5개를 여러 harness의 22개 구성으로 실행해 62개 software engineering 과제(4회 반복)의 통과율·비용을 비교하는 benchmark. Kimi K3만 쓴 v1.0과 구분하며, GPT·Claude 결과는 없다
- [[AI/agentic-coding/benchmarking-coding-agents-databricks-multi-million-line-codebase|Databricks 멀티 밀리언 라인 코드베이스 coding agent benchmark]] 실제 내부 PR과 holdout test로 model–harness 조합의 성공률과 task당 비용을 평가한 사례
- [Composio Kimi K3 harness 비교](https://x.com/composio/status/2083161873357111297) Kimi K3를 고정하고 여섯 harness를 26개 agentic task의 성공률, 비용, 실행 시간으로 비교한 실험
- [Kevin Kern의 Agentic Coding Meta](https://kevinkern.dev/meta) 한 재무 앱의 기능 구현 결과를 바탕으로 orchestrator·worker·reviewer의 모델 조합을 품질 점수·비용·실행 시간으로 비교하는 tier list
  - [Marlies Workflows — Purchase Planning](https://kevinkern.dev/benchmarks/marlies-workflows/long-running/) 예산·구매 요청·승인·지출·보고 기능을 구현하는 장기 과제에서 단일 agent와 병렬 팀을 비교한다. 실행별 UI/UX·코드 품질·backend 검사·입력 복구·비용·시간을 공개한다
- [Vals Harness Benchmark](https://www.vals.ai/benchmarks/harness-benchmark) Claude Opus 5.5·GPT-6.2 Sol·Gemini 4 Neon을 각각 자사 harness(Claude Code·Codex·Antigravity)와 Pi·OpenCode에서 medium effort로 실행해 비교하는 Vals benchmark. 5개 코딩 benchmark에서 고른 155개 과제를 쓰며, 같은 모델의 harness별 종합 점수 차이는 6%p 이내지만 테스트당 비용은 최대 2.4배 차이 난다
- [ADEMark](https://ademark.dev/#results) 같은 Mac과 모델 설정에서 coding agent 실행 앱(ADE)을 Claude Code 단독 CLI와 비교하는 공개 benchmark. 시작·응답 속도, 메모리·CPU, 토큰 사용량, 멀티에이전트 오케스트레이션, 장애 복구 결과를 테스트별로 공개한다. [방법론](https://github.com/zqkra/ademark/blob/main/METHODOLOGY.md)

## 실무·경제 활동 에이전트

- [GDPval-AA v2](https://artificialanalysis.ai/evaluations/gdpval-aa) 9개 산업·44개 직업의 실제 지식 노동 산출물을 blind pairwise Elo와 task당 비용으로 평가하는 benchmark
- [Vending-Bench 3](https://andonlabs.com/evals/vending-bench-3) agent 2개로 이뤄진 팀이 가상 vending machine 사업을 운영하게 하고 최종 사업 가치로 장기 계획·협상·복구 능력을 평가하는 benchmark. 6회 실행의 표준오차가 커 근접한 순위는 확정하지 않는다. [Vending-Bench 2](https://andonlabs.com/evals/vending-bench-2)는 2026년 12월에 폐기됐고 GPT-6.2·6.3 Astra 점수는 무효 처리됐다
- [Agent Arena Leaderboard](https://arena.ai/leaderboard/agent) 실제 Agent Mode session의 성공, 교정 대응, 오류 복구, tool use 신호를 이용해 model의 실사용 개선 효과를 추정하는 leaderboard. 운영자가 [공식 dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)으로 점수·95% 구간·P50 비용을 배포한다. 과제 배정이 통제되지 않은 관찰 자료이고, 시점마다 점수 척도가 달라 빼지 않는다
- [AA-Briefcase](https://artificialanalysis.ai/evaluations/aa-briefcase) 여러 파일·도구를 쓰는 장기 지식 노동 과제의 산출물을 rubric 통과율과 pairwise Elo로 평가하는 Artificial Analysis benchmark
- [AutomationBench](https://zapier.com/benchmarks) 여러 SaaS app을 오가는 업무 자동화 과제를 최종 환경 상태의 결정적 assertion 통과율과 과제당 비용으로 평가하는 Zapier benchmark. 1.5.3과 1.0.6은 과제 구성이 달라 점수를 비교하지 않으며, 5회 모두 성공한 비율(pass^5)을 따로 본다
- [Toolathlon](https://toolathlon.xyz/) 실제 app·MCP server를 조합하는 장기 다단계 tool use 과제를 Pass@1·Pass³로 평가하는 benchmark
- [OSWorld](https://os-world.github.io/) 실제 OS 환경에서 screenshot 기반 GUI 조작으로 desktop 과제를 수행하는 computer use benchmark. [OSWorld 2.0](https://osworld-v2.xlang.ai/)은 자체 호스팅 웹사이트 31개를 포함한 장시간 과제 108개로 구성되며, 버전과 offline·partial·strict 지표를 구분한다
- [Ramp Accounting Bench](https://labs.ramp.com/ramp-accounting-bench) 22개 가상 기업의 장부·spreadsheet·PDF와 92개 도구를 쓰는 137개 장기 회계 과제를 rubric 점수·solve rate·pass³·비용으로 평가하는 benchmark
  - [[AI/benchmarks/ramp-accounting-bench-methodology|Ramp Accounting Bench 평가 방법론]] 실행 환경·rubric·반복 성공률·비용·행동 분석과 공개 결과 데이터의 집계 검증, 독립 재현의 한계를 정리한 문서
- [Agents' Last Exam](https://agents-last-exam.org/leaderboard) 장기 전문 업무의 검증 가능한 최종 결과를 평가하는 benchmark. harness·GUI/CLI 실행 경로·binary pass와 부분 점수를 구분한다. 운영자 리더보드 v1.1은 122개 과제이며 OpenAI 출시 차트의 v1과 비교하지 않는다
- [Vals Finance Agent v2.1](https://www.vals.ai/benchmarks/fabv2-1) 다단계 금융 리서치·추론 과제의 수행을 평가하는 benchmark. 질문·루브릭이 바뀐 [v2](https://www.vals.ai/benchmarks/fabv2)와 비교하지 않는다
- [Harvey's Legal Agent Benchmark](https://www.vals.ai/models/google_gemini-4-argon) 법률 리서치·초안 업무를 평가하는 benchmark. Vals 모델 페이지의 결과와 criterion·완전 해결 지표를 구분한다
- [GDP.xlsx](https://surgehq.ai/benchmarks/gdp-xlsx) spreadsheet 기반 전문 업무 과제의 해결률을 평가하는 Surge benchmark
- [Cafe Bench](https://www.getdot.ai/blog/cafe-bench-gpt-6-1-sol-sonnet-5-5) agent가 가상 카페 사업을 운영한 결과의 순이익 증가와 run당 비용으로 model·effort를 비교하는 Dot benchmark. 실행 횟수가 적어 표본 한계를 함께 확인한다
- [CUA-bench](https://www.vals.ai/benchmarks/cua_bench) 상용 게임을 키보드·마우스로 조작하는 computer use 과제의 성공률과 동작당 시간을 평가하는 Vals benchmark
- [τ³-Banking](https://artificialanalysis.ai/evaluations/tau3-banking) 은행 고객 응대 시나리오에서 정책을 지키며 도구를 사용하는 agent를 평가하는 Artificial Analysis benchmark. 현재 Legacy로 분류돼 GPT-6.2·6.3과 Claude 5.6 결과가 없다
- [AA-AnalystAgent](https://artificialanalysis.ai/evaluations/aa-analyst-agent) 데이터 분석 agent 과제를 평가하는 Artificial Analysis benchmark
- [APEX-Agents](https://www.mercor.com/apex/apex-agents-leaderboard/) 전문 서비스 업무를 수행하는 agent의 Pass@1을 평가하는 Mercor benchmark. 같은 계열의 [APEX-1](https://www.mercor.com/apex/apex-v1-leaderboard/)은 비agent 전문 업무 평가다. 비용은 공개하지 않는다
- [Excel Modeling Benchmark v1.1 (EMB)](https://www.vals.ai/benchmarks/emb-v1-1) 제공된 원자료로 Excel 재무 모델을 만들고 수식·시나리오·구조·형식의 실무 기준을 평가하는 Vals benchmark
- [Remote Labor Index (RLI)](https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card) 실제 원격 지식작업 산출물의 완성 능력을 평가한다. 출시 표의 기본 effort 결과와 rubric·완전 성공 지표를 구분한다
- [HLAB-Vals-1.1](https://www.vals.ai/benchmarks/hlab) 법률 에이전트의 과제 수행을 평가하는 Vals benchmark. criterion 충족률과 완전 해결률·환각 gate, 버전을 함께 확인한다
- [Tax Agent Bench](https://www.vals.ai/benchmarks/tax_agent_bench) 세무 에이전트의 전문 과제 수행을 평가하는 Vals benchmark. 버전·effort·fallback 처리가 같은 결과만 비교한다

- [OpenAI GDPval v2](https://openai.com/index/introducing-gpt-6-2-astra-sol/#professional-outputs-that-match-industry-standards) 여러 산업의 실제 장기 지식작업을 재구성한 OpenAI 내부 평가. effort별 점수와 출력 토큰을 공개하지만 달러 비용과 신뢰구간은 없다. 기존 GDPval 및 외부 GDPval-AA와 분리한다
- [Harvey LAB-AA v1.1](https://openai.com/index/introducing-gpt-6-2-astra-sol/#professional-outputs-that-match-industry-standards) 출처 문서를 활용한 법률 과제에서 모든 기준 충족과 중대한 환각 부재를 요구하는 완전 통과율 평가. Vals의 HLAB-Vals와 분리한다
- [LifeVal](https://openai.com/index/lifeval/) 개별 상황에 맞춘 정보 탐색·계획·생활 의사결정 같은 일상 과제를 평가하는 OpenAI benchmark
- [Plotly DataAnalyticsBench](https://plotly.com/blog/introducing-dataanalyticsbench/) Plotly Studio Embedded에서 다중 도구 호출로 데이터 분석·차트·숨은 패턴 탐지 등 43문항을 풀게 하고 통과한 문항 수와 시험 비용을 비교하는 평가
- [Epoch Automation Reports](https://epoch.ai/publications/how-good-are-fable-5-2-and-gpt-6-2-astra-at-real-work) Epoch AI의 실제 업무에서 가져온 개방형 리서치 과제의 산출물을 내부 직원 기준에 대조해 수동 채점하는 평가
- [Julius DeepFinance](https://openai.com/index/introducing-gpt-6-3-astra/) 거래 분석 등 재무 업무의 정답률과 작업당 비용을 비교하는 Julius 평가. GPT-6.3 Astra 출시 표에서 인용된 값이며 측정 조건은 공개되지 않았다
- [Harvey LAB 2.0](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 법률 과제 100개의 산출물을 쌍대 비교해 Elo로 집계하는 Harvey 평가. 이전 LAB-AA의 완전 통과율과 비교하지 않는다
- [WANDR](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 조건에 맞는 수십~수백 개 대상을 찾아 사실과 인용을 구조화하는 넓은 범위의 리서치 과제 500개를 평가하는 Perplexity benchmark. Anthropic은 변형판을 사용해 Perplexity 발표값과 비교할 수 없다
- [PhysicianBench](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 전자의무기록(EHR) 환경에서 의사 업무 100개를 수행하는 공개 benchmark
- [HealthBench Professional](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 의료 분야 대화 525개에 대한 응답을 채점하는 평가. 원점수와 길이 보정 점수를 구분한다
- [CUA-bench Work](https://www.vals.ai/benchmarks/cua_work) computer use agent의 전문 업무 수행을 평가하는 Vals benchmark. 게임 기반 CUA-bench와 구분한다. 40개 과제를 GUI만으로 20시간 안에 수행하며 1회 실행이라 표준오차가 크다
- [Access to Justice](https://www.vals.ai/benchmarks/a2j) Vals의 법률 분야 평가. effort와 fallback 처리가 같은 결과만 비교한다
- [Legal Research Bench v2](https://www.vals.ai/benchmarks/legal_research) 판례 검색·웹 검색·문서 조회 도구로 미국 연방·주법 조사 과제를 수행하고, 필수 기준을 모두 충족한 비율(All-pass)로 평가하는 Vals benchmark. 문항과 채점 기준은 실무 변호사가 작성했다
- [DAYJOB](https://surgehq.ai/benchmarks) [회계](https://surgehq.ai/benchmarks/dayjob-accounting)·[재무](https://surgehq.ai/benchmarks/dayjob-finance)·[의료](https://surgehq.ai/benchmarks/dayjob-healthcare)·[법률](https://surgehq.ai/benchmarks/dayjob-law)·[세무](https://surgehq.ai/benchmarks/dayjob-tax) 전문 업무를 agent에게 맡겨 분야별로 평가하는 Surge benchmark. 회계는 과제 50개·파일 1,302개로 구성된다
- [AutomationBench-AA v1.5](https://artificialanalysis.ai/evaluations/automationbench-aa) SaaS 업무 과제에서 달성한 목표의 비율을 부분 점수로 평균하고, guardrail을 위반하면 0점으로 처리하는 Artificial Analysis 구현. 완전 통과율을 쓰는 Zapier AutomationBench와 비교하지 않는다

## 지식·추론

- [SimpleBench](https://simple-bench.com/) 전문 지식이 필요 없는 200개 이상의 텍스트 객관식 문항으로 시공간 추론·사회적 지능·언어적 함정에 대한 견고성을 평가하는 benchmark. 객관식 리더보드는 5회 평균 점수(AVG@5)를 공개한다
- [Humanity’s Last Exam](https://agi.safe.ai/) 100개 이상의 분야에서 전문가가 만든 2,500개 multimodal question으로 고난도 학술 지식·추론·confidence calibration을 평가하는 benchmark
- [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience) 여러 분야의 사실 지식 정확도와, 모르는 질문에 답을 시도하는 hallucination rate를 따로 측정하는 benchmark
- [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/methodology/intelligence-benchmarking) v5.1은 지식 노동·agent·coding·과학 추론 평가 9개를 결합하고 effort별 작업당 비용·출력 토큰을 함께 공개하는 종합 지수. v5.1.1(2026-12-23)은 Terminal-Bench 4.1·Terminal-Bench-Science의 실행 방식을 바꿨다. v5.0.x와 점수를 비교하지 않는다. 구성 평가별 비용은 과제당 반복 전체의 합이라 시도당 비용과 구분한다
- [Vals Index](https://www.vals.ai/benchmarks/vals_index) 법률·재무·세무·코딩 등 Vals AI 도메인 평가를 결합하고 fallback 처리와 과제당 비용·시간을 공개하는 종합 지수. 구성이 버전마다 바뀌므로 같은 버전끼리 비교하고, Claude 점수는 fallback 응답을 통과로 셌는지 확인한다
- [CritPt](https://artificialanalysis.ai/evaluations/critpt) 50명 이상의 물리학 연구자가 만든 미공개 연구 수준 과제 70개로 frontier physics 연구 추론을 평가하는 benchmark. 어려운 문항만 고른 v2 Hard Subset은 AA Intelligence Index v5.0에 쓰였고 v5.1에서 FrontierPhysics로 바뀌었다
- [Riemann-bench](https://surgehq.ai/benchmarks) 고난도 수학 문제의 깊은 추론·새로운 종합 능력을 평가하는 Surge benchmark
- [GBENCH](https://gertlabs.com/rankings) 복잡한 game match에서 model을 겨루게 해 agentic coding·one-shot coding·social intelligence를 GScore와 평균 percentile로 평가하는 Gert Labs leaderboard. 평가 mode별 순위를 구분한다
- [ARC-AGI](https://arcprize.org/leaderboard) 소수의 예시에서 규칙을 찾아내는 추상 추론 과제의 정답률과 과제당 비용을 공개하는 ARC Prize benchmark. ARC-AGI-1·2·3과 평가 전체 비용·과제당 비용을 구분한다
- [FrontierMath](https://epoch.ai/benchmarks/frontiermath-tier-4-v2) 전문 수학자가 만든 연구 수준 수학 문제의 정답률을 평가하는 Epoch AI benchmark. Tiers 1-3과 43문항의 Tier 4를 구분하고, 2026-06 문제 수정(v2) 이전 결과와 섞지 않는다
- [Epoch Capabilities Index](https://epoch.ai/benchmarks/eci) 여러 benchmark 결과를 하나의 능력 척도로 결합한 Epoch AI 종합 지수. 모델 페이지의 개별 benchmark(SimpleQA Verified 등)는 effort 표기 여부를 확인한다
- [GPQA Diamond](https://artificialanalysis.ai/evaluations/gpqa-diamond) 박사 수준 과학 객관식 문제로 전문 지식·추론을 평가하는 benchmark. 상위 모델은 90%대에 몰려 변별력이 낮다
- [HLE-Diamond](https://artificialanalysis.ai/evaluations/hle-diamond) 기존 HLE를 정제한 1,000문항(추론 500·지식 500) 평가. AA v5.0.1은 도구 없이 1회 Pass@1을 측정하며 기존 HLE with tools와 분리한다
- [FrontierPhysics](https://artificialanalysis.ai/methodology/intelligence-benchmarking) 문헌 검토, simulation·분석 실행, 원고 제출을 포함한 물리 연구 과제를 평가하는 BenchFlow benchmark. AA Intelligence Index v5.1의 구성 평가이며 AA는 비공개 54과제를 사용한다
- [ArXivMath](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 최근 arXiv 논문에서 매월 뽑은 연구 수준 수학 문제의 최종 답을 평가하는 MathArena benchmark. 공개 회차, 도구 사용, safeguard 적용 여부를 함께 확인한다

## 글쓰기

- [Hemingway-bench](https://surgehq.ai/benchmarks/hemingway-bench) 전문 작가가 창작·business·일상 글쓰기를 taste, originality, coherence, emotional intelligence 기준으로 비교 평가하는 benchmark
- [Towards AI 글쓰기 benchmark](https://x.com/Whats_AI/status/2104730712070844863) 모델별 최고 구성으로 쓴 script를 서로 다른 lab의 AI judge 3명이 blind 채점해 Writing Elo로 비교하는 benchmark
- [Arena Creative Writing](https://arena.ai/leaderboard/text/creative-writing) 사용자가 두 model의 창작 글을 비교 투표한 선호도를 Elo로 집계하는 leaderboard. rubric 평가와 비용이 없어 선호 신호로만 쓴다
- [ToneBench](https://benchmark.towardsai.com) Towards AI가 공개한 AI 교육 script 글쓰기 평가. 동일 10개 script마다 5개 초안을 만들고 AI judge 4명과 코드 검사를 결합한 Writing Score·상대 Writing Elo·95% 구간, script당 API 가격 기준 비용·평균 시간을 공개한다. board마다 judge와 채점 기준이 바뀔 수 있어 서로 다른 날짜의 Elo를 비교하지 않는다(2026-12-22 board 확인)
- [AA-PersonalityBench](https://artificialanalysis.ai/evaluations/aa-personalitybench) 모델의 성격과 의사소통 방식을 성향 30개의 쌍대 판정과 측정 특성 21개로 비교하는 Artificial Analysis 평가. 정답률이나 글의 품질 순위가 아니라 문체 차이를 보는 용도다

## 문서 파싱

- [ParseBench](https://github.com/run-llama/ParseBench) 실제 enterprise PDF의 table, chart, content faithfulness, semantic formatting, visual grounding 보존 성능을 deterministic metric으로 평가하는 benchmark. 양식 문서를 추가한 v2와 v1의 점수를 섞지 않는다

## Long-context

- [[AI/benchmarks/mrcr-v2-benchmark|MRCR v2]] 긴 대화에 반복 삽입한 여러 요청 중 지정된 순서의 답을 정확히 복원하는 long-context retrieval benchmark
- [[AI/benchmarks/mlcr-aa-benchmark|MLCR-AA]] 길고 분절된 의료 기록을 종합해 보험·헬스케어 사례를 검토하는 데 필요한 multi-document reasoning 능력을 평가하는 benchmark
- [AA-LCR](https://artificialanalysis.ai/evaluations/artificial-analysis-long-context-reasoning) 긴 문서 여러 개를 종합해야 답할 수 있는 질문으로 long-context reasoning을 평가하는 Artificial Analysis benchmark
- [GDP.pdf](https://artificialanalysis.ai/evaluations/gdp-pdf) 금융·의료·법률 등 10개 전문 분야의 표·차트·작은 글씨가 포함된 실제 PDF에 관한 질문을 모든 채점 기준 충족률(All-pass)로 평가하는 benchmark. v1.1은 100개 과제·채점 기준 1,275개이며, 모델이 agent로 문서를 읽고 agent judge가 채점해 이전 버전과 점수를 비교하지 않는다
- [GraphWalks](https://huggingface.co/datasets/openai/graphwalks) 긴 edge list에서 BFS·parent 탐색 결과를 복원하는 multi-hop 추론 benchmark. 입력 길이·문항 구성·F1을 구분한다
- [HANDBOOK.md](https://surgehq.ai/benchmarks) 100쪽 분량의 업무 규정을 읽고 끝까지 지키며 과제를 수행하는지 평가하는 Surge benchmark. 최고 effort 점수만 공개하고 비용과 신뢰구간은 없다

## Multimodal 이해

- [Chartography](https://github.com/surge-ai/chartography) 전문 차트를 읽고 질문에 답하는 시각 자료 이해 benchmark
- [LVBench](https://github.com/zai-org/LVBench) 장시간 영상의 정보 추출·이해를 평가하는 benchmark. 모델별 frame 수·sampling 조건을 함께 확인한다. 공식 페이지 표의 최신 행이 2025-05-29라 최근 모델은 출시 자료의 측정 조건을 확인한다
- [Blueprint-Bench 2](https://andonlabs.com/evals/blueprint-bench-2) 아파트 내부 사진으로 평면도를 그리게 해 공간 이해를 평가하는 Andon Labs benchmark. 사람 기준선과 함께 비교하며 effort는 표시하지 않는다
- [MMMU-Pro](https://mmmu-benchmark.github.io/) 여러 전문 분야의 이미지·텍스트 문제를 결합한 multimodal 추론 benchmark. 모델별 reasoning effort와 평가 조건을 구분한다

- [AA-3D](https://artificialanalysis.ai/evaluations/aa-3d) v1.0은 55개 3D 브라우저 과제를 오프라인 Stirrup harness에서 생성하고 사람의 블라인드 쌍대 선호를 Elo와 95% 신뢰구간으로 집계하는 평가
- [BenchCAD](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 공학 도면과 rendering 이미지로 부품·조립체·회로기판을 다시 만드는 시각·공간 추론 benchmark. 도구 제공 여부와 버전을 구분한다

## 로보틱스

- [RoboDojo Sim](https://robodojo-benchmark.com/) 카메라 영상을 바탕으로 simulation의 두 팔 robot을 제어하는 benchmark. Anthropic 내부 최고 effort 실행과 다른 harness·전용 robot system의 결과를 분리한다
- [ERQA](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) 실제 이미지의 공간·궤적·행동·과제 추론을 객관식 400문항으로 평가하는 Google DeepMind benchmark

## 보안·안전장치

- [CWE-bench](https://cwe-bench.com/) software 취약점의 감사·수정 능력을 평가하는 benchmark. 현행 v2는 250과제를 4회씩 실행하며 비용을 함께 공개한다. 버전과 Pass@1·Pass@4를 구분한다
- [Gray Swan IPI](https://deepmind.google/models/evals-methodology/gemini-4-argon) 간접 prompt injection 공격에 대한 방어를 평가한다. IPI 2.0은 이전 IPI와 시나리오 구성이 달라 비교하지 않는다. 모델 출시 자료의 결과를 사용할 때 공격 시도 횟수와 attack success rate를 함께 확인한다
- [CyberBench](https://www.vals.ai/benchmarks/cyber) 보안 취약점 PoC·patch 과제를 평가하는 Vals benchmark. safeguard 거절과 fallback 처리 방식에 따라 점수가 크게 달라진다
- [SRE Bench](https://www.vals.ai/benchmarks/srebench) software reverse engineering 과제를 평가하는 Vals benchmark
- [CVE Rediscovery](https://www.anthropic.com/claude-fable-and-mythos-5-2) 공개 CVE 수정 전 저장소 snapshot에서 취약점을 재발견하는 Anthropic 내부 평가. 2026년 10월 1,829 CVE 결과는 safeguard 미적용 조건이며 발견률·비용·effort를 함께 확인한다
- [CyScenarioBench](https://www.anthropic.com/claude-fable-and-mythos-5-2) cyber scenario 수행 능력을 평가한다. lab별 task set이 달라 발표 표의 타사 점수를 같은 과제 우열로 비교하지 않는다

## 성능 변동 추적

- [MarginLab Claude Code tracker](https://marginlab.ai/trackers/claude-code/) 같은 과제를 매일 반복 실행해 출시 후 Claude Code 통과율의 통계적 저하를 탐지하는 tracker. 기준선 수집 기간에는 판정하지 않는다. [Codex tracker](https://marginlab.ai/trackers/codex/)도 있으며, SWE-Bench Pro에서 고른 일부 과제를 Codex CLI로 매일 실행한다
- [livenerf](https://github.com/ninjahawk/livenerf) 출시 후 model 성능 저하 여부를 반복 측정으로 판정하는 open source tracker
- [AI Stupid Level](https://aistupidlevel.info/) model별 성능 변동을 주기적으로 측정해 공개하는 tracker
- [BridgeBench Nerf Bench](https://www.bridgebench.ai/nerf-bench) 비공개 50개 coding·reasoning 과제를 세션마다 3회씩 실행해, 출시일 세션을 100%로 고정하고 정답률 60%·출력 토큰 20%·비용 20%를 합성한 power로 비교하는 성능 변동 tracker. 90~110%를 정상 분산으로 보고, 밖의 결과는 연속 두 세션에서 확인돼야 게시한다([방법론](https://www.bridgebench.ai/blog/the-methodology-of-nerfbench))
