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

# HSMART–HSO Smart Context Orchestrator Recovery Protocol (HSCORP)

**Protocol ID:** HSMART-SDGDS-HSCORP-001  
**Version:** 0.1.0-proposed  
**Architectural owner:** SDGDS — Context Continuity System  
**Execution/integration host:** HSO  
**Decision:** ADR-012, PROPOSED / PENDING GOV-01 ACCEPTANCE

## Purpose

HSCORP makes knowledge and work context recoverable and transferable when an AI operator, ChatGPT account, model, agent, runtime, or execution environment changes. It reconstructs a verified working context from canonical records instead of treating a prior chat transcript or a copied summary as the current truth.

HSCORP is an SDGDS-owned protocol and capability. It is not a second project database, a replacement for PRE, HSAR, Mission Control, GitHub, Notion, or HSO, and it does not transfer credentials or authority between accounts.

## Canonical location

This is the protocol documentation and initial recovery-package contract in the HSMART repository:

`docs/sdgds/context-continuity/hscorp/`

The existing `docs/glossary/` remains the canonical SDGDS terminology registry. The Context Continuity System is a distinct SDGDS capability area; it must not be folded into glossary records or create a competing terminology store.

## Seven recovery-package components

| Component | Canonical artifact | Responsibility |
|---|---|---|
| Project Identity | `PROJECT_IDENTITY.yaml` | Stable project, repository, owner, scope and authority identity |
| Architecture Baseline | `ARCHITECTURE_BASELINE.md` | Accepted architecture, contracts, boundaries and non-goals |
| Decision Ledger | `DECISION_LEDGER.md` | ADRs, governance decisions, approval references and lifecycle state |
| Operational Snapshot | `OPERATIONAL_SNAPSHOT.yaml` | Time-bound observed work state, blockers, milestones and freshness |
| Dependency Graph | `DEPENDENCY_GRAPH.yaml` | Typed project, system, task, evidence and prerequisite relationships |
| Evidence Registry | `EVIDENCE_REGISTRY.yaml` | Immutable commit, CI, review, artifact and verification references |
| Continuation Directive | `CONTINUATION_DIRECTIVE.md` | Safe, bounded next-action instructions for the incoming operator |

`ACCOUNT_HANDOVER.md` defines the transfer procedure. `PACKAGE-MANIFEST.yaml` binds the components into one package. Templates are deliberately marked DRAFT until filled, reconciled and sealed.

## Protocol lifecycle

1. Discover canonical sources and their authority.
2. Extract relevant project, architecture, decision, state, dependency and evidence records.
3. Normalize them into the HSCORP package contract.
4. Validate required fields, provenance, integrity and schema compatibility.
5. Reconcile every material claim against its owning canonical source.
6. Reconstruct the context and explicitly surface conflicts, gaps and stale data.
7. Create a versioned snapshot and calculate its package digest.
8. Hand over the package to an incoming agent/account through an authorized channel.
9. Re-verify source state, approval scope and freshness before continuation.
10. Continue only within the incoming operator's own identity and separately granted authority.

## Authority and source-of-truth rules

- GitHub repository content at an exact commit is authoritative for code and repository-owned documents.
- Accepted ADRs and durable GOV-01 decision records are authoritative for architecture/governance decisions.
- HSO/Mission Control operational records are authoritative for live operational state only when their runtime and integrity are independently verified.
- CI evidence is valid only for the exact repository, workflow, run and commit it reports.
- Notion is a searchable mirror/reference where GitHub defines it as such; a Notion-only divergence is a reconciliation finding, not an automatic override.
- Chat transcripts, generated summaries and imported context packages are discovery/provenance inputs, not authority by themselves.
- Conflicting sources must remain visible as conflicts. HSCORP must never silently pick the newest-looking text.

## Security defaults

- Recovery starts read-only.
- No account inherits another account's session, entitlements, permissions, credentials or approvals.
- API keys, tokens, cookies, passwords, private keys and recovery codes are never included in a package or prompt.
- Missing, expired, stale, ambiguous or out-of-scope approval means HOLD / DENY for mutation.
- HSCORP cannot approve its own changes, authorize an agent, bypass policy, or promote a draft decision.
- GOV-01 remains the sole final human approval authority under the current governance baseline.

## Implementation status

This change proposes the protocol, package templates, schema and repository validation. It does **not** claim that a production HSCORP runtime, automatic account handover, live Mission Control connector, durable snapshot store, signing service, or cross-account authentication broker exists.

Acceptance remains pending GOV-01 disposition of ADR-012 and the exact pull-request head.
