# S3DM — Smart 3D Modeling & Photorealistic Rendering Engine

> **Document ID:** S3DM-PRD-001  
> **Version:** 0.1.0-DRAFT  
> **Prepared:** 29 December 2026 (Asia/Makassar)  
> **Document status:** DRAFT  
> **Readiness:** HOLD — NOT READY FOR BUILDER / RENDERER IMPLEMENTATION  
> **Product type:** Software · AI System · Platform capability  
> **Owner role:** S3DM Product & 3D Rendering Systems Lead (role proposal; individual assignment TBD)  
> **Control plane:** HSO/HACP  
> **Capability owner:** HSMART  
> **Approval authority:** GOV-01 for reserved ecosystem decisions. This PRD does not itself constitute approval of implementation, deployment, or autonomy escalation.

## 0. Document purpose and normative language

This PRD defines product scope, four-dimensional product specification, system anatomy, operating workflows, 12 visual capabilities, supporting elements, development work packages, roadmaps, milestones, benchmark targets and evidence/acceptance criteria.

Normative terms:
- **MUST:** mandatory requirement.
- **SHOULD:** recommended unless a deviation and its impact are recorded.
- **MAY:** optional.
- **TBD:** unresolved.
- **NOT_ASSESSED / NOT_RUN / NOT_VERIFIED:** no evidence yet.
- **BLOCKED:** an identified prerequisite prevents progression.

This document is a product specification, not proof that a renderer, adapter, production host or benchmark is operational.

## 1. Executive summary

S3DM is a specialist capability for turning a 3D/visual brief into a reproducible, physically based scene design and a renderer-ready implementation specification. It combines procedural geometry, PBR material mapping, displacement, optical effects, lighting, reflections, atmosphere, emissive post-processing, color management and benchmark-driven validation.

The first reference engine is Blender. Blender 5.2 LTS is the initial production baseline; current stable releases are compatibility-test targets and must not silently replace a pinned project build. Cycles is the high-fidelity reference path; EEVEE is the rapid look-development path, subject to engine-specific feature limitations.

**Product truth:** the initial plugin is skills-only. It carries specialist workflows, schemas, capability descriptors and QA procedures. It does not bundle Blender, a render worker, an MCP server, a GPU runtime or a functioning rendering adapter. Actual geometry creation and render execution require a separately built, authorized and verified runtime adapter.

## 2. Product identity and ecosystem placement

| Element | Definition |
|---|---|
| Canonical name | S3DM — Smart 3D Modeling & Photorealistic Rendering Engine |
| Capability ID | `hsmart:s3dm:smart-3d-modeling` |
| Package name | `s3dm-smart-3d-modeling` |
| Initial package version | `0.1.0` |
| Owner system | HSMART |
| Orchestration/control plane | HSO/HACP |
| Knowledge/evidence surface | Notion |
| Engineering source location | HSMART repository, `plugins/s3dm-smart-3d-modeling/` (candidate source location, pending canonical child-repository reconciliation) |
| Initial renderer reference | Blender 5.2 LTS |
| Parent/adjacent capability | VIMPE — Visual Intelligence & Media Production Engine |
| Lifecycle state | DRAFT / candidate |
| HSO eligibility | BLOCKED pending source reconciliation, renderer adapter, host activation, invocation evidence and independent review |

### 2.1 Product boundary

S3DM owns 3D scene design, geometry/material/shader planning, physically based lighting and effects, renderer-specific mapping, render-job contracts, scene QA and evidence-ready delivery.

S3DM does **not** own:
- HSO/HACP global Action identity, Action Ledger, policy, dispatch, approval or audit authority;
- HSMART's global platform, canonical capability identity or cross-ecosystem orchestration;
- VIMPE's broader 2D/video/media production, story, audio, campaign or publishing domain;
- external render engines, GPU/driver stacks, user credentials, asset licenses or production infrastructure;
- autonomous repository merge, deployment, secrets, permission or ruleset changes.

