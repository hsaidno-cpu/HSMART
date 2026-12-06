---
metadata:
  snapshot_id: HSMART-HSO-HSCORP-INIT-20261206-001
  created_at: "2026-12-06"
  source_commit_sha: "040d2f77ed57ebcf6ec1a9abc16bd502892506e0"
  last_verified_at: null
  authority: "GOV-01 is the sole final human decision authority; this package and ADR-012 remain proposals pending explicit acceptance."
  integrity_digest: null
  supersedes: null
  status: "DRAFT"
---

# Incoming Operator Continuation Directive

## Recovery mode

**READ_ONLY_RECONSTRUCTION** until HSCORP package integrity, canonical sources, current approvals and exact operational state have been revalidated.

## First strategic action

**Reconcile the canonical HSMART and HSO source state, then regenerate the operational snapshot from the latest verified commits, PRs, CI evidence, governance records and live operational sources.**

The initial package points to HSMART main dated 2026-11-25 and HSO main dated 2026-12-02. It is intentionally not declared a current verified project snapshot.

## Required entry sequence

1. Read `README.md`, `protocol/HSCORP-PROTOCOL.md`, the package manifest and all seven components.
2. Verify the package snapshot ID, schema and digest. A null digest means DRAFT / UNSEALED.
3. Read HSMART main and all relevant open PRs/branches. Confirm whether PR #40 remains the ADR-011 prerequisite and whether its head has changed.
4. Reconcile HSO main and active branches/PRs. Do not treat the last observed main SHA as the latest project work.
5. Re-read accepted ADRs, GOV-01 decision records and pending approvals from canonical files.
6. Verify PRE, HSAR, HACP, Mission Control and SDGDS operational statuses from their owning records.
7. Retrieve exact-head CI and review receipts. A green check on a different SHA is not transferable evidence.
8. Produce a discrepancy report and update the snapshot as a new version; do not overwrite this historical baseline.
9. Declare recovery gate results and explicit limitations.
10. Recommend one next action with its target, evidence, dependencies and required authority.

## Permission boundary

- Do not merge, deploy, change branch protection, alter credentials, enable secrets, increase autonomy or modify production data.
- Do not infer authorization from a previous AI account, chat transcript, generated summary, old approval or package status.
- Every mutating action requires a current durable GOV-01 grant and policy decision bound to action, repository, target, operation, base/head SHA, scope, evidence, expiry and nonce.
- GOV-01 retains final human authority. An incoming AI operator is not GOV-01.

## Output required after recovery

Return:
1. Recovered project identity and source heads.
2. Architecture/ADR status with conflicts.
3. Operational snapshot and freshness assessment.
4. Dependency/blocker graph.
5. Evidence registry with exact commit/run/artifact identifiers.
6. Recovery gate matrix G0–G6.
7. One NEXT STRATEGIC ACTION.
8. A bounded continuation directive and any required GOV-01 approval request.
