# Check event references in an incident summary

A synthetic incident summary said a database restart restored service. The timeline contained a 503 alert and a later successful health check, but no restart event.

The local lab checks the event IDs cited by proposed summary statements. It flags the restart claim because it cites E3, which is absent, and accepts a statement that points to the recorded health check. An existing event ID alone cannot establish that the wording or causal claim is accurate. The check used synthetic data and called no model.



Run `node check.cjs`. The two fixture statements represent possible AI output. Expected output:

```text
Flagged: A database restart caused recovery.
Corrected summary: all references exist.
```

For a real review, open the cited events and check timestamps, wording and causal claims before publishing a summary.
