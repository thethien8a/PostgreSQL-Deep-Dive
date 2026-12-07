# Capstone — Ecommerce PostgreSQL platform
## Required evidence
1. ERD/grain/constraints/roles, seed commands, exact version and resources.
2. Benchmark at least two query workloads, before/after plan, 3 runs, median, buffers, index size; explain write cost.
3. Demonstrate lock diagnosis and VACUUM behavior, report root cause and prevention.
4. Restore logical backup and PITR marker on separate stack; record RPO assumptions/RTO measured.
5. Streaming replication lag and manual failover with fencing; CNPG service/primary/persistence/failover on lab k3d if feasible.
6. CDC publication/slot evidence and connector event when Kafka available; batch retry/idempotency; Spark JDBC 1 vs 4 partitions if runtime available.
7. Architecture diagram, operational runbook, limitations: no real production traffic, same physical host, simulated outage, no production HA claim.

## Final cases (tutor chooses two)
A. Query customer recent orders slow; plan estimates differ from actual. Diagnose before index.
B. Consumer stopped, WAL growing; find slot retention, prevent loss, safe remediation.
C. Accidental deletion at known time; recover separate target and verify.
D. Primary unavailable; establish fencing and check current RW endpoint/marker.
E. Batch retry duplicates or missing late data; design idempotent sink and checkpoint.

## Deliverables
Save `artifacts/architecture.md`, `artifacts/benchmark.md`, `artifacts/incidents.md`, `artifacts/recovery.md`, `artifacts/final-review.md`. Include exact commands/output with credentials removed. Score: design 15, optimization 20, concurrency/storage 15, recovery/HA 25, integrations 15, evidence/runbook 10. Target 80; mandatory correct restore and no unsafe operations. Optional components not performed must be marked not tested; tutor assigns follow-up practice rather than claiming completion.
