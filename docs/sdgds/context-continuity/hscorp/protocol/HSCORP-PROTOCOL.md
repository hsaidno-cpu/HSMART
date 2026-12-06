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

# HSCORP Normative Protocol

## 1. Scope

HSCORP defines the minimum data contract and recovery sequence for transferring project context across AI accounts, agents, models, providers and execution environments. It covers context discovery, extraction, normalization, reconstruction, snapshots, integrity, source reconciliation, handover, synchronization and recovery verification.

HSCORP transfers **context and references**, not account identity, privileges, credentials, proprietary model memory, or legal authority.

## 2. Core invariants

1. One concept has one canonical owner and one authoritative source for each data class.
2. Every material assertion in a recovery package has provenance or is explicitly marked unverified.
3. A snapshot is a time-bound observation, not a live guarantee.
4. A commit SHA, workflow run, approval, dependency and artifact reference is immutable evidence only within its stated scope.
5. Context may be reconstructed; authorization may not be reconstructed from narrative.
6. A new operator uses its own authenticated identity and permission grants.
7. Recovery defaults to read-only. Mutation requires a current, durable, action-bound GOV-01 grant and policy ALLOW.
8. Conflicts, missing evidence, stale sources and incomplete coverage are first-class outcomes, never silently discarded.
9. Historical material is preserved as history and must not overwrite current canonical state.
10. The package is not sealed or verified until integrity and source-reconciliation gates pass.

## 3. Seven-component package contract

### 3.1 Project Identity

Defines stable project identifiers, canonical repositories, scope, owner, operating authority, related ecosystem systems and known identity aliases. Repository URLs must be explicit. Similar project names are not sufficient identity.

### 3.2 Architecture Baseline

Contains only accepted/current architecture and contracts, with exact source references. Proposed decisions must be separated from accepted decisions. It must record boundaries, forbidden dependencies, invariants and deferred decisions.

### 3.3 Decision Ledger

Tracks ADR ID/version/status, decision owner, decision date, approving authority, approval-record reference, scope and supersession. Status values must distinguish PROPOSED, ACCEPTED, REJECTED, SUPERSEDED and DEPRECATED. A conversation statement is not an accepted ADR unless its required governance record exists.

### 3.4 Operational Snapshot

Records observed repository heads, active branches/PRs, CI states, milestone/work-item states, blockers, incidents, pending approvals and last-seen timestamps. Every item must carry an observation status and source reference. Unknown is represented as unknown, not guessed.

### 3.5 Dependency Graph

Represents typed nodes and edges. Supported edge semantics include depends_on, blocks, owned_by, integrates_with, produces, consumes, verified_by, supersedes and mirrors. Every endpoint must resolve to a declared node or an explicitly external node. Cycles are permitted only where the relationship semantics allow them and must be reported.

### 3.6 Evidence Registry

Stores evidence identifiers, source URI, repository/ref/commit, workflow/run ID, artifact digest, collection time, verification status, scope and limitations. Evidence from a different commit or target must not be reused to claim verification for the current head.

### 3.7 Continuation Directive

Defines the first safe action, entry conditions, allowed scope, prohibited actions, verification requirements and escalation path. It must contain one next strategic action, not a speculative backlog disguised as an instruction.

## 4. Common metadata

Every component document and package manifest carries:

| Field | Requirement |
|---|---|
| `snapshot_id` | Stable ID shared by all artifacts in one snapshot |
| `created_at` | ISO 8601 creation date/time |
| `source_commit_sha` | Exact 40-character source commit for the package's primary repository baseline; null only when no source commit exists |
| `last_verified_at` | Time of the last successful source/integrity verification; null when not verified |
| `authority` | Owning authority and decision boundary; never inferred from the AI author |
| `integrity_digest` | Package SHA-256 after canonical sealing; null until sealed |
| `supersedes` | Prior snapshot/package ID or null |
| `status` | Explicit lifecycle state |

For cross-repository packages, `source_commit_sha` is the primary baseline only. Each additional source is recorded in `source_refs` with its own repository, ref and exact commit SHA. Do not compress several repositories into one fictional SHA.

## 5. Source authority and reconciliation

Authority is data-class-specific:

| Data class | Preferred authority | Secondary/reference source |
|---|---|---|
| Source code and repository documents | Exact Git commit and path | PR patch, release archive |
| Architecture and policy | Accepted ADR / approved governance record | Draft PR, discussion, design notes |
| Current work state | Verified HSO/Mission Control operational ledger | Repository issues/PRs and status reports |
| Build/test result | CI run tied to exact commit and workflow | Local test output with environment details |
| Artifact identity | Immutable URI plus digest/provenance | Human-readable filename |
| Terminology | SDGDS canonical registry in GitHub | Notion one-way mirror |
| Historical intent | Original task/chat record with timestamp | Later generated summaries |

