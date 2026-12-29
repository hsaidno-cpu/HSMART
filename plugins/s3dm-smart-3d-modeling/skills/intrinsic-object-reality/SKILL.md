---
name: intrinsic-object-reality
description: Use when specifying the physical reality of a 3D object, including geometry, topology, PBR material properties, texture-map semantics, thickness, displacement and surface microstructure.
---

# Intrinsic Object Reality

## Purpose

Define the object as a physically coherent asset before environment and camera effects are added. Follow S3DM-RIF-001 in `docs/S3DM-REALISM-INTELLIGENCE-FRAMEWORK.md`.

## Subskills

- **INTR-01 Geometry & Surface Anatomy:** primary/secondary/tertiary geometry, mesh topology, normals, bevel/chamfer, smooth shading, subdivision, thickness and geometric displacement.
- **INTR-02 Physical Material Properties:** base color/albedo, roughness, metallic, specular/IOR, normal/bump, height/displacement, transmission, SSS, coat, sheen, anisotropy, emission and alpha/opacity.
- **INTR-03 Texture Map System:** albedo, roughness, normal, height, displacement, metallic, AO, opacity, transmission, thickness, emission and coat channels.
- **INTR-04 Surface Microstructure:** pores, scratches, grain/direction, roughness variation, imperfections, edge wear, erosion, micro-cracks, dust, droplets, oxidation and corrosion.

## Procedure

1. Establish real-world dimensions, scale reference and unit system.
2. Resolve silhouette and structural features with geometry before choosing texture-map approximations.
3. Validate topology, shading normals, tangent basis, bevel scale, thickness and displacement method.
4. Define the target shader model and all material properties with physical meaning and ranges.
5. Build a channel register: map semantic, source, file, channel, bit depth, color space, UV set, tangent convention and digest.
6. Separate macro, meso and micro detail by physical scale and camera distance.
7. Identify which features require geometry versus normal/bump/height/displacement maps.
8. Generate a neutral material test under calibrated light before styling the final scene.

## Hard invariants

- Normal changes shading response; displacement changes surface shape. Do not claim one is the other.
- Roughness is not opacity or base-color brightness.
- AO does not replace GI.
- Do not bake scene shadows or reflections into base color for dynamically lit material.
- Treat data maps as non-color/linear data; use Blender `Non-Color` where applicable.
- Distinguish SSS/transmission from emission. A light source needs an emitter.
- Use measured IOR/thickness/scale where available; otherwise label assumptions.

## Acceptance checks

- Geometry dimensions and bevel/feature size match the declared scale.
- Topology and normals pass inspection; no unexplained cracks, inverted faces or smoothing artifacts.
- Each map has explicit semantic, UV, tangent convention, channel, bit depth and color-space metadata.
- Macro/meso/micro detail scales remain plausible at target camera distances and do not alias.
- Material response remains coherent under neutral HDRI and calibrated area-light tests.
- Unknown physical values remain `TBD`; do not fabricate measurements.
