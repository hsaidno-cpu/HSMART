#!/usr/bin/env python3
"""Validate HSCORP recovery-package structure, provenance metadata and references."""
from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
HSCORP_ROOT = ROOT / "docs/sdgds/context-continuity/hscorp"
RECOVERY_ROOT = HSCORP_ROOT / "context-recovery"
SCHEMA_PATH = HSCORP_ROOT / "schemas/recovery-package.schema.json"
MANIFEST_PATH = RECOVERY_ROOT / "PACKAGE-MANIFEST.yaml"

REQUIRED_METADATA = {
    "snapshot_id", "created_at", "source_commit_sha", "last_verified_at",
    "authority", "integrity_digest", "supersedes", "status",
}
ALLOWED_STATUSES = {
    "DRAFT", "PROPOSED", "SEALED", "VERIFIED", "ACCEPTED",
    "STALE", "INVALID", "SUPERSEDED", "RECOVERY_REQUIRED",
}
REQUIRED_COMPONENTS = {
    "project_identity", "architecture_baseline", "decision_ledger",
    "operational_snapshot", "dependency_graph", "evidence_registry",
    "continuation_directive",
}
SHA_RE = re.compile(r"^[a-f0-9]{40}$")
DIGEST_RE = re.compile(r"^sha256:[a-f0-9]{64}$")


