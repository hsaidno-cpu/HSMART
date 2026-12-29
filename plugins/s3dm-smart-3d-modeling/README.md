# S3DM — Smart 3D Modeling & Photorealistic Rendering Engine

**Package version:** 0.1.0  
**Lifecycle:** DRAFT / candidate  
**Initial production baseline:** Blender 5.2 LTS (pinned per project)  
**Distribution:** private Plugin Creator package; not publicly listed  
**Runtime:** skills-only; no renderer executable, MCP server or app is bundled.

## Purpose

S3DM is a specialist HSMART capability for translating a visual brief into a physically based 3D scene plan, procedural geometry/material workflow, renderer-specific implementation recipe, benchmark matrix and evidence-ready handoff.

## Twelve required visual capabilities

See [`references/capability-matrix.md`](references/capability-matrix.md) for the implementation mapping, limitations, dependencies and fixtures.

1. Procedural Noise
2. Normal Mapping
3. Roughness Map
4. Displacement
5. Refraction
6. Soft Shadows
7. Water Caustics
8. Subsurface Scattering
9. Planar Reflection
10. Volumetric Fog
11. Emissive Bloom
12. ACES Tone Mapping

## Skill map

| Skill | Responsibility |
|---|---|
| `s3dm-master-workflow` | Intake, capability decomposition and routing |
| `procedural-geometry-noise` | Deterministic procedural geometry and facade systems |
| `pbr-material-mapping` | Normal maps, roughness maps and PBR texture semantics |
| `surface-displacement-water` | Bump/true displacement, wet roads and puddles |
| `optics-subsurface-caustics` | Refraction, caustics and subsurface scattering |
| `lighting-shadows-atmosphere` | Soft shadows, light design and volumetrics |
| `emissive-color-management` | Emission, bloom/glare and ACES/AgX |
| `renderer-pipeline-integration` | Renderer selection, render-job contract and export |
| `scene-validation-benchmarking` | Benchmark fixtures, defect handling and acceptance evidence |

## Quick start

1. Invoke the master workflow and provide subject/reference, output format, scene scale, renderer/version, hardware, quality tier and budget.
2. Select specialist skills for the required effects.
3. Create a scene plan using [`schemas/s3dm-scene-plan.schema.json`](schemas/s3dm-scene-plan.schema.json).
4. Create a render-job contract using [`schemas/s3dm-render-job.schema.json`](schemas/s3dm-render-job.schema.json).
5. Validate against [`references/benchmark-protocol.md`](references/benchmark-protocol.md).
6. Execute only through a separately approved and verified renderer adapter.

## Critical limitations

- Installing this plugin does not install Blender or invoke a renderer.
- No S3DM Blender CLI/MCP adapter is included in this release.
- No actual 3D render, `.blend` scene, runtime receipt or benchmark result is claimed by package creation.
- EEVEE and Cycles do not have identical reflection, caustic, volume or path-tracing behavior.
- ACES is a display transform; it does not compensate for physically incorrect lighting/material values.
- A glowing rear lamp needs emission behind a translucent diffuser; SSS alone is not a light source.
- The HSO descriptor deliberately remains `BLOCKED` until source-repository reconciliation, a renderer adapter, exact host invocation, contract tests and independent review exist.

## HSO boundary

HSO/HACP remains the sole orchestration/control plane and Action Ledger owner. S3DM owns no global Action state, approval authority, credential store, deployment permission or autonomous merge/deploy capability. See [`references/hso-integration-boundary.md`](references/hso-integration-boundary.md).

## Source and rights

The HSMART repository is Apache-2.0 licensed. No third-party textures, HDRIs, models, fonts or proprietary renderer binaries are bundled in this package. Any future external asset must record source, license, version and SHA-256 before use.
