#!/usr/bin/env bash
# Report disk and inode usage for the filesystem that contains the supplied path.
set -euo pipefail

if (( $# > 1 )); then
    printf 'Usage: bash disk-report.sh [path]\n' >&2
    exit 2
fi

if ! target=$(realpath -e -- "${1:-.}"); then
    exit 2
fi

printf 'Filesystem usage for %s\n' "$target"
df -h -- "$target"

printf '\nInode usage\n'
df -i -- "$target"

if [[ -d "$target" ]]; then
    printf '\nDirectory usage under %s (largest first)\n' "$target"
    if ! du -x -h --max-depth=1 -- "$target" | sort -hr; then
        printf 'Directory totals may be incomplete. Check the errors above.\n' >&2
        exit 1
    fi
fi
