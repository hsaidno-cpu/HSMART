# Founder Skill — Canonical HSMART Contract Crosswalk

**Document:** HSMART-INT-FSK-CROSSWALK-001  
**Version:** 0.1.0-DRAFT  
**Date:** 8 December 2026  
**Related contract:** HSMART-INT-FSK-001 v0.2.0-DRAFT  
**Rule:** extend by reference; do not fork or replace canonical HSMART platform schemas.

## 1. Decision

Founder Skill evidence and capability claims are domain-specific sidecar records. They do not replace the canonical HSMART Capability Manifest, Domain Event Envelope or AI Agent Action Audit Record.

The canonical contracts remain authoritative for:
- capability identity, interface, runtime declaration, permissions, sandbox and lifecycle;
- event identity, producer, aggregate, correlation/causation and trace;
- actor, task, authorization, policy decision, target, action, tool invocation, evidence references, outcome and audit integrity.

The Founder Skill schemas add domain meaning that the generic records deliberately do not define: evidence origin, simulation identity, computed provenance, customer observation/experiment provenance, claim state and independent-evaluation state.

## 2. Contract-to-contract mapping

| Founder Skill sidecar field | Canonical HSMART contract | Mapping rule |
|---|---|---|
| `evidence_id` | Domain Event Envelope `data`; AI Action Record `evidence.evaluation_references` / `artifact_digests` | Store stable sidecar ID and immutable content digest as references. |
| `claim_id` | Domain Event Envelope `data`; AI Action Record `evidence.finding_references` / `evaluation_references` | Claim state transitions are events; never overwrite a prior claim record. |
| `capability_id` | Capability Manifest `metadata.id`; Event Envelope `aggregateId` | Must be the exact registry-issued HSMART ID (pattern `hsmart:<namespace>:<id>`). It is not the upstream source folder slug. |
| `source_skill_id` | AI Action Record `provenance.skills[].skill_id`; Founder Skill Evidence/Claim sidecars | Preserve the exact source slug such as `founder-cfo` or `founder-consumer`. Keep it separate from the registry-issued `capability_id`. |
| `provenance.source_commit_sha` | AI Action Record `provenance.skills[].source_reference` and `content_digest`; `evidence.source_references` | Preserve exact upstream repository, commit and immutable source digest in the sidecar and reference it in the action record. |
| `provenance.input_sha256` / `output_sha256` | AI Action Record `tool_invocations[].input_digest` / `output_digest`; `evidence.artifact_digests` | Prefix canonical audit digests as `sha256:<hex>` where the canonical action-record schema requires it. |
| `evidence_class` | Founder Skill Evidence Record | Keep evidence origin/method in the sidecar. Do not overload generic event type or action result. |
| `simulation.run_id`, persona count, prompt/pitch/customer hashes | Founder Skill Evidence Record | Keep simulation provenance in sidecar. The canonical action record references the digest and run receipt; do not reinterpret a synthetic persona as an actor/customer. |
| `computation.executor_id`, currency, locale and script revision | Founder Skill Evidence Record; AI Action Record `tool_invocations` | Link deterministic execution to the exact tool invocation and source commit. |
| `observation.*` / `experiment.*` | Founder Skill Evidence Record; AI Action Record `evidence` | Store only de-identified provenance and digests; avoid storing raw PII in the generic audit envelope. |
| `verification.state`, evaluator and receipt digest | Founder Skill Claim/Evidence Record; AI Action Record `evidence.evaluation_references` | Independent acceptance is an assurance state and separate evaluator receipt, not a new evidence class. |
| HSO GOV-01 approval receipt | AI Action Record `authorization`, `policy_decision`, `target`, `action` | Canonical audit record must capture exact approver, grant/approval reference, scope digest, target branch/head/base, CI run, action result and immutable receipt. |

## 3. Capability Manifest mapping

The canonical schema at `docs/contracts/capability-manifest.schema.json` requires `apiVersion`, `kind`, `metadata` and `spec`.

A future registered Founder Skill capability MUST:
- use the existing registry-issued `metadata.id` as `capability_id` (pattern `hsmart:<namespace>:<id>`); 
- preserve the upstream folder identity such as `founder-cfo` in `source_skill_id`; never place that slug in `capability_id`;
- declare `kind=Skill` only if the registered artifact is genuinely a skill, not a Python script or orchestration service;
- list only interfaces that actually exist in `spec.interfaces` (`mcp`, `rest`, `sdk`, `webhook`, or `native`);
- set `spec.security.sandboxRequired=true` for the deterministic Python executor path and `networkEgress=none` for the current offline OCI design;
- declare `spec.runtime.mode`, resource profile and supported execution type only after the execution target and runner are configured;
- keep lifecycle `draft` until independent acceptance; do not use `validated` or `published` because source files or CI tests exist.

The current Python adapter is library code in an open HSO PR. It has no published MCP, REST, CLI or host interface. Therefore no new published Capability Manifest is created by this crosswalk, and no manifest claims runtime availability.

## 4. Domain Event Envelope mapping

