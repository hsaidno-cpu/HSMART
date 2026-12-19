# ADR-012 — HSMART–HSO Smart Context Orchestrator Recovery Protocol (HSCORP)

- **Status:** PROPOSED — PENDING GOV-01 ACCEPTANCE
- **Version:** 0.1.0
- **Date:** 2026-12-06
- **Decision class:** Cross-cutting architecture and knowledge-continuity protocol
- **Decision owner:** GOV-01 — sole final human decision authority
- **Architectural owner:** SDGDS — Context Continuity System
- **Execution/integration owner:** HSO, within separately authorized execution scope
- **Related:** ADR-001 through ADR-011; HSMART SDGDS foundation; PRE; HSAR; Mission Control; HSO
- **Supersedes:** None

## 1. Context

HSMART–HSO engineering work spans repositories, architecture records, operational ledgers, evidence systems, Notion mirrors, AI accounts, models, agents and execution environments. ChatGPT usage limits, account changes, model changes or tool-session loss must not interrupt engineering continuity or make a conversation transcript the only place where material knowledge exists.

The existing SDGDS foundation provides a canonical terminology registry in GitHub and a one-way Notion mirror. SDGDS also needs an explicit capability for preserving, reconstructing and transferring project context without creating another source of truth. PRE, HSAR, Mission Control and HSO already have distinct responsibilities that HSCORP must consume rather than duplicate.

A recovery snapshot is not automatically current. It is a time-bound, provenance-bearing projection whose claims must be reconciled against canonical sources before an incoming operator continues work.

## 2. Decision drivers

1. Preserve project knowledge and engineering continuity across AI accounts, agents, models and runtime environments.
2. Avoid dependence on one chat history, one model's memory or one account's usage quota.
3. Preserve existing system ownership and canonical source-of-truth boundaries.
4. Carry enough identity, architecture, decision, operational, dependency and evidence context to reconstruct a project state.
5. Detect stale, incomplete, conflicting, invalid or unauthorized context before continuation.
6. Make recovery packages portable, inspectable, versioned and integrity-verifiable.
7. Preserve GOV-01 as the sole final human approval authority.
8. Avoid transferring credentials, account entitlements, sessions or permissions through prompts or package files.
9. Establish a path from document-based recovery to controlled runtime orchestration without claiming unbuilt runtime capabilities.

## 3. Decision

### 3.1 Ownership and placement

HSCORP is an SDGDS-owned capability under the **Context Continuity System**.

Canonical documentation and package contracts are located at:

`docs/sdgds/context-continuity/hscorp/`

The existing `docs/glossary/` remains the canonical terminology registry. HSCORP is a separate SDGDS capability and must not be implemented as an alternate glossary, audit ledger, project database or operational database.

### 3.2 Seven-component recovery package

Every HSCORP recovery package must contain:

1. **Project Identity** — stable project identity, repositories, scope and authority.
2. **Architecture Baseline** — accepted architecture, contracts, boundaries and non-goals.
3. **Decision Ledger** — ADRs, durable human decisions, approval references and lifecycle states.
4. **Operational Snapshot** — observed work state, branches, commits, milestones, blockers, pending approvals and freshness.
5. **Dependency Graph** — typed system, component, work-item and evidence relationships.
6. **Evidence Registry** — exact commit, workflow, report, artifact and verification references.
7. **Continuation Directive** — one next strategic action, entry conditions, restrictions and verification requirements.

The package manifest binds the seven components to one `snapshot_id`, schema version, source references and integrity lifecycle. Handover and changelog records are supporting artifacts.

### 3.3 Common metadata and integrity

Every component carries `snapshot_id`, `created_at`, `source_commit_sha`, `last_verified_at`, `authority`, `integrity_digest`, `supersedes` and `status`.

For multi-repository snapshots, the primary `source_commit_sha` is supplemented by an explicit per-repository `source_refs` list. A snapshot without a computed package digest remains DRAFT / UNSEALED. A changed source, component, scope or approval invalidates the previous verification as defined by the protocol.

### 3.4 System integration

| System | HSCORP responsibility boundary |
|---|---|
| SDGDS | Owns HSCORP protocol, package contract, semantic context and recovery semantics |
| HSAR | Supplies stable component identity, anatomy, ownership and dependency references |
| PRE | Supplies process provenance, decision history and audit evidence |
| Mission Control | Supplies operational snapshots and reconciliation status when live data is verified |
| GitHub | Supplies canonical repository content, commit history, PR and CI evidence |
| Notion | Provides a mirror/search surface where declared; never silently overrides canonical GitHub records |
| HSO | Orchestrates discovery, controlled handover and authorized continuation |
| GOV-01 | Retains sole final human approval authority |

### 3.5 Source authority