### 2.2 Relationship to VIMPE

VIMPE is the broad visual-intelligence/media-production capability. S3DM is a specialist production capability that VIMPE or another authorized workflow may consume for scene modeling/rendering. It is not a replacement or fork of VIMPE. Integration is through versioned scene/material/render contracts, not shared authority or a duplicate orchestrator.

## 3. Product problem, opportunity and value hypothesis

### 3.1 Problem

Photorealistic scenes depend on interacting systems, not isolated visual effects. A scene can have detailed textures yet still look artificial because scale, roughness, normals, lighting, refraction, reflection, atmosphere and color management disagree. The same feature may behave differently between real-time and path-traced renderers.

Manual workflows frequently lack:
- a deterministic scene specification;
- consistent scale, units, UV and color-space rules;
- renderer/version capability mapping;
- reproducible node/material recipes;
- benchmark fixtures and quality thresholds;
- complete provenance for assets, libraries and output renders;
- separation of scene-plan completion from actual renderer execution.

### 3.2 Value hypothesis

S3DM should reduce rework and improve repeatability by compiling a visual brief into a traceable scene graph, node/material setup, render-job contract and benchmark suite. Value is measured by **Time to Verified Visual Capability**, not by the number of skills or effects documented.

### 3.3 Primary users

- 3D artists and technical artists;
- architectural and product visualization designers;
- environment artists and digital-content creators;
- rendering/lighting specialists;
- technical directors and engineering agents;
- authorized HSMART–HSO workflows that need a controlled 3D specialist.

## 4. Four-dimensional product specification

# 4A. Intrinsic elements (IN)

| ID | Element | Requirement |
|---|---|---|
| IN-01 | Identity | Maintain the canonical S3DM name, package identity, capability ID and SemVer lifecycle. |
| IN-02 | Purpose | Produce realistic, reproducible 3D scene specifications and renderer-ready workflows. |
| IN-03 | Domain | Own procedural modeling, material maps, displacement, optics, lighting, reflection, atmosphere and render QA. |
| IN-04 | Core capabilities | Map the 12 requested capabilities to explicit IDs, implementation choices, dependencies, limitations and tests. |
| IN-05 | Operating model | Route requests through one master S3DM workflow and bounded specialist skills. |
| IN-06 | Output contract | Produce scene brief, scene graph, material register, effect matrix, render-job contract, QA matrix and delivery manifest as required. |
| IN-07 | Quality doctrine | Physical plausibility, deterministic inputs, renderer-aware feasibility, reproducibility and evidence over visual claims. |
| IN-08 | Lifecycle | Separate ASSERTED, DOCUMENTED, IMPLEMENTED, TESTED, VERIFIED and HOST_VERIFIED evidence states. |
| IN-09 | Non-goal | Do not build a global orchestrator, Action Ledger, approval system or general-purpose VIMPE replacement. |
| IN-10 | Differentiation | Couple specialist visual workflows to machine-readable scene/render contracts and repeatable benchmark fixtures. |

### IN-11 — Twelve visual capability requirements

