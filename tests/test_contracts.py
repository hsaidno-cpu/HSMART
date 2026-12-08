from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
import yaml
from jsonschema import Draft202012Validator, FormatChecker
from openapi_spec_validator import validate


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
MANIFEST_SCHEMA_PATH = ROOT / "docs" / "contracts" / "capability-manifest.schema.json"
EVENT_SCHEMA_PATH = ROOT / "docs" / "contracts" / "event-envelope.schema.json"
OPENAPI_PATH = ROOT / "docs" / "contracts" / "openapi.yaml"
FOUNDER_EVIDENCE_SCHEMA_PATH = ROOT / "contracts" / "evidence" / "founder-skill-evidence.schema.json"
FOUNDER_CLAIM_SCHEMA_PATH = ROOT / "contracts" / "claims" / "founder-skill-claim.schema.json"


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validator_for(path: Path) -> Draft202012Validator:
    schema = load_json(path)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def assert_valid(validator: Draft202012Validator, instance: Any) -> None:
    errors = sorted(validator.iter_errors(instance), key=lambda error: list(error.path))
    assert not errors, "\n".join(
        f"{list(error.path)}: {error.message}" for error in errors
    )


def assert_invalid(validator: Draft202012Validator, instance: Any) -> None:
    assert list(validator.iter_errors(instance)), "fixture unexpectedly passed schema validation"


def test_manifest_schema_is_valid_json_schema() -> None:
    validator_for(MANIFEST_SCHEMA_PATH)


def test_valid_capability_manifest_fixture_passes() -> None:
    assert_valid(
        validator_for(MANIFEST_SCHEMA_PATH),
        load_json(FIXTURES / "manifest-valid.json"),
    )


@pytest.mark.parametrize(
    "fixture_name",
    [
        "manifest-invalid-missing-spec.json",
        "manifest-invalid-extra-property.json",
    ],
)
def test_invalid_capability_manifest_fixtures_fail(fixture_name: str) -> None:
    assert_invalid(
        validator_for(MANIFEST_SCHEMA_PATH),
        load_json(FIXTURES / fixture_name),
    )


def test_event_schema_is_valid_json_schema() -> None:
    validator_for(EVENT_SCHEMA_PATH)


def test_valid_event_envelope_fixture_passes() -> None:
    assert_valid(
        validator_for(EVENT_SCHEMA_PATH),
        load_json(FIXTURES / "event-valid.json"),
    )


def test_event_missing_required_producer_is_rejected() -> None:
    assert_invalid(
        validator_for(EVENT_SCHEMA_PATH),
        load_json(FIXTURES / "event-invalid-missing-producer.json"),
    )


def test_openapi_document_is_valid_and_has_core_invocation_contract() -> None:
    with OPENAPI_PATH.open("r", encoding="utf-8") as handle:
        spec = yaml.safe_load(handle)

    validate(spec)

    assert spec["openapi"] == "3.1.0"
    assert "/v1/capabilities" in spec["paths"]
    assert "/v1/invoke" in spec["paths"]
    invoke = spec["paths"]["/v1/invoke"]["post"]
    assert invoke["operationId"] == "invokeCapability"
    idempotency_header = next(
        parameter
        for parameter in invoke["parameters"]
        if parameter.get("name") == "Idempotency-Key"
    )
    assert idempotency_header["required"] is True

def test_founder_skill_evidence_schema_is_valid_json_schema() -> None:
    validator_for(FOUNDER_EVIDENCE_SCHEMA_PATH)


def test_founder_skill_claim_schema_is_valid_json_schema() -> None:
    validator_for(FOUNDER_CLAIM_SCHEMA_PATH)


