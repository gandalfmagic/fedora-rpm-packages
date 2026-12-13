#!/usr/bin/env bash

# Build every RPM spec in a workspace using the Fedora rpmbuild container.
# The rpmbuild tree remains in the workspace for inspecting failed builds.

set -euo pipefail

readonly SCRIPT_NAME="${0##*/}"

# get fedora release version
FEDORA_RELEASE="$(rpm -E %fedora)"
readonly FEDORA_RELEASE
readonly RPM_IMAGE="${RPM_IMAGE:-fedora:${FEDORA_RELEASE}}"
SCRIPT_PATH="$(realpath "$0")"
readonly SCRIPT_PATH
SCRIPT_DIR="$(dirname "$SCRIPT_PATH")"
readonly SCRIPT_DIR
REPO_ROOT="$(dirname "$SCRIPT_DIR")"
readonly REPO_ROOT

usage() {
  cat <<EOF
Usage: ${SCRIPT_NAME} [workspace] [--vars NAME=VALUE,...] [--enable-rpmfusion-free] [--check|--list] [-h]

Build all spec files in workspace.

Arguments:
  workspace                 Directory containing spec files (default: current directory)
  --vars NAME=VALUE,...     Pass RPM macros to spectool, builddep, and rpmbuild
  --enable-rpmfusion-free   Install and enable the RPM Fusion Free repository
  --check                   Parse specs and validate the local build environment
  --list                    Print the package matrix as JSON
  -h, --help                Show this help
EOF
}

fail() {
  printf 'Error: %s\n' "$1" >&2
  usage >&2
  exit 2
}

