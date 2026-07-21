"""Deterministic serialization helpers for engineering knowledge models."""

from __future__ import annotations

import json
from dataclasses import fields, is_dataclass
from enum import Enum
from pathlib import Path
from typing import Any, TypeVar

from .models import (
    AlternativeModelReference,
    Condition,
    ConditionType,
    EngineeringKnowledgeRecord,
    Evidence,
    EvidenceStrength,
    EvidenceType,
    ExtractionStatus,
    ImplementationStep,
    LifecycleTransition,
    Parameter,
    ProposalOperation,
    ProposalStatus,
    Provenance,
    Quantity,
    RecordType,
    SourceScope,
    UnitDefinition,
    UpdateProposal,
    ValidityRange,
    VerificationResult,
    VerificationStatus,
)


T = TypeVar("T")


def model_to_dict(value: Any) -> Any:
    if isinstance(value, Enum):
        return value.value
    if is_dataclass(value):
        result = {}
        for field_info in fields(value):
            result[field_info.name] = model_to_dict(getattr(value, field_info.name))
        return result
    if isinstance(value, list):
        return [model_to_dict(item) for item in value]
    if isinstance(value, dict):
        return {str(key): model_to_dict(item) for key, item in value.items()}
    return value


def _coerce_enum(enum_type, value):
    if value is None or isinstance(value, enum_type):
        return value
    return enum_type(value)


def _load_unit(data: dict[str, Any] | None) -> UnitDefinition | None:
    if data is None:
        return None
    return UnitDefinition(**data)


def _load_range(data: dict[str, Any] | None) -> ValidityRange | None:
    if data is None:
        return None
    payload = dict(data)
    payload["unit"] = _load_unit(payload.get("unit"))
    return ValidityRange(**payload)


def _load_quantity(data: dict[str, Any]) -> Quantity:
    payload = dict(data)
    payload["unit"] = _load_unit(payload.get("unit"))
    return Quantity(**payload)


def _load_parameter(data: dict[str, Any]) -> Parameter:
    payload = dict(data)
    payload["unit"] = _load_unit(payload.get("unit"))
    payload["known_range"] = _load_range(payload.get("known_range"))
    return Parameter(**payload)


def _load_condition(data: dict[str, Any]) -> Condition:
    payload = dict(data)
    payload["condition_type"] = _coerce_enum(ConditionType, payload.get("condition_type"))
    payload["structured_range"] = _load_range(payload.get("structured_range"))
    return Condition(**payload)


def _load_evidence(data: dict[str, Any]) -> Evidence:
    payload = dict(data)
    payload["evidence_type"] = _coerce_enum(EvidenceType, payload.get("evidence_type"))
    payload["evidence_strength"] = _coerce_enum(EvidenceStrength, payload.get("evidence_strength"))
    return Evidence(**payload)


def _load_provenance(data: dict[str, Any]) -> Provenance:
    return Provenance(**data)


def _load_implementation_step(data: dict[str, Any]) -> ImplementationStep:
    return ImplementationStep(**data)


def _load_alternative(data: dict[str, Any]) -> AlternativeModelReference:
    return AlternativeModelReference(**data)


def _load_transition(data: dict[str, Any]) -> LifecycleTransition:
    payload = dict(data)
    payload["prior_status"] = _coerce_enum(type(LifecycleTransition.__dataclass_fields__["prior_status"].default), payload.get("prior_status"))  # pragma: no cover
    raise RuntimeError("LifecycleTransition loader should not use implicit enum discovery.")


def _build_transition(data: dict[str, Any]) -> LifecycleTransition:
    payload = dict(data)
    from .models import LifecycleStatus

    payload["prior_status"] = _coerce_enum(LifecycleStatus, payload.get("prior_status"))
    payload["new_status"] = _coerce_enum(LifecycleStatus, payload.get("new_status"))
    return LifecycleTransition(**payload)


def load_engineering_knowledge_record(data: dict[str, Any]) -> EngineeringKnowledgeRecord:
    payload = dict(data)
    payload["record_type"] = _coerce_enum(RecordType, payload.get("record_type"))
    payload["source_scope"] = SourceScope(**payload["source_scope"])
    payload["provenance"] = _load_provenance(payload["provenance"])
    payload["extraction_status"] = _coerce_enum(ExtractionStatus, payload.get("extraction_status"))
    payload["verification_status"] = _coerce_enum(VerificationStatus, payload.get("verification_status"))
    payload["transition_history"] = [_build_transition(item) for item in payload.get("transition_history", [])]
    payload["inputs"] = [_load_quantity(item) for item in payload.get("inputs", [])]
    payload["outputs"] = [_load_quantity(item) for item in payload.get("outputs", [])]
    payload["variables"] = [_load_quantity(item) for item in payload.get("variables", [])]
    payload["parameters"] = [_load_parameter(item) for item in payload.get("parameters", [])]
    payload["assumptions"] = [_load_condition(item) for item in payload.get("assumptions", [])]
    payload["initial_conditions"] = [_load_condition(item) for item in payload.get("initial_conditions", [])]
    payload["boundary_conditions"] = [_load_condition(item) for item in payload.get("boundary_conditions", [])]
    payload["validity_conditions"] = [_load_condition(item) for item in payload.get("validity_conditions", [])]
    payload["validity_ranges"] = [_load_range(item) for item in payload.get("validity_ranges", [])]
    payload["invalidity_conditions"] = [_load_condition(item) for item in payload.get("invalidity_conditions", [])]
    payload["implementation_procedure"] = [
        _load_implementation_step(item) for item in payload.get("implementation_procedure", [])
    ]
    payload["alternatives"] = [_load_alternative(item) for item in payload.get("alternatives", [])]
    payload["evidence"] = [_load_evidence(item) for item in payload.get("evidence", [])]
    payload["evidence_strength"] = _coerce_enum(EvidenceStrength, payload.get("evidence_strength"))
    return EngineeringKnowledgeRecord(**payload)


def load_verification_result(data: dict[str, Any]) -> VerificationResult:
    payload = dict(data)
    payload["overall_status"] = _coerce_enum(VerificationStatus, payload.get("overall_status"))
    return VerificationResult(**payload)


def load_update_proposal(data: dict[str, Any]) -> UpdateProposal:
    payload = dict(data)
    payload["operation"] = _coerce_enum(ProposalOperation, payload.get("operation"))
    payload["status"] = _coerce_enum(ProposalStatus, payload.get("status"))
    return UpdateProposal(**payload)


def write_json_file(value: Any, path: str | Path) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = model_to_dict(value)
    text = json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True)
    target.write_text(text + "\n", encoding="utf-8")
    return target


def load_json_file(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))
