# Why did my CloudWatch alarm stay OK?

Two one-minute CPU datapoints exceeded 80%, but the alarm expected all three periods to breach. This local lab uses synthetic metric values to isolate how Datapoints to Alarm affects the result.

From the repository root, run these Python 3 commands:

```bash
python3 labs/cloudwatch-alarm-window/alarm-window.py --required 3 91 54 93
python3 labs/cloudwatch-alarm-window/alarm-window.py --required 2 91 54 93
```

```text
OK: 2/3 periods breached; 3 required
ALARM: 2/3 periods breached; 2 required
```

The samples are already aggregated for each period. The script compares each value with a strict greater-than threshold. A value of exactly 80% does not breach.

## Check the live alarm configuration

Compare the statistic, period, threshold, evaluation periods, and datapoints-to-alarm setting with the alerting policy. If the policy calls for two breaches in three periods, set Datapoints to Alarm to 2 and Evaluation Periods to 3. Check alarm history after a complete window. If the alarm enters ALARM but no notification arrives, inspect alarm actions separately.

The script models a single complete window. It does not model missing datapoints, alarm history, state transitions, or notifications. No AWS resources were created.

[AWS alarm evaluation documentation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-evaluation.html)
