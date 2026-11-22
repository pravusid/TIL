# Node.js의 가상 파일시스템 `node:vfs`

## TLDR

- 주제: 가상 파일시스템과 기존 `fs`·모듈 로더의 통합.
- 핵심 결론: 메모리·ZIP·실행파일의 파일을 동일한 API로 읽고 import한다.
- 적용 조건: `--experimental-vfs`가 필요한 experimental 기능. 버전·provider별 지원을 확인한다.

## VFS의 개념과 목적

VFS(Virtual File System)는 데이터를 **경로가 있는 파일·디렉터리 트리로 다루게 하는 추상화**다. 파일 내용은 디스크뿐 아니라 메모리·ZIP·실행파일 내부에도 저장할 수 있으며, 실제 저장·읽기는 provider가 담당한다.

Node.js 애플리케이션과 의존성은 보통 `fs`로 설정·템플릿을 읽고 경로로 모듈을 불러온다. 파일을 ZIP이나 실행파일에 넣으면 이 코드를 그대로 쓰기 어렵다. `node:vfs`는 가상 트리를 기존 API에 연결해, **저장·배포 방식이 달라져도 파일을 사용하는 코드를 유지**하게 한다.

예를 들어 테스트 fixture를 임시 디렉터리 대신 메모리에 만들거나, 패키징한 설정 파일을 별도 asset API 없이 읽을 수 있다.

## 기초 사용법

[공식 문서](https://nodejs.org/docs/v26.10.0/api/vfs.html#basic-usage)의 API를 바탕으로 구성한 예제다. `example.mjs`로 저장한다.

```js
import { create } from 'node:vfs';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

using files = create();
files.writeFileSync('/message.txt', '가상 파일입니다');
files.writeFileSync('/answer.mjs', 'export default 42;');

console.log(files.readFileSync('/message.txt', 'utf8'));

const mountedRoot = files.mount();
console.log(readFileSync(join(mountedRoot, 'message.txt'), 'utf8'));

const answer = await import(`${files.mountPointURL}/answer.mjs`);
console.log(answer.default); // 42
```

```sh
node --experimental-vfs example.mjs
```

1. `create()`는 기본적으로 메모리 트리를 만든다. mount 전에는 VFS 인스턴스의 메서드로 `/message.txt`에 접근한다.
2. `mount()`는 트리를 기존 `fs`·모듈 로더에 연결하고 자동 할당한 경로를 반환한다. 이후에는 이 경로를 사용한다.
3. 동적 import에는 `file:` URL인 `mountPointURL`을 사용한다.
4. `using`은 범위를 벗어날 때 자동 unmount한다. 명시적으로 해제하려면 `unmount()`를 호출한다.

## mount의 경계

- 실제 경로를 덮는 overlay와 디스크 fallback은 없다.
- 모듈 해석의 상위 디렉터리 탐색은 mount에서 멈춘다. 절대경로로 실제 파일에도 접근한다.

## 저장 방식과 배포

- `MemoryProvider`: 기본값인 메모리 트리.
- `RealFSProvider`: 실제 디렉터리 매핑.
- `ZipProvider`: ZIP 접근. 재귀 `readdir`·symlink·watch 미지원.

- SEA의 `"useVfs": true`는 읽기 전용이다. 의존성은 직접 패키징하며 `useSnapshot`·`useCodeCache`와 병용하지 못한다.
- 26.10.0의 `--vfs-load=app.zip`은 mount 후 진입점을 실행한다.

## 주의할 경계

- **VFS는 sandbox가 아니다.** 비신뢰 코드에는 별도 격리가 필요하다.
- 동기 ZIP 압축·해제는 event loop를 막는다. 시작 속도는 측정해야 한다.
- native addon·FFI는 플랫폼에 따라 임시 파일을 사용한다. OS·아키텍처·ABI 호환성도 필요하다.
- unmount는 로더 캐시만 정리하며 코드·timer를 종료하지 않는다. 자동 hot reload도 없다.
