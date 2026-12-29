import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class S3DMPackageContractTests(unittest.TestCase):
    def test_portable_manifest(self):
        data = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(data["name"], "s3dm-smart-3d-modeling")
        self.assertEqual(data["version"], "0.2.0")
        self.assertLessEqual(len(data["extensions"]["com.openai"]["interface"]["shortDescription"]), 30)

    def test_hsmart_manifest_and_candidate_descriptor(self):
        manifest = json.loads((ROOT / "manifests/hsmart-capability-manifest.json").read_text(encoding="utf-8"))
        descriptor = json.loads((ROOT / "manifests/hso-capability-descriptor.candidate.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["apiVersion"], "hsmart.io/v1")
        self.assertEqual(manifest["kind"], "Plugin")
        self.assertEqual(manifest["metadata"]["version"], "0.2.0")
        self.assertEqual(descriptor["identity"]["version"], "0.2.0")
        self.assertEqual(descriptor["eligibility"]["state"], "BLOCKED")
        self.assertEqual(descriptor["source"]["state"], "CANDIDATE")
        self.assertEqual(descriptor["instructionParity"]["sourceFileCount"], 13)

    def test_required_skills_and_28_capabilities(self):
        required = {
            "s3dm-master-workflow", "intrinsic-object-reality", "extrinsic-environmental-reality",
            "supporting-detail-generation", "enabling-engineering-infrastructure",
            "procedural-geometry-noise", "pbr-material-mapping", "surface-displacement-water",
            "optics-subsurface-caustics", "lighting-shadows-atmosphere",
            "emissive-color-management", "renderer-pipeline-integration", "scene-validation-benchmarking",
        }
        actual = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(actual, required)
        matrix = (ROOT / "references/capability-matrix.md").read_text(encoding="utf-8")
        advanced = (ROOT / "references/advanced-capability-matrix.md").read_text(encoding="utf-8")
        combined = matrix + "\n" + advanced
        for i in range(1, 29):
            self.assertIn(f"S3DM-CAP-{i:02d}", combined)

    def test_schemas_and_fixture_are_valid_json(self):
        for rel in [
            "schemas/s3dm-scene-plan.schema.json", "schemas/s3dm-render-job.schema.json",
            "schemas/s3dm-realism-profile.schema.json", "tests/fixtures/wet-street-reference-scene.json",
        ]:
            json.loads((ROOT / rel).read_text(encoding="utf-8"))

    def test_four_group_taxonomy_and_execution_boundary(self):
        framework = (ROOT / "docs/S3DM-REALISM-INTELLIGENCE-FRAMEWORK.md").read_text(encoding="utf-8")
        for term in ["Intrinsic", "Extrinsic", "Supporting", "Enabling", "Context-Aware Material System", "ACES and AgX are not synonyms"]:
            self.assertIn(term, framework)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("skills/specification-only", readme)
        self.assertIn("does not include a Blender renderer adapter", readme)

if __name__ == "__main__":
    unittest.main()
