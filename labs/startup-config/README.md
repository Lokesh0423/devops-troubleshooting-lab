# Startup failure caused by invalid configuration

A service exits during startup after a configuration change. This lab isolates the startup validation step using Python 3 and a simulated worker count.

Run these commands from the repository root:

```bash
WORKER_COUNT=two python3 labs/startup-config/check-workers.py
WORKER_COUNT=0 python3 labs/startup-config/check-workers.py
WORKER_COUNT=2 python3 labs/startup-config/check-workers.py
```

| Configuration | Expected outcome |
| --- | --- |
| `two` | Error identifies the invalid integer. Exit 2. |
| `0` | Error identifies the invalid range. Exit 2. |
| `2` | Startup configuration passes. Exit 0. |

**Root cause.** Environment variables are strings. The configured worker count must parse as an integer and be at least one.

**Recovery.** Correct the value in the configuration source and rerun validation. For a deployed service, also check service readiness after restarting or rolling out the corrected configuration.

**Prevention.** Run the same validation before deployment so invalid values fail before the rollout starts.