def _parse_datetime(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        try:
            date.fromisoformat(value)
            return True
        except ValueError:
            return False


def validate_metadata(metadata: Any, label: str = "metadata") -> list[str]:
    errors: list[str] = []
    if not isinstance(metadata, dict):
        return [f"{label}: expected an object"]
    missing = REQUIRED_METADATA - set(metadata)
    if missing:
        errors.append(f"{label}: missing required fields: {', '.join(sorted(missing))}")
    if metadata.get("snapshot_id") is not None and not str(metadata["snapshot_id"]).strip():
        errors.append(f"{label}: snapshot_id must not be empty")
    if not _parse_datetime(metadata.get("created_at")):
        errors.append(f"{label}: created_at must be an ISO date or datetime")
    source_sha = metadata.get("source_commit_sha")
    if source_sha is not None and (not isinstance(source_sha, str) or not SHA_RE.fullmatch(source_sha)):
        errors.append(f"{label}: source_commit_sha must be null or a 40-character lowercase Git SHA")
    verified = metadata.get("last_verified_at")
    if verified is not None and not _parse_datetime(verified):
        errors.append(f"{label}: last_verified_at must be null or an ISO date/datetime")
    if not isinstance(metadata.get("authority"), str) or not metadata["authority"].strip():
        errors.append(f"{label}: authority must be a non-empty string")
    digest = metadata.get("integrity_digest")
    if digest is not None and (not isinstance(digest, str) or not DIGEST_RE.fullmatch(digest)):
        errors.append(f"{label}: integrity_digest must be null or sha256:<64 lowercase hex>")
    status = metadata.get("status")
    if not isinstance(status, str) or status not in ALLOWED_STATUSES:
        errors.append(f"{label}: unsupported lifecycle status")
    if metadata.get("status") == "SEALED" and digest is None:
        errors.append(f"{label}: SEALED package/component must have an integrity_digest")
    return errors


def _load_yaml(path: Path) -> tuple[Any | None, list[str]]:
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8")), []
    except Exception as exc:  # includes YAML parser and filesystem errors
        return None, [f"{path.relative_to(HSCORP_ROOT)}: cannot parse YAML: {exc}"]


def _load_markdown_frontmatter(path: Path) -> tuple[Any | None, list[str]]:
    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        return None, [f"{path.relative_to(HSCORP_ROOT)}: cannot read file: {exc}"]
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, [f"{path.relative_to(HSCORP_ROOT)}: YAML front matter is required"]
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None, [f"{path.relative_to(HSCORP_ROOT)}: front matter closing delimiter is missing"]
    try:
        return yaml.safe_load("\n".join(lines[1:end])), []
    except Exception as exc:
        return None, [f"{path.relative_to(HSCORP_ROOT)}: invalid YAML front matter: {exc}"]


def validate_manifest(manifest: Any, root: Path = HSCORP_ROOT) -> list[str]:
    errors: list[str] = []
    schema_path = root / "schemas/recovery-package.schema.json"
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        errors.extend(
            f"manifest schema: {e.message} at {'/'.join(map(str, e.absolute_path)) or '<root>'}"
            for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(manifest)
        )
    except Exception as exc:
        return [f"cannot load/validate recovery-package schema: {exc}"]

    if not isinstance(manifest, dict):
        return errors

    components = manifest.get("components", [])
    if not isinstance(components, list):
        errors.append("manifest: components must be a list")
        components = []
    ids: list[str] = []
    for i, component in enumerate(components):
        if not isinstance(component, dict):
            errors.append(f"manifest: component[{i}] must be an object")
            continue
        component_id = component.get("id")
        if not isinstance(component_id, str) or not component_id.strip():
            errors.append(f"manifest: component[{i}] id must be a non-empty string")
        else:
            ids.append(component_id)
    if len(ids) != len(set(ids)):
        errors.append("manifest: duplicate component IDs")
    if set(ids) != REQUIRED_COMPONENTS:
        errors.append(
            "manifest: component IDs must be exactly the seven required components "
            f"(missing={sorted(REQUIRED_COMPONENTS-set(ids))}, extra={sorted(set(ids)-REQUIRED_COMPONENTS)})"
        )
    if any(not c.get("required", False) for c in components if isinstance(c, dict)):
        errors.append("manifest: all seven core components must be marked required")

    metadata = manifest.get("metadata", {}) if isinstance(manifest, dict) else {}
    errors.extend(validate_metadata(metadata, "manifest.metadata"))
    expected_snapshot = metadata.get("snapshot_id") if isinstance(metadata, dict) else None

    for component in components:
        if not isinstance(component, dict):
            continue
        component_path = component.get("path")
        if not isinstance(component_path, str) or not component_path.strip():
            errors.append("manifest: component path must be a non-empty string")
            continue
        candidate = (root / "context-recovery" / component_path).resolve()
        if not candidate.is_relative_to((root / "context-recovery").resolve()):
            errors.append(f"manifest: component path escapes recovery package: {component_path}")
            continue
        if not candidate.is_file():
            errors.append(f"manifest: required component file does not exist: {component_path}")
            continue
        if component.get("format") == "markdown":
            doc, parse_errors = _load_markdown_frontmatter(candidate)
        else:
            doc, parse_errors = _load_yaml(candidate)
        errors.extend(parse_errors)
        if parse_errors or not isinstance(doc, dict):
            if not parse_errors:
                errors.append(f"{component['path']}: expected an object with metadata")
            continue
        component_metadata = doc.get("metadata")
        errors.extend(validate_metadata(component_metadata, f"{component['path']}.metadata"))
        if isinstance(component_metadata, dict) and component_metadata.get("snapshot_id") != expected_snapshot:
            errors.append(f"{component['path']}: snapshot_id does not match package manifest")

    graph_path = root / "context-recovery/DEPENDENCY_GRAPH.yaml"
    graph, graph_errors = _load_yaml(graph_path)
    errors.extend(graph_errors)
    if not isinstance(graph, dict):
        errors.append("dependency graph: document root must be an object")
    else:
        graph_body = graph.get("graph")
        if not isinstance(graph_body, dict):
            errors.append("dependency graph: graph must be an object")
            graph_body = {}
        nodes = graph_body.get("nodes", [])
        edges = graph_body.get("edges", [])
        if not isinstance(nodes, list):
            errors.append("dependency graph: nodes must be a list")
            nodes = []
        if not isinstance(edges, list):
            errors.append("dependency graph: edges must be a list")
            edges = []
        node_ids: set[str] = set()
        for i, node in enumerate(nodes):
            if not isinstance(node, dict) or not isinstance(node.get("id"), str) or not node["id"].strip():
                errors.append(f"dependency graph: node[{i}] must be an object with a non-empty string id")
                continue
            if node["id"] in node_ids:
                errors.append(f"dependency graph: duplicate node id {node['id']!r}")
            node_ids.add(node["id"])
        seen_edges: set[tuple[str, str, str]] = set()
        for i, edge in enumerate(edges):
            if not isinstance(edge, dict):
                errors.append(f"dependency graph: edge[{i}] must be an object")
                continue
            source, target, kind = edge.get("from"), edge.get("to"), edge.get("type")
            if not all(isinstance(value, str) and value.strip() for value in (source, target, kind)):
                errors.append(f"dependency graph: edge[{i}] requires non-empty string from/to/type")
                continue
            if source not in node_ids or target not in node_ids:
                errors.append(f"dependency graph: edge[{i}] has an unresolved endpoint ({source!r}, {target!r})")
            key = (source, target, kind)
            if key in seen_edges:
                errors.append(f"dependency graph: duplicate edge {key}")
            seen_edges.add(key)

    evidence_path = root / "context-recovery/EVIDENCE_REGISTRY.yaml"
    evidence_doc, evidence_errors = _load_yaml(evidence_path)
    errors.extend(evidence_errors)
    if not isinstance(evidence_doc, dict):
        errors.append("evidence registry: document root must be an object")
    else:
        evidence_items = evidence_doc.get("evidence", [])
        if not isinstance(evidence_items, list):
            errors.append("evidence registry: evidence must be a list")
            evidence_items = []
        evidence_ids = [
            item.get("id") for item in evidence_items
            if isinstance(item, dict) and isinstance(item.get("id"), str) and item["id"].strip()
        ]
        if len(evidence_ids) != len(set(evidence_ids)):
            errors.append("evidence registry: duplicate evidence IDs")
        for i, item in enumerate(evidence_items):
            if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"].strip() or not isinstance(item.get("verification_status"), str) or not item["verification_status"].strip():
                errors.append(f"evidence registry: evidence[{i}] requires non-empty string id and verification_status")

    return errors


def validate_package(root: Path = HSCORP_ROOT) -> list[str]:
    manifest_path = root / "context-recovery/PACKAGE-MANIFEST.yaml"
    manifest, errors = _load_yaml(manifest_path)
    if errors:
        return errors
    return validate_manifest(manifest, root)


def main() -> int:
    errors = validate_package()
    if errors:
        print("HSCORP recovery package validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1
    manifest, _ = _load_yaml(MANIFEST_PATH)
    component_count = len(manifest["components"])
    print(
        "HSCORP recovery package validation PASS: "
        f"{component_count} core components, shared snapshot metadata, "
        "schema, dependency endpoints and evidence identifiers valid. "
        "Digest remains null by design; package is DRAFT / UNSEALED."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
