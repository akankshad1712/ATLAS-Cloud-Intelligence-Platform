# Architecture overview

ATLAS uses a control-plane pattern. The API accepts validated requests and
records intent. A separate workflow runner should reconcile approved intent
into infrastructure and cluster state. Git remains the desired-state source
for GitOps-managed workloads.

## Design principles
1. Separate control plane from workload plane.
2. Prefer declarative desired state and reconciliation.
3. Apply least privilege at every service boundary.
4. Make privileged actions auditable and approval-gated.
5. Design for failure, retries and idempotency.
6. Measure reliability and cost rather than assuming them.

## Initial deployment topology
- Local: FastAPI API in Docker Compose.
- Lab: single-node Kubernetes/OpenShift for learning.
- Cloud: optional AWS sandbox with private networking and budget controls.
- Production-like: multi-AZ architecture is a design exercise until load,
  resilience, security and recovery tests prove the behavior.
