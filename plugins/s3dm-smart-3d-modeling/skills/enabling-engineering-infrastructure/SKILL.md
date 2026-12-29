---
name: enabling-engineering-infrastructure
description: Use when preparing material references, scan/property data, renderer and asset pipelines, texture data governance, calibration, quality assurance or performance benchmarks.
---

# Enabling Engineering Infrastructure

## Purpose

Make realism workflows consistent, measurable, reproducible and efficient. This skill governs evidence and engineering support; it does not create a second orchestrator or execution ledger.

## Subskills

- **ENB-01 Reference & Physical Data:** real-world material references, property databases, photogrammetry datasets, scans, PBR libraries, physical scale, roughness/IOR references, geological/architectural examples and color calibration.
- **ENB-02 Software & Render Infrastructure:** modeling, shader, procedural geometry, texture/material authoring, renderer, compositor, asset manager, scene pipeline, render queue, plugin adapter and automation API.
- **ENB-03 Texture Data Management:** resolution, texel density, compression, mipmapping, bit depth, EXR/PNG/TIFF, color space, channel packing, UV validation, provenance and versioning.
- **ENB-04 Quality Assurance & Validation:** material accuracy, resolution, UV stretch, normal, roughness, scale, lighting/renderer compatibility, color accuracy, reproducibility, defect detection and performance.

## Procedure

1. Identify reference source, rights, license, capture conditions, calibration, confidence and digest.
2. Establish real-world scale, units, color target, lighting target and any measured material properties.
3. Declare engine and adapter responsibilities. Blender is the initial reference engine; renderer runtime must be separately implemented and verified.
4. Set texture budgets from shot distance, texel density, bit depth, channel count, compression and memory/storage limits.
5. Validate data texture color space/channel semantics before rendering.
6. Define benchmark fixtures, metrics, thresholds and target hardware before comparing implementations.
7. Capture logs, source revision, engine/build, environment, settings, assets and output SHA-256.
8. Keep failures and approximations as traceable defects; never promote a result without evidence.

## QA matrix

At minimum check material/reference fit, texture resolution, UV stretch/seams, tangent/normal orientation, roughness range, scale consistency, renderer support, color pipeline, render reproducibility, visual defects and performance.

Each test records: requirement/capability ID, fixture ID, method, expected result, actual result, threshold source, exact build, hardware, artifacts, logs, digest, evaluator and lifecycle status.

## Hard boundaries

- Physical reference datasets require rights/provenance; do not scrape or redistribute unlicensed source assets.
- Do not mark `VERIFIED` or `HOST_VERIFIED` from skill presence, schema validity or a passing package contract test.
- No autonomous HSO Action identity, dispatch, Action Ledger, approval, credential or deployment authority is created here.
- Blender, external authoring tools, scans, GPU runtimes and render queues are dependencies until actual availability is proven.

## Acceptance checks

- Reference data includes source, license/rights, calibration, scale and digest.
- Data maps have correct color-space, bit-depth, channel and version metadata.
- Benchmark run is reproducible on declared hardware/engine and retains outputs/logs.
- QA findings distinguish heuristic detection from physical proof and include false-positive/negative measurement where automated.
- Resulting status is the highest level actually supported by evidence, never the one desired by the plan.
