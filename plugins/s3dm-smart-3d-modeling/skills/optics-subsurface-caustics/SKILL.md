---
name: optics-subsurface-caustics
description: Use when specifying glass/water refraction, transparent materials, water caustics, translucent plastics, or subsurface scattering.
---

# Optics, Refraction, Caustics & Subsurface Scattering

## Refraction (S3DM-CAP-05)

Define index of refraction, transmission, thickness, absorption, roughness and ray/path depth. For ordinary liquid water, use an initial IOR reference near 1.333 and validate against the target renderer and scene scale. Rain droplets need curved geometry, correct normals and a background/lighting setup that makes bending observable.

Use a physically based glass/transmission shader. Distinguish thin-wall approximations from closed-volume geometry. Record whether the renderer actually traces refracted rays or uses a screen-space approximation.

## Water caustics (S3DM-CAP-07)

Caustics are focused light patterns caused by reflection/refraction. The path requires:
- a light source with sufficient energy and angular extent;
- a refractive/reflective caster with smooth normals;
- a receiving surface;
- correct scene scale and light path settings;
- renderer-specific caustic support and quality/sampling controls.

In Blender Cycles, investigate the supported shadow-caustic/MNEE path. It is an approximation with limitations: do not promise arbitrary reflective caustics, caustics outside shadows, or physically exact results for rough/curved multi-interface objects. EEVEE and other renderers need separate capability mapping.

## Subsurface scattering (S3DM-CAP-08)

SSS models light entering a translucent material, scattering internally and exiting nearby. Specify material radius/scale, color, thickness, geometry closure and sampling.

Important semantic correction: a rear lamp glowing from inside is not produced by SSS alone. It normally needs an emission source behind a translucent/diffusing cover, transmission and possibly a small scattering contribution. SSS is useful for waxy/translucent plastic, skin, wax, milk or similar materials.

## Acceptance checks

- Refraction follows the declared IOR and a controlled Snell-law fixture.
- Transparency and thickness are tested for both front and back surfaces.
- Caustics have a declared caster, receiver, light, renderer and approximation note.
- SSS remains distinct from emission and transmission.
- Noise/fireflies, sample counts and render cost are recorded.
