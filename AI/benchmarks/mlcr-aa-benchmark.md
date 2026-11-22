---
title: MLCR-AA 의료 장문 추론 벤치마크 결과
tags:
  - ai
  - ai-benchmark
  - long-context
---

# MLCR-AA 의료 장문 추론 벤치마크 결과

> - 출처: [Artificial Analysis X 게시물][1](2026-08-21), [MLCR-AA leaderboard][2](2026-09-13 확인)
> - 기준: 발표 시점 게시물 차트 20개 모델, 2026-09-13 leaderboard 기본 표시 28개 모델
> - 주제: Wisedocs의 MLCR(Medical Long Context Reasoning)에서 가장 어려운 Expert·Compound 비공개 hold-out 문항을 Artificial Analysis가 독립 평가한 결과
> - 핵심 결론: 2026-09-13 기준 1위는 Claude Fable 5.1(max with fallback) 71.1%다. 모델 대부분이 source에 충실하지만(accuracy 높음) 핵심 정보를 빠뜨려(completeness 낮음) 점수를 잃는다. Anthropic 모델의 우위는 accuracy가 아니라 completeness에서 나온다.
> - 적용 조건: 의료·보험 기록 검토처럼 수십 페이지 문서를 종합해 빠짐없이 답해야 하는 업무의 model 선택에 참고한다. 비공개 dataset·LLM judge 기반이라 외부 재현은 불가능하다.

MLCR-AA는 needle 위치를 찾아 그대로 복원하는 [[AI/benchmarks/mrcr-v2-benchmark|MRCR v2]]와 달리, 긴 의료 기록 전체에서 시간 순서·인과관계·치료 경과를 추론해 전문가 답변 수준으로 종합하는 능력을 평가한다.

## 1. 벤치마크 정의와 채점 방식

### 데이터

- Wisedocs가 자사 record review 업무를 바탕으로 만든 합성(synthetic) 의료·보험 case file을 사용한다. ([Artificial Analysis][2])
- case file 크기는 leaderboard 페이지 기준 약 25,000–64,000 token이고, 게시물 기준 약 70–150페이지다. ([Artificial Analysis][2], [X][1])
- MLCR 문항은 단일 사실 검색부터 전문가 수준 임상 종합까지 6단계 난이도로 나뉜다. 공개 dataset은 [Hugging Face][5]와 [GitHub][4]에 있다.
- MLCR-AA는 공개 dataset과 별개인 **비공개 hold-out 60문항**만 평가한다. 대상은 가장 어려운 두 범주다. ([X][1])
  - **Expert**: case file 전체에 걸친 전문 임상 추론
  - **Compound**: 독립된 여러 질문을 한 query에 묶은 multi-part 추론

### 채점

1. **Conciseness gate**: 응답이 전문가 답변 길이의 5배를 넘거나 비어 있으면 judge 없이 0점이다.
2. **LLM judge panel**: 통과한 응답을 LLM judge 3개가 전문가 주석 정답과 비교하고, 과반(2/3)으로 판정한다.
   - **Accuracy**: 응답에 적힌 모든 사실이 맞는지(hallucination·오류 없음)
   - **Completeness**: 정답의 핵심 사실을 빠짐없이 포함했는지
3. **헤드라인 점수(Overall Pass Rate)**: concise하면서 accurate와 complete 판정을 모두 받은 응답의 비율이다. 문항당 3회 반복, pass@1이다.

Accuracy와 Completeness는 judge에게 전달된 응답만 분모로 삼는다. 따라서 두 지표가 모두 높아도 conciseness에서 탈락한 응답이 많으면 헤드라인 점수는 낮아진다. ([Artificial Analysis][2])

MLCR-AA는 Artificial Analysis Intelligence Index에 포함되지 않는 단독 평가다. ([Artificial Analysis][2])

## 2. 2026-09-13 leaderboard

단위: %. 페이지는 84개 모델 중 28개를 기본 표시하며, 아래 표는 그 28개다.

