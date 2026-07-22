"""Deterministic input-packet generation for the Phase 3A3 Verifier prototype."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.engineering_knowledge_builder.output_models import FieldSupportAnnotation

from .constants import BUILDER_OUTPUT_ROOT, PROJECT_ROOT, VERIFIER_INPUT_SCHEMA_VERSION


@dataclass(slots=True)
class VerifierInputPacket:
    verifier_packet_id: str
    source_builder_packet_id: str
    engineering_record: dict[str, Any]
    update_proposal: dict[str, Any]
    field_support_annotations: list[FieldSupportAnnotation] = field(default_factory=list)
    builder_confidence_notes: list[str] = field(default_factory=list)
    builder_unsupported_notes: list[str] = field(default_factory=list)
    source_evidence: list[dict[str, Any]] = field(default_factory=list)
    source_provenance: dict[str, Any] = field(default_factory=dict)
    original_equation_text: str | None = None
    normalized_equation_text: str | None = None
    source_text_context: str = ""
    existing_variable_definitions: list[dict[str, Any]] = field(default_factory=list)
    existing_assumptions: list[str] = field(default_factory=list)
    applicable_materials: list[str] = field(default_factory=list)
    applicable_regimes: list[str] = field(default_factory=list)
    implementation_guidance: list[dict[str, Any]] = field(default_factory=list)
    schema_version: str = VERIFIER_INPUT_SCHEMA_VERSION


def _normalize_text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "").strip().lower())


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_verifier_packet_id(
    *,
    source_builder_packet_id: str,
    proposal_id: str,
    subject_record_id: str,
) -> str:
    fingerprint = _stable_hash(
        [
            _normalize_text(source_builder_packet_id),
            _normalize_text(proposal_id),
            _normalize_text(subject_record_id),
        ]
    )
    return f"verifier_packet_{fingerprint}"


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def inspect_phase3a2_outputs() -> dict[str, Any]:
    proposal_paths = sorted((BUILDER_OUTPUT_ROOT / "update_proposals").glob("*.json"))
    raw_output_paths = sorted((BUILDER_OUTPUT_ROOT / "raw_outputs").glob("*.json"))
    packet_paths = sorted((BUILDER_OUTPUT_ROOT / "packets").glob("*.json"))
    validated_record_paths = sorted((BUILDER_OUTPUT_ROOT / "validated_records").glob("*.json"))
    return {
        "artifact_counts": {
            "validated_records": len(validated_record_paths),
            "update_proposals": len(proposal_paths),
            "raw_outputs": len(raw_output_paths),
            "builder_packets": len(packet_paths),
        },
        "selected_input_unit": "proposal_anchored_join",
        "selection_rationale": [
            "The Builder proposal is the strongest anchor because it already contains the proposed EngineeringKnowledgeRecord and field-support annotations.",
            "The matching Builder raw output contributes confidence notes and unsupported-field notes without mutating any A2 artifact.",
            "The embedded Builder source packet preserves page, section, chunk, and source-text provenance in the same deterministic join.",
        ],
    }


def _raw_output_by_packet_id() -> dict[str, dict[str, Any]]:
    outputs = {}
    for path in (BUILDER_OUTPUT_ROOT / "raw_outputs").glob("*.json"):
        document = _load_json(path)
        packet_id = document.get("source_packet_id")
        if packet_id:
            outputs[packet_id] = document
    return outputs


def _field_annotations(items: list[dict[str, Any]]) -> list[FieldSupportAnnotation]:
    return [FieldSupportAnnotation(**item) for item in items]


def build_verifier_packets() -> list[VerifierInputPacket]:
    raw_outputs = _raw_output_by_packet_id()
    packets: list[VerifierInputPacket] = []
    for proposal_path in sorted((BUILDER_OUTPUT_ROOT / "update_proposals").glob("*.json")):
        proposal = _load_json(proposal_path)
        payload = proposal.get("proposed_payload", {})
        source_packet = payload.get("source_packet", {})
        engineering_record = payload.get("record", {})
        field_support = _field_annotations(payload.get("field_support_annotations", []))
        source_builder_packet_id = str(source_packet.get("packet_id", ""))
        raw_output = raw_outputs.get(source_builder_packet_id, {})
        verifier_packet_id = generate_verifier_packet_id(
            source_builder_packet_id=source_builder_packet_id,
            proposal_id=str(proposal.get("proposal_id", "")),
            subject_record_id=str(engineering_record.get("record_id", "")),
        )
        packets.append(
            VerifierInputPacket(
                verifier_packet_id=verifier_packet_id,
                source_builder_packet_id=source_builder_packet_id,
                engineering_record=engineering_record,
                update_proposal=proposal,
                field_support_annotations=field_support,
                builder_confidence_notes=list(raw_output.get("confidence_notes", [])),
                builder_unsupported_notes=list(raw_output.get("unsupported_notes", [])),
                source_evidence=list(engineering_record.get("evidence", [])),
                source_provenance=dict(engineering_record.get("provenance", {})),
                original_equation_text=engineering_record.get("original_equation"),
                normalized_equation_text=engineering_record.get("normalized_equation"),
                source_text_context=str(source_packet.get("raw_source_text", "")),
                existing_variable_definitions=list(source_packet.get("variable_definitions", [])),
                existing_assumptions=list(source_packet.get("assumptions", [])),
                applicable_materials=list(engineering_record.get("applicable_materials", [])),
                applicable_regimes=list(engineering_record.get("applicable_regimes", [])),
                implementation_guidance=list(engineering_record.get("implementation_procedure", [])),
            )
        )
    return packets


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


def validate_verifier_input_packet_document(document: dict[str, Any]) -> list[str]:
    schema_path = PROJECT_ROOT / "schemas" / "engineering_knowledge_verifier" / "verifier_input_packet.schema.json"
    schema = _load_json(schema_path)
    return _schema_errors(document, schema)
