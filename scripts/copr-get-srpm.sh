#!/usr/bin/bash
set -euo pipefail

outdir=${1:?outdir is required}
spec_path=${2:?spec is required}

repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$repo_root"

spec_file=$(realpath "$spec_path")
[[ $spec_file == "$repo_root/"* ]] || {
  printf 'Spec is outside the repository: %s\n' "$spec_path" >&2
  exit 1
}
[[ -f $spec_file ]] || {
  printf 'Missing spec: %s\n' "$spec_path" >&2
  exit 1
}

# Each package directory must contain exactly one spec file.
spec_dir=$(dirname "$spec_file")
spec_count=$(find "$spec_dir" -mindepth 1 -maxdepth 1 -type f -name '*.spec' | wc -l)
[[ $spec_count -eq 1 ]] || {
  printf 'Expected exactly one spec in %s, found %s\n' "$spec_dir" "$spec_count" >&2
  exit 1
}

mkdir -p "$outdir"
topdir=$(mktemp -d)
mkdir -p "$topdir"/{SPECS,SOURCES,BUILD,BUILDROOT,RPMS,SRPMS}
cp "$spec_file" "$topdir/SPECS/"

if [[ -d $spec_dir/SOURCES ]]; then
  cp -a "$spec_dir/SOURCES/." "$topdir/SOURCES/"
fi
find "$spec_dir" -maxdepth 1 -type f \
  ! -name '*.spec' \
  ! -name '*.rpm' \
  -exec cp -p {} "$topdir/SOURCES/" \;

spectool --define "_topdir $topdir" -g -R "$topdir/SPECS/$(basename "$spec_file")"
rpmbuild --define "_topdir $topdir" -bs "$topdir/SPECS/$(basename "$spec_file")"
cp -p "$topdir"/SRPMS/*.src.rpm "$outdir/"