| ID | Capability | Intended behavior | Initial implementation direction |
|---|---|---|---|
| S3DM-CAP-01 | Procedural Noise | Transform plain facade/building surfaces into controlled, repeated windows and material variation. | Seeded procedural fields and Geometry Nodes/instances; geometry for real openings and silhouette, shading noise for surface variation. |
| S3DM-CAP-02 | Normal Mapping | Add fine road grain, cracks and surface micro-detail without excess geometry. | Tangent-space normal maps, valid UVs/tangent basis, Non-Color data and declared OpenGL/DirectX convention. |
| S3DM-CAP-03 | Roughness Map | Give paint, tire, asphalt, glass and wet patches different specular response. | Linear roughness maps and layered PBR lobes; separate coat response where appropriate. |
| S3DM-CAP-04 | Displacement | Represent raised/recessed road detail and puddle depressions at the correct scale. | Explicit choice among bump, true shader displacement and geometry displacement; record height units and subdivision. |
| S3DM-CAP-05 | Refraction | Render optical bending through rain droplets, glass and water. | Transmission/IOR/thickness/absorption path; distinguish traced refraction from screen-space approximation. |
| S3DM-CAP-06 | Soft Shadows | Produce natural penumbra rather than hard, synthetic shadow edges. | Area-light apparent size/distance and renderer sampling/shadow controls. |
| S3DM-CAP-07 | Water Caustics | Generate focused light patterns on receiving surfaces through water/glass. | Renderer-specific caustic workflow; test Cycles supported shadow-caustic/MNEE path and its known limitations. |
| S3DM-CAP-08 | Subsurface Scattering | Simulate light scattering inside translucent material. | BSSRDF/SSS radius, thickness and closed geometry. A glowing lamp also needs emission behind a diffuser; SSS alone is not emission. |
| S3DM-CAP-09 | Planar Reflection | Produce scene reflections on a wet road or other plane. | Engine-specific planar probes/ray-traced path; test view/frustum and specular limitations. |
| S3DM-CAP-10 | Volumetric Fog | Render light beams through fog with coherent depth and attenuation. | Volume bounds, extinction/density, anisotropy and volumetric shadow behavior. |
| S3DM-CAP-11 | Emissive Bloom | Create visible light sources with a controlled halo. | HDR emission plus a separately controlled compositor/glare/bloom stage. |
| S3DM-CAP-12 | ACES Tone Mapping | Preserve highlight roll-off and a consistent display transform. | Locked OCIO/ACES view transform, display device, exposure and output color space. Compare AgX as a separate look. |

### IN-12 — Critical physical semantics

- Normal mapping changes shading normals, not actual silhouette or physical geometry.
- Roughness controls specular lobe distribution; it is not a brightness map.
- Bump mapping does not physically displace the mesh.
- Refraction and caustics depend on geometry, IOR, light paths, renderer and sampling.
- SSS models internal scattering and is not an emissive light source.
- Bloom is post-processing around high-radiance pixels, not emission itself.
- ACES is a display/view transform; it does not correct poor lighting/material setup.

## 4B. Extrinsic elements (EX)

| ID | Element | Requirement |
|---|---|---|
| EX-01 | HSO/HACP | Discover and route S3DM as a bounded capability; HSO/HACP remains the sole control plane and Action Ledger owner. |
| EX-02 | HSMART | Host capability identity, platform metadata, integration contracts and evidence references. |
| EX-03 | VIMPE | Optional parent/consumer integration for larger visual/media productions. |
| EX-04 | Blender | Initial reference 3D application/runtime; pin exact executable and API version for every job. |
| EX-05 | Cycles | High-fidelity path-traced reference renderer. |
| EX-06 | EEVEE | Real-time/preview renderer; accept only those effects verified for the pinned build. |
| EX-07 | Asset providers | Textures, HDRIs, models, fonts and node groups require provenance and license clearance. |
| EX-08 | Host platform | Plugin skills host for instructions; host availability does not equal renderer runtime availability. |
| EX-09 | Repository | GitHub is the canonical source for plugin package, manifests, schemas, tests and release evidence. |
| EX-10 | Notion | Human-readable PRD, work packages, milestones, decision record and evidence index; not the operational Action Ledger. |
| EX-11 | CI/evaluation | JSON/YAML validation, package tests, schema tests, compatibility checks, asset scan and exact-head evidence. |
| EX-12 | Hardware | Declared CPU/GPU/VRAM/RAM/driver/OS profile per benchmark; no universal performance guarantee. |

### EX-13 — External dependency strategy

- Prefer Blender and open, inspectable formats where feasible.
- Do not hard-couple the product to one renderer's proprietary node system.
- External renderer integrations must be adapters with explicit versions, feature matrices, licenses and tests.
- No API endpoint, remote render service or GPU worker is assumed to exist until verified.
- The first release may remain skills-only while engine integration is implemented separately.

