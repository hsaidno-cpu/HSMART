---
name: extrinsic-environmental-reality
description: Use when scene appearance depends on illumination, weather, environmental conditions, camera/lens behavior, renderer settings or color management.
---

# Extrinsic Environmental Reality

## Purpose

Specify the conditions outside the object that govern how intrinsic material and geometry are observed. Refer to S3DM-RIF-001.

## Subskills

- **EXT-01 Lighting & Illumination:** direct/indirect lighting, GI, area lights, HDRI, soft/contact shadows, ambient contribution, light bounces, falloff, color temperature and caustics.
- **EXT-02 Context-Aware Environment:** rain, humidity, dust, snow/ice, heat, wind, fog, pollution, sunlight/UV and oxidation effects.
- **EXT-03 Camera & Optics:** focal length, aperture, DOF, focus distance, perspective/lens distortion, chromatic aberration, exposure, shutter, motion blur, sensor response and vignetting.
- **EXT-04 Render & Color Pipeline:** path/ray tracing, sampling, adaptive sampling, denoising, reflections, refraction, shadows, volumes, GI, tone mapping, HDR, grading and compositing.

## Procedure

1. Pin renderer, exact version/build, scene units, output dimensions and quality tier.
2. Define illumination sources with size, distance, energy/units, color temperature, world contribution and bounce settings.
3. Define environmental state separately from stable material identity.
4. For context-responsive material, use reproducible masks/layers and explicit state inputs (e.g. dry, humid, raining, pooled, dusty, snow-covered).
5. Define camera/lens parameters and record which optical artifacts are intentional.
6. Choose engine-supported render methods and list approximation/fallback behavior for every unsupported effect.
7. Set color pipeline explicitly: working space, OCIO config, view/display transform, exposure and output color space.
8. Benchmark sampling/noise and runtime separately from material correctness.

## Hard invariants

- Larger apparent area-light size generally softens shadows; scene scale and distance still matter.
- Same material can produce different appearance under different environments; do not "fix" environment mismatch by destructively altering albedo.
- Context-aware states must be deterministic from declared state/seed and must not silently overwrite base material identity.
- ACES/ACEScg and AgX are separate configurations; never label them interchangeable.
- Higher sampling reduces stochastic noise only; it does not correct physically wrong inputs.
- Record renderer-specific limits; do not imply Cycles/EEVEE parity.

## Acceptance checks

- Lighting setup is physically coherent with the declared scale and has traceable settings.
- Every context state can be reproduced from its parameters and seed.
- Camera settings match the visual reference or explicit creative brief.
- Render job pins engine/build, hardware, samples, denoiser and color configuration.
- Color chart/highlight/neutral reference test passes its declared tolerance.
- Approximate or unsupported effects are labelled, not presented as verified physical simulation.
