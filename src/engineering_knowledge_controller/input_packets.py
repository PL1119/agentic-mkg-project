"""Deterministic controller packet generation for Phase 3A4."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge.serialization import load_json_file

from .constants import CONTROLLER_INPUT_SCHEMA_VERSION, PROJECT_ROOT, VERIFIER_OUTPUT_ROOT
from .output_models import ControllerInputPacket, ControllerTraceability


SCHEMA_DIR = PROJECT_ROOT / "schemas" / "engineering_knowledge_controller"


def _normalize(value: Any) -> str:
    return " ".join(str(value or "").strip().lower().split())


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_controller_packet_id(
    *,
    reviewed_proposal_id: str,
    verification_result_id: str,
    subject_record_id: str,
) -> str:
    fingerprint = _stable_hash([
        _normalize(reviewed_proposal_id),
        _normalize(verification_result_id),
        _normalize(subject_record_id),
    ])
    return f"controller_packet_{fingerprint}"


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


def validate_controller_input_packet_document(document: dict[str, Any]) -> list[str]:
    errors = _schema_errors(document, load_schema("controller_input_packet.schema.json"))
    expected_id = generate_controller_packet_id(
        reviewed_proposal_id=document.get("reviewed_proposal_id", ""),
        verification_result_id=document.get("verification_result_id", ""),
        subject_record_id=document.get("subject_record_id", ""),
    )
    if document.get("controller_packet_id") != expected_id:
        errors.append("controller_packet_id does not match deterministic identifier")
    traceability = document.get("traceability", {})
    if document.get("reviewed_proposal", {}).get("proposal_id") != document.get("reviewed_proposal_id"):
        errors.append("reviewed proposal linkage is inconsistent")
    if document.get("reviewed_proposal", {}).get("verification_result_id") != document.get("verification_result_id"):
        errors.append("verification result linkage is inconsistent")
    if document.get("reviewed_proposal", {}).get("subject_record_id") != document.get("subject_record_id"):
        errors.append("subject record linkage is inconsistent")
    if traceability.get("reviewed_proposal_id") != document.get("reviewed_proposal_id"):
        errors.append("traceability reviewed proposal linkage is inconsistent")
    return errors


def inspect_phase3a3_outputs() -> dict[str, Any]:
    reviewed_dir = VERIFIER_OUTPUT_ROOT / "reviewed_proposals"
    results_dir = VERIFIER_OUTPUT_ROOT / "verification_results"
    return {
        "selected_input_unit": "reviewed_proposal_plus_verification_result",
        "artifact_counts": {
            "reviewed_proposals": len(list(reviewed_dir.glob("*.json"))),
            "verification_results": len(list(results_dir.glob("*.json"))),
        },
        "selection_rationale": [
            "Reviewed proposals are the authoritative Phase 3A4 entry point because they preserve Builder intent plus Verifier recommendation metadata.",
            "Linked verification results are joined by verification_result_id to recover category-level findings without reading any production graph artifact.",
            "Embedded Builder payloads preserve paper, page, section, chunk, evidence, and provenance traceability in one deterministic packet.",
        ],
    }


def _load_verification_results() -> dict[str, dict[str, Any]]:
    results_dir = VERIFIER_OUTPUT_ROOT / "verification_results"
    return {
        payload["verification_id"]: payload
        for payload in (
            load_json_file(path)
            for path in sorted(results_dir.glob("*.json"))
        )
    }


def build_controller_packets() -> list[ControllerInputPacket]:
    reviewed_dir = VERIFIER_OUTPUT_ROOT / "reviewed_proposals"
    verification_results = _load_verification_results()
    packets: list[ControllerInputPacket] = []
    for path in sorted(reviewed_dir.glob("*.json")):
        reviewed = load_json_file(path)
        verification = verification_results[reviewed["verification_result_id"]]
        record = reviewed["original_proposal"]["proposed_payload"]["record"]
        provenance = record.get("provenance", {})
        traceability = ControllerTraceability(
            paper_id=provenance.get("paper_id", ""),
            source_file=provenance.get("source_file"),
            page=provenance.get("page"),
            section_id=provenance.get("section_id"),
            section_name=provenance.get("section_name"),
            chunk_id=provenance.get("chunk_id"),
            source_builder_packet_id=reviewed.get("source_builder_packet_id"),
            original_builder_proposal_id=reviewed.get("original_proposal_id"),
            reviewed_proposal_id=reviewed.get("proposal_id"),
            verification_result_id=reviewed.get("verification_result_id"),
            subject_record_id=reviewed.get("subject_record_id"),
            provenance=provenance,
        )
        packets.append(
            ControllerInputPacket(
                controller_packet_id=generate_controller_packet_id(
                    reviewed_proposal_id=reviewed["proposal_id"],
                    verification_result_id=reviewed["verification_result_id"],
                    subject_record_id=reviewed["subject_record_id"],
                ),
                reviewed_proposal_id=reviewed["proposal_id"],
                original_builder_proposal_id=reviewed["original_proposal_id"],
                source_builder_packet_id=reviewed["source_builder_packet_id"],
                verification_result_id=reviewed["verification_result_id"],
                subject_record_id=reviewed["subject_record_id"],
                reviewed_proposal=reviewed,
                verification_result=verification,
                traceability=traceability,
                builder_limitations=list(reviewed["original_proposal"]["proposed_payload"]["record"].get("limitations", [])),
                verifier_limitations=list(reviewed.get("limitations", [])),
                requested_revisions=list(reviewed.get("requested_revisions", [])),
                evidence_references=list(reviewed.get("evidence_references", [])),
                schema_version=CONTROLLER_INPUT_SCHEMA_VERSION,
            )
        )
    return packets
