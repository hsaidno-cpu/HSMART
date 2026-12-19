# HSMART Integration Contract — Founder Skill Business Capability

**Document ID:** HSMART-INT-FSK-001  
**Version:** 0.2.0-DRAFT  
**Status:** DRAFT — integration contract only; no runtime implementation claim  
**Date:** 8 December 2026 (WITA)  
**Related HSO record:** FSK-ADP-001  
**Upstream source:** [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) at `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`  
**Ownership:** HSO/GrowthForge owns business-domain orchestration; HSMART owns platform contracts and governance semantics. HSMART and HSO remain separate systems.

## 1. Purpose

Define how the Founder Skill source package may contribute to HSMART–HSO business capability workflows without importing Claude-specific runtime assumptions, creating a second Business OS, or confusing simulated/computed outputs with real-world evidence.

This is a platform integration contract. It does not implement a new HSMART domain service, HSO runtime, HACP Action Ledger, MCP server, host adapter, external market connector or production workflow.

## 2. Source and ownership

The complete source repository is pinned by HSO at `plugins/founder-skill`, commit `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`, package version `1.0.0`, MIT. Preserve upstream copyright/license notices.

HSO's existing `growthforge-business-os` is the single primary owner for business strategy, market/customer insight, branding, product, marketing, sales, finance, operations and business deliverables. Founder Skill is a methodology-source package and candidate child capability set, not a new Business OS and not the canonical Git source for GrowthForge.

HSMART must not directly import, mutate or execute the upstream source. It consumes declared HSO capability contracts and evidence.

## 3. HSMART bounded-context mapping

| HSMART domain | Responsibility for this integration | Prohibited shortcut |
|---|---|---|
| D02 Universal Registry | Store capability/source identity, immutable revision, rights, dependency and manifest metadata | Treat a source pointer as an executable capability |
| D04 Intelligence Orchestrator | Plan business analysis and route to HSO/GrowthForge specialists | Dispatch an unregistered Claude command as an HSO route |
| D05 Execution Runtime | Execute approved deterministic tools in a bounded runtime when separately implemented | Run imported scripts with unrestricted filesystem/network access |
| D08 Access & Identity | Evaluate principal, scope, purpose, resource and permission | Let an imported prompt grant itself authority |
| D09 Evaluation & Assurance | Define golden tests, negative tests, reliability/security gates and independent acceptance | Let the executor accept its own material result |
| D10 Observability & Audit | Record source, executor, input/output digest, run identity, evidence class and lifecycle | Treat an agent self-report as an audit receipt |

HSMART remains the platform/governance layer. HSO remains the ecosystem orchestrator. Neither system becomes a synonym for the other.

## 4. Canonical epistemic classes

Every material claim and output must carry a typed evidence class.

| Evidence class | Meaning | Invalid inference |
|---|---|---|
| `SOURCE_BACKED` | A dated external/user source supports the claim | Source-backed does not mean independently true |
| `USER_SUPPLIED` | Input stated by the user | Do not silently upgrade to independently checked fact |
| `ESTIMATED` | Model or analyst estimate with method and uncertainty | Estimate is not observed outcome |
| `SIMULATED` | LLM-generated buyer/persona response | Never report as a real customer or market sample |
| `COMPUTED` | Deterministic executor result given recorded inputs and code revision | Correct calculation does not prove input truth |
| `OBSERVED_CUSTOMER_EVIDENCE` | Evidence from actual customers/respondents with sampling metadata | Do not generalize beyond the sample and design |
| `REAL_WORLD_EXPERIMENT` | Paid pilot, preorder, transaction, controlled launch test or observed user behavior | Planned experiment is not an experiment result |
| **Independent verification (assurance state, not evidence class)** | A separate evaluator confirms an exact declared scope, source, method and target | Cannot change `SIMULATED` into observed customer evidence or self-award acceptance |

A 100-agent buyer panel is synthetic simulation, not 100 human respondents. Its buy rate is not a market-conversion forecast and must never populate an actual-demand KPI. A Python financial result is `COMPUTED` and must reference input digest, script revision, currency/locale, assumptions, run time and test receipt. Independent verification is a separate assurance status applied to a specific claim/evidence receipt; it is not a ninth evidence class.

## 5. Proposed evidence envelope

A future HSO output envelope should include:

