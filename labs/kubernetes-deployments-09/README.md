# Episode 09 · A memory limit below the workload’s allocation

The worker allocates and touches 48 MiB at startup. The original Deployment requests 24 MiB for scheduling and limits the container to 32 MiB. The payload alone exceeds that limit. The corrected manifest raises the limit to 96 MiB and keeps the request and application code the same to isolate the change.

```mermaid
flowchart TD
    Deployment --> Pod
    Pod --> Request["24 MiB request"]
    Request --> Scheduler["Scheduler accounts for requested memory"]
    Pod --> Worker["Worker touches 48 MiB"]
    Pod --> Limit["32 MiB or 96 MiB limit"]
    Limit --> Runtime["Runtime enforces the memory limit"]
    Worker --> Runtime
```

## Verified locally

Run `python3 check.py` on Linux with Python 3 and PyYAML. The checker reads both manifests, verifies the limit is the only change, and runs each manifest’s embedded worker under a Linux process address-space cap.

```text
32 MiB address-space cap: MemoryError (exit 1)
96 MiB address-space cap: allocated and touched 48 MiB (exit 0)
```

This is a local allocation test. `RLIMIT_AS` caps virtual address space, while a Kubernetes container memory limit uses the runtime’s memory cgroup. The test did not observe `OOMKilled`, a container restart, or a Kubernetes rollout.

## Reproduce in a disposable cluster

From this directory, set `LAB_CONTEXT` to a disposable cluster context. Stop if namespace creation fails.

```bash
: "${LAB_CONTEXT:?Set LAB_CONTEXT to a disposable cluster context}"
k() { kubectl --context "$LAB_CONTEXT" "$@"; }
lab() { k -n deploy-memory-09 "$@"; }
k create namespace deploy-memory-09
lab apply -f bad.yaml
lab get pods -l app=memory-lab -w
```

After the container restarts, stop the watch with Ctrl+C. Inspect the terminated state in `lab describe pods -l app=memory-lab`. The expected reason is `OOMKilled`. Check the reason alongside exit code 137, since a forced kill can also produce that code. Image pull or scheduling errors need a separate diagnosis.

```bash
lab apply -f good.yaml
lab rollout status deployment/memory-lab --timeout=120s
lab logs deployment/memory-lab
lab get pods -l app=memory-lab
k delete namespace deploy-memory-09
```

The corrected Pod should stay running and log `allocated and touched 48 MiB`. Judge the result on the new Pod after the rollout. For a real service, measure representative peaks and account for runtime overhead before sizing both requests and limits. On Amazon EKS, compare the termination reason with workload and node memory telemetry. No EKS testing was performed.

- [Kubernetes container resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
- [Amazon EKS compute and workload sizing](https://docs.aws.amazon.com/eks/latest/best-practices/cost-opt-compute.html)
