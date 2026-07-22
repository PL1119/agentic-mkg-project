"""Strict parsing and validation for Phase 3A3 Verifier outputs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import VerificationStatus, model_to_dict
from src.engineering_knowledge_builder.output_models import FieldSupportAnnotation

from .constants import PROJECT_ROOT, VERIFIER_OUTPUT_SCHEMA_VERSION
from .output_models import (
    CategoryStatus,
    EngineeringKnowledgeVerificationResult,
    ParsedVerifierOutput,
    RecommendedLifecycleStatus,
    Severity,
    VerificationCategory,
    VerificationCheckResult,
    VerifierRejectedOutput,
)


SCHEMA_DIR = PROJECT_ROOT / "schemas" / "engineering_knowledge_verifier"


def _load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def _schema_errors(value: Any, rule: dict[str, Any], path: str = "$") -> list[str]:
    errors: list[str] = []
    expected = rule.get("type")
    type_checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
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
    if isinstance(value, dict):
        for name in rule.get("required", []):
            if name not in value:
                errors.append(f"{path}: missing required property {name!r}")
        for name, child_rule in rule.get("properties", {}).items():
            if name in value:
                errors.extend(_schema_errors(value[name], child_rule, f"{path}.{name}"))
    if isinstance(value, list) and "items" in rule:
        for index, item in enumerate(value):
            errors.extend(_schema_errors(item, rule["items"], f"{path}[{index}]"))
    return errors


def _build_check_result(item: dict[str, Any]) -> VerificationCheckResult:
    return VerificationCheckResult(
        category=VerificationCategory(item["category"]),
        status=CategoryStatus(item["status"]),
        summary=item["summary"],
        findings=list(item.get("findings", [])),
        evidence_ids=list(item.get("evidence_ids", [])),
        affected_fields=list(item.get("affected_fields", [])),
        severity=Severity(item.get("severity", Severity.INFORMATIONAL.value)),
        confidence=str(item.get("confidence", "moderate")),
        required_follow_up=list(item.get("required_follow_up", [])),
        verifier_notes=list(item.get("verifier_notes", [])),
        review_mode=str(item.get("review_mode", "")),
    )


def _build_verification_result(item: dict[str, Any]) -> EngineeringKnowledgeVerificationResult:
    return EngineeringKnowledgeVerificationResult(
        verification_id=item["verification_id"],
        subject_record_id=item["subject_record_id"],
        verifier=item["verifier"],
        verification_categories=list(item.get("verification_categories", [])),
        overall_status=VerificationStatus(item["overall_status"]),
        findings=list(item.get("findings", [])),
        limitations=list(item.get("limitations", [])),
        evidence=list(item.get("evidence", [])),
        timestamp=item["timestamp"],
        rationale=item.get("rationale"),
        source_proposal_id=item.get("source_proposal_id"),
        verifier_packet_id=item.get("verifier_packet_id"),
        verifier_identity=item.get("verifier_identity", item["verifier"]),
        verifier_version=item.get("verifier_version", ""),
        category_results=[_build_check_result(check) for check in item.get("category_results", [])],
        overall_summary=item.get("overall_summary", ""),
        supported_claims=list(item.get("supported_claims", [])),
        unsupported_claims=list(item.get("unsupported_claims", [])),
        contradicted_claims=list(item.get("contradicted_claims", [])),
        missing_information=list(item.get("missing_information", [])),
        requested_revisions=list(item.get("requested_revisions", [])),
        recommended_lifecycle_status=RecommendedLifecycleStatus(item["recommended_lifecycle_status"]),
        schema_version=item.get("schema_version", VERIFIER_OUTPUT_SCHEMA_VERSION),
        authoritative=bool(item.get("authoritative", False)),
        assessment_mode=item.get("assessment_mode", ""),
    )


def parse_verifier_output(raw_output: str, packet: dict[str, Any], *, raw_output_path: str | Path | None = None) -> ParsedVerifierOutput:
    result = ParsedVerifierOutput(
        verifier_packet_id=packet["verifier_packet_id"],
        raw_output_path=str(raw_output_path) if raw_output_path is not None else None,
        field_support_annotations=[
            item if isinstance(item, FieldSupportAnnotation) else FieldSupportAnnotation(**item)
            for item in packet.get("field_support_annotations", [])
        ],
    )
    try:
        document = json.loads(raw_output)
    except json.JSONDecodeError as exc:
        result.parser_errors.append(f"malformed JSON: {exc}")
        return result

    schema_errors = _schema_errors(document, _load_schema("verifier_output.schema.json"))
    if schema_errors:
        result.parser_errors.extend(schema_errors)
        return result
    if document.get("schema_version") != VERIFIER_OUTPUT_SCHEMA_VERSION:
        result.parser_errors.append("unsupported verifier output schema_version")
        return result
    if document.get("authoritative"):
        result.parser_errors.append("verifier output must remain non-authoritative")
        return result
    if document.get("verifier_packet_id") != packet["verifier_packet_id"]:
        result.parser_errors.append("verifier_packet_id does not match the parsed packet")
        return result

    verification_result = _build_verification_result(document["verification_result"])
    known_evidence = {
        item.get("evidence_id")
        for item in packet.get("source_evidence", [])
        if item.get("evidence_id")
    }
    invalid_evidence = [evidence_id for evidence_id in verification_result.evidence if evidence_id not in known_evidence]
    for check in verification_result.category_results:
        invalid_evidence.extend([evidence_id for evidence_id in check.evidence_ids if evidence_id not in known_evidence])
    if invalid_evidence:
        result.parser_errors.append(f"unknown evidence ids referenced: {sorted(set(invalid_evidence))}")
        return result

    if verification_result.authoritative:
        result.parser_errors.append("verification_result must remain non-authoritative")
        return result
    if verification_result.overall_status == VerificationStatus.VERIFIED:
        severe_issues = [
            check
            for check in verification_result.category_results
            if check.status not in {CategoryStatus.SUPPORTED, CategoryStatus.NOT_APPLICABLE}
        ]
        if severe_issues or not verification_result.evidence:
            result.parser_errors.append("verified recommendation requires universally supported category results and evidence")
            return result
    if verification_result.overall_status == VerificationStatus.VERIFIED_WITH_LIMITATIONS and not verification_result.limitations:
        result.parser_errors.append("verified_with_limitations requires limitations")
        return result
    major_contradiction = any(
        check.status == CategoryStatus.CONTRADICTED and check.severity in {Severity.MAJOR, Severity.CRITICAL}
        for check in verification_result.category_results
    )
    if major_contradiction and verification_result.recommended_lifecycle_status not in {
        RecommendedLifecycleStatus.CONTESTED,
        RecommendedLifecycleStatus.REJECTED,
    }:
        result.parser_errors.append("contradicted major claims must recommend contested or rejected")
        return result
    insufficient_info = any(check.status == CategoryStatus.INSUFFICIENT_INFORMATION for check in verification_result.category_results)
    if insufficient_info and verification_result.recommended_lifecycle_status == RecommendedLifecycleStatus.VERIFIED:
        result.parser_errors.append("incomplete evidence must not recommend verified")
        return result

    result.verification_result = verification_result
    result.deterministic_failures = list(document.get("deterministic_failures", []))
    return result
