#!/usr/bin/env bash
set -euo pipefail
umask 077
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
mkdir -p backups
chmod 700 backups
exec 9>backups/.backup.lock
flock -n 9 || { echo "Another backup is running" >&2; exit 1; }
file="orders-$(date -u +%Y%m%dT%H%M%SZ)-$$.dump"
tmp=$(mktemp backups/.partial.XXXXXX)
trap 'rm -f -- "$tmp"' EXIT
docker compose exec -T db pg_dump -U lab_user -d orders --format=custom > "$tmp"
test -s "$tmp"
mv -- "$tmp" "backups/$file"
(
  cd backups
  sha256sum -- "$file" > "$file.sha256.tmp"
  mv -- "$file.sha256.tmp" "$file.sha256"
)
printf '%s Backup complete: %s\n' "$(date -u +%FT%TZ)" "$file" >&2
printf '%s\n' "backups/$file"
