# Episode 01 · Follow a Deployment down to its Pods

A Deployment manages ReplicaSets, and each ReplicaSet reconciles its desired number of Pods. If the Deployment selector and the Pod template labels disagree, the API rejects the manifest before either controller can act.

```mermaid
flowchart TD
    Deployment --> ReplicaSet
    ReplicaSet --> PodA["Pod A"]
    ReplicaSet --> PodB["Pod B"]
```

With Python 3 and PyYAML, run from this directory:

```bash
python3 check-selector.py broken.yaml
python3 check-selector.py deployment.yaml
```

The broken check reports a selector mismatch and exits 1. The corrected file matches `app=series-web` and exits 0. This local check covers `matchLabels` for these fixtures. It does not substitute for API validation or exercise either controller.

## Try it on a disposable local cluster

```bash
kubectl create namespace k8s-series-01
kubectl -n k8s-series-01 apply -f broken.yaml
kubectl -n k8s-series-01 apply -f deployment.yaml
kubectl -n k8s-series-01 rollout status deployment/series-web --timeout=90s
kubectl -n k8s-series-01 get deployment,rs,pods -l app=series-web
kubectl -n k8s-series-01 get rs,pods -l app=series-web -o 'custom-columns=NAME:.metadata.name,OWNER:.metadata.ownerReferences[0].kind,OWNER-NAME:.metadata.ownerReferences[0].name'
kubectl delete namespace k8s-series-01
```

Expected cluster behavior is rejection of the broken file and, once the image is available and the rollout succeeds, one Deployment, one ReplicaSet, and two Pods. The owner columns should show Deployment → ReplicaSet → Pod. The cluster commands were not executed here. The same controller model applies on EKS. This lab did not contact EKS.

[Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [ReplicaSets](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/)
