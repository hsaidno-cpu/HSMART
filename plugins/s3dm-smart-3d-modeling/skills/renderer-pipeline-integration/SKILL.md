---
name: renderer-pipeline-integration
description: Use when choosing a 3D renderer, defining Blender scene/render jobs, integrating a renderer adapter, exporting 3D assets or validating engine compatibility.
---

# Renderer Pipeline & Integration

## Engine strategy

Initial reference: Blender 5.2 LTS for a stable production baseline; separately test the current stable series before upgrading a locked project. Lock the exact build and Python API version.

- Cycles: preferred for physically based path-traced reference output, refraction, SSS and supported caustic workflows; test noise, samples, denoising and memory.
- EEVEE: preferred for fast look-development and real-time preview; evaluate the exact reflection-probe, shadow and volumetric limits before accepting a feature.
- Other renderers: add only through a named adapter with a declared protocol, version, capability map, license and test fixture. Do not assume node or shader parity.

## Render-job contract

Every render job must specify:
- scene ID and immutable source revision;
- renderer and exact version/build;
- OS, CPU, GPU, driver, memory and device selection;
- resolution, frame range, FPS, samples, bounces, denoiser and tile/memory policy;
- color management and output format;
- assets, external libraries and provenance;
- expected output paths and hashes;
- timeout, cancellation and failure policy;
- execution receipt and environment log.

## CLI and sandbox

A future Blender adapter may invoke a pinned Blender executable with a controlled script, arguments and working directory. It must not accept arbitrary shell commands or unbounded paths. Use a job-scoped workspace, declared asset paths, resource limits, timeouts, output allowlists and explicit network egress policy.

The current plugin package does not include this adapter or a renderer endpoint. Treat CLI execution, file access, job state and artifact read-back as NOT_IMPLEMENTED until separately built and tested.

## Export

Select format by consumer:
- `.blend` for editable Blender-native scenes;
- USD for scene interchange where the receiving pipeline confirms compatibility;
- glTF/GLB for real-time/web/game delivery;
- OpenEXR for scene-linear/high-dynamic-range render intermediates;
- PNG/TIFF/JPEG only for final images according to requested bit depth and delivery constraints.

Always test the receiving application. An exported file existing is not proof that materials, lights, cameras or geometry survived correctly.
