# HSMART Integration Contract — Founder Skill Business Capability

**Document ID:** HSMART-INT-FSK-001  
**Version:** 0.1.0-DRAFT  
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
| `INDEPENDENTLY_VERIFIED` | Separate evaluator confirms an exact declared scope and target | Cannot be self-awarded by the executor |

A 100-agent buyer panel is synthetic simulation, not 100 human respondents. Its buy rate is not a market-conversion forecast and must never populate an actual-demand KPI. A Python financial result is `COMPUTED` and must reference input digest, script revision, currency/locale, assumptions, run time and test receipt.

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

This envelope is a proposed integration contract, not an implemented HSMART schema. Reconcile it with canonical event, capability manifest and AI action-record schemas before implementation.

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
| G2 Reliability | Upstream tests plus independent regression/golden/negative tests | NOT_RUN |
| G3 Security | Untrusted-input tests, prompt-injection resistance, least privilege, sandbox | NOT_RUN |
| G4 Capability contract | Portable input/output schema, GrowthForge ownership, no overlap | DRAFT |
| G5 Host invocation | Named host indexes and invokes intended capability with read-back | NOT_CONFIGURED |
| G6 Operational proof | Repeated runs, monitoring, recovery, independent acceptance | NOT_RUN |

A repository page, skill registry row, submodule, passing static validator or documentation artifact does not satisfy G5/G6.

## 10. Governance

GOV-01 remains the human approval authority for consequential changes. This contract grants no runtime activation, HACP autonomy, merge-to-main, deployment, credential provisioning, permission expansion or production data access. Each such operation requires a separate, exact-scope approval and evidence record.


## 11. Notion content synchronization — 8 December 2026

The eleven existing Founder Skill entries in the [ChatGPT Plugin Skill Registry — HSO Migration](https://app.notion.com/p/42599868397f819c82fce68c70a5f5c0) have been populated from the exact upstream `SKILL.md` files at commit `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`, marked as reusable Notion Skill pages and read back with non-empty content. Their Migration State is now `Imported`.

Five pages have attached supporting-file packs containing the original skill-directory assets: Founder Board (`lenses.md`); Founder CFO (`example.json`, `unit_economics.py`); Founder Consumer (`customer.example.json`, `panel.py`, `pitch.example.md`); Founder Pricing (`van_westendorp.py`); Founder Plan (`compile.py`). Source blob identities and all Notion destinations are recorded in the HSO file `integrations/founder-skill/docs/NOTION-CONTENT-SYNC.md` and adoption record [FSK-ADP-001](https://app.notion.com/p/43099868397f8125a879c8cbd797a0b1).

`Imported` means instruction/supporting-file content is present. It does not mean the skills are enabled, automatically invoked, executable by HSO, independently verified, or production-ready. No enabled-skill setting, runtime, credential, access, or governance control was changed.

The HSMART gates remain unchanged: G1 reproducible archive digest BLOCKED; G2 reliability NOT_RUN; G3 security NOT_RUN; G4 capability contract DRAFT; G5 host invocation NOT_CONFIGURED; G6 operational proof NOT_RUN.
