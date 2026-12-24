# Kubernetes Deployment series

| Episode | Topic | Verified lab | Commit | Validation | DEV queue status | Canonical DEV URL |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Deployment vs ReplicaSet vs Pod | [Selector and ownership lab](../../labs/kubernetes-deployments-01) | [Lab commit](https://github.com/Lokesh0423/devops-troubleshooting-lab/commit/0a028db89c50c67e4feb01f7ccdf2da71ff6a7bf) | Local static selector check passed for broken and corrected YAML. Cluster behavior is documented as expected. | Awaiting article queue | — |
| 02 | Deployment YAML | [Replica count field types](../../labs/kubernetes-deployments-02) | [Lab commit](https://github.com/Lokesh0423/devops-troubleshooting-lab/commit/c9401f10612bff7d679185d5b85b20ebae65c4ce) | Local field check rejects quoted replicas and accepts an integer. Server dry-run is documented as expected. | Awaiting article queue | — |
| 03 | Scaling and self-healing | [Scale and Pod template lab](../../labs/kubernetes-deployments-03) | [Lab commit](https://github.com/Lokesh0423/devops-troubleshooting-lab/commit/eed9469c07aedc956d2ad1c52d0804ce23f457c8) | Local fixture comparison passed for 2 → 3 replicas and rejected a changed image. Cluster exercise was not run. | Published | [DEV article](https://dev.to/lokesh0423/scaling-a-deployment-without-changing-its-pod-template-nn6) |
| 04 | Rolling updates (2026-12-21) | [Rolling update lab](../../labs/kubernetes-deployments-04) | [Lab commit](https://github.com/Lokesh0423/devops-troubleshooting-lab/commit/0686a64380765aec120470d7ddc14ede26b2b6dc) | Static fixture check accepted the image change with surge 1 and unavailable 0. Unchanged template and looser budget rejected. | Published | [DEV article](https://dev.to/lokesh0423/what-maxsurge-and-maxunavailable-allow-during-a-kubernetes-rollout-20lb) |
| 05 | Rollback and revision history (2026-12-23) | [Rollback lab](../../labs/kubernetes-deployments-05) | [Lab commit](https://github.com/Lokesh0423/devops-troubleshooting-lab/commit/8900cec37e77c807a2e6d477c244b3e73614ce72) | Static fixture check accepted the restored probe and rejected the unchanged bad template. | Published | [DEV article](https://dev.to/lokesh0423/check-the-old-pod-template-before-undoing-a-kubernetes-rollout-375g) |

## LinkedIn sharing log

| Episode | Berlin date | Source | Status |
| --- | --- | --- | --- |
| 02 | 2026-12-17 | [Deployment YAML lab](../../labs/kubernetes-deployments-02) | [Published on LinkedIn](https://linkedin.com/feed/update/urn:li:share:7539340058412277760) at 15:45 CET with a GitHub lab link. |
| 03 | 2026-12-19 | [DEV article](https://dev.to/lokesh0423/scaling-a-deployment-without-changing-its-pod-template-nn6) | [Published on LinkedIn](https://linkedin.com/feed/update/urn:li:share:7540115749730811904). Scheduled for 19:00 CET, Metricool ID 475543235. |
| AI CI evidence | 2026-12-20 | [DEV article](https://dev.to/lokesh0423/what-to-keep-in-a-ci-failure-prompt-41ld) | [Published on LinkedIn](https://linkedin.com/feed/update/urn:li:share:7540341916152963072). Scheduled for 10:00 CET, Metricool ID 475541754. |
| 04 | 2026-12-21 | [DEV article](https://dev.to/lokesh0423/what-maxsurge-and-maxunavailable-allow-during-a-kubernetes-rollout-20lb) | [Published on LinkedIn](https://linkedin.com/feed/update/urn:li:share:7540841322627284993). Scheduled for 19:04 CET, Metricool ID 479022142. |
| AI incident timeline | 2026-12-22 | [DEV article](https://dev.to/lokesh0423/when-an-incident-summary-cites-an-event-that-never-happened-44nn) | [Published on LinkedIn](https://linkedin.com/feed/update/urn:li:share:7541067055383339008). Scheduled for 10:04 CET, Metricool ID 480045178. |
| 05 | 2026-12-23 | [DEV article](https://dev.to/lokesh0423/check-the-old-pod-template-before-undoing-a-kubernetes-rollout-375g) | LinkedIn skipped. A separate post already occupied the day in Metricool (ID 482872254). |
| AI timestamp normalization | 2026-12-24 | [DEV article](https://dev.to/lokesh0423/the-incident-looked-63-minutes-long-until-the-timestamps-were-normalized-4e0g) | LinkedIn skipped. Metricool did not return the checks needed to confirm the destination and rule out duplicates. |
