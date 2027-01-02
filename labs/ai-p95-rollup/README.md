# Check a pooled p95 in an AI-assisted incident summary

A mock incident summary averaged two regional p95s and reported 550 ms for `GET /orders`. Both regions cover the same synthetic five-minute window. West handled 100 requests and its p95 was 100 ms. East handled 10 and its p95 was 1,000 ms.

The reviewer combines the request counts at each exact latency. With nearest-rank p95, the 105th of 110 requests gives 800 ms. The two regional p95 values alone cannot recover this result.

Run from this directory with Python 3:

```bash
python3 check.py 550
# Combined p95: 800 ms across 110 requests
# HOLD: claimed p95 was 550 ms (exit 1)

python3 check.py 800
# Combined p95: 800 ms across 110 requests
# MATCH: claimed p95 agrees with the fixture (exit 0)
```

For manual AI practice, give a model only this synthetic fixture and ask it to state the route, time window, pooled request count, nearest-rank p95 and method. Put its proposed p95 through the checker before using it. The example claim is simulated. The script calls no model or monitoring backend. These are counts of exact synthetic observations, so the script does not estimate p95 from production histogram buckets or handle overlapping windows.
