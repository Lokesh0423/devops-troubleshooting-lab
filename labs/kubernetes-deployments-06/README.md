# Episode 06 · CrashLoopBackOff after a bad startup setting

The process exits with status 78 when `APP_MODE` is invalid. The fixed manifest supplies `serve`.

```mermaid
flowchart TD
    A["Deployment Pod template"] --> B["Container startup"]
    B --> C{"APP_MODE is serve?"}
    C -->|No| D["Exit 78"]
    C -->|Yes| E["Start HTTP server"]
    D -->|"kubelet retries with backoff"| B
```

## Verified local check

Run `node check.cjs`. It reads the JSON-formatted YAML and runs the same shell guard in both manifests. Observed output:

```text
Bad config: exit 78, APP_MODE must be serve
Fixed config: exit 0, reached HTTP server startup
```

The check excludes filesystem setup and the server command. The cluster and EKS exercises remain untested.

## Disposable-cluster exercise

```sh
kubectl create namespace k8s-crashloop-06
kubectl -n k8s-crashloop-06 apply -f bad.yaml
kubectl -n k8s-crashloop-06 get pods -l app=crashloop-config
kubectl -n k8s-crashloop-06 describe pod -l app=crashloop-config
kubectl -n k8s-crashloop-06 logs -l app=crashloop-config --previous
kubectl -n k8s-crashloop-06 apply -f good.yaml
kubectl -n k8s-crashloop-06 rollout status deployment/crashloop-config --timeout=120s
kubectl -n k8s-crashloop-06 delete deployment crashloop-config
kubectl delete namespace k8s-crashloop-06
```

Run the previous-log command after a restart is visible. Expect repeated exits before the fix and a ready Pod after the fix. On EKS the same Pod diagnostics apply, subject to image pull access and permissions.

[Kubernetes container restarts](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#container-restarts)
