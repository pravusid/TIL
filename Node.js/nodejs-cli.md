# Node.js CLI

## 인자 전달

`$ node server.js one two=three four`

위의 명령을 실행하면 다음과 같은 방법으로 인자 배열을 출력할 수 있다

```js
const args = process.argv;
console.log(args);
```

`args`를 출력해보면 다음과 같은 형태이다: (커맨드 전체를 출력함)

```js
[
  '/usr/bin/node',
  '/home/idpravus/server.js',
  'one',
  'two=three',
  'four'
]
```

## 시작 속도 개선

CLI 시작 시 `compile cache`를 활성화하면 V8 코드를 디스크에 캐시할 수 있다. 이후 warm start에서 코드 컴파일 비용을 줄일 수 있다.

`typescript.js` 기준 시작 시간이 `130ms`에서 `80ms`로 줄어든다. 많은 코드를 불러오는 CLI에 특히 유용하다.

Node.js `22.8.0` 이상에서 `node:module`의 `enableCompileCache`를 사용한다. CLI 코드를 import하기 전에 호출한다.

```js
#!/usr/bin/env node

import nodeModule from 'node:module';

// Enable Node.js on-disk compile cache
// Available in Node.js >= 22.8.0
const { enableCompileCache } = nodeModule;

if (enableCompileCache) {
  try {
    enableCompileCache();
  } catch {}
}

const { runCLI } = await import('./cli.js');

await runCLI();
```
