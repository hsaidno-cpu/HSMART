---
name: surface-displacement-water
description: Use when specifying physical surface relief, displacement, wet surfaces, asphalt cracks, puddle masks, rainwater or water-surface geometry.
---

# Surface Displacement & Water

## Displacement (S3DM-CAP-04)

Distinguish three paths:
- Bump/normal: shading-only; efficient for fine cracks, pores and grain.
- True displacement: changes the rendered surface; requires adequate tessellation/subdivision and memory.
- Geometry displacement: changes mesh geometry before rendering and may be needed for collision, silhouette or downstream geometry operations.

Use world units. Define height source, midlevel, scale, direction, subdivision policy and bounds. Never feed arbitrary 8-bit color into displacement without validating data range and color space.

## Wet asphalt construction

1. Build the road base from physically scaled asphalt material.
2. Create a puddle/wetness mask from drainage, depressions, roughness variation or art-directed masks.
3. Lower roughness in wet patches; keep dry/wet transitions broken and spatially plausible.
4. Add micro-normal detail to road grain and cracks.
5. Use height/displacement for only those cracks, potholes or pooled water edges that affect silhouette or reflection.
6. Add puddle surfaces with explicit depth/thickness where necessary.
7. Reflect environment lighting and emissive signage; avoid uniform mirror-like wetness.

## Water surface

Define water IOR, absorption/tint, surface roughness, thickness/depth, wave scale and boundary behavior. Separate geometric ripples from micro-normal detail. Use physically consistent scene scale so refraction and depth effects behave plausibly.

## Acceptance checks

- Height-to-world-unit conversion is explicit.
- Bump-only mode is never reported as true geometric displacement.
- Wetness masks are spatially coherent and do not turn the entire road into a mirror.
- Puddle surfaces do not z-fight or float.
- Displacement memory/time cost is measured with a fixed subdivision level.