def founder_skill_simulated_evidence() -> dict[str, Any]:
    return {
        "evidence_id": "FSK-EV-SIM-001",
        "evidence_class": "SIMULATED",
        "subject": "Synthetic buyer panel response distribution",
        "scope": {
            "capability_id": "hsmart:growthforge:founder-consumer",
            "source_skill_id": "founder-consumer",
            "decision_scope": "Explore offer objections before field validation",
            "geography": "Makassar, Indonesia",
            "period_start": None,
            "period_end": None,
        },
        "created_at": "2026-12-08T04:00:00Z",
        "provenance": {
            "source_repository": "Jakeschincariol/founder-skill",
            "source_commit_sha": "fd9385b0cfe1b96bebce3898fbd506d73eff5a9d",
            "input_sha256": "a" * 64,
            "output_sha256": "b" * 64,
            "method": "Synthetic panel simulation",
        },
        "simulation": {
            "run_id": "00000000-0000-4000-8000-000000000001",
            "persona_count": 100,
            "real_customer_count": 0,
            "prompt_sha256": "c" * 64,
            "pitch_sha256": "d" * 64,
            "customer_sha256": "e" * 64,
        },
        "assumptions": ["All personas are synthetic"],
        "uncertainty": {"sampling": "synthetic, not population sampling"},
        "limitations": ["Not observed customer evidence", "Not a market forecast"],
        "verification": {
            "state": "NOT_RUN",
            "evaluator_id": None,
            "receipt_sha256": None,
            "verified_at": None,
        },
    }


def founder_skill_claim(evidence_class: str = "SIMULATED", state: str = "EVIDENCE_VERIFIED") -> dict[str, Any]:
    return {
        "claim_id": "FSK-CL-001",
        "capability_id": "hsmart:growthforge:founder-consumer",
        "source_skill_id": "founder-consumer",
        "claim_statement": "Synthetic respondents indicated exploratory interest in the offer",
        "claim_scope": {"decision": "Decide which offer hypotheses to test", "geography": "Makassar, Indonesia", "period": None},
        "asserted_value": 0.62,
        "units": "synthetic_buy_rate",
        "evidence_refs": ["FSK-EV-SIM-001"],
        "derived_evidence_class": evidence_class,
        "assumptions": ["Synthetic buyer agents are not human customers"],
        "uncertainty": {"external_validity": "not established"},
        "claim_state": state,
        "verification": {
            "state": "PASS",
            "evaluator_id": "independent-evaluator-01",
            "receipt_sha256": "f" * 64,
        },
        "created_at": "2026-12-08T04:00:00Z",
        "supersedes_claim_id": None,
    }


def test_simulated_evidence_requires_zero_real_customers() -> None:
    validator = validator_for(FOUNDER_EVIDENCE_SCHEMA_PATH)
    valid = founder_skill_simulated_evidence()
    assert_valid(validator, valid)

    invalid = founder_skill_simulated_evidence()
    invalid["simulation"]["real_customer_count"] = 100
    assert_invalid(validator, invalid)


def test_source_skill_slug_cannot_be_used_as_registry_capability_id() -> None:
    evidence = founder_skill_simulated_evidence()
    evidence["scope"]["capability_id"] = "founder-consumer"
    assert_invalid(validator_for(FOUNDER_EVIDENCE_SCHEMA_PATH), evidence)

    claim = founder_skill_claim()
    claim["capability_id"] = "founder-consumer"
    assert_invalid(validator_for(FOUNDER_CLAIM_SCHEMA_PATH), claim)


def test_independent_verification_is_not_an_evidence_class() -> None:
    invalid = founder_skill_simulated_evidence()
    invalid["evidence_class"] = "INDEPENDENTLY_VERIFIED"
    assert_invalid(validator_for(FOUNDER_EVIDENCE_SCHEMA_PATH), invalid)


def test_simulation_cannot_advance_claim_to_performance_validated() -> None:
    claim = founder_skill_claim("SIMULATED", "PERFORMANCE_VALIDATED")
    assert_invalid(validator_for(FOUNDER_CLAIM_SCHEMA_PATH), claim)


def test_evidence_verified_claim_requires_independent_pass_receipt() -> None:
    claim = founder_skill_claim("SIMULATED", "EVIDENCE_VERIFIED")
    claim["verification"]["state"] = "NOT_RUN"
    assert_invalid(validator_for(FOUNDER_CLAIM_SCHEMA_PATH), claim)


def test_performance_validated_claim_requires_observed_or_experimental_evidence() -> None:
    claim = founder_skill_claim("OBSERVED_CUSTOMER_EVIDENCE", "PERFORMANCE_VALIDATED")
    assert_valid(validator_for(FOUNDER_CLAIM_SCHEMA_PATH), claim)

    simulated = founder_skill_claim("SIMULATED", "PERFORMANCE_VALIDATED")
    assert_invalid(validator_for(FOUNDER_CLAIM_SCHEMA_PATH), simulated)

