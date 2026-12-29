# S3DM — Smart 3D Modeling & Photorealistic Rendering Engine

**Package version:** 0.2.0  
**Lifecycle:** DRAFT / capability candidate  
**Initial renderer reference:** Blender 5.2 LTS (pin exact build per project)  
**Distribution:** private Plugin Creator package; not publicly listed  
**Runtime:** skills/specification-only; no renderer executable, MCP server or app is bundled.

## Purpose

S3DM translates a visual brief into a traceable 3D scene plan, physically based material specification, context-aware surface design, renderer-specific job contract, QA matrix and evidence-ready handoff.

## Realism Intelligence Framework

The expanded architecture organizes realism into four connected groups:

1. **Intrinsic / Object Reality:** geometry, topology, normals, bevels, thickness, displacement, PBR physics, texture maps and macro/meso/micro surface structure.
2. **Extrinsic / Environmental Reality:** direct/indirect lighting, GI, HDRI, soft/contact shadows, weather/context, camera/lens behavior, rendering and color management.
3. **Supporting / Detail Generation:** procedural noise, photogrammetry and texture authoring, UV/triplanar/UDIM/projection mapping, layered materials and weathering.
4. **Enabling / Engineering Infrastructure:** physical references, scan/property data, renderer/asset pipelines, texture data governance, calibration, QA and benchmarks.

See [`docs/S3DM-REALISM-INTELLIGENCE-FRAMEWORK.md`](docs/S3DM-REALISM-INTELLIGENCE-FRAMEWORK.md) and [`references/advanced-capability-matrix.md`](references/advanced-capability-matrix.md).

## Capability scope

**28 documented capabilities** = 12 initial visual capabilities (CAP-01–12) + 16 advanced capabilities (CAP-13–28). The advanced set adds material layering, photogrammetry/scanning, triplanar mapping, anisotropic shading, thin-film effects, weathering, dirt/dust, edge wear, water, SSS profiling, spectral optics, camera sensor simulation, reference matching, procedural instancing, AI material reconstruction and automated material QA.

The matrix records dependencies, failure modes and proposed fixtures. `DOCUMENTED` does not mean `IMPLEMENTED` or `VERIFIED`.

## Skill map

| Skill | Responsibility |
|---|---|
| `s3dm-master-workflow` | Intake, realism decomposition, capability routing and output contracts |
| `intrinsic-object-reality` | Geometry, topology, PBR properties, map semantics and microstructure |
| `extrinsic-environmental-reality` | Lighting, context-aware environment, camera/optics and render/color pipeline |
| `supporting-detail-generation` | Procedural texture, authoring/scanning, mapping and surface layering |
| `enabling-engineering-infrastructure` | Physical reference data, software pipeline, texture data and QA |
| `procedural-geometry-noise` | Deterministic procedural geometry, facades and instancing |
| `pbr-material-mapping` | PBR maps, UVs, normal and roughness semantics |
| `surface-displacement-water` | Bump/true displacement, wet roads and puddles |
| `optics-subsurface-caustics` | Refraction, caustics, transmission and SSS |
| `lighting-shadows-atmosphere` | Illumination, shadows and volumetrics |
| `emissive-color-management` | Emission, bloom/glare, ACES and AgX |
| `renderer-pipeline-integration` | Renderer selection, job contract, adapters and export |
| `scene-validation-benchmarking` | Fixtures, quality checks, reproducibility and evidence |

Total: 13 Agent Skills (one master, four framework skills and eight technical specialists).

## Quick start

1. Supply subject, visual references, scene scale, output, target renderer/version, hardware and quality budget.
2. Use `s3dm-master-workflow` to classify the request across the four realism groups.
3. Build a structured profile with [`schemas/s3dm-realism-profile.schema.json`](schemas/s3dm-realism-profile.schema.json).
4. Create a scene plan and render-job contract using the existing scene/render schemas.
5. Route to the smallest necessary group and specialist skills; record capability IDs, renderer limits and fallbacks.
6. Validate against the initial and advanced capability matrices and benchmark fixtures.
7. Execute only through a separately approved, implemented and verified renderer adapter.

## Critical limitations

- This package provides skills, specifications, schemas and package tests. It does not include a Blender renderer adapter, runtime, real scene generation, AI reconstruction model or visual QA runtime.
- No actual 3D render, `.blend` scene, execution receipt or benchmark result is claimed.
- Cycles and EEVEE do not have identical feature behavior.
- Normal maps are not displacement; roughness is not opacity; AO is not GI; SSS is not emission.
- ACES/ACEScg workflows and Blender AgX must be configured and reported separately.
- The HSO descriptor remains `BLOCKED`; no HSO host activation or dispatch permission is conferred.

## HSO and adjacent-domain boundary

HSO/HACP remains the only ecosystem control plane and Action Ledger owner. S3DM owns no global Action state, approval authority, credentials, deployment permission or autonomous merge/deploy capability. VIMPE remains the broader visual/media-production capability; S3DM is the specialist 3D modeling/rendering domain.

## Source and rights

The HSMART repository is Apache-2.0 licensed. External textures, HDRIs, models, scan data and fonts require source, license, version and digest records before use.
