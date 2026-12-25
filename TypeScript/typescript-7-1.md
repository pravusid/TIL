# TypeScript 7.1 발표

> [!tldr]
> Daniel Rosenwasser, [Announcing TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/) · 2026-12-17 · TypeScript 7.1 정식판
>
> TypeScript 7.1은 네이티브 컴파일러의 구문·타입 분석 API를 공개하고 content mapper로 다른 파일 형식까지 지원한다. TypeScript 팀이 기본 타입 검사 스레드 4개와 `--noEmit`으로 측정한 5개 프로젝트에서 7.0 대비 빌드 시간은 16.9~54.2%, 최대 상주 메모리 사용량(Peak RSS)은 26.6~49.2% 줄었다. 업그레이드할 때는 DOM 선언과 분배 조건부 타입의 제약을 확인한다.

```sh
npm install -D typescript
```

Beta 이후 팀은 API와 content mapper 기본값을 개선하고 동적 import 확장자 변환을 끄는 옵션과 실험적 WebAssembly 패키지를 추가했다. RC 이후에는 API 문서와 content mapper 예제를 보강했다.

## Ambient module에서 import attributes 검사

같은 파일도 로더가 텍스트로 읽으면 `string`, 바이트로 읽으면 `Uint8Array`가 된다. 이제 프로젝트에서 경로 패턴과 `with` 속성을 함께 선언해 반환 타입을 구분하고 필수 속성 누락을 잡을 수 있다.

```ts
declare module "*" with { type: "text" } {
    const content: string;
    export default content;
}
```

이 선언과 일치하면 TypeScript는 파일 존재 여부를 검사하지 않는다. 경로 오류는 번들링이나 실행 시 드러난다. TypeScript 팀은 전역 타입 환경 차이와 향후 내장 선언과의 충돌을 고려해 각 프로젝트에서 필요한 선언을 직접 관리하도록 권한다. 내장 라이브러리에는 이 선언이 없다.

## Source phase imports

ECMAScript 제안인 `import source`는 런타임이 모듈을 파싱하고 분석한 뒤, 의존성을 로드하거나 코드를 실행하기 전의 객체를 가져온다. 예를 들어 WebAssembly 모듈을 가져와 나중에 인스턴스화할 수 있다.

```ts
import source SuperFastThing from "./super-fast-thing.wasm";
```

정적 `import source` 문은 default import만 허용하며 타입은 `AbstractModuleSource`다. `--module`은 `esnext`, `nodenext`, `preserve` 중 하나로 지정하고 `--lib` 또는 `--target`에 `esnext`를 설정한다.

동적으로는 `await import.source("./plugin.wasm")`을 사용한다. 같은 모듈을 정적·동적으로 가져오면 동일한 객체를 얻으므로 `Map`의 키나 `Set`의 원소로 쓸 수 있다. 반면 `WebAssembly.instantiate`는 호출할 때마다 새 인스턴스를 만든다.

발표 당시 최신 Node.js는 WebAssembly source import를 지원했다. JavaScript source import는 아직 여러 실행 환경과 도구에서 지원하지 않으며, 가져온 객체를 `import()`에 직접 넘기는 방식도 향후 가능성으로만 제시됐다.

## ES2026과 새 라이브러리 메서드

`--target es2026`과 `--lib es2026`이 안정화됐다. 주요 변화는 라이브러리 타입 선언에 있다.

- `Math.sumPrecise()`, `Iterator.concat()`, `Error.isError()`, `Array.fromAsync()`
- `JSON.rawJSON()`과 원문 텍스트를 사용하는 `JSON.parse()` 오버로드
- `Map`과 `WeakMap`의 `getOrInsert()`, `getOrInsertComputed()`
- `Uint8Array`의 정적 메서드 `fromHex()`, `fromBase64()`와 인스턴스 메서드 `toHex()`, `setFromHex()`, `toBase64()`, `setFromBase64()`

