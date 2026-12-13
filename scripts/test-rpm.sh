#!/usr/bin/env bash

# Install the latest binary RPMs from a package workspace in a clean Fedora
# container to verify that their runtime dependencies are complete.

set -euo pipefail

readonly SCRIPT_NAME="${0##*/}"
FEDORA_RELEASE="$(rpm -E %fedora)"
readonly FEDORA_RELEASE
readonly RPM_IMAGE="${RPM_IMAGE:-fedora:${FEDORA_RELEASE}}"
SCRIPT_PATH="$(realpath "$0")"
readonly SCRIPT_PATH
SCRIPT_DIR="$(dirname "$SCRIPT_PATH")"
readonly SCRIPT_DIR

usage() {
  cat <<EOF
Usage: ${SCRIPT_NAME} [workspace] [--enable-rpmfusion-free] [--check] [-h]

Install the latest RPM build from a workspace in a clean Fedora container.

Arguments:
  workspace                 Package directory containing rpmbuild/ (default: current directory)
  --enable-rpmfusion-free   Install and enable the RPM Fusion Free repository
  --check                   Validate the local Docker environment
  -h, --help                Show this help
EOF
}

fail() {
  printf 'Error: %s\n' "$1" >&2
  usage >&2
  exit 2
}

parse_arguments() {
  workspace="$PWD"
  action="test"
  enable_rpmfusion_free=false
  local positional_set=0

  while (($#)); do
    case "$1" in
      --check)
        action=check
        shift
        ;;
      --enable-rpmfusion-free)
        enable_rpmfusion_free=true
        shift
        ;;
      -h|--help)
        usage
        exit 0
        ;;
      -*)
        fail "unknown option: $1"
        ;;
      *)
        ((positional_set == 0)) || fail "unexpected argument: $1"
        workspace=$1
        positional_set=1
        shift
        ;;
    esac
  done
}

validate_environment() {
  command -v docker >/dev/null 2>&1 ||
    fail 'docker is required'
  docker info >/dev/null 2>&1 ||
    fail 'Docker daemon is unavailable'
  docker image inspect "$RPM_IMAGE" >/dev/null 2>&1 ||
    fail "Docker image ${RPM_IMAGE} is unavailable; run: docker pull ${RPM_IMAGE}"
}

select_rpms() {
  local rpm_root=$1
  local entry path name arch key
  declare -A selected=()
  local -a candidates=()
  local -a result=()

  mapfile -t candidates < <(
    find "$rpm_root" -type f -name '*.rpm' -printf '%T@ %p\n' |
      sort -nr
  )

  ((${#candidates[@]} > 0)) ||
    fail "no RPMs found below $rpm_root; build the package first"

  for entry in "${candidates[@]}"; do
    path=${entry#* }
    name=$(rpm -qp --qf '%{NAME}' "$path")
    arch=$(rpm -qp --qf '%{ARCH}' "$path")

    [[ $name != *-debuginfo && $name != *-debugsource ]] || continue
    key="${name}.${arch}"
    [[ -z ${selected[$key]+x} ]] || continue

    selected[$key]=1
    result+=("${path#"$rpm_root"/}")
  done

  ((${#result[@]} > 0)) ||
    fail "no installable binary RPMs found below $rpm_root"

  selected_rpms=("${result[@]}")
}

run_container_test() {
  local rpm_root=$1
  local -a container_rpms=()
  local rpm_file

  for rpm_file in "${selected_rpms[@]}"; do
    container_rpms+=("/rpms/$rpm_file")
  done

  printf 'Testing RPMs in a clean %s container:\n' "$RPM_IMAGE"
  printf '  %s\n' "${selected_rpms[@]}"

  docker run --rm --init -i \
    --mount "type=bind,source=$rpm_root,target=/rpms,readonly,Z" \
    --env "ENABLE_RPMFUSION_FREE=$enable_rpmfusion_free" \
    "$RPM_IMAGE" \
    bash -s -- "${container_rpms[@]}" <<'CONTAINER_SCRIPT'
set -euo pipefail

if [[ ${ENABLE_RPMFUSION_FREE:-false} == true ]]; then
  dnf install -y "https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"
fi

dnf install -y "$@"

printf '\nInstalled package RPMs:\n'
for rpm_file in "$@"; do
  rpm -qp --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n' "$rpm_file"
done
CONTAINER_SCRIPT
}

main() {
  local action
  local rpm_root
  local -a selected_rpms=()
  local -a package_flags=()

  parse_arguments "$@"

  bash -n "$SCRIPT_PATH"
  validate_environment
  [[ $action == test ]] || return 0

  workspace=$(realpath "$workspace")

  if [[ $enable_rpmfusion_free == false ]]; then
    mapfile -t package_flags < <("$SCRIPT_DIR/rpm-package-options.sh" "${workspace##*/}")
    for package_flag in "${package_flags[@]}"; do
      [[ $package_flag == --enable-rpmfusion-free ]] &&
        enable_rpmfusion_free=true
    done
  fi

  rpm_root="$workspace/rpmbuild/RPMS"
  [[ -d $rpm_root ]] ||
    fail "RPM output directory not found: $rpm_root"

  select_rpms "$rpm_root"
  run_container_test "$rpm_root"
}

main "$@"
