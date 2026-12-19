# HSMART Internal Ecosystem Integration

## Purpose

This document defines how existing and planned products integrate with HSMART without making the platform core depend on their internal implementation details. HSMART manages their discovery, access, distribution, execution, synchronization, and evaluation through canonical contracts.

## Product integration matrix

| Product | HSMART role | Integration domains | Migration posture |
|---|---|---|---|
| A.S.F.R.E.E Canonical | First-party evaluation capability | Registry, Runtime, Evaluation, Distribution | Primary supported product |
| A.S.F.R.E.E Legacy | Compatibility target | Registry, compatibility adapter, controlled runtime | Preserve explicit legacy identity; do not silently replace canonical |
| Skill Analyzer | Skill discovery, forensic analysis, comparison, reconstruction | Registry, Orchestrator, Runtime, Evaluation | Register its capability contract and tool schemas |
| Anatomi Prompt v3 / Octa-Prompt | Prompt engineering and decomposition capability | Registry, Orchestrator, Runtime | Integrate as a separately versioned product |
| Universal AI Invocation Gateway | Earlier remote invocation and routing concept | Gateway, Access & Identity, Runtime, Observability | Consolidate into HSMART platform domains; avoid duplicate gateway stacks |
| External publisher skills/plugins | Third-party ecosystem products | Registry, Marketplace, Evaluation, Runtime, Access | Governed publisher onboarding |
| SDGDS / HSCORP | Context terminology and cross-account/project-context continuity protocol | Documentation & Knowledge, Governance, HSAR/PRE/Mission Control integration, HSO orchestration | Proposed capability; GitHub remains canonical; no production recovery runtime claimed |

## External development workbench: Open Vetta

Open Vetta is a host integration, not a capability publisher or HSMART first-party product. Its intended role is a supervised local-first workbench for repository engineering, documentation, artifact preparation, PR review and UI prototyping.

The adapter is owned and tracked by HSO, where host-specific packaging and acceptance evidence belong. HSMART remains authoritative for capability identity, authorization, execution policy, evaluation evidence and audit contracts. The proposed relationship is recorded in [ADR-012](adr/ADR-012-open-vetta-development-workbench.md).

Integration constraints:
- Start with reviewed HSO-authored skills; skills convey procedures, not permissions.
- Enable MCP only through an authenticated D06 gateway with D08 principal/scope checks. No production gateway is claimed in the current baseline.
- Keep Vetta plugin SDK and Agent RPC paths gated until their exact host, permission, protocol, isolation and negative-test contracts pass.
- Treat remote Vetta projects as elevated-risk because upstream documents no remote sandbox; do not use them for privileged or production mutations.
- Do not use Vetta local automation as a persistent HACP worker.
- A Vetta confirmation prompt is not a substitute for HACP Action Envelope validation or GOV-01 approval.
- Preserve Vetta's upstream source pin, Apache-2.0 license and third-party NOTICE/license obligations.

The Vetta adapter begins in PLANNED status. Registration does not indicate a host installation, MCP connection, runtime invocation or capability activation.

## Integration invariants

1. Each product retains its own repository, release lifecycle, ownership, and product roadmap.
2. HSMART consumes canonical manifests, artifacts, dependency declarations, signatures, and evaluation evidence.
3. HSMART does not need to understand internal implementation details beyond declared interfaces and contracts.
4. Product identity is stable; platform adapters do not create duplicate capability identities.
5. Product releases remain immutable and independently versioned.
6. Marketplace listing does not automatically authorize execution.
7. Product-specific secrets remain in scoped secret stores and are never copied into shared manifests.
8. HSMART platform failure must not silently mutate a product's source repository.

## A.S.F.R.E.E Canonical and Legacy

A.S.F.R.E.E Canonical is the primary integration target. Legacy remains separately identifiable and is exposed only through an explicit compatibility path.

Required metadata:
- distinct capability IDs;
- explicit version and lifecycle status;
- compatibility declaration;
- dependency and schema version;
- migration/retirement notice where relevant;
- evaluation evidence.

