#!/usr/bin/env bash
# Mock Docker only; validates script control flow, not PostgreSQL itself.
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
mkdir -p "$tmp/lab/scripts" "$tmp/bin"
cp scripts/{backup,restore-check}.sh "$tmp/lab/scripts/"
cat > "$tmp/bin/docker" <<'MOCK'
#!/usr/bin/env bash
set -euo pipefail
case " $* " in
  *" pg_dump "*) printf 'mock-pg-dump\n' ;;
  *" createdb "*) echo createdb >> "$MOCK_LOG" ;;
  *" pg_restore "*) cat >/dev/null; echo pg_restore >> "$MOCK_LOG" ;;
  *" psql "*) echo 2 ;;
  *" dropdb "*) echo dropdb >> "$MOCK_LOG" ;;
  *) exit 99 ;;
esac
MOCK
chmod +x "$tmp/bin/docker"
export PATH="$tmp/bin:$PATH" MOCK_LOG="$tmp/actions.log"
cd "$tmp/lab"
backup=$(bash scripts/backup.sh)
bash scripts/restore-check.sh "$backup"
grep -Fxq createdb "$MOCK_LOG"
grep -Fxq pg_restore "$MOCK_LOG"
grep -Fxq dropdb "$MOCK_LOG"
count=$(wc -l < "$MOCK_LOG")
printf 'corrupt\n' >> "$backup"
if bash scripts/restore-check.sh "$backup"; then
  echo 'Corrupt backup unexpectedly accepted' >&2
  exit 1
fi
[[ $(wc -l < "$MOCK_LOG") == "$count" ]] || { echo 'Corruption triggered database actions' >&2; exit 1; }
if bash scripts/restore-check.sh ../../not-lab.dump; then
  echo 'Invalid path was accepted' >&2
  exit 1
fi
echo 'PASS: backup, checksum validation, isolated restore control flow, cleanup, corrupt-file and invalid-path rejection (mock Docker).'
