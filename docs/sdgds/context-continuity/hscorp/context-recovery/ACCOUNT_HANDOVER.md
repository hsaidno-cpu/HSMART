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

# Cross-Account / Cross-Agent Handover Procedure

## Before leaving the current operator

1. Finish or explicitly pause the active action. Record whether it is complete, blocked, awaiting approval or still running.
2. Generate a new HSCORP package from canonical sources, not only from chat history.
3. Include the seven components, common metadata, exact source references, unresolved discrepancies, pending approvals and one continuation directive.
4. Compute and verify the package SHA-256 digest. Mark the package SEALED only after all required checks pass.
5. Remove secrets, tokens, cookies, passwords, private keys, recovery codes and unnecessary personal data.
6. Store the package in an access-controlled, versioned location and record its URI and access policy.
7. Record handover time, source operator, intended receiver and package ID without transferring the source account's credentials.

## Incoming account or agent

1. Authenticate the new account independently.
2. Obtain only the repository, Notion, database and tool access required for the assigned role.
3. Receive the HSCORP package through an access-controlled channel.
4. Verify package digest, schema version, component list and metadata consistency.
5. Re-read source repositories and relevant records at their current heads.
6. Reconcile changed commits, PRs, CI results, dependencies, approvals and runtime state.
7. Mark each claim VERIFIED, STALE, CONFLICTED, MISSING or UNVERIFIED.
8. Produce a recovery report before execution.
9. Obtain a new GOV-01 grant for any mutation not already covered by a currently valid and exactly scoped grant.
10. Begin with the Continuation Directive only after recovery gates permit it.

## What does not transfer

HSCORP does not transfer or guarantee:
- ChatGPT subscription, usage quota or model availability.
- Chat history visibility or Memory state between accounts.
- GPT ownership, custom instructions, connector grants or API entitlements.
- Login sessions, OAuth tokens, API keys, passwords, cookies or recovery codes.
- Approval authority, policy role or permissions assigned to the previous account.
- Access to private repositories, Notion workspaces, databases or third-party services.

These must be provisioned or authorized independently using the relevant provider's secure authentication and access-control process.

## Handover receipt

The receiver records:
- package ID and snapshot ID;
- digest verification result;
- receiving account/agent stable ID (never a password or secret);
- authentication and tool-access state;
- source reconciliation time;
- discrepancies and stale references;
- recovery gate results;
- next authorized action and its approval reference.