Canonical and Legacy must not share a version namespace or be treated as interchangeable without contract tests.

## Skill Analyzer

Skill Analyzer should use HSMART Registry for capability and skill discovery, Orchestrator for delegated workflows, and Evaluation for evidence-backed analysis. Its own analysis methods remain product-owned capabilities. HSMART owns routing, access, audit, and lifecycle integration.

## Anatomi Prompt

Anatomi Prompt is a specialized prompt-engineering capability. HSMART should register its canonical interface and dependencies while leaving Octa-Prompt logic and domain methodology in its own repository. It must not become a mandatory dependency of unrelated HSMART services.

## Universal AI Invocation Gateway consolidation

The prior Gateway concept contributes:
- remote MCP and HTTP invocation;
- centralized routing;
- OIDC/OAuth;
- API key management;
- Redis-backed rate limiting/cache where appropriate;
- controlled logging and observability.

These responsibilities are assigned to D06 Distribution Gateway, D08 Access & Identity, D04 Intelligence Orchestrator, D05 Runtime, and D10 Observability. Build one HSMART gateway path rather than maintaining parallel gateways with duplicated authentication and audit logic.

## SDGDS Context Continuity System — HSCORP

HSMART–HSO Smart Context Orchestrator Recovery Protocol (HSCORP) is proposed as an SDGDS-owned capability under the Context Continuity System. SDGDS owns the protocol, recovery-package contract, semantic context and source-authority rules. HSO is the orchestration and execution consumer; it does not become the owner of canonical project knowledge.

Integration boundaries:
- **SDGDS/HSCORP:** defines project-context discovery, extraction, normalization, reconstruction, snapshots, integrity validation, source reconciliation, synchronization and recovery verification.
- **HSAR:** supplies stable component identity, anatomy, ownership and dependency references.
- **PRE:** supplies process provenance, decision history and audit evidence; HSCORP does not duplicate PRE's audit ledger.
- **Mission Control:** supplies observed operational state when the operational source and its integrity are verified.
- **GitHub:** remains canonical for repository content, architecture records and CI references at exact commits.
- **Notion:** remains a mirror/search surface where declared; it is not a competing source of truth.
- **HSO:** orchestrates authorized handover and controlled continuation using its own identity and grants.
- **GOV-01:** retains final human approval authority.

HSCORP transfers context and references, not credentials, account sessions, usage entitlements, tool permissions or approval authority. Recovery defaults to read-only. Incoming accounts/agents authenticate independently and reconcile the package against current canonical sources before continuing. ADR-012 is proposed; automatic account handover, signing, durable storage, live adapters and production runtime are not claimed.

## Registry migration and bulk ingestion

A previous planning requirement identified 427 individual Skill Registry Records as a migration workload. Treat 427 as a planning inventory count from that earlier project context, not as proof that 427 validated records currently exist in HSMART.

Bulk migration must:
1. inventory source records and provenance;
2. preserve source IDs and paths as provenance fields;
3. normalize names, domains, categories, triggers, inputs, outputs, and workflow;
4. map references, scripts, assets, commands, agents, dependencies, and permissions;
5. detect duplicates and broken references;
6. identify missing or contradictory metadata;
7. validate against the canonical manifest;
8. import into a non-public staging state;
9. run compatibility/security evaluation;
10. publish only after approval.

Migration statuses: discovered, imported, normalized, validation_failed, validated, approved, published, deprecated, retired.

No bulk import should automatically make an artifact executable or publicly discoverable.

## Integration sequence

1. Register one internal sample capability.
2. Integrate A.S.F.R.E.E Canonical through Registry and Runtime.
3. Add Skill Analyzer as an independent capability.
4. Integrate Anatomi Prompt with explicit dependency boundaries.
5. Migrate Universal AI Invocation Gateway responsibilities into HSMART platform domains.
6. Preserve A.S.F.R.E.E Legacy through a compatibility adapter.
7. Prepare external publisher onboarding only after trust controls are implemented.
