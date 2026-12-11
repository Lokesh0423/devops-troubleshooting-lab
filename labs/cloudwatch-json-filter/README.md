# CloudWatch Logs metric filter missed an error

A JSON log line contains `"level":"ERROR"`, but an error-count filter looks for `severity`. The selector points at a field the event never emits.

Run from the repository root with Python 3:

```bash
python3 labs/cloudwatch-json-filter/metric-filter-demo.py --field severity
python3 labs/cloudwatch-json-filter/metric-filter-demo.py --field level
```

The first command prints `0/3 events matched`. The second prints `payment timed out` and `1/3 events matched`. The INFO line and lowercase error are controls.

The intended filter changes from `{ $.severity = "ERROR" }` to `{ $.level = "ERROR" }`. Compare it with a fresh sample event from the log group before changing an operational metric filter. Use the CloudWatch Logs filter pattern test with representative events to verify the pattern in AWS.

The script simulates exact top-level field matching using synthetic logs. It does not evaluate arbitrary CloudWatch filter syntax or verify metric ingestion or alarm delivery. No AWS resources were created.

[AWS filter pattern syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html)
