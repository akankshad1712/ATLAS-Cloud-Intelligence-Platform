# Terraform — AWS foundation blueprint

Implement reusable modules here for:
- VPC, private/public subnets, route tables and security groups
- IAM roles and policies with least privilege
- S3 bucket for versioned backup artifacts and server-side encryption
- Optional EKS lab (only after understanding its cost)

Required safeguards:
- Remote state with encryption, versioning and restricted access
- No credentials in code or state outputs
- Explicit tags: Project=ATLAS, Owner, Environment, CostCenter
- `terraform fmt`, `terraform validate`, `terraform plan` in CI
- Manual approval before production changes

This directory intentionally contains no default AWS resources to prevent
accidental charges. Add modules and inspect every plan before applying.
