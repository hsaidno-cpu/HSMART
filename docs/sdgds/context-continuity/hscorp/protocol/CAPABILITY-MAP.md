# HSCORP Capability Map

**Capability map ID:** HSMART-SDGDS-HSCORP-CAP-001  
**Version:** 0.1.0-proposed  
**Lifecycle:** Proposed; runtime execution not implemented by this documentation foundation

This map decomposes the Context Continuity System functions into responsibilities, input/output boundaries and current maturity. The functional names are capability boundaries, not claims that a production service or independently deployable module already exists.

| Capability | Responsibility | Primary input | Output / evidence | Initial maturity |
|---|---|---|---|---|
| Context Discovery | Find approved sources, identities, owners and current references | Project identity, source allowlist | Source inventory with authority class | Specified |
| Context Extraction | Retrieve relevant records without assuming completeness | Source inventory, exact refs | Source excerpts, commit/path/record provenance | Specified |
| Context Normalization | Convert heterogeneous material into the HSCORP package model | Extracted records | Canonical normalized representation | Package schema drafted |
| Context Recovery | Rebuild project context and identify missing/conflicting facts | Normalized records, source authority map | Recovery report and gate results | Procedure specified |
| Knowledge Reconstruction | Reconnect decisions, definitions, components and work history | ADRs, SDGDS, HSAR, PRE and source records | Linked context and resolved references | Specified |
| Context Snapshot | Capture time-bound project state and component metadata | Canonical records and observations | Versioned recovery package | Template drafted |
| Context Integrity Validation | Validate schema, metadata, references and package digest | Manifest and component files | Validation report; digest verification | Structural validator drafted; sealing not implemented |
| Source Reconciliation | Compare package assertions with current canonical sources | Snapshot, live sources and freshness rules | VERIFIED / STALE / CONFLICTED findings | Procedure specified; live adapters not implemented |
| Cross-Agent Handover | Transfer a package between agent identities | Verified package, receiver identity | Handover receipt and receiver status | Procedure specified |
| Cross-Account Recovery | Rebuild working context for another account/provider | Package and independently provisioned access | Recovered context with access limitations | Procedure specified; no account migration |
| Context Synchronization | Detect changes and produce a successor snapshot | Source change events or scheduled reads | New snapshot with supersedes link | Contract specified; workers not implemented |
| Recovery Verification | Evaluate G0–G6 gates and authorize continuation readiness | Reconciled package and current grant | Gate matrix and continuation disposition | Gate model specified |

## Ownership and interfaces

- SDGDS owns the capability definitions, protocol, recovery-package schema and context semantics.
- GitHub provides canonical repository records; Notion is a mirror/search layer where explicitly declared.
- HSAR provides stable identities, component anatomy and dependency references.
- PRE provides process provenance, decision and audit records.
- Mission Control provides observed operational state only when its underlying source is verified.
- HSO orchestrates permitted operations and task continuation.
- GOV-01 remains the final human approval authority.

## Maturity vocabulary

- **Specified:** responsibility and boundary are documented.
- **Schema drafted:** machine-readable data contract exists but has not necessarily passed CI.
- **Structural validator drafted:** source code exists but execution and CI evidence are pending.
- **Procedure specified:** manual/controlled operating sequence is documented.
- **Implemented:** code exists in an accepted repository revision.
- **Verified:** tests and source/evidence checks pass for the exact revision and scope.
- **Operational:** live runtime behavior is observed and independently verified.
- **Accepted:** GOV-01 has accepted the relevant decision and scope.

Do not infer Implemented, Verified, Operational or Accepted from this capability map.
