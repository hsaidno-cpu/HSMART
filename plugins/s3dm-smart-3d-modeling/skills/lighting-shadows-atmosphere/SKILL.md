---
name: lighting-shadows-atmosphere
description: Use when designing physically plausible area lighting, soft shadows, lighting rigs, volumetric fog, beams, atmospheric depth or scene exposure.
---

# Lighting, Soft Shadows & Atmosphere

## Soft shadows (S3DM-CAP-06)

Shadow softness is primarily controlled by the apparent angular size/shape of the light source and its distance from the occluder, with renderer sampling and shadow-map/ray-tracing quality affecting artifacts.

- Prefer calibrated area lights for broad penumbrae.
- Define light size, power, color temperature, distance, orientation and exposure.
- Use realistic contact/grounding and avoid overly blurred contact shadows.
- Test shadow penumbra width against a controlled geometry/light setup.
- In real-time renderers, document shadow-map resolution, bias and ray-tracing limits.

## Volumetric fog (S3DM-CAP-10)

Use a volume region with declared bounds, density/extinction, anisotropy/phase function and scattering tint. Place lights so beams are visible but do not wash out the scene. Maintain coherent world units; density values are meaningless without scene scale.

Distinguish volumetric scattering from a flat transparent overlay. Check fog interaction with camera, reflections and refraction; engine behavior may differ.

## Lighting workflow

1. Lock a neutral exposure and scene-linear working space.
2. Establish key/fill/rim or an HDRI plus practical sources.
3. Match real-world source size and intensity where reference photography exists.
4. Tune shadow softness before using post blur.
5. Add atmosphere only after base light balance.
6. Recheck material roughness, glass and emissive elements under the final lighting.

## Acceptance checks

- Soft-shadow penumbra changes predictably with source size.
- Volumetric transmission is compared with a fixed density/path-length test.
- Fog does not create unexplained clipping or excessive contrast loss.
- Renderer limitations for volume/reflection/refraction are recorded.