task당 출력 token과 비용은 페이지 데이터의 MLCR token 합계를 60 task로 나누고 모델 표준 단가(cache 미적용)를 곱해 계산한 추정치다. 이 방식으로 Claude Fable 5가 게시물의 "task당 $1"과 같은 $1.00으로 나온다.

| 순위 | 모델                             | 개발사            | Open weights |     점수 | Accuracy | Completeness | Conciseness | 출력 token/task | 비용/task |
| ---: | -------------------------------- | ----------------- | :----------: | -------: | -------: | -----------: | ----------: | --------------: | --------: |
|    1 | Claude Fable 5.1 (max, fallback) | Anthropic         |              | **71.1** |     94.8 |     **89.0** |        86.1 |          12,005 |     $1.27 |
|    2 | Claude Fable 5 (fallback)        | Anthropic         |              |     64.4 |     90.1 |         73.8 |        95.6 |           6,583 |     $1.00 |
|    3 | Claude Opus 5 (high)             | Anthropic         |              |     59.4 |     88.6 |         81.2 |        82.8 |           3,739 |     $0.43 |
|    4 | Claude Opus 5 (xhigh)            | Anthropic         |              |     58.3 |     86.5 |         81.8 |        82.2 |           4,836 |     $0.46 |
|    5 | Claude Opus 5 (medium)           | Anthropic         |              |     56.1 |     81.4 |         78.8 |        86.7 |           2,710 |     $0.40 |
|    6 | Claude Opus 5 (max)              | Anthropic         |              |     55.6 |     81.9 |         86.1 |        80.0 |           5,566 |     $0.48 |
|    7 | Claude Sonnet 5 (max)            | Anthropic         |              |     55.0 |     84.1 |         68.2 |        94.4 |          20,243 |     $0.34 |
|    8 | Claude Opus 5 (low)              | Anthropic         |              |     53.9 |     79.2 |         69.0 |        93.3 |           1,922 |     $0.38 |
|    9 | GLM-5.3-Flash                    | Z AI              |      ✓       |     51.1 |     76.4 |         63.8 |        96.7 |           5,714 |     $0.01 |
|   10 | GLM-5.3 (max)                    | Z AI              |      ✓       |     48.3 |     81.3 |         62.0 |        95.5 |           8,134 |     $0.09 |
|   11 | Muse Spark 1.3 (max)             | Meta              |              |     41.1 |     82.8 |         47.3 |        93.9 |           4,629 |     $0.07 |
|   12 | Kimi K3 (max)                    | Kimi              |      ✓       |     38.3 |     85.0 |         45.1 |        96.1 |           3,278 |     $0.17 |
|   13 | GPT-6 Astra (max)                | OpenAI            |              |     35.0 | **98.3** |         36.8 |        96.7 |           2,924 |     $0.54 |
|   14 | GPT-5.6 Terra (max)              | OpenAI            |              |     31.7 |     93.7 |         33.9 |        96.7 |           5,297 |     $0.14 |
|   15 | GPT-5.6 Sol (max)                | OpenAI            |              |     26.1 |     92.5 |         27.6 |        96.7 |           1,975 |     $0.20 |
|   16 | Gemini 3.8 Flash (high)          | Google            |              |     21.7 |     69.7 |         26.9 |        97.2 |           4,226 |     $0.05 |
|   16 | Qwen3.8 27B (xhigh)              | Alibaba           |      ✓       |     21.7 |     89.3 |         25.6 |        93.3 |           6,058 |     $0.04 |
|   18 | Muse Glimmer (high)              | Meta              |      ✓       |     20.0 |     53.2 |         33.9 |        95.0 |           2,617 |     $0.02 |
|   19 | GPT-5.6 Luna (max)               | OpenAI            |              |     19.4 |     82.8 |         21.8 |        96.7 |           2,749 |     $0.01 |
|   20 | DeepSeek V4 Pro 0813 (max)       | DeepSeek          |      ✓       |     17.8 |     81.4 |         23.4 |        92.8 |           3,876 |     $0.07 |
|   21 | MiniMax-M3                       | MiniMax           |      ✓       |     17.2 |     53.9 |         34.7 |        92.8 |           2,621 |     $0.01 |
|   22 | Grok 4.6 (high)                  | SpaceXAI          |              |     12.2 |     77.7 |         16.8 |    **99.4** |           1,897 |     $0.09 |
|   22 | Inkling                          | Thinking Machines |      ✓       |     12.2 |     53.4 |         24.7 |        96.7 |           3,061 |     $0.05 |
|   24 | Nemotron 3 Ultra                 | NVIDIA            |      ✓       |     11.1 |     43.8 |         20.5 |        97.8 |           2,306 |     $0.03 |
|   25 | Gemini 3.5 Flash-Lite            | Google            |              |      7.2 |     50.3 |         10.2 |        98.3 |           2,525 |     $0.02 |
|   26 | Mistral Medium 3.5               | Mistral           |      ✓       |      1.7 |     37.0 |          5.8 |        96.1 |           4,647 |     $0.10 |
|   27 | gpt-oss-120b (high)              | OpenAI            |      ✓       |      1.1 |     16.2 |          9.0 |        92.8 |           2,624 |     $0.01 |
|   28 | Qwen3.8 2.4T A95B                | Alibaba           |      ✓       |      0.0 |     59.0 |          0.0 |        96.1 |           1,356 |     $0.09 |