`--lib esnext`에는 제안 단계인 `Promise.allKeyed`, `Promise.allSettledKeyed`, `Iterator.zip`, `Iterator.zipKeyed` 등의 선언이 추가됐다.

## TypeScript 7.1 API

도구 개발자는 동기식 `typescript/sync` 또는 Promise 기반 `typescript/async`로 컴파일러 옵션, 프로그램, 타입 검사기에 접근한다. `typescript/ast`는 노드 타입과 enum을, `typescript/ast/is`는 타입 가드를, `typescript/ast/factory`는 노드 생성과 불변 갱신 함수를 제공한다.

### Snapshot으로 변경 반영

`api.createSnapshot`은 특정 시점의 모든 프로젝트와 프로그램 상태를 담는다. 편집기에서 파일이 바뀌면 `snapshot.update(/*...*/)`로 기존 상태에서 새 snapshot을 만들어 데이터 전송과 재분석을 줄일 수 있다.

`update()` 이후에도 이전 snapshot을 해제하기 전까지는 변경 전후의 진단 결과를 비교할 수 있다. 다만 서로 다른 snapshot의 `Program`, `Project`, 타입 검사기에서 얻은 객체를 섞어 사용하면 안 된다.

### API 리소스 해제

`API`, `Program`, `Snapshot`은 모두 `Disposable` 객체다. JavaScript의 가비지 컬렉터에만 맡기면 Go 런타임에 할당한 메모리가 누수될 수 있다. `using`으로 선언하면 스코프를 벗어날 때 자동으로 해제된다. 직접 관리할 때는 각각 `api.close()`, `program.dispose()`, `snapshot.dispose()`를 호출한다. 해제한 객체는 다시 사용할 수 없다.

### 파일 시스템 선택

기본값은 호스트 파일 시스템이다. `typescript/fs`로 요청별로 파일을 구성할 수 있다.

| 함수 | 파일을 찾는 방식 |
| --- | --- |
| `createFileSystem(files)` | 명시한 파일과 마운트만 사용한다. |
| `createFileSystemWithLib(files)` | 컴파일러 기본 라이브러리도 읽기 전용으로 마운트한다. |
| `createFileSystemLayer(files)` | 지정한 파일만 덮어쓰고 나머지는 기존 snapshot 또는 호스트에서 찾는다. |
| `createFileSystemFromSnapshot(oldSnapshot, extraFSLayer?)` | 이전 snapshot의 가상 파일 변경을 다시 적용하고 필요하면 변경을 더한다. |

파일 감시는 도구 개발자가 별도로 구현해야 한다. 파일 생성·삭제·수정 내역은 `snapshot.update()`의 `fileNotifications` 옵션으로 전달한다. 호스트 파일 시스템에 반영되지 않은 가상 파일의 변경 내용은 추가 파일 시스템 레이어로 제공한다.

### Content mapper로 원본 파일 위치 추적

Content mapper는 Vue 같은 단일 파일 컴포넌트에서 TypeScript가 분석할 가상 파일을 만들고 진단 위치를 원본에 연결한다. `tsconfig.json` 최상위 `contentMappers`에 패키지를 등록한다. `@vue/content-mapper`는 기본적으로 `.vue`를 처리한다. 기본 확장자가 없거나 적용 범위를 좁히려면 `extensions`를 지정한다. 일부 패키지는 발표 당시 pre-release로만 제공됐다.

Content mapper는 임의의 외부 코드를 실행할 수 있으므로 등록 후 실행 권한도 부여해야 한다.

- CLI에서는 `tsc --runExternalCode`로 실행한다.
- VS Code에서는 워크스페이스를 신뢰하고 content mapper 실행도 허용해야 한다. TypeScript 7 확장의 `js/ts.contentMappers.enabled` 설정으로 기능을 끌 수 있다.

## 동적 import 확장자 변환 끄기

