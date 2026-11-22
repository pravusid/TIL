# CoLima

<https://github.com/abiosoft/colima>

## 사용방법

- 시작 (기본설정)
  - `colima start --cpus 1 --memory 2 --disk 10`
  - `colima start --edit --disk 30`
- 시작 (추가설정)
  - `colima start --cpus 1 --memory 2 --disk 30 --arch aarch64 --vm-type vz --vz-rosetta --mount-type virtiofs`
- 자동실행
  - `brew services start colima`
  - `rm -rf ~/.colima && ln -s ~/.config/colima ~/.colima` (launchd → shell 환경변수 불러오지 않아 XDG_CONFIG_HOME 처리하지 않음)
- 오류발생시
  - <https://github.com/abiosoft/colima/issues/381>
  - ~~`limactl stop -f colima`~~
  - `colima stop -f`
  - `rm ~/.colima/_lima/_networks/user-v2/usernet_user-v2.pid` (상황에 따라)
  - `colima start`
- 볼륨 연결했을 때 permission 오류 발생하는 경우
  - `시스템 설정 → 개인정보 보호 및 보안 → 파일 및 폴더`에서 볼륨이 포함된 위치 권한 추가
- options
  - <https://lima-vm.io/docs/reference/limactl_start/>
  - `--arch string` [limactl create] (virtual) machine architecture (x86_64, aarch64, riscv64)
  - `--vm-type string` [limactl create] virtual machine type (qemu, vz)
  - `--rosetta (vz-rosseta)` [limactl create] enable Rosetta (for vz instances)
  - `--mount-type string` [limactl create] mount type (reverse-sshfs, 9p, virtiofs)
    - <https://virtio-fs.gitlab.io/>

## CPU·메모리 변경

- 중지 후 변경
  - `colima stop && colima start --cpus 4 --memory 8`
  - 기존 VM을 재사용하므로 디스크 기반 데이터는 유지되며, 실행 중 프로세스와 RAM에만 있던 상태는 소실
- 실행 중 변경
  - `colima start --cpus 4 --memory 8` → `already running, ignoring`
  - 현재 VM에는 즉시 적용되지 않음. 기본값 `--save-config=true`면 새 값이 설정에 저장되어 다음 시작 때 적용될 수 있음
  - 설정도 저장하지 않으려면 `--save-config=false`

## 디스크 용량 변경

- 증설
  - `colima stop && colima start --disk 200`
  - 기존 디스크를 확장하므로 Docker 이미지·컨테이너·볼륨은 원칙적으로 유지
  - `colima list`와 `colima ssh -- df -h /var/lib/docker`로 실제 용량 확인
- v0.9.0+ 신규 인스턴스의 디스크 구분
  - `disk`: 컨테이너 데이터 디스크 (기본 100GiB)
  - `rootDisk` (`--root-disk`): VM 루트 파일시스템 (기본 20GiB)
  - Persistent Disk는 v0.9.0 이후 새로 생성한 인스턴스에만 적용되며, 기존 인스턴스는 업그레이드해도 자동 전환되지 않음
  - Persistent Disk 사용 시 `colima delete`는 데이터 디스크를 남기며, 다음 `start`에서 재연결을 시도함. `colima delete --data`는 해당 디스크를 삭제
  - 데이터 보존을 보장하지 않으며, 기존 인스턴스·Kubernetes 데이터는 `delete` 시 유실 가능
  - 구조 확인: `colima ssh -- lsblk -f`
- 디스크 축소는 지원하지 않아 요청이 무시되거나 시작에 실패할 수 있음
- 설정은 `~/.colima/default/colima.yaml` 또는 `colima start --edit`로 변경하고, `~/.colima/_lima/` 내부 생성 파일은 직접 수정하지 않음
- v0.9.x는 루트 디스크 오류가 수정된 v0.9.1 이상을 권장하며, 구형 VZ에서는 `df`로 실제 파일시스템 용량까지 확인

## 참고

- <https://x.com/darjeelingt/status/1816702772047413309?s=46&t=zQaFJ1iBc-ZF5GKv5CVZpQ>
- <https://shubham.codes/blog/2023-08-18-analysis-docker-dsktop-colima-on-mac-m1/>
- <https://medium.com/@guillem.riera/the-most-performant-docker-setup-on-macos-apple-silicon-m1-m2-m3-for-x64-amd64-compatibility-da5100e2557d>
- <https://dev.to/dkechag/improving-docker-file-performance-on-macos-537k>
- <https://www.tyler-wright.com/blog/using-colima-on-an-m1-m2-mac/>
