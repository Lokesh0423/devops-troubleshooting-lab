#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
if [[ $# != 1 || ! "$1" =~ ^backups/orders-[0-9]{8}T[0-9]{6}Z-[0-9]+\.dump$ ]]; then
  echo "Usage: bash scripts/restore-check.sh backups/orders-<timestamp>-<pid>.dump" >&2
  exit 2
fi
file=${1#backups/}
(
  cd backups
  expected=$(cat -- "$file.sha256")
  actual=$(sha256sum -- "$file")
  [[ "$actual" == "$expected" ]] || { echo "Backup checksum mismatch" >&2; exit 1; }
)
db="restore_check_$(date -u +%Y%m%d%H%M%S)_$$"
docker compose exec -T db createdb -U lab_user "$db"
trap 'docker compose exec -T db dropdb -U lab_user "$db" >&2 || true' EXIT
docker compose exec -T db pg_restore -U lab_user --exit-on-error --no-owner --no-acl -d "$db" < "backups/$file"
result=$(docker compose exec -T db psql -U lab_user -d "$db" -At -v ON_ERROR_STOP=1 -c "SELECT quantity FROM orders WHERE order_ref='LAB-001';")
[[ "$result" == "2" ]] || { echo "Restore validation failed: seed order missing or changed" >&2; exit 1; }
printf '%s Restore verified: LAB-001 quantity=2 in isolated database %s\n' "$(date -u +%FT%TZ)" "$db"
