# S3DM Realism Intelligence Framework

**Document ID:** S3DM-RIF-001  
**Framework version:** 0.2.0-DRAFT  
**Status:** DOCUMENTED / NOT IMPLEMENTED AS A RENDERER  
**Parent capability:** S3DM — Smart 3D Modeling & Photorealistic Rendering Engine

## 1. Purpose and doctrine

S3DM Realism Intelligence Framework (RIF) defines a four-group model for producing physically plausible, visually credible and reproducible 3D assets and scenes. It is a product taxonomy and engineering contract, not a claim that every effect is implemented in the current skills-only package.

**Realism is a consistency problem.** Geometry, material physics, texture data, lighting, environment, camera, rendering and validation must agree at the same real-world scale and under a declared renderer configuration. More polygons, 16K maps, noise nodes or cinematic effects do not rescue physically inconsistent inputs.

The four groups are:

1. **Intrinsic — Object Reality:** properties attached to the object: geometry, topology, material physics, texture channels and surface microstructure.
2. **Extrinsic — Environmental Reality:** conditions outside the object that determine how it is seen: illumination, weather/environment, camera/optics, renderer and color management.
3. **Supporting — Detail Generation:** methods that create, author, map, layer and weather surface details.
4. **Enabling — Engineering Infrastructure:** reference data, engines, asset/data management, calibration, validation and performance evidence.

The classification is S3DM's operational architecture. It is not represented as a universal industry taxonomy.

## 2. Intrinsic elements — Object Reality

### 2.1 Geometric structure and surface anatomy

| Element | Responsibility | Engineering rule |
|---|---|---|
| Primary geometry | Main volume and silhouette | Match dimensions, scale and silhouette before surface dressing. |
| Secondary geometry | Panels, joints, recesses, frames and seams | Model features that affect silhouette, contact, parallax or shadows as geometry. |
| Tertiary geometry | Pores, fine cracks, scratches and tiny relief | Use geometry only when the camera, silhouette or light transport requires it; otherwise use shading data. |
| Mesh topology | Vertex, edge and face structure | Validate manifoldness, normals, density and deformation suitability. |
| Surface normals | Surface orientation for shading | Preserve consistent normals and tangent basis; distinguish geometric from shading normals. |
| Bevel/chamfer | Rounded edge transitions | Add realistic radii where highlights reveal sharp manufactured edges. |
| Smooth shading | Normal interpolation | Do not use smoothing to conceal invalid topology or incorrect hard edges. |
| Subdivision | Curvature and tessellation | Control level from silhouette needs, displacement and resource limits. |
| Surface thickness | Physical thickness | Required for many transmission, refraction and subsurface workflows. |
| Geometric displacement | Actual surface/mesh change | Record height units, tessellation, subdivision and whether displacement is true geometry or shader-level. |

**Principle:** do not try to solve every physical detail with texture maps. A wooden table with infinitely sharp edges looks computer-generated; a small, correctly scaled bevel creates a believable highlight transition.

### 2.2 Physical material properties

Represent the material with a declared shader model and explicit property semantics:

- Base Color / Albedo: diffuse or base reflectance color, not a baked lighting/reflection image for a dynamically lit material.
- Roughness: microfacet-lobe distribution; not opacity or a direct brightness control.
- Metallic: conductor/dielectric material classification within the selected PBR model.
- Specular / IOR: reflection and dielectric optical response; store units/convention and source where known.
- Normal and bump: shading orientation/relief cues; neither is automatically true geometry displacement.
- Height / displacement: scalar height data and the chosen geometric or renderer-specific displacement method.
- Transmission: light passing through a material, including declared IOR, thickness and absorption assumptions.
- Subsurface Scattering: light transport beneath/within a translucent surface; not an emissive source.
- Coat / Clearcoat: additional coating reflection lobe where supported.
- Sheen: response of fibrous or cloth-like surfaces.
- Anisotropy: direction-dependent reflection, e.g. brushed metal.
- Emission: radiance emitted by the surface; keep values in scene-linear/HDR context.
- Alpha / Opacity: coverage or transparency mask, not roughness.

