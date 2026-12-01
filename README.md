# ATLAS — Autonomous Cloud Intelligence & Reliability Platform

**An enterprise-style platform engineering portfolio project**  
**Author:** Akanksha Deshmukh  
**Contact:** akankshadeshmukh308@gmail.com  
**Repository:** `ATLAS-Cloud-Intelligence-Platform`

> ATLAS is a portfolio reference implementation for cloud platform engineering. It brings together self-service application delivery, infrastructure automation, policy-driven security, observability, incident workflows, FinOps insights, and disaster-recovery exercises.

![ATLAS architecture](docs/assets/atlas-architecture.svg)

## Project vision

ATLAS provides a single control plane for teams operating cloud-native applications. Developers request environments through an API; platform automation validates requests, records an auditable plan, and coordinates deployment workflows. Operators use shared observability, security findings, cost insights, and recovery runbooks.

This repository is intentionally structured as a **progressive implementation**:
- **Foundation:** local API, service catalog, health endpoints, Docker Compose.
- **Associate:** Kubernetes manifests, AWS integration patterns, IAM boundaries, CI.
- **Advanced:** GitOps, policy-as-code, observability, backup/restore drills.
- **Principal-style design exercises:** multi-environment governance, SLOs, error budgets, blast-radius controls, cost/reliability trade-offs, threat modeling, and architecture decision records.

A portfolio project is not production experience and does not confer senior/principal-level job qualifications. The goal is to demonstrate engineering judgment through working code, tests, documented trade-offs, and repeatable demos.

## Capability map

| Capability | Implementation area | Evidence to produce |
|---|---|---|
| Self-service platform API | `services/control-plane/` | API tests, OpenAPI docs, request lifecycle |
| Infrastructure as Code | `infra/terraform/` | plan output, reusable modules, state-security notes |
| Kubernetes / OpenShift | `platform/` | manifests, probes, resource limits, policies |
| CI/CD and GitOps | `.github/`, `platform/tekton/`, `platform/argocd/` | successful build and sync history |
| Security governance | `security/` | threat model, policy tests, scan reports |
| Observability / SRE | `observability/` | dashboard, alert rules, SLO report |
| Incident response | `services/incident-service/` | incident timeline and postmortem |
| FinOps | `services/finops-service/` | cost report based on sample or AWS billing data |
| Backup and recovery | `platform/backup/` | documented restore drill and measured RTO/RPO |

## Architecture

```mermaid
flowchart TB
  Dev[Developer / Operator] --> Portal[Developer Portal]
  Portal --> API[ATLAS Control Plane API]
  API --> Catalog[Service Catalog]
  API --> Workflow[Workflow Orchestrator]
  Workflow --> IaC[Terraform / Ansible]
  Workflow --> Git[Git repository / GitOps]
  Git --> CD[Argo CD / OpenShift GitOps]
  CD --> Cluster[Kubernetes / OpenShift]
  Cluster --> Apps[Workload Applications]
  Cluster --> Obs[Metrics, Logs, Traces]
  Obs --> SRE[Alerts & Incident Service]
  API --> Sec[Policy & Security Checks]
  API --> Fin[FinOps Analyzer]
  API --> DR[Backup / Recovery Workflows]
  DR --> ObjectStore[S3-compatible Object Storage]
```

See [architecture overview](docs/architecture/overview.md), [threat model](docs/security/threat-model.md), and [operating model](docs/operations/operating-model.md).

## Quick start — local development

### Prerequisites
- Python 3.11+
- Docker and Docker Compose plugin (optional, for container workflow)
- Git
- `make` (optional)

### Run the API locally

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -e ".[dev]"
uvicorn atlas_api.main:app --reload
```

Open:
- API: http://127.0.0.1:8000
- Interactive API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health/live
- Readiness: http://127.0.0.1:8000/health/ready

### Run with Docker Compose

```bash
docker compose up --build
```

### Run tests and quality checks

```bash
pytest
ruff check .
mypy services/control-plane/src
```

## Repository map

```text
ATLAS-Cloud-Intelligence-Platform/
├── services/
│   ├── control-plane/          # FastAPI control-plane API
│   ├── incident-service/       # incident lifecycle design
│   └── finops-service/         # cost insight design
├── web/                        # portal UI implementation plan
├── infra/
│   ├── terraform/              # AWS infrastructure modules
│   └── ansible/                # host configuration automation
├── platform/
│   ├── kubernetes/             # portable Kubernetes resources
│   ├── openshift/              # OpenShift-specific overlays
│   ├── argocd/                 # GitOps application definitions
│   ├── tekton/                 # CI pipeline definitions
│   └── backup/                 # backup/restore examples
├── security/                   # policies, threat model, supply-chain notes
├── observability/              # Prometheus, Grafana, alert rules
├── tests/                      # contract and integration test plan
├── docs/                       # architecture, ADRs, runbooks, postmortems
└── scripts/                    # local developer utilities
```

## Delivery roadmap

1. **Milestone 0 — Foundation:** run API, tests, container build, CI.
2. **Milestone 1 — Service catalog:** validate deployment requests and expose catalog.
3. **Milestone 2 — Platform runtime:** deploy to local Kubernetes; add health probes and quotas.
4. **Milestone 3 — AWS foundation:** Terraform VPC, IAM, S3 and optional EKS lab; apply least privilege.
5. **Milestone 4 — GitOps:** Argo CD reconciliation and environment promotion.
6. **Milestone 5 — Security:** image scanning, policy-as-code, SBOM and threat model.
7. **Milestone 6 — SRE:** metrics, logs, SLOs, alerts, incident workflow.
8. **Milestone 7 — Recovery & FinOps:** backup restore drill, cost analysis, postmortem.

## Safety and cost guardrails

- Never commit AWS credentials, kubeconfigs, private keys, tokens, or `.env` files.
- Use IAM roles / short-lived credentials rather than long-lived access keys.
- Start with local tools and mock/sample data. AWS resources can incur charges.
- Set an AWS Budget and billing alerts before provisioning.
- Run `terraform plan` and review it before `terraform apply`.
- Destroy lab resources after use and verify that persistent resources are removed.
- Destructive remediation is **human-approved by default**. The sample control-plane API does not execute cloud changes.

## Project status

This package is a **starter repository with a runnable API foundation and implementation blueprints**. Terraform modules, cluster policies, UI, integrations, and operational workflows require completion and testing in your environment. Do not claim capabilities as implemented until you have verified them and captured evidence.

## Portfolio presentation checklist

Before adding ATLAS to a resume:
- [ ] Replace placeholder diagrams/screenshots with your own working evidence.
- [ ] Add a demo video showing a real deployment and rollback.
- [ ] Include test results and CI run links.
- [ ] Complete at least one incident simulation and postmortem.
- [ ] Complete and document one backup/restore drill.
- [ ] Add actual cost measurements and assumptions.
- [ ] Update the project status and feature matrix honestly.

## License

MIT — see [LICENSE](LICENSE).
