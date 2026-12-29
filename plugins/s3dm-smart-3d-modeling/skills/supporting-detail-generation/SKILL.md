---
name: supporting-detail-generation
description: Use when generating, authoring, scanning, projecting, layering or weathering textures and materials for realistic 3D assets.
---

# Supporting Detail Generation

## Purpose

Provide methods that create and enrich object detail while preserving the physical semantics defined by `intrinsic-object-reality`.

## Subskills

- **SUP-01 Procedural Texture Generation:** Perlin-style noise, Voronoi/cellular, fBM, Musgrave-style fractals, wave textures, domain warping, seeded random distribution and layered noise.
- **SUP-02 Texture Authoring & Material Creation:** procedural and hand-painted maps, photogrammetry/scanning, PBR conversion, blending, layer-based painting, decals, baking, masks and channel packing.
- **SUP-03 Advanced Mapping:** UV, triplanar, box/cubic, spherical, cylindrical, world/object coordinates, UDIM and projection mapping.
- **SUP-04 Surface Layering & Weathering:** primary material, coatings, dust, dirt, moisture, rust, corrosion, paint damage, biological growth and wear.

## Procedure

1. Select the correct algorithm family from the target physical structure; do not reuse generic noise for every material.
2. Declare coordinate space, scale/frequency, octave behavior, distortion, seed, remapping and output channel.
3. Prefer measured scans/photogrammetry where trustworthy, licensed and calibrated; otherwise label procedural approximations.
4. Validate UV coverage, seams, overlaps, stretch, texel density and tangent continuity.
5. Use triplanar/projection methods only where their blending and axis-transition artifacts are controlled.
6. Build material layers with separate masks, blending behavior, physical interpretation, provenance and reproducible parameters.
7. Derive weathering from plausible exposure, gravity, contact, water flow, shelter and surface curvature rather than unbounded randomness.
8. Bake maps only with a declared bake engine, cage, ray distance, bit depth, color space and source revision.

## Algorithm rule

Use implementation-neutral algorithm contracts. Blender's Musgrave node changed over time; specify a Musgrave-style multi-octave/fBM behavior and parameters rather than depending on a historical node label.

## Acceptance checks

- Fixed input and seed reproduce equivalent procedural maps and masks.
- Pattern scale, repetition and direction match material scale and camera distance.
- UV/triplanar/projection seams and axis transitions are measured and visually inspected.
- Layer masks and outputs preserve material semantics; no lighting/shadows accidentally baked into albedo.
- Scan/photo assets have provenance, rights, capture conditions, calibration and digest.
- Weathering distribution has a plausible causal rule and does not float, repeat obviously or apply uniformly without reason.
