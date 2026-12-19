# ADR-012 — Open Vetta as a Governed External Development Workbench

- **Status:** PROPOSED — pending GOV-01 ratification
- **Date:** 7 December 2026
- **Decision owners:** HSMART architecture; HSO adapter implementation
- **Related decisions:** ADR-002, ADR-003, ADR-004, ADR-005, ADR-007, ADR-010
- **Related repository:** [HSO Vetta adapter contract](https://github.com/hsaidno-cpu/Hypersystem-Orchestrator/blob/main/docs/VETTA-ADAPTER.md)

## Context

Open Vetta is an open-source, local-first desktop AI agent and development workbench. The inspected upstream release v0.6.42 exposes desktop and CLI hosts, skills, MCP connectors, a plugin SDK, a JSONL Agent RPC sidecar, GitHub Workbench, batch tasks, local automation, remote development and a design canvas.

These features can improve supervised HSMART/HSO engineering work: repository inspection, code and documentation changes, review preparation, artifact generation and UI prototyping. They do not make Vetta a suitable replacement for HSMART's Control Plane, Registry, Access & Identity, Evaluation or Execution Runtime.

The upstream README establishes important limitations:
- remote projects have no sandbox and commands execute with the SSH login user's permissions;
- plugins run in the desktop renderer and are curated code, not an arbitrary-code sandbox;
- local automation requires Vetta/the host computer to remain active;
- the CLI repository contains a `vetta-agent-rpc` JSONL sidecar, but its existence alone does not establish a stable HSMART execution contract.

HSMART's current repository baseline is an application foundation, not a deployed platform. KM 0 / KM 1 exit gates remain open; no production Distribution Gateway, persistent execution runtime or production endpoint is claimed. A direct Vetta-to-production integration would therefore invent infrastructure and bypass the architecture's own acceptance gates.

## Decision

Treat Open Vetta as an **external development workbench and host-adapter target**, not as a first-party HSMART capability, Control Plane, policy engine, evidence store or persistent runtime.

1. **Adapter ownership.** HSO owns the host adapter identity, package mapping, source pin, feature gaps, acceptance evidence and lifecycle record in its platform-adapter registry. Vetta remains an independently maintained upstream project. No source code is absorbed into HSMART or HSO by registration.
2. **Initial scope.** Begin with reviewed, HSO-authored skills and supervised operator workflows. Skills provide methods and context only; they do not grant execution permissions.
3. **MCP path.** A Vetta MCP connector may access HSMART only through D06 Distribution Gateway and D08 Access & Identity after those services expose a real authenticated test endpoint. The first live conformance slice is read-only. No endpoint or runtime is presumed to exist today.
4. **Plugin SDK path.** Keep native Vetta plugins gated until the exact SDK, manifest, permission model, renderer isolation, lifecycle and security behavior are independently reviewed. Do not store HACP credentials or privileged policy authority in renderer plugins.
5. **Agent RPC path.** Treat `vetta-agent-rpc` as a feasibility candidate only. A production adapter requires a versioned protocol, Action-envelope binding, exact workspace scope, idempotency, cancellation, timeout, process lifecycle, resource isolation, event ordering, negative tests and complete receipts.
6. **Execution authority.** Vetta is a client and operator surface. It cannot create capabilities, approve its own actions, mint grants, change policy, write the canonical registry, or treat host consent as HSMART authorization.
7. **Governed mutations.** Any governance-sensitive repository write is mediated by an HACP Action Envelope and ledger, bound to one Action ID, target repository/operation, exact base/head SHA, scope digest, required CI/evaluation evidence, expiry and nonce. GOV-01 remains the human approval authority. Stale or changed evidence invalidates the approval. Merge, deploy, secrets, permissions, rulesets and autonomy changes remain separately reserved actions.
8. **Host risk.** Remote Vetta projects are prohibited for privileged or production operations until an independent sandbox boundary is implemented and tested. Vetta's local scheduling is not accepted as a persistent HACP worker.
9. **Source assurance.** Pin the inspected upstream release to its exact commit. The repository-level license is Apache-2.0, while `NOTICE` lists third-party components with separate licenses. The inspected commit is unsigned; source provenance, release assets, build inputs, dependency licenses and SBOM must be verified before redistribution or runtime use.

## Domain mapping

| HSMART domain | Relationship to Vetta |
|---|---|
| D01 Studio & Developer Experience | Vetta is an optional operator workbench for authoring and reviewing source artifacts |
| D02 Universal Registry | HSMART remains authoritative; Vetta consumes authorized metadata only |
| D04 Intelligence Orchestrator | HSMART/HSO retain planning and routing authority; Vetta does not replace the orchestrator |
| D05 Execution Runtime | Remains HSMART-owned and separately governed; Vetta desktop automation is not the runtime |
| D06 Distribution Gateway | Future authenticated client adapter path for Vetta MCP |
| D08 Access & Identity | Owns principal, grants, scopes, revocation and secret references; no trust in client-supplied identity |
| D09 Evaluation & Assurance | Owns evidence and release gates for artifacts created with Vetta |
| D10 Observability & Audit | Receives invocation, action, policy and receipt events through canonical contracts |

## Consequences

### Positive

- Adds a capable local-first development surface without adding another control plane.
- Reuses Vetta's skills/MCP/plugin extension model where each format is actually supported.
- Provides a potential design workbench for Mission Control and HSO Observatory.
- Keeps source ownership, capability identity, policy, execution and evidence authoritative in the existing HSMART–HSO architecture.

### Constraints and costs

- Vetta becomes another host-specific compatibility target that needs exact-version testing and lifecycle maintenance.
- Local-first execution introduces user-device, local credential and remote SSH trust boundaries.
- A read-only MCP integration is blocked until HSMART D06/D08 services exist and pass their own gates.
- RPC and plugin integration require additional protocol/security work and must not be inferred from package names or documentation.
- The upstream commit and release assets need independent provenance and dependency-license assurance.

## Acceptance gates

| Gate | Required evidence | Initial state |
|---|---|---|
| V0 Source assurance | Exact source pin, release digest verification, SBOM and third-party license assessment | PARTIAL |
| V1 Adapter contract | HSO platform registry entry, host contract and responsibility map | PROPOSED |
| V2 Skills package | Versioned HSO-owned skills, validation and provenance | NOT_STARTED |
| V3 Host activation | Named Vetta version installs, discovers and invokes skills in a disposable profile | NOT_RUN |
| V4 Read-only MCP | Authenticated D06/D08 test calls, scope denial, revocation and audit receipts | BLOCKED — no gateway endpoint |
| V5 RPC feasibility | Versioned RPC contract, isolation, cancellation, negative tests and Action-envelope binding | NOT_RUN |
| V6 Lifecycle/security | Update, disable, uninstall, rollback, independent security review and receipt integrity | NOT_RUN |

This ADR remains **PROPOSED** until GOV-01 explicitly ratifies it. Passing static repository validation does not close any host, runtime, security or production gate.