## 4C. Anatomy (AN)

### AN-01 — Product architecture layers

1. **Intent & Scene Intake:** visual brief, constraints, references, quality tier and deliverable.
2. **Scene Intelligence:** object decomposition, scene graph, dimensions, scale, camera, environment and dependencies.
3. **Procedural Geometry Engine:** seeded generation, instancing, detail/LOD, geometry validation.
4. **Material & Texture System:** PBR, UV validation, normal/roughness/height maps and asset provenance.
5. **Optics & Surface System:** displacement, refraction, transmission, caustics, SSS and reflection.
6. **Lighting & Atmosphere:** area lights, soft shadows, fog volumes, emissive objects and exposure.
7. **Render & Color Pipeline:** renderer adapter, sampling, denoising, passes, OCIO, ACES/AgX and export.
8. **Verification & Benchmark:** fixtures, metrics, regression, defect tracking and reproducibility.
9. **Evidence & Delivery:** receipts, hashes, source references, environment manifest and handoff package.
10. **HSO Integration Boundary:** capability discovery/dispatch through HSO; no independent control plane.

### AN-02 — Skill and subskill decomposition

| Layer | Skill | Responsibility |
|---|---|---|
| Master | `s3dm-master-workflow` | Intake, scope, capability routing and output contracts. |
| S1 | `procedural-geometry-noise` | Procedural facade, noise, Geometry Nodes, instances, seed and LOD. |
| S2 | `pbr-material-mapping` | PBR materials, normal maps, roughness, UV and color-space handling. |
| S3 | `surface-displacement-water` | Bump/true displacement, wet asphalt, puddles and water surfaces. |
| S4 | `optics-subsurface-caustics` | Refraction, water caustics, transparent/translucent materials and SSS. |
| S5 | `lighting-shadows-atmosphere` | Soft shadows, area lighting, volumetrics and exposure. |
| S6 | `emissive-color-management` | Emission, bloom/glare, ACES and color-managed output. |
| S7 | `renderer-pipeline-integration` | Engine choice, render job, adapters, CLI/sandbox and export. |
| S8 | `scene-validation-benchmarking` | Fixtures, metrics, performance, defects, evidence and acceptance. |

The skill files are specialist instructions. They do not confer filesystem, network, render, deployment or approval permissions.

### AN-03 — Data and artifacts

- `SceneBrief`: user intent, visual direction, constraints and output target.
- `ScenePlan`: scale/units, scene graph, geometry, camera and requested capabilities.
- `MaterialRegister`: shader model, PBR channels, UVs, color spaces and asset sources.
- `EffectMatrix`: requested effect, renderer/version support, fallback and test ID.
- `RenderJob`: renderer version, hardware, sampling, timeout, color transform and output allowlist.
- `ExecutionReceipt`: Action ID, exact source revision, host, environment, result, logs and output digests.
- `BenchmarkRun`: fixture, expected/actual, metric, render settings, evidence and evaluator.
- `DeliveryManifest`: final artifacts, formats, licenses, source revisions and SHA-256 hashes.

### AN-04 — Interfaces

- Initial plugin interface: native skill invocation; no MCP renderer endpoint is included.
- Planned renderer adapter interface: `inspect_scene`, `build_scene_from_spec`, `render_job`, `collect_artifacts`.
- HSO/HACP Action interface: canonical Action envelope/ledger and policy gates, implemented by HSO rather than S3DM.
- File interchange: `.blend`, USD, glTF/GLB, OpenEXR and PNG/TIFF/JPEG subject to receiver compatibility.
- Schema files: S3DM Scene Plan and Render Job JSON Schemas.

## 4D. Physiology (PH)

### PH-01 — Operating workflow

