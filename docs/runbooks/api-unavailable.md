# Runbook: ATLAS API unavailable

1. Check service health endpoint and deployment status.
2. Inspect recent rollout and container exit reason.
3. Review CPU/memory pressure and resource limits.
4. Inspect application logs using request/correlation ID.
5. Roll back only if a recent release is implicated and rollback is safe.
6. Record timeline, impact, cause and follow-up actions.

Do not run destructive commands without verifying the target environment.
