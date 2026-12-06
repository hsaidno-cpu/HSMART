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

# HSCORP Architecture Baseline

## Ownership

HSCORP is a capability of the **SDGDS Context Continuity System**. SDGDS owns the protocol, package contract, source-authority model and recovery semantics. HSO consumes HSCORP contracts and orchestrates permitted handover/recovery workflows. PRE provides process provenance and audit. HSAR provides component identity and dependency metadata. Mission Control provides current operational state where its source and integrity are verified.

## Capability boundary

HSCORP is a knowledge/context continuity protocol. It does not become:
- a second system of record for application state;
- an authorization service or policy bypass;
- a copy of PRE's audit ledger;
- a replacement for HSAR's component registry;
- a substitute for the live operational ledger;
- an account credential or memory migration tool.

HSCORP packages are portable, versioned projections with explicit source references. Canonical facts remain owned by their source systems.

## Architecture contracts

1. **Identity contract:** project and repository identities use stable IDs and exact repository URLs.
2. **Source contract:** each material statement points to an owner, ref, commit, record ID or evidence URI.
3. **Decision contract:** proposals and accepted decisions are separate states.
4. **State contract:** operational claims include observation time, status, freshness and source.
5. **Dependency contract:** graph nodes use stable identities and typed edges.
6. **Evidence contract:** CI/review/verification receipts are tied to exact target commits and workflow IDs.
7. **Integrity contract:** all package files share one snapshot ID and are bound by a package SHA-256 digest after sealing.
8. **Handover contract:** the receiver authenticates independently and revalidates sources.
9. **Authorization contract:** no permission, credential or approval is inherited across accounts or agents.
10. **Recovery contract:** unresolved conflicts or missing critical evidence prevent a VERIFIED recovery status.

## Data flow

`Canonical sources → discovery → extraction → normalization → source reconciliation → reconstruction → package snapshot → integrity verification → authenticated handover → receiver-side revalidation → controlled continuation`

## Deployment posture

The proposed protocol is initially documentation- and package-contract-based. Runtime automation, signed snapshots, immutable artifact storage, connectors, policy enforcement and synchronization workers are separate implementation milestones. Do not report them as delivered by this ADR or PR.