Blender Principled BSDF is a useful integrated reference shader, but the S3DM material contract remains renderer-neutral and records renderer-specific mapping and unsupported lobes.

### 2.3 Texture mapping system and channel semantics

| Map | Meaning | Common use |
|---|---|---|
| Albedo/Base Color | Base reflectance color | Concrete, paint, asphalt |
| Roughness | Microfacet roughness | Tire, dull paint, wet/dry patches |
| Normal | Shading normal perturbation | Asphalt grain, pores |
| Height | Scalar surface height | Stone relief |
| Displacement | Actual rendered/geometric surface offset | Large cracks and relief |
| Metallic | Metallic mask/value | Steel, aluminium |
| Ambient Occlusion | Local occlusion approximation | Contact creases and small cavities |
| Opacity | Coverage/transparency | Leaves, mesh fencing |
| Transmission | Transmission control/data | Glass and water |
| Thickness | Thickness estimate/data | Leaves and translucent skin-like surfaces |
| Emission | Emitted radiance/color | Lamps and displays |
| Coat | Additional coating response | Vehicle clear coat/varnish |

Semantic invariants:
- Normal maps perturb lighting response; displacement changes surface geometry. They are not interchangeable.
- Roughness is not opacity.
- AO is not a substitute for global illumination or physically traced indirect light.
- Base Color should not contain baked shadows or reflections when the scene will be dynamically relit.
- Normal, roughness, metallic, height, displacement, AO, thickness and similar data channels must use an appropriate non-color/linear interpretation. In Blender this commonly means `Non-Color`; exact texture and color-management handling must be recorded per channel.
- Record tangent-space convention (OpenGL/DirectX), UV set, channel packing, bit depth, units, color space and source provenance.

### 2.4 Surface microstructure

Surface detail should represent plausible material formation and wear rather than arbitrary noise. Relevant features include micro-pores, fine scratches, grain and grain direction, roughness variation, imperfections, edge wear, erosion, micro-cracks, dust, droplets, oxidation and corrosion.

Use three linked spatial frequencies:

- **Macro:** large cracks, panels, joints, deformations and broad stains.
- **Meso:** chipped paint, water stains, dirt, scratches and local weathering.
- **Micro:** pores, fibres, grains, fine scratches and sub-pixel reflectance variation.

All three require scale calibration against real object dimensions and camera distance. Avoid high-frequency noise that aliases or reads as glitter.

## 3. Extrinsic elements — Environmental Reality

### 3.1 Lighting and illumination

Support direct and indirect lighting, global illumination, area lights, HDRI/world illumination, soft and contact shadows, ambient contribution, repeated light bounces, physically plausible falloff, color temperature and caustics.

The apparent size and distance of an area source affect penumbra softness. Record source size, intensity/units, color temperature, scene scale, bounce configuration, sampling and renderer limitations. Caustics are path-, geometry-, lighting- and renderer-dependent.

### 3.2 Environmental and weather context

Environmental states can include rain, humidity, dust, snow/ice, heat, wind, fog, pollution, sunlight/UV exposure and oxidation. S3DM should express these as context variables and controlled material/scene layers, not as arbitrary changes to base-color values.

**Context-Aware Material System (CAMS):** a material has a stable material identity and a set of context-responsive layers/parameters. Example states for the same asphalt material: dry, humid, recently rained, actively rained on, pooled water, dusty and frozen. A context profile may alter wetness masks, roughness, water-film thickness, droplets, puddles, dirt adhesion, snow cover and lighting/environment response. Each transition must be reversible or reproducible from declared input state and seed.

### 3.3 Camera and optical characteristics

Model focal length, aperture, depth of field, focus distance, perspective, lens distortion, chromatic aberration, exposure, shutter speed, motion blur, sensor response and vignetting. These parameters affect perceived scale, sharpness, contrast and texture visibility. Avoid adding optical artifacts by default; use only when supported by the target image/camera reference.

