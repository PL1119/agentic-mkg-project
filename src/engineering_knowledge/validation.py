"""Validation helpers and JSON schema checks for the engineering knowledge prototype."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .ids import (
    generate_evidence_id,
    generate_record_id,
    generate_update_proposal_id,
    generate_verification_id,
)
from .models import (
    EngineeringKnowledgeRecord,
    EvidenceStrength,
    LifecycleStatus,
    ProposalOperation,
    ProposalStatus,
    RecordType,
    UpdateProposal,
    VerificationResult,
    VerificationStatus,
)
from .serialization import model_to_dict


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = PROJECT_ROOT / "schemas" / "engineering_knowledge"


def load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def _schema_errors(value: Any, rule: dict[str, Any], path: str = "$") -> list[str]:
    errors: list[str] = []
    expected = rule.get("type")
    type_checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
        "boolean": lambda item: isinstance(item, bool),
        "null": lambda item: item is None,
    }
    if isinstance(expected, list):
        if not any(type_checks[name](value) for name in expected if name in type_checks):
            return [f"{path}: expected one of {expected}, got {type(value).__name__}"]
    elif expected in type_checks and not type_checks[expected](value):
        return [f"{path}: expected {expected}, got {type(value).__name__}"]
    if "enum" in rule and value not in rule["enum"]:
        errors.append(f"{path}: {value!r} is not one of {rule['enum']}")
    if isinstance(value, str) and len(value) < rule.get("minLength", 0):
        errors.append(f"{path}: string is shorter than {rule['minLength']}")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        minimum = rule.get("minimum")
        if minimum is not None and value < minimum:
            errors.append(f"{path}: value is less than {minimum}")
    if isinstance(value, dict):
        for name in rule.get("required", []):
            if name not in value:
                errors.append(f"{path}: missing required property {name!r}")
        properties = rule.get("properties", {})
        for name, child_rule in properties.items():
            if name in value:
                errors.extend(_schema_errors(value[name], child_rule, f"{path}.{name}"))
    if isinstance(value, list) and "items" in rule:
        for index, item in enumerate(value):
            errors.extend(_schema_errors(item, rule["items"], f"{path}[{index}]"))
    return errors


def validate_json_document(document: dict[str, Any], schema_name: str) -> list[str]:
    return _schema_errors(document, load_schema(schema_name))


def _validate_range(range_record, label: str) -> list[str]:
    errors: list[str] = []
    lower = range_record.lower_bound
    upper = range_record.upper_bound
    if lower is not None and upper is not None:
        try:
            if lower > upper:
                errors.append(f"{label}: lower_bound must not exceed upper_bound")
        except TypeError:
            errors.append(f"{label}: lower_bound and upper_bound must be comparable")
        if range_record.unit and not range_record.unit.unit_text:
            errors.append(f"{label}: unit.unit_text is required when a unit is supplied")
    return errors


def validate_engineering_knowledge_record(record: EngineeringKnowledgeRecord | dict[str, Any]) -> list[str]:
    if not isinstance(record, EngineeringKnowledgeRecord):
        from .serialization import load_engineering_knowledge_record

        errors = validate_json_document(record, "engineering_knowledge_record.schema.json")
        if errors:
            return errors
        try:
            record = load_engineering_knowledge_record(record)
        except (TypeError, ValueError) as exc:
            return [f"record deserialization failed: {exc}"]
    errors: list[str] = []
    document = model_to_dict(record)
    errors.extend(validate_json_document(document, "engineering_knowledge_record.schema.json"))

    expected_record_id = generate_record_id(
        record_type=record.record_type,
        paper_id=record.source_scope.paper_id,
        page=record.source_scope.page,
        section_id=record.source_scope.section_id,
        chunk_id=record.source_scope.chunk_id,
        normalized_equation=record.normalized_equation,
        name=record.name,
    )
    if record.record_id != expected_record_id:
        errors.append("record_id does not match deterministic source-scoped identifier")

    if record.source_scope.paper_id != record.provenance.paper_id:
        errors.append("source_scope.paper_id must match provenance.paper_id")
    if record.source_scope.page is not None and record.provenance.page is not None:
        if record.source_scope.page != record.provenance.page:
            errors.append("source_scope.page must match provenance.page when both are present")

    for index, evidence in enumerate(record.evidence):
        expected_evidence_id = generate_evidence_id(
            paper_id=evidence.paper_id,
            source_file=evidence.source_file,
            page=evidence.page,
            section_id=evidence.section_id,
            chunk_id=evidence.chunk_id,
            evidence_text=evidence.evidence_text,
        )
        if evidence.evidence_id != expected_evidence_id:
            errors.append(f"evidence[{index}].evidence_id does not match deterministic identifier")

    for index, range_record in enumerate(record.validity_ranges):
        errors.extend(_validate_range(range_record, f"validity_ranges[{index}]"))
    for bucket_name in (
        "assumptions",
        "initial_conditions",
        "boundary_conditions",
        "validity_conditions",
        "invalidity_conditions",
    ):
        for index, condition in enumerate(getattr(record, bucket_name)):
            if condition.structured_range is not None:
                errors.extend(_validate_range(condition.structured_range, f"{bucket_name}[{index}].structured_range"))

    orders = [step.order for step in record.implementation_procedure]
    if orders and orders != sorted(orders):
        errors.append("implementation_procedure orders must be sorted ascending")
    if len(orders) != len(set(orders)):
        errors.append("implementation_procedure orders must be unique")

    if record.verification_status == VerificationStatus.VERIFIED and not record.evidence:
        errors.append("verified records require supporting evidence")
    if record.verification_status == VerificationStatus.VERIFIED_WITH_LIMITATIONS:
        if not record.evidence:
            errors.append("verified_with_limitations records require supporting evidence")
        if not record.limitations:
            errors.append("verified_with_limitations records require limitations")
    if record.verification_status in {
        VerificationStatus.CONTESTED,
        VerificationStatus.REJECTED,
        VerificationStatus.DEPRECATED,
    } and not str(record.status_rationale or "").strip():
        errors.append(f"{record.verification_status.value} records require status_rationale")

    if record.evidence_strength not in set(EvidenceStrength):
        errors.append("invalid evidence_strength")
    if record.record_type not in set(RecordType):
        errors.append("invalid record_type")
    return errors


def validate_verification_result(result: VerificationResult | dict[str, Any]) -> list[str]:
    if not isinstance(result, VerificationResult):
        from .serialization import load_verification_result

        errors = validate_json_document(result, "verification_result.schema.json")
        if errors:
            return errors
        try:
            result = load_verification_result(result)
        except (TypeError, ValueError) as exc:
            return [f"verification result deserialization failed: {exc}"]
    errors: list[str] = []
    document = model_to_dict(result)
    errors.extend(validate_json_document(document, "verification_result.schema.json"))
    expected_id = generate_verification_id(
        subject_record_id=result.subject_record_id,
        verifier=result.verifier,
        verification_categories=result.verification_categories,
        overall_status=result.overall_status.value,
        findings=result.findings,
        evidence=result.evidence,
    )
    if result.verification_id != expected_id:
        errors.append("verification_id does not match deterministic identifier")
    if result.overall_status in {
        VerificationStatus.VERIFIED,
        VerificationStatus.VERIFIED_WITH_LIMITATIONS,
    } and not result.evidence:
        errors.append("verified verification results require evidence")
    if result.overall_status == VerificationStatus.VERIFIED_WITH_LIMITATIONS and not result.limitations:
        errors.append("verified_with_limitations verification results require limitations")
    if result.overall_status in {
        VerificationStatus.CONTESTED,
        VerificationStatus.REJECTED,
        VerificationStatus.DEPRECATED,
    } and not str(result.rationale or "").strip():
        errors.append(f"{result.overall_status.value} verification results require rationale")
    return errors


def validate_update_proposal(proposal: UpdateProposal | dict[str, Any]) -> list[str]:
    if not isinstance(proposal, UpdateProposal):
        from .serialization import load_update_proposal

        errors = validate_json_document(proposal, "update_proposal.schema.json")
        if errors:
            return errors
        try:
            proposal = load_update_proposal(proposal)
        except (TypeError, ValueError) as exc:
            return [f"update proposal deserialization failed: {exc}"]
    errors: list[str] = []
    document = model_to_dict(proposal)
    errors.extend(validate_json_document(document, "update_proposal.schema.json"))
    expected_id = generate_update_proposal_id(
        operation=proposal.operation,
        proposer=proposal.proposer,
        target_record_id=proposal.target_record_id,
        target_relation=proposal.target_relation,
        proposed_payload=proposal.proposed_payload,
        rationale=proposal.rationale,
    )
    if proposal.proposal_id != expected_id:
        errors.append("proposal_id does not match deterministic identifier")

    if proposal.operation == ProposalOperation.ADD_RECORD:
        if proposal.target_record_id is not None:
            errors.append("ADD_RECORD must not set target_record_id")
        if not isinstance(proposal.proposed_payload, dict) or not proposal.proposed_payload:
            errors.append("ADD_RECORD requires proposed_payload")
    elif proposal.operation == ProposalOperation.UPDATE_RECORD:
        if not proposal.target_record_id:
            errors.append("UPDATE_RECORD requires target_record_id")
        if not isinstance(proposal.proposed_payload, dict) or not proposal.proposed_payload:
            errors.append("UPDATE_RECORD requires proposed_payload")
    elif proposal.operation == ProposalOperation.ADD_RELATION:
        if not proposal.target_record_id:
            errors.append("ADD_RELATION requires target_record_id")
        if not isinstance(proposal.target_relation, dict) or not proposal.target_relation:
            errors.append("ADD_RELATION requires target_relation")
    elif proposal.operation in {ProposalOperation.CONTEST_RECORD, ProposalOperation.DEPRECATE_RECORD}:
        if not proposal.target_record_id:
            errors.append(f"{proposal.operation.value} requires target_record_id")
        if proposal.proposed_payload not in (None, {}):
            errors.append(f"{proposal.operation.value} must not carry proposed_payload")
    if proposal.status not in set(ProposalStatus):
        errors.append("invalid proposal status")
    return errors
