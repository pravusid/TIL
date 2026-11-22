---
tags:
  - kamal
  - deployment
  - docker
---

# Kamal Deploy

<https://kamal-deploy.org/docs/installation/>

> 기준: Kamal 2.x
> 핵심 원칙: **앱만 교체하면 `redeploy`, 서버·프록시 상태까지 관리하면 `deploy`**

## 명령별 역할

| 명령                       | 용도                                                  |
| -------------------------- | ----------------------------------------------------- |
| `kamal setup`              | 신규 서버 최초 구성 및 배포                           |
| `kamal deploy`             | 앱 배포 + 프록시 확인 + Registry 로그인 + 리소스 정리 |
| `kamal redeploy`           | 기존 정상 환경에서 앱만 빠르게 재배포                 |
| `kamal prune all`          | 오래된 이미지·컨테이너 정리                           |
| `kamal rollback <VERSION>` | 이전 버전으로 복구                                    |

## 기본 배포 흐름

### 1. 최초 배포

```bash
kamal setup
```

- 신규 서버 대상
- Docker 설치 확인
- Accessory 기동
- 프록시 및 애플리케이션 배포
- 최초 배포에 `redeploy` 사용 금지

### 2. 두 번째 배포부터

일반 코드 변경:

```bash
kamal redeploy
```

- 애플리케이션 코드 변경
- 패키지·의존성 변경
- Dockerfile 변경
- 일반적인 기능 및 버그 수정

다음 조건이면 `deploy` 사용:

```bash
kamal deploy
```

- 서버 상태가 불확실함
- Registry 인증 변경·만료 가능성
- `kamal-proxy` 중단 가능성
- 오래된 이미지 정리가 필요함
- 인프라 관련 설정 변경

### 3. 짧은 시간 내 연속 배포

```bash
kamal redeploy --lock-wait
```

- 수정과 배포를 여러 번 반복
- 프록시 확인 및 prune 반복 생략
- 다른 배포가 진행 중이면 종료될 때까지 대기

연속 배포 종료 후 필요 시 정리:

```bash
kamal prune all
```

CI에서는 중간 커밋을 모두 배포하지 않고 최신 작업만 남기도록 설정:

```yaml
concurrency:
  group: production-deploy
  cancel-in-progress: true
```

## 주요 예외 시나리오

| 시나리오                     | 권장 명령                                |
| ---------------------------- | ---------------------------------------- |
| 완전 신규 서버               | `kamal setup`                            |
| 기존 서버에 일반 코드 배포   | `kamal redeploy`                         |
| 환경변수·Secret만 변경       | `kamal redeploy --skip-push`             |
| 신규 서버 추가               | `kamal setup --hosts=<HOST>`             |
| 서버·프록시 상태가 불확실    | `kamal deploy`                           |
| Registry 인증 변경           | `kamal deploy`                           |
| Registry 로그인을 별도 수행  | `kamal registry login && kamal redeploy` |
| 도메인·SSL·프록시 설정 변경  | `kamal deploy`                           |
| 프록시 자체 재기동           | `kamal proxy reboot`                     |
| 다중 서버 프록시 순차 재기동 | `kamal proxy reboot --rolling`           |
| 오래된 이미지 누적           | `kamal prune all` 또는 `kamal deploy`    |
| DB·Redis Accessory 변경      | `kamal accessory reboot <NAME>`          |
| 잘못된 배포 복구             | `kamal rollback <VERSION>`               |
| 현재 앱 컨테이너만 재기동    | `kamal app boot`                         |

## `deploy`와 `redeploy` 선택 기준

### `redeploy` 사용

- 서버와 프록시가 정상임
- 앱 컨테이너만 교체하면 됨
- 배포 빈도가 높음
- Registry 로그인과 prune을 별도 관리함
- 배포 작업 범위를 최소화하려는 경우

### `deploy` 사용

- 서버 상태를 신뢰하기 어려움
- 프록시 실행 여부를 보장해야 함
- Registry 인증을 갱신해야 함
- 오래된 이미지·컨테이너를 정리해야 함
- 별도 유지보수 자동화가 없음

## 권장 운영안

```bash
# 최초 배포
kamal setup

# 평상시 코드 배포
kamal redeploy --lock-wait

# 서버 상태 점검 및 정리가 필요한 배포
kamal deploy --lock-wait

# 연속 배포 후 정리
kamal prune all

# 장애 발생 시 버전 확인 및 복구
kamal app containers -q
kamal rollback <VERSION>
```

## 최종 판단 규칙

```text
신규 서버를 준비한다
→ setup

정상 서버에서 앱만 변경한다
→ redeploy

프록시·Registry·디스크 상태까지 관리한다
→ deploy

현재 이미지로 설정만 다시 적용한다
→ redeploy --skip-push

이전 정상 버전으로 복구한다
→ rollback
```
