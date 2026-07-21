"""Deterministic identifier helpers for the engineering knowledge prototype."""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any

from .models import ProposalOperation, RecordType


def normalize_text(value: Any) -> str:
    text = re.sub(r"\s+", " ", str(value or "").strip().lower())
    return text


def _normalize_for_key(value: Any) -> str:
    text = normalize_text(value)
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text)
    return text.strip("_")


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_record_id(
    *,
    record_type: RecordType | str,
    paper_id: str,
    page: int | None = None,
    section_id: str | None = None,
    chunk_id: str | None = None,
    normalized_equation: str | None = None,
    name: str | None = None,
) -> str:
    record_type_value = record_type.value if isinstance(record_type, RecordType) else str(record_type)
    prefix_map = {
        "equation": "ekr_eq",
        "model": "ekr_model",
        "constitutive_law": "ekr_const",
        "governing_equation": "ekr_gov",
        "empirical_correlation": "ekr_emp",
        "algorithm": "ekr_alg",
        "implementation_procedure": "ekr_impl",
        "other": "ekr_other",
    }
    prefix = prefix_map.get(record_type_value, "ekr")
    fingerprint = _stable_hash(
        [
            record_type_value,
            _normalize_for_key(paper_id),
            page,
            _normalize_for_key(section_id),
            _normalize_for_key(chunk_id),
            _normalize_for_key(normalized_equation),
            _normalize_for_key(name),
        ]
    )
    return f"{prefix}_{fingerprint}"


def generate_evidence_id(
    *,
    paper_id: str,
    source_file: str,
    page: int | None = None,
    section_id: str | None = None,
    chunk_id: str | None = None,
    evidence_text: str = "",
) -> str:
    fingerprint = _stable_hash(
        [
            _normalize_for_key(paper_id),
            _normalize_for_key(source_file),
            page,
            _normalize_for_key(section_id),
            _normalize_for_key(chunk_id),
            _normalize_for_key(evidence_text),
        ]
    )
    return f"ev_{fingerprint}"


def generate_verification_id(
    *,
    subject_record_id: str,
    verifier: str,
    verification_categories: list[str],
    overall_status: str,
    findings: list[str],
    evidence: list[str],
) -> str:
    fingerprint = _stable_hash(
        [
            _normalize_for_key(subject_record_id),
            _normalize_for_key(verifier),
            [_normalize_for_key(value) for value in verification_categories],
            _normalize_for_key(overall_status),
            [_normalize_for_key(value) for value in findings],
            [_normalize_for_key(value) for value in evidence],
        ]
    )
    return f"ver_{fingerprint}"


def generate_update_proposal_id(
    *,
    operation: ProposalOperation | str,
    proposer: str,
    target_record_id: str | None = None,
    target_relation: dict[str, Any] | None = None,
    proposed_payload: dict[str, Any] | None = None,
    rationale: str = "",
) -> str:
    operation_value = operation.value if isinstance(operation, ProposalOperation) else str(operation)
    fingerprint = _stable_hash(
        [
            _normalize_for_key(operation_value),
            _normalize_for_key(proposer),
            _normalize_for_key(target_record_id),
            target_relation or {},
            proposed_payload or {},
            _normalize_for_key(rationale),
        ]
    )
    return f"proposal_{fingerprint}"
