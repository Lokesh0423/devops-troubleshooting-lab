# Linux Infrastructure Automation & Security Lab

A separate personal practice lab for Linux server operations: Ansible hardening, security patching, PostgreSQL logical backup and restore, scheduling and operational logging. No production systems are targeted.

## Architecture

- Disposable Ubuntu 24.04 VM: Ansible over SSH, limited SSH hardening, unattended security updates and persistent journal configuration.
- Local Docker Compose: PostgreSQL 16, isolated Compose network, synthetic orders data, no published database port.
- Backup pipeline: pg_dump custom-format -> permission-restricted local file -> SHA-256 integrity check -> pg_restore into a separate verification database.
- systemd user timer: daily backup with journal output and an operational runbook.

## 1. Backup and restore lab

Prerequisites: Linux with Docker Engine + Compose v2, Bash, sha256sum and flock. Use only a local lab account.

```bash
cd linux-infrastructure-security-lab
umask 077
printf 'POSTGRES_PASSWORD=%s\n' "$(openssl rand -hex 24)" > .env
docker compose up -d --wait
backup=$(bash scripts/backup.sh)
bash scripts/restore-check.sh "$backup"
```

Expected success: restore verifies LAB-001 quantity=2 and removes the isolated restore database. This is a sample-row test, not a complete recovery guarantee. To stop the database without removing its data: `docker compose down`. Do not run `down -v` if you need to preserve data.

## 2. Ansible configuration and security updates

Use a fresh disposable Ubuntu 24.04 VM with Python, console access and non-root sudo-enabled SSH access. Do not apply to a work or production server. Install ansible-core on the control machine.

```bash
cp ansible/inventory.example.ini ansible/inventory.ini
# Edit inventory.ini: uncomment and replace example host and username.
ansible-playbook -i ansible/inventory.ini ansible/site.yml --syntax-check
ansible-playbook -i ansible/inventory.ini ansible/site.yml -e lab_confirm=true
# Explicitly opt in only during a maintenance window on your lab VM:
ansible-playbook -i ansible/inventory.ini ansible/site.yml -e lab_confirm=true -e lab_apply_security_patches=true
```

The playbook validates SSH configuration and sets journal limits; SSH reload and any reboot require manual review. Ansible config and scheduling are separate from the Compose backup lab.

## 3. Schedule backups

Clone the parent repository at ~/devops-troubleshooting-lab so the supplied user service paths resolve. Adjust the paths if it lives elsewhere.

```bash
mkdir -p ~/.config/systemd/user
cp systemd/orders-lab-backup.{service,timer} ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now orders-lab-backup.timer
systemctl --user start orders-lab-backup.service
systemctl --user list-timers orders-lab-backup.timer
journalctl --user -u orders-lab-backup.service -n 30
```

The timer runs as the current lab account (which needs Docker access). It does not grant system access itself. A user timer requires a running user manager. Disable it after practice with `systemctl --user disable --now orders-lab-backup.timer`.

## 4. Operational evidence

See [recovery runbook](docs/runbook.md) for fault handling, security validation and limitations. Local backup is not an offsite or encrypted backup. Keep secrets and backup files untracked. No AWS resources are provisioned.

**Validation status (18 December 2026):** [GitHub Actions run #1](https://github.com/Lokesh0423/devops-troubleshooting-lab/actions/runs/50261257280) succeeded. Static and mock tests, Ansible syntax check, actual PostgreSQL 16 backup and isolated restore, source row preservation, corruption rejection and CI cleanup all passed at commit `859b799`. The Ansible playbook has not yet been executed against an Ubuntu VM; SSH hardening, patch application and user timer activation remain live-lab verification steps. No cloud or production deployment is claimed.

Mocked control-flow test: `bash tests/test-backup-flow.sh` checks backup creation, checksum validation, isolated restore commands and cleanup; corrupted dumps and out-of-scope paths are rejected. This mock is not proof of actual database recovery.