Claude Fable 5는 Opus 4.8 fallback, Fable 5.1은 기본 fallback 설정으로 평가됐다. 안전 정책으로 거절한 요청이 fallback model로 넘어간 결과가 점수에 섞일 수 있다. ([Artificial Analysis][2])

지표별 1위는 다음과 같다. 전체 84개 모델 기준이다. ([Artificial Analysis][2])

| 지표         | 1위                                   | 2위                      | 3위                         |
| ------------ | ------------------------------------- | ------------------------ | --------------------------- |
| 점수         | Claude Fable 5.1 (max, fallback) 71.1 | Claude Fable 5 64.4      | Claude Opus 5 (high) 59.4   |
| Accuracy     | GPT-6 Astra (max) 98.3                | Claude Fable 5.1 94.8    | GPT-5.6 Terra (max) 93.7    |
| Completeness | Claude Fable 5.1 (max, fallback) 89.0 | Claude Opus 5 (max) 86.1 | Claude Opus 5 (xhigh) 81.8  |
| Conciseness  | Nova Lite 100.0                       | Grok 4.6 (high) 99.4     | Gemini 3.1 Pro Preview 99.4 |

## 3. 발표 시점 결과 (2026-08-21)

게시물 차트에는 20개 모델이 실렸다. 게시물 이후 출시된 Claude Fable 5.1, GPT-6 Astra, Muse Spark 1.3, GLM-5.3-Flash, Gemini 3.8 Flash가 leaderboard에 추가됐고, 차트에 있던 모델의 점수는 2026-09-13 leaderboard와 같다. 아래는 2026-09-13 기본 표시 28개에 없는 모델만 옮긴 것이다. ([X][1])

| 모델                         | 점수 |
| ---------------------------- | ---: |
| Qwen3.8 Max                  | 19.4 |
| Gemini 3.1 Pro Preview       | 15.6 |
| Gemini 3.7 Flash (high)      | 15.0 |
| DeepSeek V4 Flash 0731 (max) | 13.3 |
| GLM-5.2 (max)                |  7.2 |
| Gemini 3.1 Flash-Lite        |  6.1 |

게시물의 주요 발견은 다음과 같다. ([X][1])

- 의료 기록 검토는 AI로 부분적으로 가능하지만 비용이 높고 개선 여지가 크다. 1위 Claude Fable 5가 task당 $1에 64.4%이고, 차트 모델의 중앙값은 15% 미만이다.
- 모델의 약 40%가 accuracy 80%를 넘지만, 대부분은 completeness가 50% 미만이다. 즉 보고한 내용은 대체로 맞지만 많은 정보를 빠뜨린다.
- GPT-5.6 Terra (max)는 당시 accuracy 1위(93.7%)였지만 completeness 때문에 10위에 머물렀다.
- Anthropic 모델의 accuracy는 최상위 OpenAI 모델과 비슷하거나 낮다. 차이는 전문가 답변의 범위를 빠짐없이 다루는 completeness에서 나온다.
- Claude Opus 5는 effort에 따라 53.9–59.4%이고, 발표 시점 open weights 1위는 Kimi K3 (max) 38.3%였다.

