# Linux lab operations and recovery runbook

## SSH hardening and patching
Use a disposable Ubuntu 24.04 VM. Verify key login as a non-root sudo user and maintain console access before applying changes. Take a VM snapshot. The playbook writes a dedicated SSH policy, checks the complete configuration and effective root-login setting, and does not reload SSH automatically. Verify with `sudo sshd -t` and `sudo sshd -T | grep -E 'permitrootlogin|maxauthtries|loglevel'`. Only when the checks pass, run `sudo systemctl reload ssh` from the console, keep the old session open and confirm a second login.

Security updates are previewed by unattended-upgrade. Use explicit lab_apply_security_patches=true for application and automatic daily updates. Check `sudo unattended-upgrade --dry-run --verbose`, `sudo journalctl -u apt-daily-upgrade.service` and /var/log/unattended-upgrades/. Review reboot-required and schedule any reboot manually. The lab restricts origins to Ubuntu security; production and ESM configuration requires separate review.

## Backup and recovery
1. Keep database running, run `bash scripts/backup.sh` and record the backup filename. A nonzero status is a failure.
2. Run `bash scripts/restore-check.sh backups/<exact-filename>.dump`. It validates the checksum, imports into a newly created database and checks a known sample row. Source database is not overwritten; a cleanup trap removes only the created restore-check database.
3. For any failure check `docker compose ps`, `docker compose logs --tail 50 db`, backup path permissions, free disk space and the timer journal.
4. If the dump is incomplete or checksum fails, preserve it for inspection and recover from a known-good backup. Never restore blindly over the original database.
5. The local checksum detects accidental corruption, not malicious tampering. No encryption, offsite copy, PITR, retention automation or disaster recovery SLA is demonstrated. Keep real customer data out of this lab.

## Schedule and logs
Install the user timer only on your lab Linux system. Check `systemctl --user list-timers`, `systemctl --user status orders-lab-backup.timer`, and `journalctl --user -u orders-lab-backup.service`. A timer can enforce scheduling but not backup success; review failure logs. If a scheduled backup misses its expected time, check the user systemd session and the database readiness. Review storage usage and remove only verified disposable lab backups; do not delete the only known-good recovery point.
