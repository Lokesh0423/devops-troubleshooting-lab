# Episode 05 · Deployment rollback and revision history

The updated Pod template probes a path that the stock nginx image does not serve. Inspect the retained revision before rolling back, then check whether the prior probe path is present again.

```mermaid
flowchart TD
    A["Revision 1 · readiness path /"] --> B["Revision 2 · /missing-health"]
    B --> C["Inspect revision 1"]
    C --> D["Undo to revision 1"]
    D --> E["New revision · prior Pod template"]
```

## Static fixture check

The manifests use JSON syntax, which kubectl accepts. Run these from this directory:

```sh
node check.cjs
node check.cjs bad.yaml
```

The check logic accepted the restored fixture and returned `Fixture check: / -> /missing-health -> /`. The negative fixture was rejected with `Previous Pod template was not restored`. This compares Pod templates using synthetic inputs. It does not execute kubectl, send HTTP requests, or simulate a Kubernetes controller.

## Optional disposable-cluster exercise

```sh
kubectl create namespace k8s-rollback-05
kubectl -n k8s-rollback-05 apply -f good.yaml
kubectl -n k8s-rollback-05 rollout status deployment/rollback-demo --timeout=120s
kubectl -n k8s-rollback-05 apply -f bad.yaml
kubectl -n k8s-rollback-05 get pods -l app=rollback-demo
kubectl -n k8s-rollback-05 rollout status deployment/rollback-demo --timeout=45s
kubectl -n k8s-rollback-05 rollout history deployment/rollback-demo
kubectl -n k8s-rollback-05 rollout history deployment/rollback-demo --revision=1
kubectl -n k8s-rollback-05 rollout undo deployment/rollback-demo --to-revision=1
kubectl -n k8s-rollback-05 rollout status deployment/rollback-demo --timeout=120s
kubectl -n k8s-rollback-05 get deployment rollback-demo -o jsonpath='{.spec.template.spec.containers[0].readinessProbe.httpGet.path}'
kubectl -n k8s-rollback-05 rollout history deployment/rollback-demo
```

On a fresh namespace, expect the bad rollout to time out and the recovered probe path to be `/`. The kubectl wait timeout is independent of the Deployment's progress deadline. Rollback restores the retained Pod template and advances the revision. It does not revert external state.

Cleanup: `kubectl delete namespace k8s-rollback-05`. Use a disposable context. The same Deployment revision mechanism applies on EKS. Neither cluster exercise nor EKS was run.

[Kubernetes rollback documentation](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-back-a-deployment)
