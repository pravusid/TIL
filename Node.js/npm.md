# npm (node.js package manager)

## npm

### npm install

- `npm install --only=production` (or `--only=prod`): devDependencies 설치하지 않음
- `npm install && npm prune --production`: 모든 의존성 설치 후, 필요할 때 devDependencies 제외

> The npm install command installs package files based on dependencies and devDependencies in package.json.

### npm ci

npm 5.7.0 이상 사용가능한 커맨드

> package-lock.json takes precedence over package.json for npm ci.

`npm ci`는 `package-lock.json` 파일을 우선으로 하여 패키지를 설치함

> When you run ci command, all of the node_modules folder installed by npm is deleted by default, and package is reinstalled based on package-lock.json.

### version in `package.json`

<https://docs.npmjs.com/misc/semver>

`[major, minor, patch]`

- `version`: 정확히 일치하는 버전
- `>version`: 특정 버전 초과
- `>=version`: 특정 버전 이상
- `<version`: 특정 버전 미만
- `<=version`: 특정 버전 이하
- `~version`: (tilde) minor 있으면 patch 변경가능, minor 없으면 minor 변경가능, m.m.p 인 경우 해당 버전 이상
- `^version`: (caret) m.m.p 버전에서 0이 아닌 가장 왼쪽 버전은 변경 불가, m.m.p 인 경우 해당 버전 이상
- `1.2.x`: 1.2.0, 1.2.1, etc ... 그러나 1.3.0 불가능
- `http://...`: <https://docs.npmjs.com/files/package.json#urls-as-dependencies>
- `*`: 아무 버전이나 가능
- `""`: 비어있는 문자열 `*`와 같음
- `version1 - version2`: between 버전1 and 버전2
- `range1 || range2`: 두 버전 범위중 하나
- `git...`: <https://docs.npmjs.com/files/package.json#git-urls-as-dependencies>
- `user/repo`: <https://docs.npmjs.com/files/package.json#github-urls>
- `tag`: <https://docs.npmjs.com/cli/dist-tag>
- `path/path/path`: <https://docs.npmjs.com/files/package.json#local-paths>

### npm global modules 확인

`npm ls -g --depth=0`

### npm 의존성 추가

운영이 아닌 개발 단계에서만 필요한 의존성 모듈들은 devDependencies로 설치

peerDependencies는 현재 모듈과 다른 모듈간의 호환성 표시 (npm install시 node_modules에 설치되지 않음)

peer dependencies 확인: `npm info "패키지명@버전" peerDependencies`

1. `npm install`: ./node_modules 패키지 설치
2. `npm install --save / --save-dev(-D)` ./node_modules에 패키지 설치 + ./package.json 업데이트

### npm 캐시삭제

`npm cache clean --force`

### npmrc

> npm gets its config settings from the command line, environment variables, and npmrc files.

- <https://docs.npmjs.com/cli/configuring-npm/npmrc>
- <https://docs.npmjs.com/cli/using-npm/config>

```env
fund=false
audit=false
```

package registry 설정

```env
; bad config
_authToken=MYTOKEN

; good config
@myorg:registry=https://somewhere-else.com/myorg
@another:registry=https://somewhere-else.com/another
//registry.npmjs.org/:_authToken=MYTOKEN

; would apply to both @myorg and @another
//somewhere-else.com/:_authToken=MYTOKEN

; would apply only to @myorg
//somewhere-else.com/myorg/:_authToken=MYTOKEN1

; would apply only to @another
//somewhere-else.com/another/:_authToken=MYTOKEN2
```

## pnpm

### pre/post scripts

