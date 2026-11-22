# ai-agent-cost-effectiveness-comparison

## GPT-5.6 Luna와 DeepSeek V4 Flash 비교

> [!note] 비교 기준
> `GPT-5.6 Luna (max)`와 `DeepSeek V4 Flash 0731 (Reasoning, Max Effort)`를 비교한다.
> 점수와 비용은 Artificial Analysis Intelligence Index v4.1의 표시값을 사용한다.
> Artificial Analysis의 전체 평가 비용은 단일 API 요청 비용이 아니다.

### 결론

- **순수 비용 효율은 DeepSeek V4 Flash가 우위다.** Intelligence Index는 49.93점으로 Luna의 51.24점에 근접한다.
- **최고점과 한 번에 끝내는 경험은 GPT-5.6 Luna가 우위다.** 두 모델의 차이는 작지만, 동일한 실험에서 Luna가 재시도 없이 더 빨리 끝났다.
- **Flash는 토큰을 많이 사용한다.** 낮은 토큰 단가가 실제 작업 비용과 항상 일치하지 않는다.
- **권장 기본값은 작업에 따라 다르다.** 대량 텍스트·오픈 웨이트·낮은 평가 비용은 Flash를 선택한다. 이미지 입력·한 번의 성공·재시도 비용은 Luna를 선택한다.

### 핵심 지표

| 지표                                   | GPT-5.6 Luna (max) | DeepSeek V4 Flash 0731 (max) | 해석                              |
| -------------------------------------- | -----------------: | ---------------------------: | --------------------------------- |
| Artificial Analysis Intelligence Index |              51.24 |                        49.93 | Luna가 1.31점 높다                |
| Coding Index                           |              71.45 |                        69.06 | Luna가 2.39점 높다                |
| Agentic Index                          |              45.60 |                        45.67 | 사실상 동률이다                   |
| GDPval                                 |           1,581.94 |                     1,558.61 | Luna가 23.33 Elo 높다             |
| 컨텍스트 윈도                          |          1M tokens |                    1M tokens | 동일하다                          |
| 입력 모달리티                          |      텍스트·이미지 |                       텍스트 | 이미지 작업은 Luna가 유리하다     |
| 가중치                                 |        Proprietary |                 Open weights | Flash는 자체 호스팅 선택지가 있다 |

### 가격과 평가 비용

Artificial Analysis 모델 페이지의 토큰 가격은 다음과 같다.

| 가격                  | GPT-5.6 Luna | DeepSeek V4 Flash |
| --------------------- | -----------: | ----------------: |
| 입력 / 1M tokens      |        $0.20 |             $0.14 |
| 출력 / 1M tokens      |        $1.20 |             $0.28 |
| Cache hit / 1M tokens |        $0.02 |           $0.0028 |
| Cache discount        |          90% |               98% |

Artificial Analysis Intelligence Index 전체를 실행하는 비용은 다음과 같다.

| 모델                         | 전체 평가 비용 | Intelligence Index |
| ---------------------------- | -------------: | -----------------: |
| GPT-5.6 Luna (xhigh)         |        $106.08 |              49.07 |
| GPT-5.6 Luna (max)           |        $190.87 |              51.24 |
| DeepSeek V4 Flash 0731 (max) |         $72.02 |              49.93 |

- Flash의 전체 평가 비용은 Luna max보다 약 **62% 낮다**.
- Flash는 같은 평가에서 Luna max보다 약 **2.65배 저렴하다**.
- Flash의 지능 점수는 Luna xhigh와 Luna max 사이에 있다.
- `pigeon__s`는 이 구간의 단순 보간 비용을 $148.48로 보고 Flash가 약 **2.06배 높은 비용 효율**을 보인다고 계산했다.
- Artificial Analysis는 Flash가 평가 과정에서 **2억 1천만 토큰**을 생성했다고 설명한다.
- 같은 페이지의 중앙값은 1억 토큰이다.
- 따라서 Flash는 가격은 낮지만 토큰 효율은 높지 않다.
- `pigeon__s`는 같은 지능 수준에서 Flash가 비교 가능한 GPT-Luna보다 약 **2.2배 많은 토큰**을 사용한다고 평가했다.

### 실제 코딩 테스트