### 3.4 Rendering and color management

Render profiles may include path tracing, ray tracing, sampling, adaptive sampling, denoising, reflections, refraction, shadows, volumes, global illumination, tone mapping, HDR output, grading and compositing.

Higher sample counts can reduce stochastic noise; they cannot fix wrong geometry, material values, light or camera. Benchmark quality and cost separately.

**ACES and AgX are not synonyms.** Record the OCIO configuration, working space, display/view transform, exposure, output color space and metadata. ACES workflows may use ACEScg as a scene-linear working space with a specific ACES view/output transform. AgX is a separate Blender view transform. Neither is a texture map or a substitute for physically correct scene setup.

## 4. Supporting elements — Detail Generation

### 4.1 Procedural texture generation

Support algorithm families and declared behaviors rather than relying on one node name: Perlin-style gradient noise, Voronoi/cellular distance fields, fractal Brownian motion (fBM), Musgrave-style multi-octave fractals, wave patterns, domain warping, cellular structures, seeded random distributions and layered noise.

Every procedural definition records algorithm family, coordinate space, frequency/scale, octaves, lacunarity/persistence where applicable, distortion, seed, remapping, output channel, version and anti-aliasing strategy. Blender's historical Musgrave node naming/implementation has changed; contract on algorithm and parameters rather than a specific node label.

### 4.2 Texture authoring and material creation

Support procedural authoring, hand-painted maps, photogrammetry/material scanning, PBR conversion, layer-based painting, material blending, decals, texture baking, mask generation and multi-channel packing. External tools may include Blender, Material Maker, Krita, Substance 3D Painter and Materialize; integration is optional and not implied by documentation.

### 4.3 Advanced mapping

Support UV, triplanar, box, cubic, spherical, cylindrical, world-coordinate, object-coordinate, UDIM and projection mapping. UV workflows must validate seam placement, overlap, stretch, texel density and tangent continuity. Triplanar projection is useful where UV seams are expensive, but can create blending or axis-transition artifacts.

### 4.4 Surface layering and weathering

A material can compose primary material, secondary coating, dust, dirt, moisture, rust, corrosion, paint damage, biological growth and surface wear. Each layer declares mask, blend/coverage behavior, physical meaning, coordinate frame, parameters, source and procedural seed. Weathering should respond to plausible geometry, gravity, exposure, water flow, contact, shelter and material—not uniform random noise.

## 5. Enabling elements — Engineering Infrastructure

### 5.1 Reference and physical data

Use real-world material references, property databases, photogrammetry datasets, surface scans, PBR libraries, measured scale, roughness references, IOR data, geological/architectural surfaces and color/lighting calibration. Each source needs provenance, rights/license, scale, capture conditions, color space, calibration and confidence. A visually interesting noise pattern is not evidence of physical realism.

### 5.2 Software and rendering infrastructure

The architecture may compose modeling, shader, procedural geometry, texture-generation, material-authoring, rendering, compositing, asset-management, scene-pipeline, render-queue, adapter and automation API components. Blender is the initial reference engine; alternative engines are pluggable through explicit adapters and compatibility matrices. The current S3DM plugin is skills/specification only and does not bundle or operate these engines.

### 5.3 Texture data management

Track resolution, texel density, compression, mipmaps, bit depth, format (e.g. EXR, PNG, TIFF), color space, channel packing, UV validation, provenance and version. Treat data textures separately from display-color textures. Store SHA-256 and source/transform metadata when assets are staged.

### 5.4 Quality assurance and validation

Validate material accuracy, texture resolution, UV stretching, normal/tangent correctness, roughness consistency, scale, lighting compatibility, renderer compatibility, color accuracy, reproducibility, visual defects and performance. A rendered image is not by itself proof that the underlying asset or material is correct.