- [Don't run the pre/post scripts](https://github.com/pnpm/pnpm/issues/2891)
- <https://pnpm.io/cli/run#enable-pre-post-scripts>

### 버전 자동 전환·업데이트

pnpm은 Corepack 없이 프로젝트의 `packageManager`에 지정된 버전으로 자동 전환하며, 전역 pnpm은 덮어쓰지 않는다. 설정과 동작은 **최초 실행되는 pnpm 버전**에 따라 달라진다.

자동 전환과 `self-update` 실행 검증은 npm 레지스트리 연결 실패·시간 초과로 완료하지 못했다.

#### 자동 전환과 버전 관리자

- pnpm은 프로젝트·워크스페이스 루트의 `package.json`을 읽고, 지정 버전의 캐시가 없으면 다운로드·검증·설치한 뒤 해당 실행 파일에 명령을 위임한다.
- `"packageManager": "pnpm@10.15.0"`인 프로젝트에서 `pnpm --version`은 선택된 `10.15.0`을 출력한다. [`pnpm with current --version`](https://pnpm.io/cli/with)은 최초 실행된 pnpm 버전을 확인한다.
- **Corepack**은 shim 단계에서 먼저 버전을 선택한다. pnpm은 Corepack 경유를 감지하면 자체 전환을 생략한다.
- **mise**는 pnpm 실행 전 버전과 경로를 선택한다. mise에 버전 선택을 일임하려면 pnpm 11 이상에서 `pmOnFail: ignore`로 자체 전환을 끈다.

#### 버전별 설정

| 최초 실행되는 pnpm | 자동 전환 설정 |
| --- | --- |
| 9.7 이상, 10 미만 | `manage-package-manager-versions=true`로 활성화하는 옵트인 방식 |
| 10 | `managePackageManagerVersions` 기본값이 `true` |
| 11 이상 | 버전 관리·엄격성 설정을 `pmOnFail`로 통합, 기본값 `download` |

```yaml
# pnpm-workspace.yaml — pnpm 11 이상
pmOnFail: download
```

[`pmOnFail`](https://pnpm.io/settings/cli#pmonfail)은 다운로드 실패가 아니라 **선언 버전과 실행 버전의 불일치**를 처리한다. `download`는 자동 준비·전환, `error`는 실패, `warn`은 경고 후 현재 버전 사용, `ignore`는 검사·전환 생략이다.

#### 지속적 업데이트와 일회성 실행

```sh
pnpm self-update           # 최신 안정판으로 변경
pnpm self-update 10        # 10.x 최신 버전으로 변경
pnpm self-update 10.15.0   # 정확한 버전으로 변경, 다운그레이드도 가능
pnpm with 10.15.0 --version # 버전 지정을 바꾸지 않고 한 번 실행
```

- 기본 설정에서 프로젝트 루트에 pnpm `packageManager` 지정이 있으면 [`self-update`](https://pnpm.io/cli/self-update)는 **`package.json`의 지정 버전만 변경**한다. 다음 pnpm 명령이 새 버전을 준비·실행한다.
- pnpm 버전 지정이 없거나 `pmOnFail: ignore`로 지정을 무시하면 `self-update`가 **전역 설치를 갱신**한다. 적용 범위를 구분하려면 전역 업데이트는 프로젝트 밖에서 실행한다.
- Corepack 경유 시 pnpm은 `self-update`를 거부한다.

#### 캐시·검증·오프라인

- [pnpm 12.3.4](https://github.com/pnpm/pnpm/releases/tag/v12.3.4)의 기본 자동 전환 엔진 저장 위치는 `$PNPM_HOME/package-manager-store/v11/`이다. `v11`은 저장소 형식이며, 프로젝트 의존성 저장소 및 메타데이터용 `cacheDir`과 구분한다.
- pnpm은 다운로드 타볼의 `integrity`와 새 엔진 설치 시 서명을 검증한다. `packageManager`의 `+sha224.…` 접미사는 버전 해석 시 제거하므로, 접미사 검증과 자체 무결성 검증은 다르다.
- 오프라인 실행에는 엔진과 해석용 메타데이터 등 필요한 캐시가 모두 있어야 한다. 기본 `download` 정책에서 캐시가 부족하면 실패하며, 전역 버전으로 조용히 대체하지 않는다.

## yarn

### yarn 설치

<https://yarnpkg.com/getting-started/install>

```sh
npm install -g yarn
```

> Using a single package manager across your system has always been a problem.
> To be stable, installs need to be run with the same package manager version across environments,
> otherwise there's a risk we introduce accidental breaking changes between versions - after all,
> that's why the concept of lockfile was introduced in the first place!
> And with Yarn being in a sense your very first project dependency,
> it should make sense to "lock it" as well.

### yarn berry (`>=v2`) 사용

프로젝트 yarn 버전 변경

- 해당프로젝트에 `.yarn/`, `.yarnrc.yml`, `.pnp.cjs` 등이 생성됨
- yarn 커맨드가 classic 대신 berry로 작동함

```sh
yarn set version berry
```

에디터 SDK 설정

yarn berry는 `node_modules` 대신 압축된 의존성이 [PnP](https://yarnpkg.com/features/pnp)로 작동하므로 별도의 에디터 설정이 필요

<https://yarnpkg.com/getting-started/editor-sdks>

```sh
# VSCode
yarn dlx @yarnpkg/sdks vscode
```

파일 구조

- `.pnp.cjs`: node가 패키지를 불러오는데 사용할 의존성 트리가 포함됨 (ZeroInstall 관련사항)

- `.yarn`

  - `cache`: 압축된 의존성이 위치함 (GlobalCache 및 ZeroInstall 관련사항)
  - `patches`: `yarn patch-commit` 명령어 결과물인 패치
  - `plugins`, `releases`: 저장소에서 사용하는 yarn 관련 파일들 (`yarn-berry.cjs` ...)
  - `sdks`: 에디터 통합등을 위한 sdk 위치함
  - `unplugged`
    - 의존성 압축을 풀어서 관리함
    - native 파일이 포함된 경우 자동으로 unplug 실행함 <https://github.com/yarnpkg/berry/pull/853>
  - `versions`: 버전 플러그인이 릴리즈 정의를 위해 사용하는 기록

- `yarn.lock`: lockfile

- `.yarnrc.yml`: yarn 설정파일

Zero Install

> `node_modules` 디렉토리와 용량 및 파일 숫자면에서 엄청난 변화가 있으므로,
> 버전관리에 포함시켜 CI 및 배포등의 과정에서 의존성 다운로드 및 설치를 생략할 수 있다

- <https://yarnpkg.com/getting-started/qa#which-files-should-be-gitignored>
- <https://yarnpkg.com/features/zero-installs/>

### yarn 기본 명령어

- `yarn` == `npm install` packages.json에 명시된 의존성 패키지를 다운로드/설치 한다.
- `yarn (global) add/bin/list/remove/upgrade [--prefix]`

### yarn add prefix

- `--dev`(-D) : devDependencies (개발용)
- `--peer`(-P) : peerDependencies (호환성이 있음을 명시: 의존성이 있는것은 아님)
- `--optional`(-O) : optionalDependencies에
- `--exact`(-E) : 명시한 버전과 정확한 경우에만 설치
- `--tilde`(-T) : 명시한 버전과 같은 minor 버전의 최신버전 설치 (버전 세 번째 자리)

### yarn workspace

[[monorepo]] 페이지 참조

### yarn 캐시삭제

```sh
yarn cache clean
```

## npm package publishing

TS 기준

<https://docs.npmjs.com/files/package.json>

`package.json`

```json
{
  "script": {
    // npm install 되고 난 후 실행됨
    "prepare": "npm run build",
    // npm publish 직전 실행됨
    "prepublishOnly": "npm run lint"
  },
  "main": "lib/index.js",
  "types": "lib/index.d.ts",
  // publishing후 module에 포함할 파일 경로
  "files": ["lib/**/*"],
  // cli를 포함하고 있다면
  "bin": {
    "my-package": "./cli.js"
  },
  "homepage": "https://pravusid.kr",
  "repository": {
    "type": "git",
    "url": "https://github.com/pravusid/my-package.git"
  },
  "bugs": {
    "url": "https://github.com/pravusid/my-package/issues"
  }
}
```

### npm package publishing & lockfile

<https://docs.npmjs.com/cli/configuring-npm/package-lock-json#package-lockjson-vs-npm-shrinkwrapjson>

> The difference is that package-lock.json cannot be published, and it will be ignored if found in any place other than the root project.
> In contrast, npm-shrinkwrap.json allows publication, and defines the dependency tree from the point encountered.
> This is not recommended unless deploying a CLI tool or otherwise using the publication process for producing production packages.

그러나, 패키지매니저에 따라 `npm-shrinkwrap` 파일 역시 무시될 수 있다. <https://pnpm.io/limitations>

## corepack

<https://github.com/nodejs/corepack>

> Corepack is a zero-runtime-dependency Node.js script that acts as a bridge between Node.js projects and the package managers they are intended to be used with during development.
> In practical terms, Corepack lets you use Yarn, npm, and pnpm without having to install them.

### disable corepack by default

> nodejs@25 부터 런타임 기본 번들에서 corepack 제거 예정

- <https://github.com/nodejs/node/issues/50963>
- <https://github.com/nodejs/TSC/pull/1697#issuecomment-2737093616>

## unified package managers

- <https://github.com/unjs/nypm>
- <https://github.com/antfu/ni>

## security

- <https://pnpm.io/blog/2025/12/05/newsroom-npm-supply-chain-security>
  - <https://pnpm.io/supply-chain-security>
- <https://github.com/npm/cli/pull/8965>
- <https://github.com/bodadotsh/npm-security-best-practices>
  - 종속성 버전 고정 (lockfile)
  - lifecycle 스크립트 비활성화 (pnpm, deno, bun 은 기본옵션임)
  - `MinimumReleaseAge` 옵션 사용
  - 런타임 권한모델(Permission Model) 사용
  - 외부 종속성 최소화

`.npmrc`

- npm: `ignore-scripts=true`
- npm: `min-release-age=7`
- pnpm: `minimum-release-age=10080`
- bun: `minimumReleaseAge = 604800`
