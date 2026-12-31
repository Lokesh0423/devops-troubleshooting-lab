# AWS troubleshooting labs

| Lab | What the check showed | Verification |
| --- | --- | --- |
| [EC2 HTTP listener diagnostics](../labs/ec2-http-listener) | A localhost request succeeded while a second loopback address refused the connection. Rebinding the listener to the requested address restored HTTP 200. | Local Linux socket and HTTP test. |
| [ALB health check path mismatch](../labs/alb-health-check-path) | A local HTTP probe returned 404 on the wrong path and 200 on the health path. | Local HTTP test. No load balancer was provisioned. |
| [CloudWatch custom metric dimensions](../labs/cloudwatch-metric-dimensions) | A partial dimension set missed the series in the fixture. The full dimension set retrieved it. | Local fixture simulation. |
| [ECS rollout with a missing image tag](../labs/ecs-image-tag) | A missing tag failed preflight and the known tag passed. | Local fixture simulation. No image was pulled. |

These labs document AWS troubleshooting concepts and include service-specific follow-up checks. The results above come from local tests and synthetic fixtures.