## 4. 해석

### Accuracy가 아니라 Completeness가 순위를 가른다

2026-09-13 기준 28개 중 16개 모델이 accuracy 80%를 넘지만, completeness 50% 이상은 10개뿐이다. 점수 상위 10개 모델은 모두 completeness 60% 이상이다.

가장 극단적인 사례는 GPT-6 Astra (max)다. accuracy 98.3%로 전체 1위지만 completeness가 36.8%라 점수는 35.0%로 13위다. GPT-5.6 Sol·Terra·Luna도 같은 패턴이다. OpenAI 모델은 짧고 정확하게 답하지만 전문가 답변이 요구하는 세부 사항을 덜 포함한다.

### Effort를 올린다고 점수가 오르지 않는다

Claude Opus 5는 high 59.4% > xhigh 58.3% > medium 56.1% > max 55.6% > low 53.9% 순이다. max는 completeness가 86.1%로 가장 높지만 conciseness가 80.0%로 가장 낮아, 길이 제한에 걸린 응답이 늘면서 점수가 떨어진다. 이 benchmark에서는 max보다 high가 점수와 비용 모두 유리하다.

Claude Sonnet 5 (max)는 task당 출력 token이 20,243개로 가장 많지만 점수는 Opus 5 (low)와 비슷하다.

### Open weights 모델

발표 시점 open weights 1위는 Kimi K3 (max) 38.3%였지만, 2026-09-13 기준으로는 GLM-5.3-Flash가 51.1%로 앞선다. 추정 비용은 task당 약 $0.01로 Claude Fable 5.1의 약 1/100 수준이다.

Qwen3.8 2.4T A95B는 accuracy 59.0%인데 completeness가 0.0%로 점수 0%다. 페이지에서 원인은 확인되지 않는다.

## 5. 해석할 때 주의할 점

- **재현 불가**: 평가 문항은 비공개 hold-out이고 채점은 LLM judge panel이 한다. 공개 dataset 결과와 직접 비교할 수 없으며, judge model과 기준에 따라 점수가 달라질 수 있다.
- **Fallback 설정**: Claude Fable 계열 점수에는 안전 정책 거절 시 다른 model로 넘긴 결과가 포함될 수 있다.
- **입력 token 차이**: 같은 case file인데도 Anthropic 모델의 task당 입력 token은 약 67,000개, 다른 개발사 모델은 약 39,000–45,000개다. tokenizer 차이로 보이며, 비용 비교 시 단가만 보면 안 된다.
- **비용은 추정치**: 이 문서의 task당 비용은 token 합계와 표준 단가로 계산한 값이다. 실제 청구액은 cache, batch 할인, 재시도에 따라 달라진다.
- **기본 표시 모델만 수록**: leaderboard는 84개 모델을 평가했지만 이 문서의 표는 기본 표시 28개와 게시물 차트 20개를 합친 범위다.

관련 문서: [[AI/claude/claude-opus-5|Claude Opus 5]], [[AI/claude/claude-fable-5.1|Claude Fable 5.1]]

## 참고 자료

[1]: https://x.com/ArtificialAnlys/status/2090836826487734494 'Artificial Analysis — Announcing MLCR-AA'
[2]: https://artificialanalysis.ai/evaluations/mlcr-aa 'Medical Long Context Reasoning (MLCR-AA) | Artificial Analysis'
[3]: https://www.wisedocs.ai/blogs/medical-long-context-reasoning 'Wisedocs — Medical Long Context Reasoning'
[4]: https://github.com/Wisedocs-AI/medical-long-context-reasoning 'Wisedocs-AI/medical-long-context-reasoning'
[5]: https://huggingface.co/datasets/Wisedocs/mlcr-dataset 'Wisedocs/mlcr-dataset · Hugging Face'

- [Wisedocs MLCR 발표][3]
- [MLCR GitHub 저장소][4]
- [MLCR 공개 dataset][5]
