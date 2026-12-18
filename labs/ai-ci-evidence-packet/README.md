# Prepare CI failure evidence before asking an AI assistant

A synthetic CI log includes a timeout, a free-text detail field with a fake token, an unknown error code, and a passing test. Copying the full record into a prompt would include the fake token. This lab builds a smaller packet from known fields and values.

From this directory, run `python3 prepare-evidence.py`. Expected output:

```json
[{"test_id": "orders-health", "error_code": "timeout"}]
```

Try this prompt with the resulting evidence: “Summarize the observed test failure in one sentence. Separate the symptom from the cause. Give one follow-up check. State which evidence is missing.”

The verified evidence is a timeout in the orders health test. The next check could compare the configured test deadline with request timing and dependency logs. The packet does not establish a root cause. The local test checked the raw fixture and the filtered output, including exclusion of the passing record and unknown error code. This is a fixed fixture and allowlist, not a general-purpose secret scanner. No model or external endpoint was called.