A QA record includes requirement ID, fixture, reference, pinned engine/build, hardware, expected/actual, metric, threshold source, artifacts, logs, digests, defect status and evaluator. Distinguish DOCUMENTED, IMPLEMENTED, TESTED, VERIFIED and HOST_VERIFIED.

## 6. Advanced capability extension — S3DM-CAP-13 through S3DM-CAP-28

The original 12 capabilities remain the initial visual-effects baseline. This extension adds 16 advanced capabilities, for a total documented scope of 28. Full engineering mapping is in `references/advanced-capability-matrix.md`.

13. Advanced Procedural Material Layering.
14. Photogrammetry & Material Scanning.
15. Triplanar & Seamless Mapping.
16. Microfacet & Anisotropic Shading.
17. Thin-Film Interference.
18. Weathering Simulation.
19. Dirt & Dust Accumulation.
20. Edge Wear & Surface Damage.
21. Realistic Water System.
22. Subsurface Material Profiling.
23. Spectral / Advanced Optical Effects.
24. Camera Sensor Simulation.
25. Material Reference Matching.
26. Procedural Asset Instancing.
27. AI Material Reconstruction.
28. Automated Material QA.

These are documented requirements and staged R&D targets, not claims that the current plugin executes them.

## 7. End-to-end wet-asphalt reference workflow

1. Establish road dimensions, world units and surface profile from a reference.
2. Model macro aggregate, joints, potholes and major cracks where silhouette/contact/shadow require geometry.
3. Create base color with measured/albedo-consistent variation; do not bake lighting.
4. Generate tangent-space normal for grain and smaller cracks using validated UVs and tangent convention.
5. Define a roughness field for dry, damp, wet and coated regions.
6. Generate puddle/wetness masks from geometry and context, not random uncorrelated blobs.
7. Add a water layer with declared IOR, thickness, absorption and coverage.
8. Use displacement only where actual height and silhouette/parallax require it.
9. Add rain droplets, streaking, dust/dirt accumulation and local edge wear as separate layers.
10. Set city/night lighting, area-source size, environment reflections and camera profile.
11. Render with a pinned engine, version, sampling and ACES or AgX configuration.
12. Compare against a calibrated reference and record image/asset digest, scene manifest, logs, QA and defects.

Darkening the Base Color is not a physically sufficient wet-asphalt model. A water film changes interface reflection, roughness, transmission and highlight structure.

## 8. Quality model

Use the following conceptual decomposition:

`R = f(G, M, T, L, E, C, Q)`

where G = geometry accuracy, M = material physics, T = texture fidelity, L = lighting accuracy, E = environmental consistency, C = camera/color management and Q = rendering quality/validation. This is an organizational model, not a physical equation, measured score or claim of linear weighting.

A result should be called **verified photorealistic output** only when physical plausibility, visual credibility and reproducibility are supported by the declared validation evidence. A cinematic look alone is not acceptance.

## 9. Implementation order

| Phase | Focus | Exit evidence |
|---|---|---|
| 1 — Material Foundation | Scale, geometry, PBR, UV, normal, roughness, displacement, seeded procedural texture | Geometry/material fixtures and channel/UV validation pass. |
| 2 — Surface Intelligence | Layering, microstructure, mapping, scanning, weathering, dirt, corrosion, edge wear | Measured references, repeatable masks and material QA evidence. |
| 3 — Optical & Environmental Realism | Refraction, SSS, caustics, reflections, water, soft shadows and fog | Renderer/version-specific tests with explicit limitations. |
| 4 — Rendering & Visual Fidelity | GI, sampling, denoising, camera model, ACES/AgX, HDR and compositing | Reproducible image pipeline with color chart and resource benchmarks. |
| 5 — Intelligence & Automation | Material reconstruction, scene instancing, automated QA and HSO-governed dispatch | Evaluated model outputs, false-positive/negative benchmarks and authorized HSO receipts. |

No phase implies permission to activate a host or renderer. HSO/HACP remains the single control plane and approval/Action Ledger authority. VIMPE remains the broader visual/media domain; S3DM is its specialist 3D capability.