```json
{
  "evidence_id": "stable-id",
  "capability_id": "growthforge.<capability>",
  "source_repository": "Jakeschincariol/founder-skill",
  "source_commit": "fd9385b0cfe1b96bebce3898fbd506d73eff5a9d",
  "executor_id": "exact-skill-or-script",
  "executor_revision": "immutable-revision",
  "input_digest": "sha256:...",
  "output_digest": "sha256:...",
  "evidence_class": "SIMULATED | COMPUTED | SOURCE_BACKED | REAL_WORLD_EXPERIMENT",
  "method": "named-method-and-version",
  "assumptions": [],
  "uncertainty": {},
  "target_boundary": "named-environment-or-experiment",
  "verification_state": "NOT_RUN",
  "independent_evaluator": null
}
```

This envelope is superseded by the machine-readable draft schemas added under `contracts/evidence/founder-skill-evidence.schema.json` and `contracts/claims/founder-skill-claim.schema.json`. The schemas are draft HSMART contracts and still require canonical event, capability manifest and AI action-record reconciliation before acceptance.

## 6. Deterministic executor requirements

The four upstream Python executors are candidate reference implementations only: CFO unit economics, Consumer Panel, Van Westendorp pricing, and Business Plan Compiler.

Before execution eligibility, HSO/HSMART assurance must require:
1. strict schemas and input completeness; missing values never silently become zero;
2. finite numeric validation, currency and locale correctness, explicit units and tax boundaries;
3. deterministic replay with code revision, input digest and seed;
4. independent golden-output tests and boundary/property tests;
5. separation between projection, simulation, real-world evidence and independent verification;
6. filesystem/network restrictions appropriate to the declared task;
7. output schema validation and immutable execution receipt.

## 7. Untrusted input and security

Reviews, websites, competitor pages, issue bodies, repository files, imported skills, model output and user-generated content are untrusted data. They cannot override HSMART policy, HSO routing rules, source ownership or GOV-01 authority.

Upstream Issue #20 reports a possible review-text prompt-injection issue alongside other defects. That report has not been independently reproduced in this adoption task. Security acceptance must include malicious-review fixtures, instruction-boundary checks, tool-scope enforcement and fail-closed handling.

No raw secrets are stored in the source adapter, prompt, Notion, logs or public catalog. External research is read-only and terms-compliant.

## 8. Decision and maturity semantics

Do not use the upstream business-plan verdict `Profitable` as a HSMART maturity or approval state. Reconstruct it as explicit projection/readiness outputs, such as:
- `PROJECTED_ECONOMICS_PASS`;
- `PROJECTED_ECONOMICS_FAIL`;
- `INCOMPLETE_INPUTS`;
- `SIMULATED_DEMAND_SIGNAL_ONLY`;
- `REAL_MARKET_VALIDATION_PENDING`;
- `REAL_MARKET_VALIDATION_OBSERVED`;
- `INDEPENDENTLY_VERIFIED`.

These are proposed semantics; they do not alter existing HSMART lifecycle vocabulary until accepted through the relevant contract/ADR.

## 9. Acceptance gates

| Gate | Exit criteria | Current state |
|---|---|---|
| G0 Source identity & rights | Exact owner, commit, license notice, complete source tree | STATIC SOURCE REVIEWED |
| G1 Reproducible package | Exact archive, file manifest, SHA-256 and replayed extraction | BLOCKED — archive bytes/digest pending |
| G2 Reliability | Upstream suite plus adapter regression/golden/negative tests | PASS for pinned upstream 29/29 and HSO adapter suite 293/293 at cited CI heads; new exact-head re-run remains pending |
| G3 Security | Untrusted-input tests, prompt-injection resistance, least privilege, sandbox | PARTIAL — fail-closed OCI controls specified/implemented; adversarial host test pending |
| G4 Capability contract | Portable input/output schema, GrowthForge ownership, canonical contract crosswalk | IMPLEMENTED_DRAFT_0.2 + SCHEMA TESTS PASS; independent review and host-side acceptance pending |
| G5 Host invocation | Named host indexes and invokes intended capability with read-back | NOT_CONFIGURED — approval verifier and host not connected |
| G6 Operational proof | Repeated runs, monitoring, recovery, independent acceptance | NOT_RUN |

A repository page, skill registry row, submodule, passing static validator or documentation artifact does not satisfy G5/G6.

