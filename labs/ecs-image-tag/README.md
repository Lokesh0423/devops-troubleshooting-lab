# ECS rollout references an unpublished image tag

The synthetic release expects `orders:build-140`, but the synthetic registry contains only `orders:build-104`. The app never gets a chance to start if its image cannot be pulled.

Run from the repo root with Python 3:

```bash
python3 labs/ecs-image-tag/check-image.py --tag build-140
python3 labs/ecs-image-tag/check-image.py --tag build-104
```

The first command reports `SIMULATED image tag missing` and exits 1. The second reports `SIMULATED image tag exists` and exits 0. In this example, the expected recovery revision points to the previously published tag.

## Check the real rollout

For a stopped task with `CannotPullContainerError`, inspect its stopped reason and the exact image reference in the task definition. Compare the registry account, Region, repository, and tag or digest against the build artifact. If the intended reference is absent, publish the intended artifact or roll back to a known-good task definition under your normal release process. Check the service events and running task health after the deployment. If the image exists, inspect registry permissions and network reachability separately.

The script tests an image-tag existence check against a local fixture. It does not pull an image, call AWS, or model ECS retries or recovery.

[AWS ECS stopped task errors](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/stopped-tasks-error-messages-updates.html)
