from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/sdgds"))
from validate_hscorp import HSCORP_ROOT, validate_manifest, validate_metadata, validate_package


class HSCORPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import yaml
        cls.manifest = yaml.safe_load(
            (HSCORP_ROOT / "context-recovery/PACKAGE-MANIFEST.yaml").read_text(encoding="utf-8")
        )

    def test_initial_package_structure_is_valid(self):
        self.assertEqual(validate_package(), [])

    def test_metadata_requires_all_eight_fields(self):
        errors = validate_metadata({"snapshot_id": "test"}, "test")
        self.assertTrue(any("missing required fields" in e for e in errors))

    def test_invalid_source_commit_sha_is_rejected(self):
        metadata = {
            "snapshot_id": "test",
            "created_at": "2026-12-06",
            "source_commit_sha": "not-a-sha",
            "last_verified_at": None,
            "authority": "GOV-01",
            "integrity_digest": None,
            "supersedes": None,
            "status": "DRAFT",
        }
        self.assertTrue(any("source_commit_sha" in e for e in validate_metadata(metadata, "test")))

    def test_missing_core_component_is_rejected(self):
        broken = copy.deepcopy(self.manifest)
        broken["components"] = broken["components"][:-1]
        self.assertTrue(any("component IDs must be exactly" in e for e in validate_manifest(broken)))

    def test_sealed_package_requires_digest(self):
        metadata = {
            "snapshot_id": "test",
            "created_at": "2026-12-06",
            "source_commit_sha": "a" * 40,
            "last_verified_at": None,
            "authority": "GOV-01",
            "integrity_digest": None,
            "supersedes": None,
            "status": "SEALED",
        }
        self.assertTrue(any("SEALED" in e for e in validate_metadata(metadata, "test")))

    def test_unresolved_dependency_endpoint_is_rejected(self):
        broken = copy.deepcopy(self.manifest)
        graph_path = HSCORP_ROOT / "context-recovery/DEPENDENCY_GRAPH.yaml"
        import yaml
        graph = yaml.safe_load(graph_path.read_text(encoding="utf-8"))
        graph["graph"]["edges"].append({"from": "MISSING", "to": "HSCORP", "type": "depends_on"})
        from validate_hscorp import validate_manifest as vm
        # Validate the normal manifest, then exercise the graph check through a temporary copy.
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            import shutil
            temp_root = Path(tmp) / "hscorp"
            shutil.copytree(HSCORP_ROOT, temp_root)
            (temp_root / "context-recovery/DEPENDENCY_GRAPH.yaml").write_text(
                yaml.safe_dump(graph, sort_keys=False), encoding="utf-8"
            )
            errors = vm(broken, temp_root)
        self.assertTrue(any("unresolved endpoint" in e for e in errors))

    def test_malformed_yaml_container_shapes_return_validation_errors(self):
        import shutil
        import tempfile
        import yaml

        cases = [
            ("graph-section", "graph", {"graph": []}, "dependency graph: graph must be an object"),
            ("edges-container", "graph", {"graph": {"nodes": [], "edges": {}}}, "dependency graph: edges must be a list"),
            ("nodes-container", "graph", {"graph": {"nodes": {}, "edges": []}}, "dependency graph: nodes must be a list"),
            ("evidence-container", "evidence", {"evidence": {}}, "evidence registry: evidence must be a list"),
        ]
        for name, target, payload, expected in cases:
            with self.subTest(case=name), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp) / "hscorp"
                shutil.copytree(HSCORP_ROOT, temp_root)
                relative = "context-recovery/DEPENDENCY_GRAPH.yaml" if target == "graph" else "context-recovery/EVIDENCE_REGISTRY.yaml"
                (temp_root / relative).write_text(yaml.safe_dump(payload), encoding="utf-8")
                errors = validate_manifest(copy.deepcopy(self.manifest), temp_root)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_duplicate_dependency_node_id_is_rejected(self):
        import shutil
        import tempfile
        import yaml

        with tempfile.TemporaryDirectory() as tmp:
            temp_root = Path(tmp) / "hscorp"
            shutil.copytree(HSCORP_ROOT, temp_root)
            graph_path = temp_root / "context-recovery/DEPENDENCY_GRAPH.yaml"
            graph = yaml.safe_load(graph_path.read_text(encoding="utf-8"))
            graph["graph"]["nodes"].append(copy.deepcopy(graph["graph"]["nodes"][0]))
            graph_path.write_text(yaml.safe_dump(graph, sort_keys=False), encoding="utf-8")
            errors = validate_manifest(copy.deepcopy(self.manifest), temp_root)
        self.assertTrue(any("duplicate node id" in error for error in errors), errors)

    def test_non_object_manifest_returns_controlled_error(self):
        errors = validate_manifest([])
        self.assertTrue(any("manifest schema" in error for error in errors), errors)


    def test_unhashable_nested_values_return_validation_errors(self):
        import shutil
        import tempfile
        import yaml

        broken = copy.deepcopy(self.manifest)
        broken["metadata"]["status"] = []
        broken["components"][0]["id"] = []
        broken["components"][0]["path"] = []
        with tempfile.TemporaryDirectory() as tmp:
            temp_root = Path(tmp) / "hscorp"
            shutil.copytree(HSCORP_ROOT, temp_root)
            evidence_path = temp_root / "context-recovery/EVIDENCE_REGISTRY.yaml"
            evidence = yaml.safe_load(evidence_path.read_text(encoding="utf-8"))
            evidence["evidence"][0]["id"] = []
            evidence_path.write_text(yaml.safe_dump(evidence), encoding="utf-8")
            errors = validate_manifest(broken, temp_root)
        self.assertTrue(any("unsupported lifecycle status" in e for e in errors), errors)
        self.assertTrue(any("id must be a non-empty string" in e for e in errors), errors)
        self.assertTrue(any("component path must be a non-empty string" in e for e in errors), errors)
        self.assertTrue(any("requires non-empty string id" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