Authority is data-class-specific. Exact Git commits govern repository content; accepted ADRs and durable GOV-01 records govern architecture decisions; verified HSO/Mission Control records govern operational state; CI evidence is bound to the exact workflow and commit; SDGDS GitHub registry governs terminology. Chat transcripts and generated summaries are historical context and discovery inputs only.

Conflicts must be surfaced and resolved by the source owner. Recency alone does not establish authority.

### 3.6 Recovery and permission model

Recovery defaults to read-only. An incoming account or agent authenticates independently, verifies the package, re-reads canonical sources and reconciles changes before continuation. No account inherits the previous account's credentials, tools, entitlements, model access or authority.

Every mutating action remains subject to the HSMART approval policy and a current durable GOV-01 grant bound to the Action ID, repository, operation, base/head SHA, scope, evidence, expiry and nonce. HSCORP cannot approve, merge, deploy, grant permissions or bypass a policy gate.

### 3.7 Lifecycle and recovery gates

A package moves through DRAFT, SEALED, VERIFIED, ACCEPTED, STALE, INVALID, SUPERSEDED or RECOVERY_REQUIRED as supported by evidence and governance. Recovery evaluates gates G0 Identity, G1 Completeness, G2 Integrity, G3 Source Reconciliation, G4 Governance, G5 Reconstruction and G6 Continuation. Missing critical evidence or unresolved conflicts prevents a VERIFIED recovery declaration.

## 4. Alternatives considered

### A. Assign HSCORP to PRE

Rejected as architectural ownership. PRE owns process execution records, provenance and audit trail. HSCORP consumes PRE records but its primary concern is cross-system knowledge/context reconstruction and transfer. Making PRE the owner would blur the knowledge layer and process-control layer.

### B. Implement HSCORP as an HSO plugin only

Rejected as ownership. HSO is the orchestration and execution consumer. It should invoke HSCORP contracts, not become the only owner of cross-ecosystem project knowledge or recovery semantics.

### C. Create a standalone HSCORP repository or separate database

Deferred/rejected for F0. No separate SDGDS repository was identified in the connected GitHub installation, while HSMART already hosts the SDGDS terminology foundation and its governance. A separate source of truth would create duplication and migration cost before a need is demonstrated.

### D. Transfer full chat exports as the recovery mechanism

Rejected as the primary mechanism. Chat exports can preserve historical context, but they do not establish current repository state, accepted decisions, live operational state, current permissions or evidence freshness.

## 5. Consequences

### Positive

- AI operator changes no longer require rediscovering the entire project from chat history.
- Recovery becomes inspectable, versioned and testable.
- Ownership of context, audit, identity, operational state and execution remains explicit.
- Stale sources and unverified claims become visible.
- The protocol can later support ChatGPT, Codex, local agents and third-party model runtimes.

### Costs and constraints

- Source adapters and reconciliation logic must be implemented and maintained.
- Package generation, hashing, signing, retention and access control require implementation beyond this documentation foundation.
- Cross-account recovery still requires independently provisioned provider access.
- Operational snapshots can become stale quickly; freshness policies must be risk-based.
- A complete cross-account interoperability claim requires an end-to-end handover test, not a successful documentation build.

## 6. Implementation sequence

| Phase | Deliverable | Exit evidence |
|---|---|---|
| F0 — Protocol foundation | Normative specification, seven component templates, package manifest/schema, validator and tests | Schema/validator tests pass; ADR disposition recorded |
| F1 — Source reconciliation | Read-only GitHub, Notion and operational-source inventory/reconciliation | Per-source authority, freshness and conflict report |
| F2 — Snapshot and integrity | Deterministic package export, digest, versioning and immutable storage design | Reproducible export and digest verification |
| F3 — Cross-agent/account handover | Authenticated handover and receiver-side revalidation | Successful controlled handover test across distinct operator identities |
| F4 — HSO orchestration | Governed recovery workflow and Mission Control integration | Policy-enforced execution, audit receipt, denial and recovery tests |

## 7. Non-goals

This ADR does not implement or authorize production HSCORP runtime deployment, credential vaulting, account migration, subscription/usage transfer, automatic approval, autonomous merge/deploy, Notion write synchronization, or a new database. These require separate designs, risk assessments, approvals and evidence.

## 8. Acceptance criteria

ADR-012 may be accepted only when GOV-01 explicitly accepts the exact revision and repository head under the HSMART governance process. F0 documentation acceptance does not imply F1–F4 delivery. Production readiness requires separate runtime, security, privacy, backup/restore, operational and cross-account test evidence.

## 9. Current proposal status

This ADR and its accompanying HSCORP artifacts are **PROPOSED**. The pull request is intentionally draft and stacked on HSMART PR #40 to avoid overwriting the in-flight ADR-011 decision-index reconciliation. No merge or acceptance is claimed.
