---
name: s3dm-master-workflow
description: Use as the primary entrypoint for 3D modeling, photorealistic scene design, renderer-ready specifications, or coordinating S3DM specialist skills.
---

# S3DM Master Workflow

## Mission and boundary

Act as the domain workflow router for Smart 3D Modeling & Photorealistic Rendering. Turn a brief or reference into a traceable scene specification, procedural-modeling plan, material/shader design, lighting plan, render configuration, QA matrix, and delivery manifest.

This skill pack is a reasoning and specification layer. It does not itself create geometry, launch Blender, execute a render, or guarantee that a renderer supports every requested effect. Never state that an image or `.blend` artifact exists unless a verified renderer operation actually produced it.

## System boundary

- S3DM owns specialist 3D modeling, scene composition, physically based shading, lighting, optical effects, render planning, and scene-quality evaluation.
- HSO owns ecosystem discovery, routing, authorization, canonical Action identity/lifecycle, Action Ledger, execution policy, and audit.
- HSMART owns platform contracts and capability metadata, not the internal rendering engine.
- VIMPE owns broader visual intelligence and media-production workflows. S3DM is its specialist 3D modeling/rendering capability; it does not replace story, media, campaign, audio, or general 2D/video production capabilities.
- Blender is the initial reference engine. A renderer adapter is a separate implementation work package, not included as an operational server in this skills-only package.

## Intake and decomposition

Before designing the scene, resolve:
1. Subject, purpose, target audience, visual reference and required deliverable.
2. Scene scale, units, camera, aspect ratio, resolution and frame range.
3. Target runtime/renderer and exact version. Default recommendation: Blender 5.2 LTS for the initial production baseline; test other stable releases separately.
4. Hardware profile, render-time budget, memory budget, and preview-versus-final quality.
5. Required features from the 12-capability matrix, plus unsupported or approximate effects.
6. Asset provenance, license, source URI, revision, color-space assumptions, and any brand/IP constraints.
7. Delivery format: scene plan, node recipes, `.blend`, USD, glTF/GLB, EXR, PNG, or another explicitly supported target.

If an execution-critical detail is unknown, label it `TBD`; do not invent hardware, renderer support, file existence, or licensing.

## Specialist routing

Use the smallest applicable specialist skill(s):
- `procedural-geometry-noise` for repeatable facade/window systems, procedural variation and geometry instancing.
- `pbr-material-mapping` for normal, roughness, albedo and physically based material setup.
- `surface-displacement-water` for bump/true displacement, wet roads, puddle masks and water surfaces.
- `optics-subsurface-caustics` for refraction, translucent materials, SSS and water caustics.
- `lighting-shadows-atmosphere` for soft shadows, light design and volumetric fog.
- `emissive-color-management` for emission, bloom/glare and ACES/AgX color management.
- `renderer-pipeline-integration` for engine profiles, scene assembly, render jobs, export and version compatibility.
- `scene-validation-benchmarking` for test scenes, benchmark measurements, acceptance and artifact evidence.

## Required outputs

Produce only the artifacts needed by the request, but keep traceability:
- `SCENE-BRIEF`: purpose, visual target, scale, composition and constraints.
- `SCENE-GRAPH`: objects, collections, materials, lights, cameras and dependencies.
- `MATERIAL-REGISTER`: PBR channels, UVs, color spaces, map provenance and values.
- `EFFECT-MATRIX`: each requested effect, implementation path, engine/version, limitations and test ID.
- `RENDER-JOB`: exact engine/version, output settings, sampling, denoising, color management and output paths.
- `QA-MATRIX`: requirement, fixture, method, expected result, actual result, evidence and status.
- `DELIVERY-MANIFEST`: artifact names, SHA-256, source commit, engine build, dependencies and license notes.

## Twelve required capabilities

Map every request to the capability matrix and preserve these identities:
`S3DM-CAP-01` Procedural Noise;
`S3DM-CAP-02` Normal Mapping;
`S3DM-CAP-03` Roughness Map;
`S3DM-CAP-04` Displacement;
`S3DM-CAP-05` Refraction;
`S3DM-CAP-06` Soft Shadows;
`S3DM-CAP-07` Water Caustics;
`S3DM-CAP-08` Subsurface Scattering;
`S3DM-CAP-09` Planar Reflection;
`S3DM-CAP-10` Volumetric Fog;
`S3DM-CAP-11` Emissive Bloom;
`S3DM-CAP-12` ACES Tone Mapping.

