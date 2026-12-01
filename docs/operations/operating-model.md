# Operating model

## Environments
- Development: fast feedback, synthetic data, disposable resources.
- Staging: production-like configuration and release validation.
- Production: protected branch, peer review, approval and change record.

## Change lifecycle
1. Pull request and automated checks.
2. Security and policy evaluation.
3. Plan review.
4. Approval for protected environments.
5. Deployment and post-deploy health checks.
6. Audit event and release record.

## Reliability practice
- Define SLI/SLO with measured baselines.
- Maintain runbooks for critical alerts.
- Review incidents without blame.
- Track corrective actions to closure.
