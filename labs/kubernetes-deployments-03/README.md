# Episode 03 · Scaling and self-healing

A Deployment manages a ReplicaSet that maintains the desired number of Pods. Scaling changes the desired count. If a Pod is deleted on a healthy cluster, the ReplicaSet can create a replacement while the desired count stays the same.

```mermaid
flowchart TD
    Deployment["Deployment: replicas 2 → 3"] --> ReplicaSet["ReplicaSet"]
    ReplicaSet --> Pods["Pods"]
    Pods --> Reconcile["Deleted Pod"]
    Reconcile --> ReplicaSet
```

With Python 3 and PyYAML installed, run from this directory.

```bash
python3 check-scale.py deployment.yaml scaled.yaml
```

Observed locally

```text
Replica count: 2 -> 3
Selector and Pod template unchanged
```

The check compares two fixtures and verifies that only `spec.replicas` changed. It does not run the Kubernetes controllers or validate the full API schema.

For a separate exercise on a disposable cluster, first confirm your current context with `kubectl config current-context`. Create a new namespace with a name that is unused in that cluster.

```bash
set -e
kubectl create namespace k8s-series-03
kubectl -n k8s-series-03 apply -f deployment.yaml
kubectl -n k8s-series-03 rollout status deployment/series-scale --timeout=90s
kubectl -n k8s-series-03 scale deployment/series-scale --replicas=3
kubectl -n k8s-series-03 rollout status deployment/series-scale --timeout=90s
kubectl -n k8s-series-03 get deployment,rs,pods -l app=series-scale
kubectl -n k8s-series-03 get pods -l app=series-scale -w
```

In a second terminal, delete one Pod from this namespace and observe the replacement in the watch. The replacement is expected to have a new name. After the exercise, delete only the namespace you created.

```bash
kubectl -n k8s-series-03 delete pod <pod-name>
kubectl delete namespace k8s-series-03
```

The cluster commands were not run here. On EKS the same controller model applies, but this lab did not contact AWS or EKS.

[Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [ReplicaSets](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/)
