# GOV-01 Bounded Authorization Record — HSCORP F0

- **Grant ID:** HSMART-GOV-GRANT-HSCORP-F0-20261206-001
- **Action ID:** HSMART-HSCORP-F0-20261206-001
- **Approver:** GOV-01
- **Approval source:** Explicit GOV-01 instruction in the connected project conversation dated 2026-12-06
- **Issued:** 2026-12-06
- **Expires:** 2026-12-06T23:59:59+08:00
- **Risk class:** R2 — Controlled documentation change
- **Status:** BOUNDED PREPARATION AUTHORIZED; MERGE/ACCEPTANCE NOT AUTHORIZED

## Objective

Establish the HSMART–HSO Smart Context Orchestrator Recovery Protocol (HSCORP) as an SDGDS-owned context-continuity capability, prepare its normative protocol, seven-component recovery-package contract, machine-readable validation, architecture decision proposal, terminology entry, and a draft pull request.

## Authorized target and scope

- **Repository:** `hsaidno-cpu/HSMART`
- **Base dependency:** PR #40 head `040d2f77ed57ebcf6ec1a9abc16bd502892506e0` on branch `fix/adr-011-index-acceptance-reconciliation-20261202`
- **Working branch:** `feat/sdgds-hscorp-context-continuity-20261206`
- **Allowed paths:**
  - `docs/sdgds/context-continuity/hscorp/**`
  - `docs/architecture/adr/ADR-012-hscorp-context-continuity.md`
  - `docs/architecture/DECISION-LOG.md`
  - `docs/architecture/ECOSYSTEM-INTEGRATION.md`
  - `docs/architecture/GLOSSARY.md` (generated from the canonical registry only)
  - `docs/glossary/README.md`
  - `docs/glossary/terms.json`
  - `.github/workflows/sdgds.yml`
  - `scripts/sdgds/validate_hscorp.py`
  - `tests/test_sdgds_hscorp.py`
  - this bounded authorization record
- **Allowed operations:** create branch; add or update only the paths above; run the existing SDGDS validation/test workflow; open one draft PR stacked on PR #40.

## Explicit exclusions

This grant does **not** authorize:
- Merge, acceptance of ADR-012, or main-branch mutation.
- Changes to repository rulesets, branch protection, secrets, credentials, authentication scopes, or external account permissions.
- Deployment, provisioning, procurement, paid services, production data changes, or runtime activation.
- Notion writes or synchronization.
- Marking HSCORP operational, verified, sealed, or production-ready before evidence exists.
- Changing the authority of GOV-01 or allowing an incoming AI account/agent to inherit permissions from a previous account.

## Acceptance boundary

ADR-012 must remain **PROPOSED / PENDING GOV-01 ACCEPTANCE** in this PR. The PR must remain draft. A later merge/acceptance decision requires a separate explicit GOV-01 disposition bound to the exact Action ID, repository, target branch, operation, base SHA, exact head SHA, scope, CI evidence, expiry, and nonce.

This record documents the bounded authority for proposal preparation only. It is not an approval to merge or to declare the protocol accepted.
