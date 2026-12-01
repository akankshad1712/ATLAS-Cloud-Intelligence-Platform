# ATLAS threat model

## Assets
- Cloud resources and cluster workloads
- Deployment artifacts and container images
- Secrets and identity credentials
- Audit records, metrics and incident data

## Trust boundaries
- Developer browser to API
- API to workflow runner
- CI system to artifact registry
- GitOps controller to cluster
- Cluster to AWS services

## Threat scenarios and mitigations

| Threat | Mitigation | Verification |
|---|---|---|
| Unauthorized deployment | OIDC/authentication, RBAC, approval gates | Negative API tests |
| Leaked credentials | Short-lived identity, secret manager, scanning | Secret scan |
| Malicious image | Image scanning, provenance, allowed registries | CI policy test |
| Privilege escalation | Restricted security context, least privilege | Admission test |
| Destructive automation | Dry-run, approval, audit trail | Approval workflow test |
| Data loss | Versioned backup, restore drills | Recorded recovery test |

This is a starter threat model, not a completed security assessment.
