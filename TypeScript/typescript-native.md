# TypeScript Native (A 10x Faster TypeScript)

- <https://devblogs.microsoft.com/typescript/typescript-native-port/>
- <https://github.com/microsoft/typescript-go>
- <https://github.com/microsoft/typescript-go/discussions/categories/faqs>
- <https://devblogs.microsoft.com/typescript/progress-on-typescript-7-december-2025/>

## TypeScript 6.0

> JavaScript 기반 컴파일러의 마지막 버전이다. TypeScript 7.0 네이티브 전환을 준비할 수 있도록 여러 설정의 기본값을 변경했다.

- <https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/>
- <https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#the---stabletypeordering-flag>
- <https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/#breaking-changes-and-deprecations-in-typescript-6.0>
- <https://github.com/andrewbranch/ts5to6>

## TypeScript 7.0

> [!tldr]
> **출처:** [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) · **기준:** 2026-07-08, TypeScript 7.0

TypeScript 7은 TypeScript를 Go로 다시 작성한 네이티브 포트다. 기존 코드베이스의 구조와 논리를 최대한 충실하게 유지해 두 컴파일러가 일관되고 호환되는 결과를 내도록 했다. 새 코드베이스는 네이티브 코드의 속도와 공유 메모리 멀티스레딩, 여러 최적화를 활용해 전체 빌드를 일반적으로 8~12배 빠르게 처리한다.

다른 릴리스와 마찬가지로 npm에서 설치할 수 있다.

```sh
npm install -D typescript
```

