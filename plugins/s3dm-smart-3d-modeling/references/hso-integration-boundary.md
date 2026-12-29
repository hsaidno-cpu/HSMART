# HSO Integration Boundary — S3DM

## Ownership

- Capability owner: HSMART product package `S3DM`.
- Ecosystem control plane: HSO/HACP.
- Global Action identity, Action Ledger, policy, authorization, dispatch, event sequence, verification and audit remain HSO/HACP-owned.
- GOV-01 remains the human approval boundary for reserved operations.
- Notion contains the human-readable PRD, roadmap, decision and evidence index; it is not the operational Action Ledger.
- S3DM has no autonomous merge, deployment, credential, permission or registry-write authority.

## Current integration state

- Plugin package: skills-only; no MCP server, backend renderer process or interactive app is bundled.
- Plugin Creator scope: private USER or workspace scope as returned by the creation record; no public discoverability is implied.
- HSMART repository path: `plugins/s3dm-smart-3d-modeling/`.
- HSO capability descriptor: candidate, not eligible.
- Dedicated plugin-source repository registration: unresolved. HSMART is cataloged by HSO as a related platform repository, not a child plugin source repository; do not silently change that classification.
- Blender runtime adapter, sandbox invocation, host activation and real render receipts: not implemented / not run.

## Future adapter contract

A future adapter may expose bounded operations such as:
- `inspect_scene`: read-only inventory of scene metadata and dependencies;
- `build_scene_from_spec`: create a scene in an isolated workspace from a validated S3DM scene plan;
- `render_job`: execute a pinned renderer build under declared resource/time limits;
- `collect_artifacts`: return allowlisted outputs, logs, environment manifest and SHA-256 digests.

These are design candidates, not present MCP tools.

Every action must be mediated by HSO/HACP with:
- canonical Action ID and lifecycle;
- exact target repo/scene/job revision;
- bounded input/output paths;
- idempotency key and replay protection;
- worker fencing and timeout/cancellation;
- scoped filesystem and network permissions;
- artifact digest and execution receipt;
- policy decision and required GOV-01 approval.

Do not build a second orchestration plane or plugin-owned Action Ledger.

## Promotion gates

1. Canonical source repository identity, immutable release and source parity.
2. License/rights and dependency inventory.
3. Versioned adapter contract and positive/negative tests.
4. Isolated renderer worker with least privilege, timeout and resource limits.
5. Exact host activation and real invocation receipt.
6. Independent review of source, tests, output and evidence.
7. GOV-01 approval where required and HSO/HACP registration-state readback.