1. Receive visual brief and assets.
2. Resolve intended output, scene scale, renderer, hardware, quality tier and budget.
3. Compile scene graph and procedural-geometry plan.
4. Define material maps, UVs, units and color-space handling.
5. Select optical, reflection, lighting and atmosphere methods.
6. Select renderer profile and document exact feature support/limitations.
7. Generate preview specification and execute only through a verified adapter.
8. Compare output against fixtures, measurements and visual references.
9. Capture actual logs, hashes, environment and defect state.
10. Produce delivery package and handoff record.

### PH-02 — Capability workflow dependencies

`Procedural geometry → UV/material mapping → surface displacement → optical path → lighting/atmosphere → post-processing/color management → render/export → verification`.

Dependencies may be parallelized where possible, but renderer and scene-scale assumptions must be stable before comparison.

### PH-03 — Fail-closed behavior

Stop or downgrade the requested feature when:
- renderer/version support is unknown;
- scene scale, unit conversion or IOR is missing;
- source asset rights are unknown;
- the requested quality exceeds the declared resource budget;
- a render worker or host adapter is unavailable;
- expected output paths cannot be safely bounded;
- output artifacts or logs cannot be read back;
- contract or negative tests fail.

Return `NOT_RUN`, `BLOCKED` or a documented approximation rather than claiming visual success.

## 5. Functional requirements

| Requirement | Description | Acceptance evidence |
|---|---|---|
| S3DM-FR-001 | Intake a natural-language/reference brief and produce a structured scene brief. | Required fields, unresolved assumptions and output targets are present. |
| S3DM-FR-002 | Decompose a scene into a stable scene graph and units. | Scene Plan schema validation; geometry dependency graph. |
| S3DM-FR-003 | Plan all 12 visual capabilities individually. | 12 IDs mapped to method, engine, limitations, dependency and fixture. |
| S3DM-FR-004 | Generate repeatable procedural geometry instructions. | Seeded facade fixture and geometry manifest comparison. |
| S3DM-FR-005 | Define PBR maps and color-space semantics. | UV/channel/color-space tests pass. |
| S3DM-FR-006 | Select bump/true displacement/geometry displacement appropriately. | Depth and resource measurements. |
| S3DM-FR-007 | Map refraction, caustics and SSS to supported renderer paths. | IOR/caustic/translucent fixtures and limitation report. |
| S3DM-FR-008 | Specify soft shadows, fog and reflections. | Calibrated light/volume/reflection fixtures. |
| S3DM-FR-009 | Separate emission from bloom and define ACES configuration. | HDR emission pass, post pass, color chart and metadata. |
| S3DM-FR-010 | Build a renderer-specific job contract. | Schema validation and bounded job configuration. |
| S3DM-FR-011 | Validate/export scene artifacts. | Receiving-application import test and output hashes. |
| S3DM-FR-012 | Record failures and regression evidence. | Defect IDs, retained logs and retest receipts. |
| S3DM-FR-013 | Integrate through HSO without duplicating control-plane functions. | Descriptor, host activation and HACP receipt. |
| S3DM-FR-014 | Produce a reproducible evidence bundle. | Revision, digest, environment and evaluator fields complete. |

## 6. Non-functional requirements

- **Correctness:** scene units, maps, IOR and material semantics must be explicit.
- **Reproducibility:** deterministic scene construction for fixed source/input/seed/engine version.
- **Performance:** record render duration, P95, peak memory and device usage per declared hardware.
- **Scalability:** use instancing, LOD, culling and texture resolution appropriate to camera distance.
- **Interoperability:** isolate engine-specific graphs behind adapters; test exports in the receiving tool.
- **Security:** isolated job workspace, output allowlist, timeout, resource limit, no arbitrary shell execution.
- **Reliability:** idempotent job identity, cancellation handling, safe retry and retained failure evidence.
- **Maintainability:** modular skills, node groups, schemas and versioned reference fixtures.
- **Licensing:** every third-party model, texture, HDRI, font and plugin dependency has a recorded license.
- **Accessibility:** technical outputs and workflow states are readable and understandable; color-only status encoding is insufficient.