parse_arguments() {
  workspace="${PWD}"
  local positional_set=0
  action=build
  enable_rpmfusion_free=false

  while (($#)); do
    case "$1" in
      --vars)
        (($# >= 2)) || fail '--vars requires NAME=VALUE,...'
        rpm_vars_csv=$2
        shift 2
        ;;
      --vars=*)
        rpm_vars_csv=${1#*=}
        shift
        ;;
      --enable-rpmfusion-free)
        enable_rpmfusion_free=true
        shift
        ;;
      --check)
        action=check
        shift
        ;;
      --list)
        action=list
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

parse_rpm_variables() {
  rpm_defines=()

  [[ -n ${rpm_vars_csv:-} ]] || return 0
  [[ $rpm_vars_csv != ,* && $rpm_vars_csv != *, && $rpm_vars_csv != *,,* ]] ||
    fail '--vars contains an invalid empty assignment'

  declare -A seen_names=()
  local assignment name value
  local -a assignments
  IFS=',' read -r -a assignments <<<"$rpm_vars_csv"

  for assignment in "${assignments[@]}"; do
    [[ $assignment == *=* ]] || fail "expected NAME=VALUE, got: $assignment"
    name=${assignment%%=*}
    value=${assignment#*=}
    [[ $name =~ ^[A-Za-z_][A-Za-z0-9_]*$ ]] ||
      fail "invalid RPM macro name: $name"
    [[ -n $value ]] || fail "missing value for RPM macro: $name"
    [[ -z ${seen_names[$name]+x} ]] || fail "duplicate RPM macro: $name"
    seen_names[$name]=1
    rpm_defines+=(--define "$name $value")
  done
}

validate_environment() {
  command -v docker >/dev/null 2>&1 ||
    fail 'docker is required'
  docker info >/dev/null 2>&1 ||
    fail 'Docker daemon is unavailable'
  docker image inspect "$RPM_IMAGE" >/dev/null 2>&1 ||
    fail "Docker image ${RPM_IMAGE} is unavailable"
  docker image inspect "$RPM_IMAGE" >/dev/null 2>&1 ||
    fail "Docker image ${RPM_IMAGE} is unavailable"
}

detect_build_identity() {
  if grep -q 'rootless: true' < <(docker info 2>/dev/null); then
    # In rootless Docker, container UID 0 maps to the host account.
    rpmbuild_owner='0:0'
    build_uid=0
    build_gid=0
  else
    rpmbuild_owner="$(id -u):$(id -g)"
    build_uid="$(id -u)"
    build_gid="$(id -g)"
  fi
}

prepare_host_tree() {
  host_rpmbuild="$workspace/rpmbuild"
  mkdir -p "$host_rpmbuild"/{SPECS,SOURCES,BUILD,BUILDROOT,RPMS,SRPMS}

  # This preflight container normalizes ownership of an existing persistent tree.
  docker run --rm --init \
    --mount "type=bind,source=$host_rpmbuild,target=$host_rpmbuild,Z" \
    "$RPM_IMAGE" \
    chown -R "$rpmbuild_owner" "$host_rpmbuild"

  cp -p "${spec_files[@]}" "$host_rpmbuild/SPECS/"
  if [[ -d $workspace/SOURCES ]]; then
    cp -a "$workspace/SOURCES/." "$host_rpmbuild/SOURCES/"
  fi

  find "$workspace" -maxdepth 1 -type f \
    ! -name '*.spec' \
    ! -name '*.rpm' \
    -exec cp -p {} "$host_rpmbuild/SOURCES/" \;
}

run_container_build() {
  printf 'Building RPMs in workspace: %s\n' "$workspace"
  printf 'Persistent rpmbuild BUILD directory: %s/BUILD\n' "$host_rpmbuild"

  docker run --rm --init -i \
    --mount "type=bind,source=$host_rpmbuild,target=$host_rpmbuild,Z" \
    --env "HOST_UID=$build_uid" \
    --env "HOST_GID=$build_gid" \
    --env "HOST_RPMBUILD=$host_rpmbuild" \
    --env "ENABLE_RPMFUSION_FREE=$enable_rpmfusion_free" \
    "$RPM_IMAGE" \
    bash -s -- "${rpm_defines[@]}" <<'CONTAINER_SCRIPT'
set -euo pipefail

# Package installation and source download intentionally run as container root.
if [[ ${ENABLE_RPMFUSION_FREE:-false} == true ]]; then
  dnf install -y "https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"
fi

dnf install -y spectool

spec_files=("$HOST_RPMBUILD"/SPECS/*.spec)
((${#spec_files[@]} > 0))
spectool --define "_topdir $HOST_RPMBUILD" "$@" "${spec_files[@]}" -g -R

dnf builddep -y "$@" "${spec_files[@]}"

chown -R "$HOST_UID:$HOST_GID" \
  "$HOST_RPMBUILD/SPECS" \
  "$HOST_RPMBUILD/SOURCES" \
  "$HOST_RPMBUILD/BUILD" \
  "$HOST_RPMBUILD/BUILDROOT" \
  "$HOST_RPMBUILD/RPMS" \
  "$HOST_RPMBUILD/SRPMS"

# rpmbuild needs a private writable HOME.
mkdir -p /tmp/rpmbuild-home
chown "$HOST_UID:$HOST_GID" /tmp/rpmbuild-home

# Run the complete build under the host identity.
setpriv \
  --reuid="$HOST_UID" \
  --regid="$HOST_GID" \
  --clear-groups \
  env HOME=/tmp/rpmbuild-home \
  rpmbuild --define "_topdir $HOST_RPMBUILD" -ba "$@" "${spec_files[@]}"
CONTAINER_SCRIPT
}

main() {
  local workspace host_rpmbuild rpmbuild_owner build_uid build_gid rpm_vars_csv='' action
  local -a rpm_defines spec_files

  parse_arguments "$@"
  if [[ $action == list ]]; then
    python3 "$REPO_ROOT/scripts/package-matrix.py"
    return
  fi

  if [[ $action == check ]]; then
    workspace=$(realpath "$workspace")
    bash -n "$SCRIPT_PATH"
    command -v docker >/dev/null 2>&1 ||
      fail 'docker is required'
    docker info >/dev/null 2>&1 ||
      fail 'Docker daemon is unavailable'
    python3 "$REPO_ROOT/scripts/package-matrix.py" --check
    return
  fi

  workspace=$(realpath "$workspace")

  if [[ $enable_rpmfusion_free == false ]]; then
    mapfile -t package_flags < <("$REPO_ROOT/scripts/rpm-package-options.sh" "${workspace##*/}")
    for package_flag in "${package_flags[@]}"; do
      [[ $package_flag == --enable-rpmfusion-free ]] &&
        enable_rpmfusion_free=true
    done
  fi

  shopt -s nullglob
  spec_files=("$workspace"/*.spec)
  ((${#spec_files[@]} > 0)) ||
    fail "no spec files found in $workspace"

  parse_rpm_variables
  validate_environment
  detect_build_identity
  prepare_host_tree
  run_container_build
}

main "$@"
