"""Request contracts for the Phase 3C1 engineering implementer."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from enum import Enum
from typing import Any

from .constants import REAL_EXECUTION_MODE, REQUEST_SCHEMA_VERSION


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class ImplementerDetailLevel(StringEnum):
    BRIEF = "brief"
    STANDARD = "standard"
    DETAILED = "detailed"


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


def generate_request_id(original_query: str, retrieval_result_id: str, execution_mode: str) -> str:
    return f"engr_impl_request_{_stable_hash([original_query.strip().lower(), retrieval_result_id, execution_mode])}"


@dataclass(slots=True)
class EngineeringImplementerRequest:
    request_id: str
    original_query: str
    engineering_query: dict[str, Any]
    retrieval_result_id: str
    retrieval_result_path: str | None = None
    retrieval_result: dict[str, Any] | None = None
    requested_detail_level: str = ImplementerDetailLevel.STANDARD.value
    allow_pending_information_display: bool = False
    maximum_models_to_discuss: int = 2
    execution_mode: str = REAL_EXECUTION_MODE
    schema_version: str = REQUEST_SCHEMA_VERSION


def build_implementer_request(
    original_query: str,
    retrieval_result: dict[str, Any],
    *,
    retrieval_result_path: str | None = None,
    requested_detail_level: str = ImplementerDetailLevel.STANDARD.value,
    allow_pending_information_display: bool = False,
    maximum_models_to_discuss: int = 2,
    execution_mode: str = REAL_EXECUTION_MODE,
) -> EngineeringImplementerRequest:
    return EngineeringImplementerRequest(
        request_id=generate_request_id(original_query, retrieval_result.get("result_id", ""), execution_mode),
        original_query=original_query,
        engineering_query=dict(retrieval_result.get("query", {})),
        retrieval_result_id=retrieval_result.get("result_id", ""),
        retrieval_result_path=retrieval_result_path,
        retrieval_result=retrieval_result,
        requested_detail_level=requested_detail_level,
        allow_pending_information_display=allow_pending_information_display,
        maximum_models_to_discuss=maximum_models_to_discuss,
        execution_mode=execution_mode,
    )
