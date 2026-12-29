---
name: scene-validation-benchmarking
description: Use when measuring scene quality, validating renderer output, designing S3DM benchmark fixtures, managing defects or preparing evidence-based acceptance.
---

# Scene Validation & Benchmarking

## Evidence discipline

A benchmark is an executed measurement, not a target number copied into a plan. Record:
- benchmark ID and requirement ID;
- project/scene revision and SHA-256;
- renderer/build, OS, CPU/GPU, drivers, memory and power mode;
- camera, resolution, frame, samples, bounces and denoiser;
- asset/texture versions and color management;
- exact command and start/end time;
- actual output, metrics, logs, timing, memory, defect and evidence digest;
- evaluator and acceptance status.

Use `NOT_RUN`, `BLOCKED`, `FAIL`, `PASS` and `NOT_ASSESSED` without converting one into another.

## Reference fixtures

- `S3DM-BM-01` Facade: repeated windows, procedural variation, seed determinism, LOD and shadow silhouette.
- `S3DM-BM-02` Wet road: asphalt normal/roughness maps, cracks, displacement, puddle masks and planar reflections.
- `S3DM-BM-03` Droplet/glass: refraction, IOR, thickness, curved normals and controlled light/background.
- `S3DM-BM-04` Water caustics: refractive caster, receiving plane, caustic light and renderer limits.
- `S3DM-BM-05` Translucent lamp: emission behind diffuser, transmission and optional SSS.
- `S3DM-BM-06` Foggy street: soft shadows, volumetric fog, emissive signage, bloom and color transform.
- `S3DM-BM-07` Color chart: ACES/AgX comparison, exposure, highlight rolloff and output color metadata.

## Candidate quality thresholds

The initial thresholds in `references/benchmark-protocol.md` are proposed engineering targets, not measured results or acceptance. Calibrate each threshold against a fixed reference scene and human visual review before making it normative.

## Release gates

- G0 specification: requirement IDs, feature map, scene units and renderer profile defined.
- G1 package integrity: manifests, schemas, file references, licenses and SHA-256 verified.
- G2 engine prototype: one named Blender build opens the fixture scene and executes a bounded render job.
- G3 feature vertical slice: facade plus wet-road scene validates all relevant geometry/material/reflection features.
- G4 optics/lighting slice: droplet, caustic, SSS/transmission and volumetric fixtures pass or record justified limitations.
- G5 host integration: HSO discovery, adapter authorization, sandboxed invocation, receipt and artifact read-back pass.
- G6 independent acceptance: an evaluator other than the implementer reviews exact-head evidence; GOV-01 retains approval authority.

## Defect handling

Record defect ID, severity, reproducible fixture, expected/actual result, environment, source revision, root cause, mitigation, regression test and retest evidence. Preserve failed evidence; do not overwrite a broken render with a successful render and erase the history.
