---
name: pbr-material-mapping
description: Use when specifying physically based materials, normal maps, roughness maps, UVs, texture channels, or material consistency across renderers.
---

# PBR Materials, Normal Maps & Roughness Maps

## Material model

Start from a declared PBR workflow and the target shader model. Record base color/albedo, metallic, roughness, normal, height/displacement, ambient occlusion (when used), alpha/transmission and emission as separate channels.

A material is not "realistic" because it has more maps. Each channel must represent a physical property at the intended scale.

## Normal mapping (S3DM-CAP-02)

- Use a tangent-space normal map unless the pipeline explicitly requires object/world space.
- Configure the image texture as `Non-Color` data.
- Match the UV set used to generate the tangent basis.
- Record OpenGL (+Y) or DirectX (-Y) green-channel convention; convert once at the adapter boundary if needed.
- Connect through the renderer's Normal Map node rather than treating RGB as base color.
- Tune strength conservatively. Excessive strength causes embossed-looking asphalt, broken highlights and inconsistent scale.
- Use bump for procedural height-to-normal effects when no baked normal map exists.

## Roughness map (S3DM-CAP-03)

- Treat the roughness map as linear scalar data (`Non-Color`).
- Define the channel (R/G/B/A), inversion, remapping curve and min/max range.
- A tire sidewall, tire tread, clear coat, painted body panel and wet asphalt should not share one constant roughness value by default.
- Layer roughness at macro, meso and micro scales. Avoid high-frequency noise that looks like glitter.
- Keep clearcoat/coat roughness separate when the target shader supports a layered coat lobe.

## Physical checks

- Verify texture dimensions, channel count, UV coverage, color-space metadata and missing tiles.
- Check seams on a normal-map test sphere and a grazing-light plane.
- Confirm material response under a neutral HDRI and a calibrated area light, not only under a stylized lighting setup.
- Record source image URI, license, file digest and texture-bake settings.

## Acceptance checks

- Normal-map orientation test has no inverted lighting across a known tangent-space fixture.
- Roughness regions map to the assigned materials and remain distinct under a fixed light/camera.
- No material map is accidentally gamma-decoded as sRGB color data.
- UV seams, stretching and channel packing are documented and measured.
