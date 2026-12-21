# Episode 04 · Rolling updates

These manifests change the container image while retaining three desired replicas. The rolling-update budget allows one surge replica and zero unavailable replicas during the rollout.

```mermaid
flowchart TD
    D["Deployment · 3 desired replicas"]
    D --> O["Old ReplicaSet · scales down"]
    D --> N["New ReplicaSet · scales up"]
    N --> R["New Pod · readiness probe"]
    R -->|"Ready capacity permits scale-down"| O
```

## Static check

Run `node check-rollout.cjs` from this directory. The manifests use JSON syntax, which kubectl accepts.

The local check printed `Desired replicas: 3. Surge allowance: 1. Unavailable allowance: 0.` for the image change. It rejected an unchanged Pod template and a fixture that allowed one unavailable replica. This checks fixture fields and does not measure service availability.

## Optional disposable-cluster exercise

```sh
kubectl create namespace k8s-rollout-04
kubectl -n k8s-rollout-04 apply -f v1.yaml
kubectl -n k8s-rollout-04 rollout status deployment/rolling-demo --timeout=120s
kubectl -n k8s-rollout-04 apply -f v2.yaml
kubectl -n k8s-rollout-04 get rs,pods -l app=rolling-demo
kubectl -n k8s-rollout-04 rollout status deployment/rolling-demo --timeout=120s
kubectl -n k8s-rollout-04 get rs,pods -l app=rolling-demo
```

Expect a second ReplicaSet and, after success, three desired replicas on the new ReplicaSet. The first listing may already show the completed rollout. If rollout status times out, inspect Pod events and readiness.

Cleanup: `kubectl delete namespace k8s-rollout-04`. Use a disposable context. The same Deployment fields apply on EKS. Neither cluster execution nor EKS was tested.

[Kubernetes rolling update documentation](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-update-deployment)
