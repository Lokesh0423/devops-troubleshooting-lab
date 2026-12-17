# Episode 02 · Deployment YAML and field types

Both files parse as YAML. In the broken file, quotes turn the replica count into a string. The Deployment schema expects an integer for `spec.replicas`.

```mermaid
flowchart TD
    File["Deployment YAML"] --> Parse["Parse YAML"]
    Parse --> Check["Check spec.replicas type"]
    Check --> Result["String fails · integer passes"]
```

With Python 3 and PyYAML, run from this directory:

```bash
python3 check-replicas.py broken.yaml
python3 check-replicas.py deployment.yaml
```

Observed locally: the first command printed `Invalid spec.replicas: '2' (str)` and exited 1. Removing the quotes made the second command print `Valid spec.replicas: 2 (int)` and exit 0. The selector and Pod template are identical in both files.

On a disposable Kubernetes cluster, compare API validation without creating resources:

```bash
kubectl apply --dry-run=server -f broken.yaml
kubectl apply --dry-run=server -f deployment.yaml
```

The expected result is rejection of the string and acceptance of the integer, subject to cluster admission policies and permissions. These commands create no objects, so there is nothing to delete. Only the local field check ran here. No Kubernetes API server or EKS cluster was contacted.

[Kubernetes Deployment API reference](https://kubernetes.io/docs/reference/kubernetes-api/apps/deployment-v1/)