Reconciliation must compare source version, authority, freshness, scope and integrity. A more recent timestamp does not override a higher-authority source. When sources disagree, set the affected claim to CONFLICTED and require resolution by its owner.

## 6. Integrity contract

- Parse YAML/JSON/Markdown front matter into a normalized data model.
- Normalize text as UTF-8 with LF newlines.
- Canonicalize structured objects using deterministic key ordering, deterministic scalar representation and no insignificant formatting differences.
- Compute SHA-256 over a deterministic manifest containing sorted relative paths and the normalized content digests of all package files.
- Exclude the `integrity_digest` values themselves from the digest input to avoid self-reference.
- Store the result as `sha256:<64 lowercase hexadecimal characters>`.
- A package with a null digest is DRAFT / UNSEALED, even when individual files are present.
- Any content, path, source SHA, component membership or scope change invalidates the previous package digest and requires re-sealing.

The initial repository validator checks metadata and package structure. Cryptographic sealing/signature, immutable storage and remote attestation are future runtime capabilities, not claimed by this documentation change.

## 7. Snapshot freshness and invalidation

A snapshot is stale when any material source changes, including:
- primary or referenced repository commit changes;
- a branch/PR is merged, closed, retargeted or force-updated;
- a CI result is superseded or tied to a different head SHA;
- an approval expires, is revoked, or its Action ID/scope/target changes;
- a dependency changes identity, version, status or compatibility;
- a canonical Notion mirror is found divergent from GitHub;
- the package schema or protocol version becomes incompatible;
- a snapshot's configured maximum age is exceeded.

Freshness is evaluated per evidence item and data class. The protocol does not impose a universal TTL; each source class must declare one based on operational risk. High-impact actions require revalidation immediately before execution.

## 8. Recovery gates

| Gate | Test | Failure disposition |
|---|---|---|
| G0 — Identity | Project and source identities resolve to expected repositories | HOLD |
| G1 — Completeness | Seven required components and metadata are present | INCOMPLETE |
| G2 — Integrity | Package digest and any signatures verify | INVALID / UNSEALED |
| G3 — Source Reconciliation | Material claims reconcile with canonical sources | CONFLICTED / STALE |
| G4 — Governance | Decision and approval scopes are current and target-bound | HOLD / DENY |
| G5 — Reconstruction | Incoming agent can rebuild the declared working context and dependency map | RECOVERY_REQUIRED |
| G6 — Continuation | Next action is bounded, evidence-backed and within current grant | READY or HOLD |

A gate may be PASS, PASS_WITH_CAVEATS, HOLD, FAIL or NOT_ASSESSED. Overall recovery cannot be PASS if G0–G4 are not PASS.

## 9. Cross-account and cross-agent handover

1. Export only the approved project context package.
2. Keep secrets and private session material outside the package.
3. Transfer the package through an access-controlled channel.
4. Authenticate the incoming account independently.
5. Verify package digest, package schema and source references.
6. Re-read canonical repositories and operational systems.
7. Reconcile changes since snapshot creation.
8. Re-evaluate the incoming agent's identity, connected tools and permissions.
9. Obtain a new action-bound authorization for any mutation not already covered by a still-valid grant.
10. Record handover receipt, recovery result, discrepancies and the next action.

A handover does not carry over subscription entitlements, usage limits, memory, chat history visibility, connector authorizations or account permissions. Platform-specific data export/import procedures remain separate from HSCORP.

## 10. Synchronization and retention

Snapshots are immutable once sealed. New state creates a new snapshot with a `supersedes` reference; it does not silently rewrite historical snapshots. Synchronization is idempotent and append-oriented. Retention, privacy, deletion, legal hold and data-residency rules are inherited from the owning source systems and applicable policy.

## 11. Failure handling

- Missing source: mark MISSING; do not fabricate replacement content.
- Inaccessible source: mark UNAVAILABLE and record the failed retrieval.
- Conflicting source: mark CONFLICTED and route to the data owner.
- Invalid digest/signature: quarantine the package.
- Expired/revoked approval: deny mutation.
- Unknown operator identity or missing provenance: read-only HOLD.
- Schema mismatch: reject package or invoke an explicit versioned migration with evidence.
- Partial recovery: allow read-only analysis with caveats; do not claim verified continuation.

## 12. Acceptance boundary

ADR-012 defines the proposed architecture. The protocol becomes an accepted ecosystem standard only after GOV-01 accepts the exact ADR revision and repository head under the established HSMART approval process. A green CI result proves only the checks actually run; it does not grant authority or prove that a production runtime exists.