The canonical schema at `docs/contracts/event-envelope.schema.json` remains the outer envelope. A Founder Skill event must use its required fields:
`eventId`, `eventType`, `eventVersion`, `occurredAt`, `producer`, `aggregateId` and `data`.

The proposed sidecar event payload (draft; event type vocabulary requires a separate registry decision) should carry references, not duplicate full records:

```json
{
  "capabilityId": "<registry-issued Capability Manifest metadata.id>",
  "sourceSkillId": "founder-consumer",
  "evidenceRef": "<stable evidence_id>",
  "evidenceSha256": "<64 lowercase hex>",
  "claimRef": "<stable claim_id or null>",
  "claimState": "CLAIMED | EVIDENCE_VERIFIED | PERFORMANCE_VALIDATED | STALE | REVOKED",
  "evidenceClass": "SIMULATED | COMPUTED | OBSERVED_CUSTOMER_EVIDENCE | REAL_WORLD_EXPERIMENT",
  "actionId": "<HACP Action ID>",
  "executionReceiptSha256": "<64 lowercase hex>"
}
```

Do not add unregistered event-type strings to a production producer. Register exact event types/versions and transition semantics before publishing.

## 5. AI Agent Action Audit Record mapping

The canonical schema at `docs/contracts/ai-agent-action-record.schema.json` remains the append-only action-level record. A completed HSO executor call maps as follows:

- `actor`: HSO orchestrator/executor identity and human approver where applicable.
- `task`: stable task ID and bounded objective.
- `authorization`: GOV-01 approval/grant reference, exact scope digest and expiry.
- `policy_decision`: HACP allow/deny/hold result and policy version.
- `target`: HSO repository, branch, base/head SHA, source path and named environment.
- `action`: exact operation, mutating state, result and before/after digests.
- `provenance.skills`: upstream `source_skill_id`/version/source reference/source digest; the registered capability identity is separately the Capability Manifest `metadata.id`.
- `provenance.tools` and `tool_invocations`: executor, provider, OCI image digest, run ID, request, input/output digests, timestamps and secret exposure state.
- `evidence`: source references, CI run, independent-evaluator receipt, finding references and artifact digests.
- `outcome`: result and explicit limitations.
- `audit_integrity`: append-only HACP store reference, previous hash, event hash and optional signature.

The HSO adapter currently returns a local structured execution receipt. It does **not** yet persist the canonical AI Action Record to HACP, verify read-back from the append-only store or emit a canonical Domain Event Envelope. The corresponding host integration remains blocked.

## 6. Evidence-class and lifecycle invariants

1. A source commit, Capability Manifest, event or action record does not change `SIMULATED` to `OBSERVED_CUSTOMER_EVIDENCE`.
2. `INDEPENDENTLY_VERIFIED` is never an evidence class. It is a verification/assurance state attached to an exact evidence or claim record.
3. `COMPUTED` states that a calculation was performed against a recorded input/code revision. It does not prove the inputs were true.
4. `EVIDENCE_VERIFIED` requires an independent PASS receipt for integrity, provenance and scope.
5. `PERFORMANCE_VALIDATED` requires `OBSERVED_CUSTOMER_EVIDENCE` or `REAL_WORLD_EXPERIMENT` plus independent PASS. Simulation-only claims are schema-invalid at this state.
6. Missing or stale lineage changes verification state to pending/stale; it does not rewrite the underlying evidence origin.
7. Append-only canonical action records and event envelopes are not edited in place. Corrected claims/evidence supersede prior IDs and preserve the earlier record.

## 7. Acceptance and unresolved governance

Structural mapping against the current canonical schemas is complete at draft level. JSON Schema and negative tests are included in the HSMART `tests/test_contracts.py` suite and executed by the existing Specification Validation workflow.

Still required before WP-04 can be called fully accepted:
- independent exact-head review, not authored by the adapter/contract implementer;
- formal registration of capability IDs and event-type vocabulary;
- canonical Action Record and Event Envelope emission from the named HSO host;
- HACP append-only persistence, signature/chain integrity and read-back proof;
- independent acceptance of the full cross-system contract.

No canonical HSMART schema is replaced or silently revised by this document. HSMART and HSO remain separate systems.


## 8. Identity separation rule (added 8 December 2026)

Three different identity spaces must not be collapsed:

1. **Upstream source skill ID**: a folder/skill slug such as `founder-cfo`. The HSO adapter invocation contract calls this field `skill_id`.
2. **HSMART capability ID**: an ID issued by the canonical Universal Capability Registry, matching `hsmart:<namespace>:<id>`. The HSMART Evidence and Claim schemas call this `capability_id`.
3. **Execution Action ID**: a unique HACP governance/action-ledger identity for one scoped operation. It is not a skill or capability identifier.

The current HSO feature branch does not create or reserve eleven HSMART capability registry IDs. Therefore its `skill_id` fields must not be copied directly into the HSMART `capability_id` field. Evidence/claim records can only be bound to a registered capability after the registry owner has allocated and read back the canonical ID. A proposed identifier in a test fixture is illustrative, not a registry reservation or published manifest.
