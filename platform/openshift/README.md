# OpenShift deployment notes

This folder is reserved for OpenShift-specific resources and overlays.

Suggested implementation tasks:
1. Create an OpenShift Project for `atlas-system`.
2. Adapt the Kubernetes Deployment to OpenShift SCC constraints.
3. Expose the service with an OpenShift Route.
4. Configure quotas and LimitRanges.
5. Add NetworkPolicies and RBAC.
6. Document image registry authentication and build strategy.

Validate manifests against the OpenShift version used in your lab. Do not assume
that every upstream Kubernetes resource or security context behaves identically
under every OpenShift configuration.
