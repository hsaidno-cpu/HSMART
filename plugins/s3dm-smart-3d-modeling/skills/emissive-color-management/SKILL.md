---
name: emissive-color-management
description: Use when designing emissive lamps/signage, bloom/glare post-processing, exposure, HDR output, ACES tone mapping or color-managed delivery.
---

# Emissive Effects, Bloom & Color Management

## Emissive bloom (S3DM-CAP-11)

Emission is radiance from a surface; bloom/glare is a post-process or compositor response around bright pixels. Do not conflate them.

- Set emission in scene-linear/HDR values.
- Keep physical lamp geometry and practical light contribution separate from the emissive visible surface.
- Apply a controlled glare/bloom node or equivalent compositor stage.
- Specify threshold, knee, radius/quality, intensity, clamp and compositing mode.
- Preserve a non-bloom render pass for debugging and downstream compositing.
- Avoid bloom that erases text, clips highlights or makes every bright material glow.

## ACES tone mapping (S3DM-CAP-12)

The user-requested ACES mapping is a display/view transform, not a substitute for exposure, correct lighting or proper material energy.

- Record OCIO configuration, ACES version, display device, view transform, look, exposure, gamma and output color space.
- Choose ACES 1.3 as the initial reproducibility target when supported by the locked Blender build; compare to AgX as a separate approved look. Do not silently mix transforms across outputs.
- Keep render intermediates scene-linear (for example, OpenEXR) and apply a display transform for the intended output.
- Include color-chart and highlight-rolloff fixtures.
- Do not claim color fidelity without a declared display/viewing condition.

## Acceptance checks

- Emission values remain scene-linear and separate from bloom intensity.
- Bloom threshold and radius are reproducible.
- ACES configuration is explicit and locked by version.
- Output files embed or accompany color-space/view-transform metadata.
- Color-chart error and highlight clipping are measured against an agreed reference.
