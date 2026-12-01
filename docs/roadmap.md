# ATLAS implementation roadmap

## Phase 0 — Runnable foundation
- [x] FastAPI service, health endpoints and service catalog
- [x] Deployment request validation and production approval status
- [x] Unit tests, Dockerfile and CI starter
- [ ] Persistent database and authentication

## Phase 1 — Developer platform
- [ ] Web portal and service templates
- [ ] PostgreSQL-backed request and audit store
- [ ] Asynchronous workflow runner

## Phase 2 — Kubernetes / OpenShift
- [ ] Deploy API to local cluster
- [ ] Add quotas, RBAC, routes and network policy
- [ ] Add Helm chart and OpenShift overlay

## Phase 3 — AWS and IaC
- [ ] Terraform VPC, IAM and encrypted S3 modules
- [ ] Optional EKS sandbox with budget controls
- [ ] Ansible Linux automation

## Phase 4 — Delivery and security
- [ ] Tekton pipeline and Argo CD
- [ ] Trivy, SBOM and policy-as-code
- [ ] Audit events and approval workflow

## Phase 5 — SRE and intelligence
- [ ] Prometheus, Grafana, logs and traces
- [ ] SLOs, alert routing and incident workflow
- [ ] FinOps reporting
- [ ] Backup/restore drill and postmortem
- [ ] Human-approved remediation suggestions
