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

# HSMART–HSO Decision Ledger (Recovery Baseline)

This is a recovery-oriented index, not a replacement for the canonical ADR files or GOV-01 decision records. Each entry must be re-read from its owning source during recovery.

| Decision | Observed status | Authority/source | Recovery treatment |
|---|---|---|---|
| ADR-001 through ADR-010 | Accepted baseline in HSMART decision index | `docs/architecture/DECISION-LOG.md` on HSMART main | Re-read individual ADRs before relying on details |
| ADR-011 v1.2.0 | Accepted by GOV-01 as internal KM 1 technical baseline; vendor/procurement decisions deferred | Detailed ADR-011 and GOV-01 record `HSMART-GOV-DEC-2026-11-22-002` | HSMART PR #40 reconciles the decision index; PR #40 is still a draft in this baseline |
| ADR-012 — HSCORP | PROPOSED / PENDING GOV-01 ACCEPTANCE | This proposal and its exact PR head | Must not be represented as accepted until a durable GOV-01 disposition binds the exact revision and SHA |

## Required decision fields during recovery

Capture ADR ID, version, status, owner, date, approval authority, approval-record ID, scope, base/head SHA where the decision concerns a code change, superseded decisions, evidence and consequences.

## Conflict handling

If an index conflicts with an individual ADR or durable GOV-01 record, preserve the discrepancy and resolve it against the higher-authority decision record. Do not silently rewrite the historical record. Draft PRs, chat instructions and model summaries do not independently convert a decision to ACCEPTED.
