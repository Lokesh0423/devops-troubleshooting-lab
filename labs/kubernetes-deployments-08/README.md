# Episode 08 · Separate readiness from liveness

The original Deployment uses `/readyz` for liveness. A simulated dependency outage makes the app return HTTP 503 to both probes even though its HTTP server can still respond. After enough failed liveness checks, Kubernetes can restart a working process while the dependency is still down.

Keep `/readyz` for readiness and point liveness to `/livez`. The app takes eight seconds to initialize. Its startup probe checks `/startupz` and gates both other probes until it succeeds.

```mermaid
flowchart TD
    Start["Startup probe · /startupz"] -->|After success| Ready["Readiness probe · /readyz"]
    Start -->|After success| Live["Liveness probe · /livez"]
    Dependency[Simulated dependency] --> Ready
    Ready -->|Controls endpoint readiness| Service[Service traffic]
    Live -->|Repeated failure| Restart[Container restart]
```

## Verified locally

Run `node check.cjs` with Node.js 22. The check starts the lab HTTP server on loopback with controlled initialization and dependency state, then requests the paths defined in both manifests. It also checks that the only container configuration change is the liveness path.

```text
starting (corrected): startup=503 readiness=503 liveness=200
healthy (original): startup=200 readiness=200 liveness=200
dependency down (original): startup=200 readiness=503 liveness=503
dependency down (corrected): startup=200 readiness=503 liveness=200
recovered (corrected): startup=200 readiness=200 liveness=200
```

The first row contains direct HTTP calls. Kubernetes would wait for startup to succeed before scheduling the other probes. The local test did not run a kubelet, observe Kubernetes restarts or endpoint updates, pull the container image, or use EKS.

## Try it in a disposable cluster

From this directory, set `LAB_CONTEXT` to your disposable cluster context. Create a fresh namespace and stop if namespace creation fails. The manifests use JSON syntax, which Kubernetes accepts as YAML.

```bash
: "${LAB_CONTEXT:?Set LAB_CONTEXT to a disposable cluster context}"
k() { kubectl --context "$LAB_CONTEXT" "$@"; }
lab() { k -n deploy-probes-08 "$@"; }
k create namespace deploy-probes-08
lab create configmap probe-app --from-file=server.cjs
lab apply -f bad.yaml
lab rollout status deployment/probe-lab --timeout=120s
lab expose deployment probe-lab --port=8080 --target-port=http
lab exec deploy/probe-lab -- touch /tmp/lab-dependency-down
lab get pods -w
```

Expected with the original manifest: readiness drops and repeated liveness failures increase the restart count. The marker may disappear on restart. Stop the watch with Ctrl+C and use `lab describe pods -l app=probe-lab` to look for probe failures and a restart event.

```bash
lab apply -f good.yaml
lab rollout status deployment/probe-lab --timeout=120s
lab exec deploy/probe-lab -- touch /tmp/lab-dependency-down
lab get pods -w
```

Expected with the corrected manifest: wait for `0/1` and watch for at least 10 seconds, longer than the lab's three liveness attempts at two-second intervals. The restart count should stay flat. Stop the watch and check that the Service endpoint is marked unready, then remove the marker and wait for readiness to return.

```bash
lab get endpointslice -l kubernetes.io/service-name=probe-lab -o yaml
lab exec deploy/probe-lab -- rm /tmp/lab-dependency-down
lab wait --for=condition=Ready pod -l app=probe-lab --timeout=30s
lab get endpointslice -l kubernetes.io/service-name=probe-lab -o yaml
k delete namespace deploy-probes-08
```

On EKS, kubelet probes have the same roles. For workloads behind an AWS load balancer, check target group health separately. This lab uses a ClusterIP Service and does not create an AWS load balancer.

- [Kubernetes probe behavior](https://kubernetes.io/docs/concepts/workloads/pods/probes/)
- [Kubernetes probe configuration](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
- [Amazon EKS load balancing](https://docs.aws.amazon.com/eks/latest/best-practices/load-balancing.html)
