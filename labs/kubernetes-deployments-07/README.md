# Episode 07 · ImagePullBackOff after a bad tag

The bad manifest names a deliberately invalid BusyBox tag. The corrected manifest changes only the tag. Check the image reference and Pod events before investigating application logs.

```mermaid
flowchart TD
    D["Deployment Pod template"] --> P["Pod image reference"]
    P --> K["Kubelet image pull"]
    K --> R{"Registry resolves the tag?"}
    R -->|No| B["Pull error and retry backoff"]
    R -->|Yes| S["Container can start"]
```

## Verified local check

Run `node check.cjs`. The two JSON-formatted YAML manifests are checked against a synthetic inventory. Observed output:

```text
Missing from fixture: docker.io/library/busybox:1.37.0-lab-no-such-tag
Present in fixture: docker.io/library/busybox:1.37.0
```

The check does not query Docker Hub or run a Kubernetes controller. The cluster exercise and EKS remain untested.

## Optional disposable-cluster exercise

```sh
kubectl create namespace k8s-imagepull-07
kubectl -n k8s-imagepull-07 apply -f bad.yaml
kubectl -n k8s-imagepull-07 get pods -l app=pull-demo
kubectl -n k8s-imagepull-07 describe pods -l app=pull-demo
kubectl -n k8s-imagepull-07 apply -f good.yaml
kubectl -n k8s-imagepull-07 rollout status deployment/pull-demo --timeout=120s
kubectl -n k8s-imagepull-07 logs deployment/pull-demo
kubectl delete namespace k8s-imagepull-07
```

Allow a retry before inspecting events. Expect the bad tag to show a pull error and then backoff. With registry access, the fixed Pod should start and log `started`. If both tags fail, inspect the event for rate limits, registry access or network errors. The same events are useful on EKS, where private registries may also require authenticated pulls.

[Kubernetes image pull documentation](https://kubernetes.io/docs/concepts/containers/images/#imagepullbackoff)
