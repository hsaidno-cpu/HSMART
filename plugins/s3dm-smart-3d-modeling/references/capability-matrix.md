# S3DM Capability Matrix

| ID | Capability | Engineering implementation | Key dependencies | Main failure modes | Initial fixture |
|---|---|---|---|---|---|
| S3DM-CAP-01 | Procedural Noise | Noise fields + seeded Geometry Nodes/instances; geometry for windows, shading noise for surface variation | Scene scale, node version, seed, LOD | Random seed drift, tiling, aliasing, heavy instances | BM-01 facade |
| S3DM-CAP-02 | Normal Mapping | Tangent/object/world normal texture through Normal Map node | UV/tangent basis, Non-Color, OpenGL/DirectX convention | Green channel inverted, seams, wrong UV | BM-02 asphalt plane |
| S3DM-CAP-03 | Roughness Map | Linear scalar map, remapping and layered material lobes | Non-Color map, channel packing, PBR shader | sRGB decode, inverted roughness, uniform material response | BM-02 tire/asphalt/paint |
| S3DM-CAP-04 | Displacement | Bump, true material displacement or geometry displacement selected by scale/need | Height data, units, subdivision, memory | Bump misreported as geometry, insufficient tessellation, cracks | BM-02 road patch |
| S3DM-CAP-05 | Refraction | Transmission shader with IOR/thickness/absorption and traced/approximated path | Renderer ray/path support, mesh thickness, normals | Screen-space approximation, wrong IOR, missing backface | BM-03 water droplet |
| S3DM-CAP-06 | Soft Shadows | Area-light size/distance with renderer sampling/shadow quality | Light size, scene scale, sampling | Light leaks, acne, unstable shadow maps | BM-01/BM-06 |
| S3DM-CAP-07 | Water Caustics | Renderer-specific caustic path; Cycles MNEE/shadow caustics evaluated where suitable | Smooth caster normals, light, receiver, renderer | Fireflies, intensity/shape approximation, unsupported caustic path | BM-04 |
| S3DM-CAP-08 | Subsurface Scattering | BSSRDF/SSS radius and thickness for translucent material | Closed geometry, scale, sample quality | Over-scattering, holes/overlap, confusing SSS with emission | BM-05 |
| S3DM-CAP-09 | Planar Reflection | Plane reflection probe or renderer-specific planar/ray-traced reflection | Probe setup, view frustum, renderer feature support | Missing specular contribution, stale probe, screen-space clipping | BM-02 wet road |
| S3DM-CAP-10 | Volumetric Fog | Volume region with extinction/density/anisotropy and volumetric shadowing | Scene scale, volume bounds, renderer volume support | Excessive noise, no reflection/refraction integration, clipping | BM-06 |
| S3DM-CAP-11 | Emissive Bloom | HDR emission + compositor glare/bloom stage | Linear color pipeline, threshold, post-process | Washed highlights, glow everywhere, clipped output | BM-06 |
| S3DM-CAP-12 | ACES Tone Mapping | Locked OCIO/ACES view transform and display/output configuration | OCIO version, display, exposure, output metadata | Double transform, inconsistent display, clipped highlights | BM-07 |

## Semantic corrections

- **Normal mapping** perturbs the shading normal; it does not create cracks in silhouette or physical depth.
- **Roughness** controls the width/distribution of the specular response; it is not a direct brightness map.
- **Bump mapping** is not true displacement.
- **Caustics** are renderer- and path-dependent. Cycles' supported MNEE shadow caustics are approximate and have documented limitations.
- **Subsurface scattering** simulates light transport inside translucent material. A lit tail lamp still requires emission behind a translucent/diffusing cover; SSS does not generate light.
- **Bloom** is a controlled post-process around bright pixels, not a property of the material's emission alone.
- **ACES** is a view/display transform. It does not repair incorrect material values or lighting.

## Engine posture

The first reference pipeline is Blender 5.2 LTS. Cycles is the physically based reference path; EEVEE is the preview/look-development path. Feature support must be tested on a pinned engine build. Do not claim parity between engines. Blender 5.3 stable is a compatibility test target, not an automatic production upgrade.