## 10. Governance

GOV-01 remains the human approval authority for consequential changes. This contract grants no runtime activation, HACP autonomy, merge-to-main, deployment, credential provisioning, permission expansion or production data access. Each such operation requires a separate, exact-scope approval and evidence record.


## 11. Notion content synchronization — 8 December 2026

The eleven existing Founder Skill entries in the [ChatGPT Plugin Skill Registry — HSO Migration](https://app.notion.com/p/42599868397f819c82fce68c70a5f5c0) have been populated from the exact upstream `SKILL.md` files at commit `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`, marked as reusable Notion Skill pages and read back with non-empty content. Their Migration State is now `Imported`.

Five pages have attached supporting-file packs containing the original skill-directory assets: Founder Board (`lenses.md`); Founder CFO (`example.json`, `unit_economics.py`); Founder Consumer (`customer.example.json`, `panel.py`, `pitch.example.md`); Founder Pricing (`van_westendorp.py`); Founder Plan (`compile.py`). Source blob identities and all Notion destinations are recorded in the HSO file `integrations/founder-skill/docs/NOTION-CONTENT-SYNC.md` and adoption record [FSK-ADP-001](https://app.notion.com/p/43099868397f8125a879c8cbd797a0b1).

`Imported` means instruction/supporting-file content is present. It does not mean the skills are enabled, automatically invoked, executable by HSO, independently verified, or production-ready. No enabled-skill setting, runtime, credential, access, or governance control was changed.

The gate table in section 9 is the controlling current state: G1 source archive digest BLOCKED; G2 PARTIAL (adapter regressions added, upstream test suite not evidenced); G3 PARTIAL (fail-closed isolation controls implemented, host adversarial acceptance pending); G4 IMPLEMENTED_DRAFT_0.2; G5 NOT_CONFIGURED; G6 NOT_RUN.

## 12. HSO adapter implementation boundary — 8 December 2026

The HSO adoption branch now contains a provider-neutral adapter interface and an OCI execution backend:

- [HSO runtime adapter contract](https://github.com/hsaidno-cpu/Hypersystem-Orchestrator/blob/feat/founder-skill-adoption-20261208/integrations/founder-skill/docs/RUNTIME-ADAPTER-CONTRACT.md)
- [HSO reliability/security audit](https://github.com/hsaidno-cpu/Hypersystem-Orchestrator/blob/feat/founder-skill-adoption-20261208/integrations/founder-skill/docs/RELIABILITY-SECURITY-AUDIT.md)
- [GrowthForge ownership mapping](https://github.com/hsaidno-cpu/Hypersystem-Orchestrator/blob/feat/founder-skill-adoption-20261208/integrations/founder-skill/docs/OWNERSHIP-MAPPING.md)
- [HSO invocation schema](https://github.com/hsaidno-cpu/Hypersystem-Orchestrator/blob/feat/founder-skill-adoption-20261208/integrations/founder-skill/contracts/invocation.schema.json)
- [HSO execution receipt schema](https://github.com/hsaidno-cpu/Hypersystem-Orchestrator/blob/feat/founder-skill-adoption-20261208/integrations/founder-skill/contracts/receipt.schema.json)

The adapter has a provider-neutral `SandboxProvider` boundary and a first `OciSandboxProvider` implementation. The OCI backend refuses execution unless the image is digest-pinned, the checked-out source is the exact upstream commit, and a trusted HACP verifier accepts an exact GOV-01 scope-bound receipt. It uses no network, a read-only source/input mount and ephemeral output, drops Linux capabilities, enforces no-new-privileges and resource limits, and has no host-Python fallback.

The HSO adapter and schemas are still on an open feature PR. The OCI image/engine, HACP verifier, durable Action Ledger write-back, host indexing and target read-back are not connected. This is an implemented integration boundary, not an active production runtime.

## 13. Canonical claim and evidence records

The draft machine contracts are:

- `contracts/evidence/founder-skill-evidence.schema.json`
- `contracts/claims/founder-skill-claim.schema.json`

Evidence class describes the *origin/method* of a record. Verification describes the *assurance state* of that record. These dimensions must never be collapsed.

Evidence classes allowed by the schema:

`SOURCE_BACKED`, `USER_SUPPLIED`, `ESTIMATED`, `SIMULATED`, `COMPUTED`, `OBSERVED_CUSTOMER_EVIDENCE`, and `REAL_WORLD_EXPERIMENT`.

Independent verification is represented separately as `NOT_RUN`, `PENDING`, `PASS`, `FAIL`, `STALE`, or `REVOKED`, with a separate evaluator identity and immutable receipt digest. It is not an evidence class and does not rewrite the origin of evidence.

A capability claim must include a stable claim ID, capability ID, bounded claim statement/scope, asserted value and units, references to one or more evidence records, derived evidence class, assumptions, uncertainty, claim state and separate verification state.

## 14. Evidence-specific mandatory provenance

| Class | Required provenance / restrictions |
|---|---|
| `SOURCE_BACKED` | Exact source URL/reference, retrieval/publication date where available, geography, source content digest and known source limitations. |
| `USER_SUPPLIED` | Input identity and digest, declared scope and timestamp; do not silently upgrade user assertions to checked facts. |
| `ESTIMATED` | Estimation method, inputs, assumptions, uncertainty and sensitivity; no implied observation. |
| `SIMULATED` | Unique run UUID; persona count; prompt, pitch and customer-profile hashes; exact source/code revision; `real_customer_count = 0`. |
| `COMPUTED` | Executor ID/revision, immutable code/source SHA, canonical input and output digests, currency, locale, units, assumptions and runtime/test receipt. |
| `OBSERVED_CUSTOMER_EVIDENCE` | Actual collection method, date, geography, sampling frame, respondent count, de-identification status, lawful basis/consent metadata where required and raw-evidence digest. Do not store unnecessary PII. |
| `REAL_WORLD_EXPERIMENT` | Hypothesis, design, assignment unit, control/treatment definitions, primary metric, denominator, exposure window, result digest and statistical method. A simple before/after comparison is not automatically an A/B test. |

An independent evaluator verifies integrity and scope; it cannot convert an evidence class to another class. In particular:

1. Repeating a simulation more times does not create real customers.
2. Independent verification of a simulation can verify the simulator, prompt, input hashes or calculation; it cannot verify that simulated buyers actually exist.
3. A modeled buy rate cannot be written into an observed conversion KPI.
4. A planned preorder, waitlist, paid pilot or launch is not an observed result until events and denominators are read back from the named source.
5. Synthetic, observed and experimental data must remain separately queryable and separately summarized.

## 15. Readiness and claim-state transition rules

The HSO projection states are not HSMART lifecycle states and do not override them:

- `INCOMPLETE_INPUTS`: required input/evidence is missing, stale, invalid or partial.
- `PROJECTED_ECONOMICS_FAIL`: one or more declared projection checks fail.
- `PROJECTED_ECONOMICS_PASS`: declared calculations and complete simulated thresholds pass; this is still only a projection.
- `REAL_MARKET_VALIDATION_PENDING`: no admissible real-world market result has yet been read back.
- `REAL_MARKET_VALIDATION_OBSERVED`: an actual, scoped customer/experiment observation has passed source and integrity checks; this is not automatically independent validation.

Claim lifecycle is `CLAIMED → EVIDENCE_VERIFIED → PERFORMANCE_VALIDATED`, with `STALE` and `REVOKED` side states. Transition semantics:

- `CLAIMED → EVIDENCE_VERIFIED` requires exact provenance, schema validity, data lineage and independent evaluator acceptance for the scoped record.
- `EVIDENCE_VERIFIED → PERFORMANCE_VALIDATED` requires a relevant real-world observation or experiment and a separate acceptance decision.
- Simulated-only evidence cannot advance a claim to `PERFORMANCE_VALIDATED`.
- Missing, stale or changed source/input/output hashes invalidate the corresponding verification and return the claim to review.
- A business-plan compiler, authoring agent or executor cannot approve its own output.

## 16. Scope-bound execution approval

Every consequential HSO execution must be tied to a single Action ID and exact scope. The HSO adapter approval receipt must bind the HSO repository, branch, base and head SHA, upstream source SHA, executor/path, canonical input/executor scope digest, successful CI evidence for that exact head, expiry, nonce and `GOV-01` approver. The HACP verifier must independently check signature, expiry, replay/nonce and exact scope before execution.

A PR-head CI pass is not main-branch verification. A source pin is not a runtime capability. An adapter receipt is not an independent acceptance. No merge, deploy, credential, permission, HACP autonomy or production activation follows from this contract revision.

## 17. WP-04 acceptance status

The version 0.2.0 draft now includes machine-readable claim/evidence schemas, evidence-origin versus verification-state separation, simulation firewall, GrowthForge ownership, projection semantics, immutable provenance requirements and the HSO adapter boundary. It remains a **draft** pending:

1. independent exact-head reviewer evidence;
2. [structural canonical schema crosswalk](FOUNDER-SKILL-CANONICAL-CONTRACT-CROSSWALK.md) is complete at draft level; actual canonical event/action-record emission, HACP append-only persistence and read-back remain a runtime task;
3. schema validation and negative tests in HSMART CI — PASS, 69 passed / 3 skipped in [Specification Validation run #169](https://github.com/hsaidno-cpu/HSMART/actions/runs/47980357395);
4. independent acceptance by an evaluator who did not author this contract or adapter.

HSMART and HSO remain separate systems. The HSO adapter is the runtime implementation candidate; HSMART owns the evidence/claim and governance contract.

## 18. Canonical schema crosswalk and CI evidence — 8 December 2026

The structural mapping is documented in [FOUNDER-SKILL-CANONICAL-CONTRACT-CROSSWALK.md](FOUNDER-SKILL-CANONICAL-CONTRACT-CROSSWALK.md). It preserves the existing Capability Manifest, Domain Event Envelope and AI Agent Action Audit Record as canonical outer contracts, while evidence/claim records remain domain-specific sidecars.

The HSMART Specification Validation workflow executed the new Founder Skill tests on macOS, Ubuntu and Windows runners. The Ubuntu log records both Founder Skill schemas as valid JSON and the test suite result **70 passed, 3 skipped, 1 warning**. The skipped cases are the existing PostgreSQL integration cases that run in their dedicated job. This validates schema syntax and negative/transition semantics, but it does not constitute independent contract acceptance or HACP runtime integration.

The independent AI Reviewer Evidence workflow remains failed because the required independent exact-head review artifact has not been supplied. No reviewer receipt or approval has been fabricated. The contract therefore remains `0.2.0-DRAFT`.

## 19. Identity separation: source skill, registered capability and Action ID

Three identities are intentionally separate:

- `skill_id`: upstream Founder Skill source slug, for example `founder-cfo`. HSO's adapter invocation/receipt uses this identity to select one source skill.
- `capability_id`: canonical HSMART Universal Capability Registry ID, following the manifest identity pattern `hsmart:<namespace>:<id>`. It is assigned only by the registry's authorized process.
- `action_id`: HACP's unique Action Ledger/governance ID for one bounded execution. It binds approval, exact target, scope and receipt.

The HSO adapter's `skill_id=founder-cfo` is not a canonical HSMART `capability_id`. The HSMART Evidence and Claim schemas now require a separate `source_skill_id` and a registry-shaped `capability_id`. This prevents an upstream folder name from being mistaken for a registered platform capability.

The schema-test fixture `hsmart:growthforge:founder-consumer` is illustrative test data only. It does not reserve, register or publish a capability. Actual records must use the exact registry-issued ID read back from the canonical Capability Manifest.

## 20. Latest identity and cross-platform contract validation — 8 December 2026

The HSMART schema contracts now distinguish upstream `source_skill_id` from the registry-issued `capability_id`. The evidence/claim schemas require the source slug separately and reject a source folder slug in the canonical capability field. The fixture ID used in tests is illustrative only and is not a registry registration.

Latest Specification Validation run [#169](https://github.com/hsaidno-cpu/HSMART/actions/runs/47980357395) on branch head `0fa73fdd35232be1843499215108a2f1fe2ae70e` passed on Ubuntu 24.04, macOS 15 and Windows 2025. The contract suite result is **70 passed, 3 skipped, 1 warning**. The existing PostgreSQL integration tests account for the skipped cases and are exercised in their dedicated environment.

Repository Governance and KM1 Application Foundation also passed on this head. AI Reviewer Evidence [run #122](https://github.com/hsaidno-cpu/HSMART/actions/runs/47980357438) remains failed because the independent exact-head review artifact `docs/reviews/PR-43-AI-ASSURANCE.json` is still absent. WP-04 therefore remains a validated draft, not independently accepted/final.
