# ALB health check probes the wrong path

The application is listening, but the probe receives HTTP 404. In this example the probe requests `/` while the application exposes its health endpoint at `/health`.

From the repository root, run with Python 3:

```bash
python3 labs/alb-health-check-path/probe-target.py --path /
python3 labs/alb-health-check-path/probe-target.py --path /health
```

The first command prints `GET / -> HTTP 404 (expected 200)` and exits 1. The second prints `GET /health -> HTTP 200 (expected 200)` and exits 0. Both probes make a real local HTTP request.

On an Application Load Balancer, check the target health reason code. For `Target.ResponseCodeMismatch`, compare the target group's protocol, port, path, and success codes with the response from the app. If the path is wrong, correct it and confirm target health after the required consecutive successful checks. Avoid widening the success codes to accept 404 when that would hide the mismatch.

The script tests an HTTP path mismatch on loopback. It does not create an ALB or model target health thresholds.

[AWS target group health checks](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html)
