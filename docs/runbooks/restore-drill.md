# Runbook: backup and restore drill

1. Define a disposable namespace and synthetic dataset.
2. Record dataset checksum and timestamp.
3. Run backup using the selected tool (Velero/OADP in the lab).
4. Delete only the disposable test namespace.
5. Restore into a clean target namespace.
6. Verify object counts, application health and data checksum.
7. Record measured RTO and RPO.
8. Attach logs and evidence to the drill report.

Never test deletion or recovery against a real production namespace.