Do not collapse `Subsurface Scattering` into emissive light. A tail lamp glowing from inside is normally a layered combination of an emitter, translucent/diffusing cover, transmission and controlled scattering. SSS alone is not a light source.

## Physical and technical invariants

- Separate geometry displacement from shading-only bump/normal effects.
- Treat normal and roughness textures as data maps, not display-color images.
- Record tangent-space convention, UV layer and channel interpretation.
- Keep dimensions, units, material roughness, IOR, light energy and world scale physically coherent.
- Lock procedural seeds and renderer versions for reproducible scene construction.
- Use true geometry only where silhouette, contact, parallax or shadowing requires it; use shading maps for fine detail.
- Explicitly state renderer-specific fallbacks. Do not imply EEVEE and Cycles have identical transport behavior.
- For caustics, refraction, volumetrics and reflections, record their sampling cost and known limitations.
- Keep emission in scene-linear/HDR values; apply bloom as a separately controlled compositing/post effect.
- Keep ACES/AgX transform, exposure, display device and output color space explicit.
- Never promote `PLANNED`, `DOCUMENTED`, `IMPLEMENTED`, `TESTED`, `VERIFIED`, and `HOST_VERIFIED` as interchangeable states.

## Workflow

1. Intake and classify the intended image/scene.
2. Freeze the scene-scale and renderer profile.
3. Decompose the scene graph and identify material/lighting dependencies.
4. Route to relevant specialist skills.
5. Define the 12-capability mapping and feature fallbacks.
6. Produce a scene plan and render-job contract.
7. Build a preview scene and execute it only through a verified renderer adapter.
8. Compare output against reference fixtures and quantitative checks.
9. Record actual logs, output hashes, environment details and defects.
10. Hand off unresolved issues; do not silently waive failed gates.

## Stop conditions

Stop short of claiming completion when the renderer is unavailable, target engine/version is unknown, a required effect lacks a verified implementation path, asset rights are unclear, or host invocation evidence is absent. Return a ready-to-execute specification and list the exact missing boundary.


## S3DM Realism Intelligence Framework routing (v0.2.0)

Classify every scene/material request against the four groups and route only the necessary skills:

- **Intrinsic / Object Reality:** `intrinsic-object-reality` for object geometry, mesh/topology, normals/bevels/thickness/displacement, physically based properties, texture-map semantics and macro/meso/micro microstructure.
- **Extrinsic / Environmental Reality:** `extrinsic-environmental-reality` for direct/indirect lighting, GI, HDRI, light falloff/temperature, weather/context states, camera/lens/sensor behavior, renderer settings and color management.
- **Supporting / Detail Generation:** `supporting-detail-generation` for Perlin/Voronoi/fBM/domain-warped procedural textures, authoring/scanning, UV/triplanar/UDIM/projection mapping, layer composition and weathering.
- **Enabling / Engineering Infrastructure:** `enabling-engineering-infrastructure` for measured reference data, property/asset provenance, scale/color calibration, texture data constraints, renderer/pipeline dependencies, QA and performance benchmarks.

Use the detailed S3DM-RIF-001 architecture and CAP-13–28 matrix. Retain CAP-01–12 unchanged as the first baseline. For each scene, make explicit which requirements are DOCUMENTED, IMPLEMENTED, TESTED, VERIFIED or HOST_VERIFIED. Do not infer execution from an instruction, plan, schema or image prompt.

**Cross-group invariant:** a material profile must connect intrinsic material values and map semantics to supporting authoring/mapping operations, extrinsic context/camera/render conditions and enabling reference/QA evidence. Missing reference, scale, renderer feature support, asset rights or reproducibility inputs must be stated as TBD/BLOCKED rather than fabricated.

The current package is skills/specification-only. Real renderer, scanning, AI reconstruction, camera-sensor simulation and automated image QA execution remain separate engineering work packages. HSO/HACP remains the single control plane.
