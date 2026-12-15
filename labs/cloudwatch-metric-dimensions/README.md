# CloudWatch custom metric has no datapoints

The publisher emits the synthetic `OrdersProcessed` metric with two dimensions: `Service=orders` and `Environment=staging`. A dashboard query supplies only `Service=orders`, so it selects an unpublished dimension set.

From the repo root, run with Python 3:

```bash
python3 labs/cloudwatch-metric-dimensions/query-metric.py --service orders
python3 labs/cloudwatch-metric-dimensions/query-metric.py --service orders --environment staging
python3 labs/cloudwatch-metric-dimensions/query-metric.py --service orders --environment prod
```

The first query prints an empty list and exits 1. Adding the missing staging dimension retrieves `[42, 48, 51]` and exits 0. Querying the wrong environment still returns an empty list.

In CloudWatch, compare the account, Region, namespace, metric name, and full dimension set with the publisher. Correct the query to match the published series. If the series is still empty, check the selected time window and period against when and how often the metric was emitted.

This script checks an exact key against a local fixture. No AWS calls were made. It does not model CloudWatch aggregation, ingestion delay, or dashboard rendering.

[AWS dimension lookup documentation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetMetricStatistics.html)
