# Claude

#claude

Claude의 모델별 평가와 데이터 처리 정책은 `AI/claude/`에서 관리한다.

## 모델

- [[AI/claude/claude-model-selection|Claude 모델·effort 선택 가이드]] — Fable 5.2·Opus 5.6·Sonnet 5.6·Haiku 5.5 및 검증 조직용 Mythos 5.2의 작업 유형별 모델·effort 권장안, 비교 단위별 frontier, 변경 이력
- [[AI/claude/claude-opus-5.6|Claude Opus 5.6]] — 공식·독립 평가, 낮은 effort의 성능 향상, 문서 산출물 후퇴, 목적별 effort 운영안, safeguard·API 전환
- [[AI/claude/claude-sonnet-5.6|Claude Sonnet 5.6]] — 공식·독립 평가, 코드 리뷰·자동화의 저비용 활용, Opus 5.6 승격 기준, 기본 effort 변경·API 전환
- [[AI/claude/claude-fable-5.2|Claude Fable 5.2]] — 공식·독립 평가, effort별 성능·비용, Opus 승격 기준, preserved thinking·구독 출시 혜택
- [[AI/claude/claude-haiku-5.5|Claude Haiku 5.5]] — 100K 가격 구간, 대량·subagent 용도, effort별 독립 평가, safeguard·API 전환
- [[AI/claude/claude-sonnet-5.5|Claude Sonnet 5.5]] — 공식·독립 벤치마크(AA, Vals, CursorBench, Coding Agent Index 등), Opus 5.5와의 역할 분담, 목적별 effort 운영안, API breaking change, 사용자 반응
- [[AI/claude/spending-your-effort|Claude Code에서 effort를 어디에 쓸 것인가]] — effort의 의미, 빌드 실험과 Terminal-Bench 3.0 실패 유형 분석, 작업별 effort 선택 기준 (Opus 5.5·Fable 5.1 기준)
- [[AI/claude/claude-opus-5.5|Claude Opus 5.5]] — 공식·독립 벤치마크(AA, Vals, CursorBench, ARC-AGI 등), 목적별 effort 운영안, safeguard 변경, 사용자 반응
- [[AI/claude/claude-fable-5.1|Claude Fable 5.1]] — 코딩·전문 산출물·과학 연구 성능, effort별 효율, 사실성과 fallback, API 전환 호환성
- [[AI/claude/claude-opus-5|Claude Opus 5]] — 벤치마크, 비용·성능, effort 선택, 기존 워크플로 호환성

## 데이터 처리 정책

- [[AI/claude/claude-privacy|Claude 데이터 처리 정책]] — Fable 5·Mythos급 모델의 데이터 보관, ZDR, 소비자 개인정보 보호정책

## 성능 변동

- [[AI/claude/claude-fable-5-reasoning-reduction|Fable 5 추론량 감소 분석과 성능 저하 논쟁]] — 같은 effort에서 실제 thinking token이 작고 조각나며 줄었다는 원문 분석(The Inference Gap)과 HN 찬반 의견
