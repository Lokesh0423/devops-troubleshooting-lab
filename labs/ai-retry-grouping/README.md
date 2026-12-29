# Keep failed attempts in a CI summary

The final CI result was green, but the orders check failed on its first attempt. A summary built from only the latest result would lose that detail.

This lab groups synthetic records by check and orders them by attempt number. The assertion verified that the retried check ended in a pass while retaining failed attempt 1. The check that passed immediately had no failed attempts.

The fixture simulates evidence preparation for an AI-assisted review. No model or CI service was called. A retry alone doesn't explain the failure or prove the test is flaky.

Run `node check.cjs` with Node.js 22 or later. Observed output:

```text
orders: passed on retry; failed attempt 1 retained
checkout: passed; no failed attempts
```

The example covers a single check ID per test in one run. Real pipelines should include job and matrix identifiers when grouping retries across parallel jobs.
