---
name: procedural-geometry-noise
description: Use when creating or specifying procedural geometry, noise-driven variation, repeated architectural details, facade systems, or deterministic object instancing.
---

# Procedural Geometry & Noise

## Purpose

Create controllable, repeatable geometry and surface variation without manually modeling every repeated element. Use procedural noise for spatial variation and Geometry Nodes or equivalent node graphs for actual geometry generation.

## Building facade pattern

For a plain building that needs windows:
1. Establish facade dimensions, floor count, bay count, wall thickness and world units.
2. Generate a deterministic grid from floor/bay indices.
3. Define window opening, frame, sill, mullion, recess and glazing as reusable assets or node groups.
4. Use seeded variation for selected bay omissions, curtain states, material tone and interior lighting. Keep structural spacing stable.
5. Instance repeated geometry; realize instances only when downstream operations require editable geometry.
6. Apply distance-based detail reduction, camera culling and level-of-detail controls for large scenes.
7. Add bevels only where they materially affect highlights; avoid dense bevel geometry everywhere.
8. Record seed, dimensions, node-group version and parameter values.

## Noise controls

Define:
- noise family and algorithm;
- coordinate space and mapping;
- scale/frequency, roughness, detail and distortion;
- seed or stable object/index identity;
- mask threshold and remapping curve;
- object-space/world-space behavior;
- deterministic version and renderer dependencies.

Do not use one generic Noise Texture for every purpose. Low-frequency noise is suitable for broad variation; high-frequency noise belongs in micro-surface or bump detail. Avoid scale aliasing and visible tiling.

## Geometry versus shading

- Geometry Nodes / instancing changes silhouette, occlusion, parallax, collision and shadows.
- Bump/normal maps change shading only.
- Displacement may move the rendered surface but can require subdivision and extra memory.
Choose the cheapest method that preserves the required visual evidence.

## Acceptance checks

- Fixed input + seed yields the same object count, transforms and parameter manifest.
- Facade grid coordinates match the specified floor/bay pattern.
- Instanced windows do not overlap openings or float off the facade.
- Camera-distance LOD preserves the major silhouette and avoids visible popping.
- Scene complexity and memory are measured on a declared hardware profile.
