"""Strict parsing and validation for Builder outputs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import (
    VerificationStatus,
    generate_evidence_id,
    generate_record_id,
    load_engineering_knowledge_record,
    validate_engineering_knowledge_record,
)

from .constants import BUILDER_OUTPUT_SCHEMA_VERSION
from .output_models import BuilderRejectedCandidate, FieldSupportAnnotation, ParsedBuilderOutput, ParsedCandidate
from .input_packets import BuilderInputPacket


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = PROJECT_ROOT / "schemas" / "engineering_knowledge_builder"



def _load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def _schema_errors(value: Any, rule: dict[str, Any], path: str = "$") -> list[str]:
    errors: list[str] = []
    expected = rule.get("type")
    type_checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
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


def _validate_builder_output_document(document: dict[str, Any]) -> list[str]:
    return _schema_errors(document, _load_schema("builder_output.schema.json"))


def _validate_field_support_annotations(annotations: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    for index, annotation in enumerate(annotations):
        label = annotation.get("label")
        if label == "inferred":
            if not str(annotation.get("rationale") or "").strip():
                errors.append(f"field_support_annotations[{index}] inferred labels require rationale")
            if not annotation.get("supporting_evidence_ids"):
                errors.append(f"field_support_annotations[{index}] inferred labels require supporting_evidence_ids")
            if not str(annotation.get("confidence") or "").strip():
                errors.append(f"field_support_annotations[{index}] inferred labels require confidence")
            if not str(annotation.get("warning") or "").strip():
                errors.append(f"field_support_annotations[{index}] inferred labels require warning")
    return errors


def _recompute_ids(candidate: dict[str, Any], packet: BuilderInputPacket) -> list[str]:
    audit_notes = []
    candidate["record_id"] = generate_record_id(
        record_type=candidate.get("record_type", "equation"),
        paper_id=packet.paper_id,
        page=packet.page,
        section_id=packet.section_id,
        chunk_id=packet.chunk_id,
        normalized_equation=candidate.get("normalized_equation"),
        name=candidate.get("name"),
    )
    audit_notes.append("record_id recomputed from deterministic source-scoped fields")
    for evidence in candidate.get("evidence", []):
        evidence["evidence_id"] = generate_evidence_id(
            paper_id=evidence.get("paper_id") or packet.paper_id,
            source_file=evidence.get("source_file") or packet.source_file,
            page=evidence.get("page"),
            section_id=evidence.get("section_id"),
            chunk_id=evidence.get("chunk_id"),
            evidence_text=evidence.get("evidence_text", ""),
        )
    if candidate.get("verification_status") != VerificationStatus.UNVERIFIED.value:
        audit_notes.append("candidate carried unsupported verification status and must be rejected")
    return audit_notes


def parse_builder_output(
    raw_output: str,
    packet: BuilderInputPacket,
    *,
    raw_output_path: str | Path | None = None,
) -> ParsedBuilderOutput:
    output = ParsedBuilderOutput(
        source_packet_id=packet.packet_id,
        raw_output_path=str(raw_output_path) if raw_output_path is not None else None,
    )
    try:
        document = json.loads(raw_output)
    except json.JSONDecodeError as exc:
        output.parser_errors.append(f"malformed JSON: {exc}")
        return output

    schema_errors = _validate_builder_output_document(document)
    if schema_errors:
        output.parser_errors.extend(schema_errors)
        return output

    if document.get("schema_version") != BUILDER_OUTPUT_SCHEMA_VERSION:
        output.parser_errors.append("unsupported builder output schema_version")
        return output
    if document.get("source_packet_id") != packet.packet_id:
        output.parser_errors.append("source_packet_id does not match the packet being parsed")
        return output
    annotation_errors = _validate_field_support_annotations(document.get("field_support_annotations", []))
    if annotation_errors:
        output.parser_errors.extend(annotation_errors)
        return output
    packet_annotations = [FieldSupportAnnotation(**item) for item in document.get("field_support_annotations", [])]

    for index, candidate in enumerate(document.get("candidate_records", [])):
        if not isinstance(candidate, dict):
            output.rejected_candidates.append(
                BuilderRejectedCandidate(
                    candidate_name=f"candidate_{index}",
                    reason="candidate record is not an object",
                )
            )
            continue
        provenance = candidate.get("provenance")
        if not isinstance(provenance, dict) or not provenance.get("paper_id") or not provenance.get("source_file"):
            output.rejected_candidates.append(
                BuilderRejectedCandidate(
                    candidate_name=str(candidate.get("name") or f"candidate_{index}"),
                    reason="missing required provenance",
                )
            )
            continue
        audit_notes = _recompute_ids(candidate, packet)
        if candidate.get("verification_status") != VerificationStatus.UNVERIFIED.value:
            output.rejected_candidates.append(
                BuilderRejectedCandidate(
                    candidate_name=str(candidate.get("name") or f"candidate_{index}"),
                    reason="unsupported verified status",
                    details=audit_notes,
                )
            )
            continue
        try:
            record = load_engineering_knowledge_record(candidate)
        except (TypeError, ValueError) as exc:
            output.rejected_candidates.append(
                BuilderRejectedCandidate(
                    candidate_name=str(candidate.get("name") or f"candidate_{index}"),
                    reason="record deserialization failed",
                    details=[str(exc)],
                )
            )
            continue
        validation_errors = validate_engineering_knowledge_record(record)
        if validation_errors:
            output.rejected_candidates.append(
                BuilderRejectedCandidate(
                    candidate_name=record.name,
                    reason="validation failed",
                    details=validation_errors,
                )
            )
            continue
        output.valid_records.append(
            ParsedCandidate(
                record=record,
                field_support_annotations=packet_annotations,
                audit_notes=audit_notes,
            )
        )
    return output
