# Developer Tools

## 개발환경 구성

- <https://github.com/pkgxdev/pkgx> Run Anything
- <https://github.com/cachix/devenv> Fast, Declarative, Reproducible, and Composable Developer Environments
- <https://github.com/jetify-com/devbox> a command-line tool that lets you easily create isolated shells for development
- <https://github.com/flox/flox> Developer environments you can take with you
- <https://github.com/vercel-labs/portless> Replace port numbers with stable, named local URLs.

## Version Managers

- <https://mise.jdx.dev/>
  - <https://mise.jdx.dev/configuration.html#idiomatic-version-files>
  - [[mise|mise backend 선택 원칙]]
- <https://github.com/nvm-sh/nvm>
  - `.nvmrc`
  - > You can make nvm support `.node-version` in a project by making `.nvmrc` a symlink to `.node-version`
- <https://github.com/Schniz/fnm>
  - `.node-version`, `.nvmrc`
- nodejs version definition
  - <https://github.com/nvm-sh/nvm?tab=readme-ov-file#nvmrc>
  - <https://github.com/shadowspawn/node-version-usage>
- <https://github.com/aquaproj/aqua> Declarative CLI Version manager written in Go

## Toolkit

- [[nodejs#Node.js CLI]] built-in
- <https://github.com/nubjs/nub> all-in-one Node.js toolkit

## Containers

- <https://github.com/apple/container>
- [[colima]]
- rancher-desktop
  - <https://rancherdesktop.io/>
  - <https://formulae.brew.sh/cask/rancher>
- <https://podman-desktop.io/>
- <https://orbstack.dev/> (유료)
- <https://github.com/libracoder/kiri> Rust로 작성한 경량 Docker Desktop 대체 도구 (macOS·Windows·Linux, docker CLI·Compose 호환)
- <https://github.com/lavie/runlike> Given an existing docker container, prints the command line necessary to run a copy of it.

## macOS

- homebrew GUI
  - <https://github.com/milanvarady/Applite>
- XCode
  - <https://github.com/RobotsAndPencils/XcodesApp>
- window(display) management
  - <https://rectangleapp.com/>
  - <https://ianyh.com/amethyst/> A tiling window manager for macOS
  - <https://github.com/nikitabobko/AeroSpace> i3-like tiling window manager for macOS
  - <https://github.com/MrKai77/Loop> A tiling window manager for macOS
- launcher
  - <https://github.com/abue-ammar/tinycast> SwiftUI/AppKit native launcher (app 실행, global·per-app hotkey, clipboard history, Raycast extension 실행), 의존성·telemetry 없음, macOS 26+
- clipboard
  - <https://maccy.app/>
  - <https://clipy-app.com/>
- mouse
  - <https://linearmouse.org/ko-KR/>
  - <https://github.com/noah-nuebling/mac-mouse-fix>
- menubar
  - <https://github.com/dwarvesf/hidden>
- security
  - <https://github.com/maxgoedjen/secretive> Store SSH keys in the Secure Enclave
  - <https://github.com/remko/age-plugin-se> Age plugin for Apple's Secure Enclave
- iCloud 동기화 안 될때
  - <https://superuser.com/questions/1045791/icloud-drive-sync-stuck>
  - `killall bird`
- Markdown editor
  - <https://github.com/tw93/MiaoYan>
  - <https://github.com/MarkEdit-app/MarkEdit>
  - <https://github.com/pluk-inc/markdown-preview>

## HTTP Client

- <https://docs.insomnia.rest/>
- <https://hoppscotch.io/>
- <https://paw.cloud/>

## DB Client

- <https://dbeaver.io/> [[dbeaver-shortcut|DBeaver-단축키-설정]]
- <https://dbgate.org/>
- <https://github.com/l1xnan/duckling> A fast viewer for CSV/Parquet files and databases
- <https://sequel-ace.com/> (MySQL/MariaDB)
- <https://dev.mysql.com/downloads/workbench/> (MySQL/MariaDB)
- <https://tableplus.com/> (유료)

## 파일 공유

- <https://localsend.org/ko> An open-source cross-platform alternative to AirDrop
- <https://github.com/schollz/croc> Easily and securely send things from one computer to another
- <https://github.com/Forceu/Gokapi> Lightweight selfhosted Firefox Send alternative without public upload

## 파일 백업

- <https://github.com/syncthing/syncthing> Open Source Continuous File Synchronization
- <https://github.com/rclone/rclone> rsync for cloud storage
- <https://github.com/awslabs/mountpoint-s3> A simple, high-throughput file client for mounting an Amazon S3 bucket as a local file system
- <https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html>
- <https://github.com/restic/restic> Fast, secure, efficient backup program
- <https://github.com/kopia/kopia> fast, incremental backups, client-side end-to-end encryption, compression and data deduplication
- <https://github.com/westpoint-io/lazyrsync> terminal UI for rsync

## Tunneling

- <https://github.com/anderspitman/awesome-tunneling>
- <https://www.cloudflare.com/ko-kr/products/tunnel/>
- <https://github.com/unjs/untun>

## Log Viewers

- <https://github.com/tstack/lnav>
- <https://github.com/bensadeh/tailspin>
- <https://github.com/pamburus/hl>

## Env Initialization

- <https://github.com/bensadeh/tailspin>
- <https://github.com/binpash/try>
- <https://github.com/jtesta/ssh-audit>