## 7. Intrinsic and extrinsic support elements

### 7.1 Supporting technologies

- Blender 5.2 LTS as the first production baseline.
- Blender Cycles for the path-traced reference workflow.
- Blender EEVEE for preview/look development where feature support is verified.
- Geometry Nodes, shader nodes, compositor, Python API and controlled CLI invocation (adapter not yet implemented).
- OpenColorIO/ACES and AgX color transforms.
- OpenEXR, USD, glTF/GLB and image delivery formats.
- Python for orchestration scripts and fixture tooling; Rust may be considered for deterministic verification/control components if a separate runtime is justified.

### 7.2 Supporting operational elements

- source and asset registry;
- node-group/version inventory;
- benchmark fixture library;
- render-job queue only under HSO/HACP execution controls;
- execution receipts and SHA-256 artifact verification;
- defect register and independent review;
- compatibility matrix and adapter conformance suite.

## 8. Workflow and delivery lifecycle

| Stage | Input | Output | Gate |
|---|---|---|---|
| W0 Intake | Brief, refs, constraints | SceneBrief | Scope and output known |
| W1 Scene design | SceneBrief | ScenePlan and graph | Units, scale, camera locked |
| W2 Geometry | ScenePlan | Procedural geometry recipe | Seed and geometry tests |
| W3 Materials | Geometry + assets | MaterialRegister | UV/maps/color-space tests |
| W4 Effects | MaterialRegister | EffectMatrix | Renderer feature support mapped |
| W5 Render setup | Scene + effects | RenderJob | Engine/version/resources pinned |
| W6 Render execution | Authorized RenderJob | Render artifacts/logs | Host receipt and artifact read-back |
| W7 QA | Artifacts + fixtures | BenchmarkRun/DefectList | Required metrics and visual checks |
| W8 Delivery | Verified outputs | DeliveryManifest | Hashes, rights and receiver compatibility |

## 9. Development roadmap and milestones

Roadmap dates are not commitments. Milestones advance only when exit evidence exists.

| Milestone | Work package | Deliverable | Exit gate | Current state |
|---|---|---|---|---|
| M0 | WP-00 Product definition | PRD, skill map, 12-capability matrix, schemas and integration boundary | Scope and capability identities recorded | DRAFTED |
| M1 | WP-01 Source/package reconciliation | Canonical source repo, package parity, licenses, manifests and version pins | Source identity and exact revision read-back | OPEN / BLOCKED |
| M2 | WP-02 Renderer adapter architecture | Adapter contract, Blender build pin, isolated worker design, security model | Contract and negative tests pass in isolated prototype | NOT_STARTED |
| M3 | WP-03 Controlled 3D vertical slice | Procedural facade + wet asphalt + material/reflection pipeline | Reproducible scene build and render artifact receipt | NOT_STARTED |
| M4 | WP-04 Advanced optics/lighting slice | Droplet/refraction, caustics, SSS/transmission, fog, bloom and ACES fixtures | Feature-specific tests pass or limitations formally accepted | NOT_STARTED |
| M5 | WP-05 HSO/HACP integration | HSO discovery, authorization, idempotency, fencing, execution receipt and artifact read-back | Named-host invocation and negative authorization tests | NOT_STARTED |
| M6 | WP-06 Verification and release | Independent review, benchmark report, release manifest, SBOM/license and handoff | Exact-head CI, independent review and GOV-01 acceptance where required | NOT_STARTED |

### 9.1 Work package breakdown

