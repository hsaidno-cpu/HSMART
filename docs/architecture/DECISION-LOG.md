# HSMART Architecture Decision Log

| ADR | Decision | Status |
|---|---|---|
| ADR-001 | Modular monolith first; extract services by evidence | Accepted baseline |
| ADR-002 | Logical separation of Control, Execution, and Data Planes | Accepted baseline |
| ADR-003 | Canonical Universal Capability Manifest | Accepted baseline |
| ADR-004 | MCP-native with REST/SDK interoperability | Accepted baseline |
| ADR-005 | Hybrid managed-cloud and self-hosted runtime | Accepted baseline |
| ADR-006 | Risk-adaptive desired/observed-state synchronization | Accepted baseline |
| ADR-007 | Zero Trust and workload identity | Accepted baseline |
| ADR-008 | Tenant isolation and domain-owned data | Accepted baseline |
| ADR-009 | Governed multi-publisher marketplace | Accepted baseline |
| ADR-010 | Immutable release artifacts and provenance | Accepted baseline |
| ADR-011 | MVP application stack and infrastructure direction | **Accepted by GOV-01 — internal KM 1 technical baseline (2026-11-22); provider/procurement decisions deferred** |
| ADR-012 | HSMART–HSO Smart Context Orchestrator Recovery Protocol (HSCORP) | **PROPOSED — pending GOV-01 acceptance; draft implementation only** |

## ADR-011 approval scope and current boundary

The detailed record [ADR-011 v1.2.0 — MVP Application Stack & Infrastructure Direction](adr/ADR-011-implementation-stack-and-infrastructure.md) records GOV-01 acceptance under **HSMART-GOV-DEC-2026-11-22-002** on 22 November 2026.

The acceptance establishes the internal KM 1 application-stack direction:
- Python 3.12 + FastAPI.
- Modular monolith with explicit domain modules and a separate worker process.
- PostgreSQL as the primary database.
- SQLAlchemy 2.x + Alembic, subject to proof-of-fit.
- PostgreSQL-backed outbox/job table and independently restartable worker.
- S3-compatible object storage with versioning/retention controls to be verified.
- External OIDC adapter and managed secrets/KMS conventions.
- OCI container packaging and OpenTelemetry-compatible observability.

**This approval does not select or procure a cloud provider, region, identity-provider vendor, KMS/secret-manager vendor, artifact-store vendor, public domain, paid service, production endpoint or spending ceiling.** Those choices remain deferred pending their own evidence and GOV-01 authorization.

ADR-011 acceptance is also **not** KM 1 exit acceptance, proof of a deployed production system, or authorization to provision infrastructure. KM 1 exit remains subject to the exact implementation commit's CI, PostgreSQL integration/migration and assurance evidence, reproducibility requirements and a separate GOV-01 disposition.
### Historical transcriptions retained for provenance (not canonical decision-index rows)

The following status transcriptions are retained as historical evidence. The canonical decision status is recorded only in the ADR index above and the linked detailed ADR.

| Record class | ADR reference | Decision wording | Historical status transcription |
|---|---|---|---|
| Historical transcription | ADR-011 | MVP application stack and infrastructure direction | Recommended baseline; formal acceptance pending team, security, operations, budget and accountable-role evidence |
| Historical transcription | ADR-012 | Open Vetta as a governed external development workbench; HSO owns the host adapter | Proposed — pending GOV-01 ratification |
| Historical transcription | ADR-011 | MVP application stack and infrastructure direction | Accepted by GOV-01 (HSMART-GOV-DEC-2026-11-22-002) — internal KM1 technical baseline; provider/procurement choices deferred |
| Historical transcription | ADR-011 | MVP application stack and infrastructure direction | Accepted by GOV-01 — internal KM1 technical baseline; procurement and deployment deferred |

## Recommended MVP direction

Python 3.12 + FastAPI; PostgreSQL; SQLAlchemy 2.x + Alembic subject to proof-of-fit; PostgreSQL-backed transactional outbox with a separate worker; S3-compatible immutable/versioned artifact storage; external OIDC; managed secret manager/KMS; OCI containers; one-region managed container deployment; OpenTelemetry-compatible observability.

These are accepted internal engineering defaults for KM 1, not an accepted procurement decision or deployed stack.

## Open decisions

- Team capability confirmation and backend vertical-slice result.
- Concrete message broker (deferred unless workload evidence requires one).
- OIDC provider and KMS/secret manager vendors.
- Cloud provider and production region.
- Artifact/container signing service.
- Infrastructure-as-code tool after provider selection.
- Public domain, DNS/TLS and network topology.
- Marketplace payment provider and financial/legal model.
- Public/private licensing and trademark policy.
- Initial SLO and support commitments.
- GOV-01 ratification of ADR-012 and the initial Open Vetta adapter scope.

Open decisions require a new ADR or explicit amendment. Do not silently overwrite accepted decisions or interpret a recommendation as an approval.