| 출처                                                                                    | 관찰                                                                                                                                                                                     |
| --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [J A Z I I의 동일 프롬프트 테스트](https://x.com/notjazii/status/2083185676548469082)   | 최고 reasoning 설정에서 Luna는 Devin에서 3분 이내에 모든 작업을 한 번에 끝냈다. Flash는 AIHubMix CLI에서 움직임을 고치기 위한 추가 프롬프트가 필요했고 5분 이상 걸렸다.                  |
| [J A Z I I의 비용 보고](https://x.com/notjazii/status/2083186636968616062)              | 세 테스트 비용은 Luna 약 $0.75, Flash 약 $1.30이었다. 두 모델 모두 좋은 Minecraft clone을 만들지는 못했다.                                                                               |
| [Naymur Rahman의 게임 생성 테스트](https://x.com/naymur_dev/status/2083245446491938982) | `/design` 명령으로 같은 게임을 만들었을 때 Flash 비용은 $0.0005였다. 생성 결과는 playable했지만 움직임이 너무 빨라 두 번 수정했다. 비교 대상인 V4 Pro는 $0.0008, GLM 5.2는 $0.048이었다. |

위 실험은 모델의 절대 성능보다 **모델·하네스·Provider·재시도 정책의 조합**을 보여준다. Devin과 AIHubMix CLI가 달랐으므로 $0.75와 $1.30을 일반적인 API 비용으로 해석하면 안 된다.

### 선택 기준

| 우선순위                         | 권장 모델                    | 이유                                      |
| -------------------------------- | ---------------------------- | ----------------------------------------- |
| 대량 텍스트 처리                 | **DeepSeek V4 Flash**        | 낮은 입력·출력·캐시 가격이다              |
| Open weights와 자체 호스팅       | **DeepSeek V4 Flash**        | 가중치를 사용할 수 있다                   |
| 이미지 입력                      | **GPT-5.6 Luna**             | Flash는 텍스트 입력만 지원한다            |
| 한 번의 성공과 낮은 재시도 비용  | **GPT-5.6 Luna**             | 실사용 코딩 테스트에서 더 빠르게 완료했다 |
| 낮은 벤치마크 평가 비용          | **DeepSeek V4 Flash**        | Luna max보다 62% 낮다                     |
| 토큰 수와 지연시간의 예측 가능성 | **GPT-5.6 Luna를 우선 검증** | Flash는 더 많은 토큰을 사용할 수 있다     |

### 주의할 점

- Artificial Analysis 점수는 9개 평가를 합산한 지수다.
- 전체 평가 비용은 실제 서비스의 입력 길이·캐시 적중률·출력 길이에 따라 달라진다.
- X의 코딩 테스트는 표본이 작고 Provider와 하네스가 서로 다르다.
- `pigeon__s`가 V4 Pro preview의 토큰 감소율을 이용해 GA 비용을 $176.51로 추정한 부분은 관측값이 아닌 선형 외삽이다.
- 따라서 이 비교의 가장 안전한 결론은 **Flash는 낮은 가격의 대규모 처리용 모델이고, Luna는 재시도와 모달리티를 포함한 완성도 중심 모델**이라는 것이다.

### 출처

- [Artificial Analysis — DeepSeek V4 Flash 0731](https://artificialanalysis.ai/models/deepseek-v4-flash)
- [Artificial Analysis — GPT-5.6 Luna와 DeepSeek V4 Flash 비교](https://artificialanalysis.ai/models/comparisons/gpt-5-6-luna-vs-deepseek-v4-flash)
- [J A Z I I — DeepSeek V4 Flash vs GPT-5.6 Luna](https://x.com/notjazii/status/2083185676548469082)
- [J A Z I I — 테스트 비용](https://x.com/notjazii/status/2083186636968616062)
- [ρ:ɡeon — 토큰 효율 비교](https://x.com/pigeon__s/status/2083274394248634627)
- [ρ:ɡeon — 평가 비용 비교](https://x.com/pigeon__s/status/2083275748887154880)
- [ρ:ɡeon — V4 Pro 비용 추정](https://x.com/pigeon__s/status/2083277313257648142)
- [ρ:ɡeon — V4 Pro preview 토큰 비교](https://x.com/pigeon__s/status/2083278441940746295)
- [Naymur Rahman — 게임 생성 비용 비교](https://x.com/naymur_dev/status/2083245446491938982)
