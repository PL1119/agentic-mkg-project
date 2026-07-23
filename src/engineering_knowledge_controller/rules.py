"""Deterministic controller decision rules for Phase 3A4."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from .constants import PROJECT_ROOT
from .constants import CONTROLLER_IDENTITY
from .output_models import ControllerDecision, ControllerTraceability, DecisionSeverity, GraphAction


SCHEMA_DIR = PROJECT_ROOT / "schemas" / "engineering_knowledge_controller"


def _normalize(value: Any) -> str:
    return " ".join(str(value or "").strip().lower().split())


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_decision_id(*, controller_packet_id: str, action: GraphAction | str, reasoning_summary: str) -> str:
    action_value = action.value if isinstance(action, GraphAction) else str(action)
    fingerprint = _stable_hash([_normalize(controller_packet_id), _normalize(action_value), _normalize(reasoning_summary)])
    return f"controller_decision_{fingerprint}"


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
        for name, child_rule in rule.get("properties", {}).items():
            if name in value:
                errors.extend(_schema_errors(value[name], child_rule, f"{path}.{name}"))
    if isinstance(value, list) and "items" in rule:
        for index, item in enumerate(value):
            errors.extend(_schema_errors(item, rule["items"], f"{path}[{index}]"))
    return errors


def validate_controller_decision_document(document: dict[str, Any]) -> list[str]:
    errors = _schema_errors(document, _load_schema("controller_decision.schema.json"))
    expected_id = generate_decision_id(
        controller_packet_id=document.get("controller_packet_id", ""),
        action=document.get("action", ""),
        reasoning_summary=document.get("reasoning_summary", ""),
    )
    if document.get("decision_id") != expected_id:
        errors.append("decision_id does not match deterministic identifier")
    if document.get("authoritative") is not False:
        errors.append("controller decisions must remain non-authoritative")
    return errors


def evaluate_controller_packet(packet: dict[str, Any]) -> ControllerDecision:
    verification = packet["verification_result"]
    traceability = ControllerTraceability(**packet["traceability"])
    category_results = verification.get("category_results", [])
    lifecycle = verification.get("recommended_lifecycle_status")
    requested_revisions = list(dict.fromkeys(packet.get("requested_revisions", [])))
    evidence = sorted(set(packet.get("evidence_references", [])))
    reasoning_details: list[str] = []
    blocking_issues: list[str] = []
    severity = DecisionSeverity.INFORMATIONAL

    provenance = traceability.provenance or {}
    provenance_complete = bool(provenance.get("paper_id") and provenance.get("source_file"))
    traceability_complete = all(
        [
            packet.get("reviewed_proposal_id"),
            packet.get("original_builder_proposal_id"),
            packet.get("verification_result_id"),
            packet.get("subject_record_id"),
            traceability.paper_id,
        ]
    )

    contradicted = [item for item in category_results if item.get("status") == "contradicted"]
    unsupported_major = [
        item
        for item in category_results
        if item.get("status") == "unsupported" and item.get("severity") in {"major", "critical"}
    ]
    insufficient = [item for item in category_results if item.get("status") == "insufficient_information"]
    limited = [item for item in category_results if item.get("status") == "supported_with_limitations"]

    if not provenance_complete:
        blocking_issues.append("Provenance is incomplete, so the proposal cannot be accepted.")
    if not traceability_complete:
        blocking_issues.append("Traceability is incomplete across Builder, Verifier, and controller artifacts.")
    if contradicted:
        blocking_issues.append("Verifier reported contradicted scientific findings.")
    if unsupported_major:
        blocking_issues.append("Verifier reported major unsupported scientific claims.")
    if lifecycle in {"rejected", "contested"}:
        blocking_issues.append(f"Verifier lifecycle recommendation is {lifecycle}.")

    if blocking_issues:
        severity = DecisionSeverity.CRITICAL if not provenance_complete or contradicted else DecisionSeverity.MAJOR
        reasoning_details.extend(blocking_issues)
        reasoning_details.append("Controller rules forbid acceptance when provenance is incomplete or contradictions remain unresolved.")
        action = GraphAction.REJECT
        summary = "Reject the proposal because required scientific or traceability conditions were not met."
    elif insufficient or lifecycle in {"under_review", "proposed"} or not evidence:
        severity = DecisionSeverity.MAJOR if insufficient else DecisionSeverity.MINOR
        reasoning_details.append("Verifier left important scientific questions unresolved, so the proposal should wait for stronger evidence.")
        if insufficient:
            reasoning_details.extend(
                [f"{item['category']}: {item['summary']}" for item in insufficient[:5]]
            )
        if not evidence:
            reasoning_details.append("No controller-visible evidence references were attached to the reviewed proposal.")
        action = GraphAction.HOLD_FOR_MORE_EVIDENCE
        summary = "Hold the proposal for more evidence before any graph action is considered."
    elif limited or lifecycle == "verified_with_limitations" or requested_revisions:
        severity = DecisionSeverity.MINOR
        reasoning_details.append("Verifier support is conditional or limited, so revisions should be requested before acceptance.")
        reasoning_details.extend([f"Requested revision: {item}" for item in requested_revisions[:8]])
        action = GraphAction.REQUEST_REVISION
        summary = "Request revision because the proposal is promising but still limited or incomplete."
    elif lifecycle == "verified" and all(item.get("status") == "supported" for item in category_results):
        severity = DecisionSeverity.INFORMATIONAL
        reasoning_details.append("Verifier findings are fully supported and traceability is complete.")
        action = GraphAction.ACCEPT
        summary = "Accept the proposal for future graph integration review."
    else:
        severity = DecisionSeverity.MINOR
        reasoning_details.append("Controller rules were not decisive enough to accept or reject automatically.")
        action = GraphAction.HOLD_FOR_MORE_EVIDENCE
        summary = "Hold the proposal conservatively pending further review."

    return ControllerDecision(
        decision_id=generate_decision_id(
            controller_packet_id=packet["controller_packet_id"],
            action=action,
            reasoning_summary=summary,
        ),
        controller_packet_id=packet["controller_packet_id"],
        reviewed_proposal_id=packet["reviewed_proposal_id"],
        original_builder_proposal_id=packet["original_builder_proposal_id"],
        verification_result_id=packet["verification_result_id"],
        subject_record_id=packet["subject_record_id"],
        action=action,
        reasoning_summary=summary,
        reasoning_details=reasoning_details,
        blocking_issues=blocking_issues,
        requested_revisions=requested_revisions,
        supporting_evidence=evidence,
        controller_identity=CONTROLLER_IDENTITY,
        authoritative=False,
        traceability=traceability,
        severity=severity,
    )