`--rewriteRelativeImportExtensions`는 `import(dir + "/foo.ts")`처럼 인수가 리터럴이 아닌 `import()`와 `require()`에 런타임 변환 함수를 추가한다. Content mapper가 `outputExtensions`와 `include` glob을 함께 지정하면 함수가 출력 경로를 안정적으로 결정할 수 없어 동적 경로에서 오류가 발생한다.

`--disableDynamicImportExtensionRewriting`을 켜면 정적 상대 경로 변환은 유지하고 런타임 함수 생성을 끈다. 개발자나 다른 도구가 동적 경로를 작성하고 실행 시 올바르게 해석되는지 확인해야 한다.

## 실험적 WebAssembly 지원

`@typescript/typescript-wasip1-wasm`의 `lib/tsc.wasm`을 `typescript/wasm`으로 인스턴스화하거나 WASI 런타임에서 CLI 또는 LSP 서버로 실행할 수 있다. TypeScript Playground와 웹용 VS Code 확장에서도 이 기능을 활용한다.

## TypeScript 7.0과 7.1의 성능 비교

TypeScript 팀은 타입 검사기 사이의 파일 배분과 내부 자료 구조를 개선하고 단일 파일 변경 시 프로그램 재사용을 늘렸다. 아래 원문 그래프는 프로젝트별로 두 버전의 빌드 시간(초)과 Peak RSS(MiB)를 비교한다. 두 지표 모두 낮을수록 좋다.

![프로젝트별 빌드 시간](imgs/typescript-7-1-wall.webp)
![프로젝트별 Peak RSS](imgs/typescript-7-1-mem.webp)

원문 표 두 개를 합쳤다. 기본 타입 검사 스레드 4개와 `--noEmit`을 사용한 결과다.

| 프로젝트 | 시간(초) 7.0 → 7.1 | 속도 향상 | 시간 감소 | Peak RSS(MiB) 7.0 → 7.1 | Peak RSS 감소 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bluesky | 3.97 → 3.3 | 1.2배 | 16.9% | 2,036 → 1,466 | 28.0% |
| mui-docs | 19.1 → 8.77 | 2.2배 | 54.2% | 7,043 → 3,580 | 49.2% |
| sentry | 17.5 → 12.8 | 1.4배 | 26.6% | 6,459 → 4,668 | 27.7% |
| t3code-server | 23 → 16.9 | 1.4배 | 26.5% | 6,716 → 4,768 | 29.0% |
| vscode | 19.4 → 14.9 | 1.3배 | 23.0% | 8,401 → 6,162 | 26.6% |

## 업그레이드 시 달라지는 타입 검사

### DOM 선언

DOM 선언 변경으로 `lib.d.ts`를 사용하는 기존 코드에서 새 오류가 발생할 수 있다.

### 분배 조건부 타입의 제약 검사

`Show<A, B>`는 `B`가 `A`의 하위 타입이어야 한다. `Issue`도 같은 제약을 선언하지만, 조건부 타입이 유니온의 각 구성원으로 분배되면 분기 안의 `A`는 원래보다 좁아진다.

```ts
type Show<A extends number, B extends A> = `${B} extends ${A}`;

type Issue<A extends number, B extends A> =
    A extends B ?
        never :
        Show<A, B>;

type UhOh = Issue<0 | 1, 0>;
```

TypeScript 7.0까지는 `UhOh`의 결과가 `"0 extends 1"`이었다. `A`가 `0`인 분기는 `never`가 되고, `1`인 분기는 `Show<1, 0>`이 되기 때문이다. `0`은 원래 유니온 `0 | 1`의 하위 타입이지만 `1`의 하위 타입은 아니다.

TypeScript 7.1은 `Issue`를 선언할 때부터 거짓 분기의 `Show<A, B>`에서 `B`가 제약을 충족하지 못한다고 보고한다. 불필요한 제약은 제거하고 필요한 관계는 조건부 타입으로 추가 검사한다.

## 향후 계획

TypeScript 팀은 발표 당시 7.2에서도 빌드 속도와 메모리 효율을 개선할 계획이라고 밝혔다.
