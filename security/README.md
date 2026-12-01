# Security engineering

Recommended controls:
- Threat model every trust boundary.
- Least-privilege IAM and Kubernetes RBAC.
- Container image scanning with Trivy.
- SBOM generation and dependency scanning.
- Admission policies with Kyverno or OPA Gatekeeper.
- Secret management via a dedicated secret manager.
- Audit events for privileged actions.
- Human approval for destructive remediation.

Do not claim CIS compliance merely because a checklist exists. Record the
benchmark/version, scope, test method, exceptions and evidence.