- **WP-00 Product baseline:** PRD, feature taxonomy, scope, requirements and success measures.
- **WP-01 Source/package reconciliation:** choose canonical child repo or an approved source layout; map Plugin Creator package ↔ Git source; pin exact source commit and digest; validate license/rights; instruction parity.
- **WP-02 Renderer adapter:** define safe scene API; pin Blender executable/build; create isolated job workspace, timeouts, resource caps, path allowlists, cancellation and receipt.
- **WP-03 Vertical slice:** build facade/window generation and wet asphalt scene with normal, roughness, displacement and reflection methods.
- **WP-04 Visual effects:** build refraction, caustic, SSS/transmission, soft shadows, fog, emission/bloom and ACES fixtures.
- **WP-05 HSO integration:** register candidate through canonical HSO mechanisms; route execution via HSO/HACP; no duplicate Action Ledger; prove positive/negative execution.
- **WP-06 Assurance:** validate package, schemas, renderer behavior, output, compatibility, asset provenance, performance, security and independent acceptance.

## 10. Benchmark and quality framework

The benchmark fixture suite:
- `S3DM-BM-01` Facade/procedural geometry.
- `S3DM-BM-02` Wet road/material/displacement/reflection.
- `S3DM-BM-03` Droplet/refraction.
- `S3DM-BM-04` Water caustics.
- `S3DM-BM-05` Translucent lamp/SSS + emission.
- `S3DM-BM-06` Foggy street/soft shadow/bloom.
- `S3DM-BM-07` Color chart/ACES.

### 10.1 Provisional quantitative targets

These are proposed thresholds, not measured results:
- deterministic geometry manifest: exact equality for the same input/seed/build;
- facade spacing deviation: ≤0.5% against its declared grid;
- roughness scalar target error: ≤0.03;
- displacement height error: ≤5% of test height;
- refraction angular deviation: ≤2° against a controlled Snell-law fixture;
- shadow penumbra width deviation: ≤10%;
- caustic centroid error: ≤5 px at 1080p, only against a renderer-specific reference;
- SSS/reference color difference: ΔE00 ≤5 under fixed lighting;
- planar reflection alignment: ≤2 px at 1080p where engine path supports it;
- volume transmission error: ≤5% against Beer-Lambert fixture;
- bloom halo-energy deviation: ≤10% against fixed compositor fixture;
- ACES color-chart deviation: ΔE00 ≤5 under declared display/reference conditions.

Thresholds MUST be calibrated and approved before becoming normative. No benchmark is PASS until actual renderer measurements and evidence are attached.

### 10.2 Performance benchmarks

Report median/P95/max render time, peak memory, CPU/GPU use, cold/warm start, resolution, samples, bounces, denoiser and hardware identity. Do not promise a render time without a fixed workload and reference host. CPU fallback may be possible but may be much slower; high-fidelity rendering is not assumed to run on low-resource devices.

## 11. Risks, constraints and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Renderer feature mismatch | Requested effects differ or are absent across engines | Versioned capability matrix, per-engine tests and explicit fallbacks |
| High sampling/displacement cost | Excessive render time/memory | Preview/final tiers, LOD, bounded subdivision and profiling |
| Caustic noise/fireflies | Unstable or physically inaccurate result | Renderer-specific fixtures, sample convergence, document MNEE limits |
| SSS mistaken for emission | Tail lamp or translucent object looks physically wrong | Separate emission, transmission/diffuser and SSS roles |
| Color pipeline mismatch | Different output appearance across machines | Locked OCIO config and color chart |
| Asset rights unclear | Distribution or commercial-use exposure | Provenance and license clearance before bundling |
| Plugin/source drift | Package and GitHub content diverge | Canonical source location, digest, exact release/source parity tests |
| Unbounded local renderer access | File/command execution risk | HSO-controlled isolated adapter, path allowlist, timeout and least privilege |
| Duplicate control plane | Conflicting authority and audit state | HSO/HACP remains sole control plane and Action Ledger owner |

## 12. Governance, security and rights

