# TypeScript 7.1 Content Mapper

> [!tldr]
> - **출처와 기준** · [TypeScript 7.1 정식 발표](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/) (2026-12-17), TypeScript Handbook의 [Content mappers](https://www.typescriptlang.org/docs/handbook/content-mappers/introduction.html)와 [Implementing content mappers](https://www.typescriptlang.org/docs/handbook/content-mappers/implementation.html)
> - **핵심** · Content Mapper는 `.vue` 같은 파일을 TypeScript가 분석할 수 있는 가상 파일로 변환하고, 원본과 가상 파일의 코드 구간을 연결한다. `tsc`는 이 연결을 따라 원본에 타입 오류를 표시한다. 에디터에서 원본 파일을 열면 바로 타입을 조회하거나 정의로 이동할 수 있다.
> - **적용 조건** · 해당 형식의 Content Mapper를 설치하고 `tsconfig.json`에 확장자를 등록한다. 검사할 파일을 프로젝트에 포함하고 명령줄 인터페이스(CLI)와 에디터에서 각각 외부 코드 실행을 허용해야 한다.

## 외부 파일의 타입 선언과 본문 검사

외부 파일을 import할 때 모듈이 어떤 타입을 내보내는지 알아도 파일 안의 표현식이 올바른지는 따로 검사해야 한다.

- [`allowArbitraryExtensions`](https://www.typescriptlang.org/tsconfig/allowArbitraryExtensions.html)를 켜면 `app.d.css.ts`에 선언한 타입을 `app.css`를 import하는 코드에서 사용할 수 있다. 이 선언만으로 TypeScript가 CSS 본문을 검사하지는 않는다.
- 기존 [Language Service Plugin](https://github.com/microsoft/TypeScript/wiki/Writing-a-Language-Service-Plugin)은 에디터 기능을 확장한다. 일반적인 명령줄 타입 검사에서 `tsc`는 이 플러그인을 로드하지 않는다.

TypeScript 7.1은 [Volar가 사용해 온 가상 파일과 위치 매핑 방식](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/)을 컴파일러와 언어 서버 양쪽에서 지원한다. 프레임워크가 Content Mapper로 검사할 코드를 제공하면 에디터와 지속적 통합(CI) 환경에서 같은 변환 결과로 타입을 검사할 수 있다.

## 가상 파일과 위치 매핑이 함께 필요한 이유

Vue 컴포넌트에서는 `<script>`에서 선언한 값을 `<template>`에서 사용할 수 있다. 스크립트만 추출하면 TypeScript는 템플릿에서 그 값을 어떻게 사용하는지 알 수 없다.

아래 `Counter.vue`의 템플릿은 숫자 `count`에 문자열 메서드 `toUpperCase`를 호출한다.

```vue
<script setup lang="ts">
const count = 3
</script>

<template>
  <span>{{ count.toUpperCase() }}</span>
</template>
```

Vue용 Content Mapper가 템플릿 표현식까지 **가상 파일(virtual file)**에 포함한다고 하자. 설명을 위해 생성 코드를 단순화했다.

```ts
const count = 3
count.toUpperCase()
```

1. Content Mapper가 선언과 템플릿 표현식을 같은 스코프에 두면 TypeScript는 두 곳의 `count`를 같은 변수로 해석한다.
2. TypeScript는 가상 파일 2행에서 오류를 찾는다. 숫자 리터럴 타입 `3`에는 `toUpperCase` 메서드가 없다.
3. TypeScript는 Content Mapper가 제공한 **span mapping**을 따라 `Counter.vue` 6행의 `toUpperCase`에 오류를 표시한다.

**span**은 시작 위치와 길이로 나타내는 텍스트 구간이다. 원본과 가상 파일은 줄 수나 표현식의 길이가 다를 수 있어 Content Mapper가 서로 대응하는 구간을 쌍으로 연결한다.

에디터는 이 연결을 반대 방향으로도 이용한다. 원본 템플릿의 `count`에 커서를 올리면 에디터가 가상 파일에서 해당 식별자의 타입을 조회한다.

**TypeScript가 검사할 수 있는 표현식은 Content Mapper가 생성한 코드에 따라 달라진다.** 위 예제에서 가상 파일에 선언만 남기면 TypeScript는 템플릿의 잘못된 메서드 호출을 발견할 수 없다.

## Span Mapping

### 원본과 가상 코드가 다를 때

[Handbook의 예제](https://www.typescriptlang.org/docs/handbook/content-mappers/implementation.html)처럼 Content Mapper가 Lisp 표현식 `(+ 1 2 "oops")`를 TypeScript의 `add(1, 2, "oops")`로 변환한다고 하자. 문자열은 그대로 복사했지만 연산자 `+`는 함수 이름 `add`로 바뀌었다. Content Mapper는 두 구간의 관계에 맞게 `SpanMapKind`를 선택한다.

| 종류 | 구간의 관계 | 예제에서 오류를 표시하는 방식 |
| --- | --- | --- |
| `Verbatim` | 두 구간의 텍스트가 같다. | 숫자 인수가 필요한 자리에 문자열을 넘기면 원본의 `"oops"`를 가리킨다. |
| `Atom` | 내용이나 길이가 다른 두 구간을 통째로 대응시킨다. | `add`를 찾지 못하면 원본의 `+`를 가리키고 메시지에는 `add`를 표시한다. |
| `Alias` | 두 구간이 같은 대상을 다른 이름으로 표현한다. | `add`를 찾지 못하면 원본의 `+`를 가리키고 메시지에도 `+`를 표시한다. |

### 에디터 기능과 오류 표시

원본의 한 구간이 가상 파일의 여러 구간에 대응할 수 있다. Content Mapper는 `SpanMapFeature`로 구간마다 타입 조회, 정의로 이동, 이름 변경 등 어떤 기능을 지원할지 정한다.

TypeScript는 원본과 가상 코드에서 텍스트와 길이가 일치하는 `Verbatim` 구간에서만 편집 결과를 원본에 반영한다. 그래서 정의로 이동할 수 있어도 원본의 이름은 바꿀 수 없는 구간이 있다.

`SpanMapFeature` 설정은 타입 오류 표시에 영향을 주지 않는다. Content Mapper가 특정 오류를 억제하려면 `diagnosticDirectives`를 사용한다.

원본과 연결되지 않은 보조 코드에서 발생한 오류도 TypeScript가 대부분 보고한다. CLI는 가상 코드 일부를 함께 보여 주고, 언어 서버는 원본 파일 상단에 오류를 모아 표시한다.

### 원본 하나에서 여러 가상 파일 만들기

Astro 컴포넌트에 `<script>` 블록이 여러 개라면 각 블록을 따로 검사해야 할 때가 있다. 이때 Content Mapper는 기본 가상 파일과 함께 **추가 가상 파일(supplemental virtual files)**을 반환할 수 있다. TypeScript는 기본 가상 파일과 추가 가상 파일을 같은 프로그램에 포함한다.

추가 가상 파일은 그 이름으로 직접 import할 수 없다. 추가 가상 파일 안에서 상대 경로로 import하면 TypeScript는 원본 파일의 디렉터리를 기준으로 경로를 해석한다.

## 프로젝트 설정

[Handbook의 Vue 설정 예시](https://www.typescriptlang.org/docs/handbook/content-mappers/introduction.html)를 바탕으로 한 `tsconfig.json`이다. 패키지 이름과 옵션은 사용하는 Content Mapper의 배포 문서에서 확인한다.

```json
{
  "compilerOptions": {
    "noEmit": true
  },
  "include": ["src"],
  "contentMappers": [
    {
      "package": "@vue/content-mapper",
      "extensions": [".vue"],
      "options": { "target": 3.5 }
    }
  ]
}
```

`contentMappers`는 `compilerOptions`와 같은 최상위에 둔다. TypeScript는 `extensions`로 처리할 파일을 고르고 `options`를 해당 패키지에 전달한다. 여기서 `target: 3.5`는 Vue용 옵션이다. JavaScript 출력 버전은 `compilerOptions.target`이 정한다.

### 프로젝트와 Content Mapper의 `include` 차이

| 설정 | 역할 | 예시 |
| --- | --- | --- |
| 최상위 `include` | 프로젝트가 직접 수집할 파일을 정한다. | `["src"]`는 등록된 `.vue` 파일도 수집한다. `["src/**/*.ts"]`는 `.vue` 파일을 직접 수집하지 않는다. |
| `contentMappers[].include` | 해당 Content Mapper가 처리할 파일을 추가로 제한한다. | `["src/components/**/*"]`로 지정하면 이 Content Mapper는 `src/pages/App.vue`를 처리하지 않는다. |

최상위 `include` 패턴과 일치하지 않는 파일도 `files`에 명시하거나 다른 파일에서 import하면 프로젝트에 포함될 수 있다. 상대 경로로 import할 때는 `import Counter from './Counter.vue'`처럼 확장자를 적는다.

### CLI와 에디터 실행 권한

```sh
tsc --runExternalCode
```

- **CLI와 CI** · 이 플래그를 생략하면 TypeScript는 Content Mapper를 무시한다. CI에서 템플릿 오류를 놓친다면 실제 검사 명령과 파일 포함 범위를 함께 확인한다.
- **VS Code** · Workspace Trust와 Content Mapper 실행 권한이 모두 필요하다. `js/ts.contentMappers.enabled`를 `false`로 설정하면 기능을 끌 수 있다.

## 컴파일 결과물

위 설정은 `noEmit: true`로 모든 파일의 출력을 끈다. **출력을 켜도 TypeScript는 Content Mapper가 만든 가상 파일을 JavaScript로 내보내지 않는다.** 브라우저에서 실행할 Vue 컴포넌트는 Vue 빌드 도구가 생성한다.

TypeScript는 [가상 코드에서 타입 선언을 생성](https://www.typescriptlang.org/docs/handbook/content-mappers/implementation.html)할 수 있다.

- `declaration`을 켜면 `App.svelte`의 기본 선언 파일 이름은 `App.d.svelte.ts`다. `declarationMap`도 켜면 TypeScript는 선언 파일에서 가상 파일을 거쳐 원본으로 이어지는 위치 정보를 결합한다.
- Content Mapper가 패키지 설정의 `outputExtensions`로 실제 빌드 결과의 확장자를 알려 주면 선언 파일 이름도 달라진다. 예를 들어 Ember가 `Component.gts`를 `Component.js`로 빌드하면 TypeScript는 `Component.d.ts`를 생성한다. 이 경우 프로젝트 설정에서 [`rewriteRelativeImportExtensions`](https://www.typescriptlang.org/tsconfig/rewriteRelativeImportExtensions.html)를 켜야 한다. 그러면 TypeScript는 출력 코드의 상대 import 경로도 `./Component.js`로 바꾼다.

## Content Mapper는 어떻게 실행되는가

[구현 프로토콜](https://www.typescriptlang.org/docs/handbook/content-mappers/implementation.html)에 따르면 TypeScript는 패키지의 `package.json`에 있는 `typescript.contentMapper.exec` 명령으로 자식 프로세스를 시작한다. 이 명령이 외부 코드를 실행하므로 신뢰할 수 있는 프로젝트와 패키지에만 실행을 허용한다.

Content Mapper는 어떤 언어로든 구현할 수 있으며 Node.js 패키지로 배포한다. TypeScript는 표준 입출력으로 다음 JSON-RPC 요청을 보내고 Content Mapper가 응답한다.

| 요청 | 역할 |
| --- | --- |
| `initialize` | 텍스트 위치를 계산할 인코딩 등 세션에서 사용할 규약을 정한다. |
| `openProject` | Content Mapper가 프로젝트별 설정을 받아 준비한다. |
| `transform` | Content Mapper가 원본 파일을 받아 가상 코드와 span mapping을 반환한다. |
| `closeProject` | Content Mapper가 해당 프로젝트의 정보를 더 이상 보관하지 않아도 된다. |

### 설정 변경과 디버깅

외부 설정을 읽는 Content Mapper는 `dynamicConfig: true`를 선언하고 `openProject` 응답에 설정을 식별하는 `configIdentity`를 담는다. TypeScript는 이 값을 변환 캐시 키의 일부로 사용한다.

`--watch` 모드와 언어 서버에서 TypeScript는 `watchedFiles`에 등록된 파일이 바뀌면 프로젝트를 닫았다가 다시 연다. 변환 결과에 영향을 주는 설정이 바뀌면 Content Mapper도 새 식별자를 반환해야 한다.

Content Mapper가 비정상 종료하거나 프로토콜을 위반하면 TypeScript는 오류를 보고하고 해당 파일을 빈 TypeScript 파일로 취급한다. 같은 프로젝트에서 한 Content Mapper가 다섯 번 실패하면 TypeScript는 그 Content Mapper로 더 이상 변환을 시도하지 않는다.

CLI에서 `TS_CONTENT_MAPPER_DEBUG=1 tsc --runExternalCode`를 실행하면 JSON-RPC 통신과 Content Mapper의 표준 오류 출력을 확인할 수 있다. VS Code에서는 언어 서버 프로토콜(LSP)의 로그 수준을 `Trace`로 설정하고 TypeScript 7 출력 채널을 확인한다.
