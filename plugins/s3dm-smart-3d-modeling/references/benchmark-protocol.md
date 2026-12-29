# S3DM Benchmark Protocol v0.1.0-DRAFT

## 1. Rules

All numerical thresholds below are **provisional targets**. They are not measurements, test results, independent verification or product acceptance. Calibrate them against controlled reference scenes before treating them as hard release gates.

Every run records exact Blender build, OS, CPU, GPU, driver, memory, power mode, renderer, color management, camera, resolution, frame, samples, bounces, denoiser, project SHA, assets, start/end time, measured duration, peak memory, logs and output hashes.

Do not compare render times across machines without declaring the hardware difference. Pixel-level comparisons require fixed sampling/denoising and a renderer-specific tolerance.

## 2. Benchmark fixtures and candidate checks

| Fixture | Features | Candidate target | Measurement method |
|---|---|---|---|
| BM-01 Facade | Procedural noise, deterministic windows, soft shadows | Exact floor/bay count; same seed yields identical geometry parameter manifest; grid spacing deviation <= 0.5% | Geometry manifest comparison and image overlay |
| BM-02 Wet road | Normal, roughness, displacement, planar reflection | No normal-convention inversion; roughness region means within 0.03 of declared targets; displacement height error <= 5% of declared test height; reflection alignment error <= 2 px at 1080p where supported | UV test sphere, scalar map samples, calibrated depth and reflection chart |
| BM-03 Droplet | Refraction | Ray direction deviation <= 2 degrees from controlled Snell-law fixture using declared IOR | Refractive plane/droplet with known incoming angle and output vector |
| BM-04 Water caustics | Water caustics | Caustic centroid displacement <= 5 px at 1080p against the renderer-specific reference; relative energy deviation <= 10% after sample convergence | Reference receiver-plane energy map; renderer limitations annotated |
| BM-05 Translucent lamp | SSS + transmission + emission | Color difference ΔE00 <= 5 under fixed illumination/reference; emission independently identifiable from scattering | Color chart and isolated material/pass comparison |
| BM-06 Foggy street | Soft shadows, volumetric fog, emission, bloom | Shadow penumbra width deviation <= 10%; Beer-Lambert transmission error <= 5%; bloom halo energy deviation <= 10% | Shadow-width ruler, volume path-length test, compositor energy integral |
| BM-07 Color chart | ACES tone mapping | ΔE00 <= 5 against agreed display/reference condition; no unintended double-transform; highlight clipping within pre-agreed limit | Calibrated chart, EXR/display transform readback and metadata inspection |

## 3. Performance report

No absolute render-time claim is permitted until a reference host and scene workload are fixed. Report:
- preview profile: resolution, sample count, denoising, scene complexity, elapsed time, peak memory;
- final profile: resolution, sample count, bounce limits, denoising and output bit depth;
- cold-start versus warm-start;
- CPU-only versus GPU execution where supported;
- failure/cancellation rate across repeated runs;
- render-time variance (median, P95, maximum).

## 4. Determinism

The minimum reproducibility target is:
- same source revision + same inputs + same seed + same engine build = identical scene graph/parameter manifest;
- all textures, HDRIs, fonts, linked assets and node groups are versioned or hashed;
- non-deterministic renderer sampling is reported separately from deterministic scene construction.

## 5. Evidence bundle

Each benchmark package contains:
1. `benchmark.json` with run metadata and actual measurements;
2. exact scene source revision and SHA-256;
3. reference fixture and expected metrics;
4. rendered output(s), render passes and output hashes;
5. renderer log and environment manifest;
6. defect list and retest references;
7. evaluator and acceptance disposition.

## 6. Current state

As of 2026-12-29, the fixture design and candidate thresholds are documented only. No Blender renderer adapter has been executed from this plugin package, no S3DM render benchmark has been run, and no visual/host acceptance is claimed.