- No renderer operation without a scoped HSO/HACP Action.
- No plugin-owned Action Ledger or global scheduler.
- No implicit filesystem/network/shell access from skill instructions.
- Renderer adapter must use least privilege, isolated workspaces, resource limits, timeout and output allowlist.
- External assets must be attributable and licensed for the specific intended use.
- Plugin source and release identities must remain immutable and traceable.
- AI agents may generate models/specifications but cannot self-certify their own output.
- Independent review must be separate from implementation; GOV-01 retains the human approval role.
- Merge, deployment, credentials, permission changes and autonomy escalation remain explicitly gated.

## 13. Acceptance criteria

The product cannot be called implementation-ready until:
1. All 12 capabilities have a declared renderer path, limitation and test fixture.
2. Package/manifest/schema tests pass on the exact source head.
3. Canonical source repository and Plugin Creator package parity are reconciled.
4. Blender adapter is implemented and independently reviewed.
5. Facade/wet-road vertical slice builds and renders in a named environment.
6. Advanced optics/lighting features are tested or explicitly downgraded.
7. Actual render files, logs, environment manifest and SHA-256 receipts are read back.
8. HSO/HACP can authorize, execute, audit and deny unauthorized jobs.
9. No control-plane or Action Ledger duplication exists.
10. Independent review and applicable GOV-01 approval are recorded.

## 14. Current implementation and evidence status (29 December 2026)

| Artifact/capability | State | Evidence boundary |
|---|---|---|
| Initial skills-only package | PACKAGED after private creation succeeds | Plugin Creator result + file inventory |
| Git source in HSMART repo | PROPOSED / PR OPEN if created | Exact branch/head and PR URL |
| HSMART capability manifest | DOCUMENTED | Schema/package validation only |
| HSO capability descriptor | DOCUMENTED / BLOCKED | Candidate descriptor only; not HSO eligibility |
| 9 skills (master + 8 specialists) | DOCUMENTED | Source files and package inventory; runtime usage not independently verified |
| 12 feature capability matrix | DOCUMENTED | Mapping and benchmark plan only |
| Blender renderer adapter | NOT_IMPLEMENTED | No renderer server bundled |
| Actual render output | NOT_RUN | No output claimed |
| Benchmark measurements | NOT_RUN | Thresholds are provisional only |
| HSO host activation | NOT_RUN | No named host invocation receipt |
| Independent review/acceptance | NOT_RUN | Must be done separately |
| Release/public distribution | NOT_AUTHORIZED | Private plugin creation is not public listing |

Update this section only with exact source revisions and evidence. Preserve failed runs and previous states.

## 15. Source and reference basis

- HSMART `docs/contracts/capability-manifest.schema.json` and `docs/contracts/uede-capability-descriptor.schema.json`.
- HSMART `docs/architecture/ECOSYSTEM-INTEGRATION.md` and `docs/architecture/UEDE-HSO-CAPABILITY-DISCOVERY.md`.
- HSO catalog contract and current repository registry: HSO remains the control plane; HSMART is currently classified as a related platform repository, not a child plugin source.
- Blender official release information and manual for the pinned Blender series; feature support must be checked against the exact engine build.
- Blender official manual: [Cycles caustics and rendering limitations](https://docs.blender.org/manual/en/5.3/render/cycles/object_settings/object_data.html), [EEVEE limitations](https://docs.blender.org/manual/en/latest/render/eevee/limitations/limitations.html), [normal mapping](https://docs.blender.org/manual/en/5.3/render/shader_nodes/displacement/normal_map.html), [displacement](https://docs.blender.org/manual/en/5.3/render/shader_nodes/displacement/displacement.html), [subsurface scattering](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/sss.html), [color management](https://docs.blender.org/manual/en/5.0/render/color_management/index.html).

## 16. Change log

- **2026-12-29 — v0.1.0-DRAFT:** Initial S3DM product definition; 12 capability mapping; master/specialist skill taxonomy; scene and render job schemas; HSO boundary; staged roadmap; provisional benchmark design. No runtime acceptance or production readiness implied.