이 명령은 새 `tsc` 실행 파일을 워크스페이스에 설치한다. 설치한 컴파일러는 `npx tsc`로 실행할 수 있다. TypeScript 7은 Language Server Protocol(LSP)을 지원하므로 VS Code, Visual Studio, WebStorm 등 최신 편집기에서도 사용할 수 있다. VS Code는 [TypeScript 7 전용 확장](https://marketplace.visualstudio.com/items?itemName=TypeScriptTeam.native-preview)을 제공하며, Visual Studio는 워크스페이스에 따라 TypeScript 7을 자동으로 활성화한다.

### 더 빨라진 TypeScript의 의미

TypeScript는 개발 과정 전반에 관여한다. 편집기에서 프로젝트를 열고, *find all references*를 실행하고, 코드를 수정하면서 자동 완성과 실시간 진단을 받고, `tsc` 또는 `tsc --watch`로 빌드한다. TypeScript 7은 이 모든 피드백 과정을 단축한다.

- 편집기가 프로젝트를 처음 불러오는 시간
- _find all references_, 자동 완성, 진단의 응답 시간
- 전체 빌드와 `--watch` 모드의 반복 빌드 시간

같은 장비에서 대규모 오픈 소스 코드베이스의 전체 빌드 시간을 측정한 결과는 다음과 같다.

| 코드베이스 | TypeScript 6 | TypeScript 7 | 속도 향상 |
| ---------- | -----------: | -----------: | --------: |
| vscode     |      125.7초 |       10.6초 |    11.9배 |
| sentry     |      139.8초 |       15.7초 |     8.9배 |
| bluesky    |       24.3초 |        2.8초 |     8.7배 |
| playwright |       12.8초 |       1.47초 |     8.7배 |
| tldraw     |       11.2초 |       1.46초 |     7.7배 |

전체 빌드 과정에서 사용한 누적 메모리도 대체로 줄었다.

| 코드베이스 | TypeScript 6 | TypeScript 7 | 메모리 변화 |
| ---------- | -----------: | -----------: | ----------: |
| vscode     |        5.2GB |        4.2GB |        -18% |
| sentry     |        4.9GB |        4.6GB |         -6% |
| bluesky    |        1.8GB |        1.3GB |        -26% |
| playwright |        1.0GB |        0.9GB |        -11% |
| tldraw     |        0.6GB |        0.5GB |        -15% |

같은 장비에서 오류가 있는 VS Code 코드베이스 파일을 열었을 때, 편집기를 실행한 시점부터 첫 오류가 표시될 때까지 걸리는 시간은 약 17.5초에서 1.3초 미만으로 줄었다. 13배가 넘는 향상이다.

### 실전 검증과 프로덕션 준비

TypeScript 프로젝트는 10년 넘게 축적한 수만 개의 테스트를 `main` 브랜치의 모든 커밋에서 실행한다. TypeScript 7은 이 테스트 스위트 외에도 여러 방법으로 프로덕션 안정성을 검증했다.

- Microsoft 안팎의 대규모 팀이 1년 동안 실제 코드베이스에서 프리뷰 버전을 시험했다.
- Microsoft의 Loop, Office, PowerBI, Teams, Xbox와 Bloomberg, Canva, Figma, Google, Lattice, Linear, Miro, Notion, Sentry, Slack, Vanta, Vercel, VoidZero 등이 테스트와 피드백에 참여했다.
- [VS Code 팀도 TypeScript 7 프리뷰를 적용한 경험](https://code.visualstudio.com/blogs/2026/06/26/iterating-faster-with-ts-7)을 공개했다.
- TypeScript 6 이하에서 컴파일러와 언어 서비스의 회귀를 찾는 데 사용하던 GitHub TypeScript·JavaScript 프로젝트 대상 자동·수동 테스트 인프라를 TypeScript 7용으로 다시 구축했다.
- 명시적인 피드백과 자동 충돌 보고서, 강도 높은 테스트를 결합한 결과, 새 언어 서버에서 명령이 실패하는 횟수는 TypeScript 6.0보다 80% 이상 줄었고 서버 충돌은 60% 이상 줄었다.

대규모 팀이 보고한 효과는 다음과 같다.

- Slack은 merge queue 시간을 40% 줄였고, [CI 타입 검사 시간을 약 7.5분에서 1.25분으로 단축했다](https://bsky.app/profile/slack.engineering/post/3lry3ml3qok2f). 이전에는 언어 서버 로딩이 너무 느려 로컬 편집기를 사실상 사용할 수 없었고 전체 타입 검사를 주로 CI에 맡겼다. TypeScript 7은 같은 코드베이스를 몇 초 안에 불러와 로컬 타입 검사를 다시 실용적인 선택지로 만들었다.
- Vanta는 가장 큰 프로젝트 중 하나에서 [최대 9배의 속도 향상](https://bsky.app/profile/chriskrycho.com/post/3melxwy2lkycq)을 확인했다.
- Microsoft News Services 팀은 CI 빌드 대기 시간을 매달 400시간 절약했다.
- PowerBI 개발자는 편집기에서 사용하는 TypeScript 7을 “life-saving”이라고 평가했다. VS Code의 이름 바꾸기 기능이 지원되기 전부터 이를 기본 환경으로 채택했다.
- Loop 모노레포 개발자는 기존 편집기 환경은 규모상 사용할 수 없는 수준이었지만 TypeScript 7은 “amazing”하다고 평가했다.
- Canva는 편집기에서 첫 오류를 확인하는 시간이 약 58초에서 4.8초로 줄었다고 보고했다.

### TypeScript 6.0과 함께 사용하기

TypeScript 7.0은 프로그래밍 API를 제공하지 않는다. TypeScript 7.1에서 기존과 다른 새 API를 제공할 예정이다. 그전까지는 `typescript-eslint`처럼 컴파일러 API가 필요한 도구를 위해 TypeScript 6.0과 7.0을 함께 사용할 수 있다.

호환 패키지인 `@typescript/typescript6`은 `tsc6` 실행 파일을 제공하고 TypeScript 6.0 API를 다시 내보낸다. 따라서 `tsc`에는 TypeScript 7을 사용하면서 다른 도구에서는 6.0 API를 계속 사용할 수 있다.

`typescript-eslint`처럼 peer dependency를 통해 `typescript`를 직접 불러오는 도구에는 npm alias 사용을 권장한다.

```sh
npm install -D typescript@npm:@typescript/typescript6
```

또는 `package.json`을 다음과 같이 설정한다.

```json
{
  "devDependencies": {
    "typescript": "npm:@typescript/typescript6@^6.0.2"
  }
}
```

이 구성은 `tsc6` 실행 파일만 설치한다. TypeScript 7의 `tsc`도 사용하려면 7.0 alias를 추가한다.

```json
{
  "devDependencies": {
    "@typescript/native": "npm:typescript@^7.0.2",
    "typescript": "npm:@typescript/typescript6@^6.0.2"
  }
}
```

이 구성에서는 `npx tsc`가 TypeScript 7을 실행한다.

#### Nightly 빌드와 `@typescript/native-preview`

TypeScript 7 개발 중에는 대부분 `@typescript/native-preview`에서 nightly 빌드를 설치했다. 이 패키지는 주간 다운로드 수가 850만 회를 넘었다. 앞으로 nightly 빌드는 표준 `typescript` 패키지의 `next` 태그로 돌아간다.

```sh
npm install -D typescript@next
```

### 병렬 처리와 제어

TypeScript 7.0은 구문 분석, 타입 검사, 코드 출력을 비롯한 여러 단계를 병렬로 처리한다. 구문 분석과 코드 출력은 파일별로 대부분 독립적이므로 큰 코드베이스일수록 오버헤드가 적고 병렬 확장이 잘 된다. 하지만 빌드의 모든 단계를 같은 수준으로 병렬화할 수 있는 것은 아니다.

TypeScript 7은 복잡한 타입 검사와 project reference 빌드를 조정할 수 있도록 실험적인 `--checkers`, `--builders` 옵션을 추가했다. 자원이 제한된 환경이나 디버깅 상황을 위해 병렬 처리를 완전히 끄는 `--singleThreaded` 옵션도 제공한다.

#### 타입 검사 병렬화

타입 검사는 파일 간 의존 관계가 복잡하다. 여러 파일이 의존성과 전역 범위의 같은 타입 정보를 사용하므로 검사기를 완전히 독립적으로 실행하면 계산과 메모리가 낭비된다. 한편 타입 검사는 때때로 프로그램 정보의 상대적인 순서에 의존한다. 따라서 처음부터 검사할 때는 같은 결과를 얻기 위해 같은 파일을 항상 같은 순서로 검사해야 한다.

TypeScript 7.0은 이 문제를 피하면서 병렬화하기 위해 각자 독립된 상태를 가진 고정된 수의 타입 검사 워커를 만든다. 워커 사이에 공통 작업이 일부 중복될 수 있지만, 입력 파일이 같으면 항상 같은 방식으로 작업을 나누고 같은 결과를 낸다.

기본 워커 수는 4이며 `--checkers`로 바꿀 수 있다. CPU 코어가 많은 장비에서 큰 코드베이스를 빌드할 때 워커 수를 늘리면 더 빨라질 수 있지만 메모리 사용량도 늘어난다. 앞선 측정은 기본값인 `--checkers 4`를 사용했다. 같은 장비에서 `--checkers 8`을 사용한 결과는 다음과 같다.

| 코드베이스 | TypeScript 6 | TypeScript 7 (`--checkers 8`) | 속도 향상 |
| ---------- | -----------: | ----------------------------: | --------: |
| vscode     |      125.7초 |                        7.51초 |    16.7배 |
| sentry     |      139.8초 |                       12.08초 |    11.6배 |
| bluesky    |       24.3초 |                        2.01초 |    12.1배 |
| playwright |       12.8초 |                        1.16초 |      11배 |
| tldraw     |       11.2초 |                        1.06초 |    10.6배 |

효과는 프로젝트와 장비에 따라 다르다. CPU 코어와 메모리가 적은 CI runner 등에서는 워커 수를 줄여 불필요한 오버헤드를 피할 수 있다. `--checkers 1`은 타입 검사를 사실상 단일 스레드로 만들고 중복 작업을 없앤다.

드물게 `--checkers` 수를 바꾸면 순서에 따라 달라지는 결과가 드러날 수 있다. 모든 빌드 환경에서 같은 값을 사용하면 결과의 일관성을 높일 수 있지만, 값을 고정할지는 팀이 결정할 수 있다.

#### Project reference 빌드 병렬화

TypeScript 7.0은 한 프로젝트 안의 작업뿐 아니라 여러 프로젝트도 동시에 빌드할 수 있다. `--build`를 실행할 때 `--builders` 옵션으로 동시에 실행할 project reference builder 수를 정한다. 프로젝트가 많은 모노레포에서 특히 유용하다.

Builder 수를 늘리면 빌드 속도가 빨라질 수 있지만 메모리를 더 사용한다. `--builders`는 `--checkers`와 곱으로 작용한다. 예를 들어 `--checkers 4 --builders 4`는 최대 16개의 타입 검사기를 동시에 실행할 수 있으므로 과도할 수 있다.

`--checkers`와 달리 builder 수를 바꿔도 결과가 달라져서는 안 된다. 다만 project reference 빌드의 병렬성은 기본적으로 프로젝트 의존성 그래프의 제약을 받는다. `--isolatedDeclarations`와 별도의 구문 기반 declaration 파일 출력을 사용하는 코드베이스의 타입 검사는 예외다.

#### 단일 스레드 모드

`--singleThreaded`는 컴파일러 전체를 단일 스레드로 실행한다. 다음과 같은 상황에 유용하다.

- 디버깅할 때
- TypeScript 6과 7의 성능을 비교할 때
- 외부 도구에서 빌드를 병렬로 조정할 때
- 자원이 매우 제한된 환경에서 실행할 때

이 옵션은 타입 검사 워커를 하나로 제한할 뿐 아니라 구문 분석과 코드 출력도 단일 스레드로 실행한다.

### 개선된 `--watch` 모드

TypeScript 7의 `--watch` 모드는 완전히 새로 만들었다. 새 구현은 [Parcel bundler의 file watcher](https://github.com/parcel-bundler/watcher)를 바탕으로 하며, 여러 운영체제에서 효율적이고 안정적으로 파일을 감시한다.

Go 표준 라이브러리에는 파일 감시 API가 없다. 검토한 서드 파티 라이브러리도 안정성, 성능, 크로스 플랫폼 지원, 빌드 도구 통합 가운데 일부에 문제가 있었다. 파일 변경 여부를 주기적으로 확인하는 폴링 방식은 여러 운영체제에서 작동했지만, 특히 `node_modules` 의존성이 많은 대규모 프로젝트에서 계산 비용이 컸다. 동적인 스케줄링 전략을 적용해도 순수 폴링 방식은 일반적인 용도로 사용하기에 부담이 컸다.

VS Code는 오래전부터 [`@parcel/watcher`](https://www.npmjs.com/package/@parcel/watcher)를 사용했고, 최근 TypeScript도 VS Code 안에서 이를 간접적으로 사용했다. 다만 Parcel watcher는 C++로 작성되어 빌드하려면 전체 C++ 툴체인이 필요했다. TypeScript 팀은 새 툴체인 의존성을 추가하지 않기 위해 최소한의 assembly shim과 함께 watcher를 Go로 포팅했다.

처음에는 C++ 코드를 직접 옮긴 형태였지만, 이후 포팅한 테스트 스위트를 계속 통과하면서도 Go다운 코드를 사용하는 패키지로 다듬었다. Watcher는 무엇을 왜 감시하는지와 실제 감시 방법을 분리한 독립형 패키지다. 새 구현은 여러 플랫폼에서 `--watch` 모드의 자원 사용량을 크게 줄였으며, 프리뷰 사용자에게도 긍정적인 평가를 받았다.

TypeScript 팀은 Parcel 작업으로 VS Code와 TypeScript 프로젝트에 큰 도움을 준 Devon Govett에게 감사를 전했다. 또한 이 Go 포트가 앞으로 원래 Parcel watcher 코드베이스에도 기회와 통찰을 제공하기를 기대한다.

### TypeScript 5.x 이후의 변화와 6.0의 새 동작

TypeScript 7.0은 TypeScript 6.0의 타입 검사와 명령줄 동작에 호환되도록 설계했다. `stableTypeOrdering`을 켜고 `ignoreDeprecations`를 설정하지 않은 TypeScript 6.0에서 정상적으로 컴파일되는 TypeScript 코드는 거의 모두 7.0에서도 동일하게 컴파일되어야 한다.

TypeScript 7.0은 6.0의 새 기본값을 채택하고, 6.0에서 폐기한 옵션과 문법을 하드 오류로 처리한다. TypeScript 7.0으로 옮기기 전에 TypeScript 6.0을 도입해 전환을 준비하는 것이 좋다.

주요 설정의 기본값은 다음과 같이 바뀐다.

- `strict`의 기본값은 `true`다.
- `module`의 기본값은 `esnext`다.
- `target`의 기본값은 `esnext` 바로 전의 최신 안정판 ECMAScript 버전이다.
- `noUncheckedSideEffectImports`의 기본값은 `true`다.
- `libReplacement`의 기본값은 `false`다.
- `stableTypeOrdering`의 기본값은 `true`이며 끌 수 없다.
- `rootDir`의 기본값은 `./`이며 내부 소스 디렉터리를 명시해야 한다.
- `types`의 기본값은 `[]`다. 이전 동작은 `["*"]`로 복원할 수 있다.

`rootDir`과 `types`가 가장 예상하기 어려운 변화일 수 있다. `tsconfig.json`이 `src` 같은 소스 디렉터리 밖에 있는 프로젝트는 기존 출력 디렉터리 구조를 유지하기 위해 `rootDir`을 명시해야 한다.

```json
{
  "compilerOptions": {
    "rootDir": "./src"
  },
  "include": ["./src"]
}
```

특정 전역 선언에 의존하는 프로젝트는 필요한 `@types` 패키지를 명시해야 한다.

```json
{
  "compilerOptions": {
    "types": ["node", "jest"]
  }
}
```

TypeScript 6.0에서 폐기한 다음 항목은 7.0에서 아무 동작도 하지 않으며 하드 오류가 발생한다.

- `target: "es5"`를 지원하지 않는다.
- `downlevelIteration`을 지원하지 않는다.
- `moduleResolution: "node" | "node10"`을 지원하지 않는다. `nodenext` 또는 `bundler` 사용을 권장한다.
- `module: "amd" | "umd" | "systemjs" | "none"`을 지원하지 않는다. Bundler 또는 브라우저 기반 모듈 해석과 함께 `esnext` 또는 `preserve`를 사용하는 것이 좋다.
- `baseUrl`을 지원하지 않는다. `paths`를 프로젝트 루트 기준 상대 경로로 바꿀 수 있다.
- `moduleResolution: "classic"`을 지원하지 않는다. `bundler` 또는 `nodenext` 사용을 권장한다.
- `esModuleInterop`과 `allowSyntheticDefaultImports`를 `false`로 설정할 수 없다.
- `alwaysStrict`는 항상 `true`로 간주하며 `false`로 설정할 수 없다.
- Namespace 선언에서 `module` 키워드를 사용할 수 없다.
- Import에서 `asserts` 키워드를 사용할 수 없다. ECMAScript import attribute 문법에 맞춰 `with`를 사용해야 한다.
- `skipDefaultLibCheck`를 사용할 때 `/// <reference no-default-lib />` 지시문을 더 이상 적용하지 않는다.
- 현재 디렉터리에 `tsconfig.json`이 있으면 명령줄 빌드에 파일 경로를 직접 전달할 수 없다. 파일 경로를 전달하려면 `--ignoreConfig`를 명시해야 한다.

#### Template literal 타입에서 Unicode code point 보존

TypeScript 7.0은 template literal 타입을 추론할 때 Unicode code point를 더 자연스럽게 다룬다.

```typescript
type HeadTail<S> = S extends `${infer Head}${infer Tail}` ? [Head, Tail] : never;

type Result = HeadTail<'😀abc'>;
// TypeScript 7.0: ["😀", "abc"]
// 이전: ["\ud83d", "\ude00abc"]
```

이전에는 JavaScript의 UTF-16 indexing 동작에 따라 `"😀"`의 surrogate pair를 둘로 나눴다. JavaScript indexing과 기술적으로 일치했지만 일반적인 의도와 달랐고, 의미 없는 unpaired surrogate가 들어 있는 문자열 리터럴 타입을 만들 수 있었다.

이 변화는 UTF-16 code unit을 의도적으로 모델링한 타입 수준 문자열 처리에 호환성을 깨뜨리는 변경이 될 수 있다. 일부 문자열 `Length` 유틸리티가 그 예다. 새 동작은 `for...of`로 순회하거나 `[...str]`로 펼칠 때처럼 `"😀"`를 한 단위로 다룬다.

#### JavaScript의 차이

TypeScript는 JSDoc 주석과 특정 코드 패턴을 인식해 JavaScript 파일을 분석하고 타입을 추론해 왔다. 널리 쓰이는 패턴뿐 아니라 Closure와 JSDoc 문서 생성 도구가 이해할 수 있는 패턴도 지원했다. 느슨하게 작성한 JSDoc 코드베이스에는 유용했지만, 많은 특수 처리와 타협이 필요했고 `.ts` 파일을 분석하는 방식과도 달랐다.

TypeScript 7.0은 JavaScript 분석을 TypeScript 파일 분석과 더 일관되도록 다시 구성했다.

- 타입이 필요한 위치에 값을 사용할 수 없다. 대신 `typeof someValue`를 쓴다.
- `@enum`을 특별하게 처리하지 않는다. `(typeof YourEnumDeclaration)[keyof typeof YourEnumDeclaration]`에 `@typedef`를 만든다.
- 독립된 `?`를 타입으로 사용할 수 없다. 대신 `any`를 쓴다.
- `@class`를 붙여도 함수가 생성자가 되지 않는다. 대신 `class` 선언을 쓴다.
- Postfix `!`를 지원하지 않는다. `T`를 그대로 쓴다.
- 타입 이름은 식별자 옆이 아니라 `@typedef` 태그 안에서 정의해야 한다. 즉 `/** @typedef {T} TypeAliasName */`을 사용하고 `/** @typedef {T} */ TypeAliasName;`은 사용하지 않는다.
- `function(string): void` 같은 Closure 방식의 함수 문법을 지원하지 않는다. `(s: string) => void` 같은 TypeScript 축약형을 쓴다.
- `this`에 별칭을 붙이거나 함수의 `prototype` 전체를 다시 할당하는 일부 JavaScript 패턴도 더 이상 특별하게 처리하지 않는다.

TypeScript 6.0과 7.0의 JavaScript 차이는 [`CHANGES.md`](https://github.com/microsoft/typescript-go/blob/main/CHANGES.md)에 계속 정리한다.

### 편집기 환경

TypeScript 7.0의 성능 향상은 명령줄뿐 아니라 편집기에도 적용된다.

- VS Code 사용자는 [TypeScript 7 전용 확장](https://marketplace.visualstudio.com/items?itemName=TypeScriptTeam.native-preview)을 설치하면 TypeScript 7을 기본으로 사용하게 된다. 명령 팔레트의 “Disable TypeScript 7 Language Server”와 “Enable TypeScript 7 Language Server”로 켜고 끌 수 있다. 향후 VS Code 자체에 포함될 예정이다.
- 최신 Visual Studio는 워크스페이스에 따라 TypeScript 7을 자동으로 활성화한다.
- 다른 편집기도 LSP 기반 언어 서버를 사용할 수 있다. 새 언어 서버는 여러 스레드에서 요청을 동시에 처리한다.

처음 공개한 뒤로 자동 import, 펼칠 수 있는 hover, inlay hint, code lens, go-to-source-definition, JSX linked editing, 태그 자동 완성 등을 추가했다. 7.0 beta에서 빠졌던 semantic highlighting, “sort imports”, “remove unused imports” 등도 포함했다.

최근에는 언어 서버의 성능과 안정성도 개선했다. GitHub의 주요 TypeScript·JavaScript 코드베이스를 대상으로 fuzz test를 실행할 수 있도록 테스트와 진단 인프라를 다시 구축했다. 앞서 언급했듯 새 언어 서버는 TypeScript 6보다 훨씬 안정적이다.

#### TypeScript와 embedded language

Vue, MDX, Astro, Svelte 등의 작업 흐름에서는 아직 TypeScript 7을 활용하기 어렵다. Angular template의 특수 타입 검사도 마찬가지다. TypeScript 7.0이 안정적인 프로그래밍 API를 제공하지 않으므로 Volar처럼 TypeScript를 자체 컴파일러와 언어 서비스에 내장하는 도구는 현재 TypeScript 6.0에 의존해야 한다.

TypeScript 팀은 이를 일시적인 제약으로 보고 새 API와 해결책을 제공할 계획이며, 각 프로젝트의 유지보수자와 협력할 예정이다. 그전까지는 다음 방식을 권장한다.

- 언어 서버 플러그인이 필요하지 않은 경우 TypeScript 7을 사용한다.
- Angular 프로젝트는 명령줄에서 프로젝트 전체의 오류를 빠르게 검사할 때 TypeScript 7의 `tsc`를 사용하고, 편집기 지원에는 TypeScript 6.0을 사용할 수 있다.
- Vue, MDX, Astro, Svelte 등은 당분간 TypeScript 6.0을 사용한다.
- VS Code에서는 “Disable TypeScript 7 Language Server” 명령으로 TypeScript 6.0으로 돌아갈 수 있다.

## TypeScript 7.1

- [[TypeScript/typescript-7-1|TypeScript 7.1 발표]] — 네이티브 컴파일러 API, content mapper, 7.0 대비 성능과 타입 검사 변경 사항

## tsrs: Cloudflare의 TypeScript Rust 포트

> [!tldr]
> **출처:** [Introducing tsrs: A port of TypeScript to Rust](https://blog.cloudflare.com/typescript-rust-port/) · **기준:** 2026-10-20 발표
> **주제·핵심 결론:** TypeScript를 Rust로 포팅해 타입 검사 속도와 메모리 효율을 높이고, WebAssembly로 개발 환경의 실행 범위를 넓히려는 프로젝트다.
> **적용 조건:** 발표 당시 실험적 릴리스다. 성능은 초기 벤치마크 결과이며, upstream과 진단 출력 순서 등의 차이가 남아 있다.

- **개발 주체와 방향:** Cloudflare·VoidZero·Owner.com의 Max Schwenk가 TypeScript 팀과 협력해 Oxc 툴체인 안에서 개발한다. 언어 설계는 TypeScript 팀에 맡기고, 원래 구현의 동작을 충실히 유지하는 포트를 지향한다.
- **성능과 비교 조건:** 같은 수의 타입 검사 워커를 사용했을 때 TypeScript 7.0보다 최대 8배 빠르고 메모리를 약 70% 적게 사용했다고 보고했다. 장비에 맞춰 조정하는 기본 설정은 메모리를 더 쓰는 대신 속도를 높인다. TypeScript 7.1 beta도 일부 tsrs 최적화를 반영해 7.0보다 최대 2.5배 빨라졌으므로, 비교 버전과 설정을 함께 봐야 한다.
- **Rust를 선택한 이유:** Go는 WebAssembly에 garbage collector를 함께 포함해야 하지만, Rust는 guest와 host 사이의 메모리 연동에 유리하다. 작은 메모리 사용량을 바탕으로 Workers·브라우저·임베디드 환경에서 샌드박스 개발 툴체인과 에이전트를 실행하려 한다.
- **호환성과 유지보수:** AI 에이전트로 upstream 변경 추적, 테스트 기반 호환성 확인, 수정 제안을 자동화할 계획이다. 성능 개선은 Go 구현에도 환원하고, `tsc-rs`와 통합해 LSP·content mapper를 포함한 전체 기능을 지원하려 한다. 이는 발표 당시의 계획이다.
