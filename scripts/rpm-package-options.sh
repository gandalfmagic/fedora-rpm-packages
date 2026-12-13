#!/usr/bin/env bash

set -euo pipefail

if (($# != 1)); then
  printf 'Usage: %s <package>\n' "${0##*/}" >&2
  exit 2
fi

case "$1" in
telegram-desktop)
  printf '%s\n' --enable-rpmfusion-free
  ;;
esac
