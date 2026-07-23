"""Request models for grounded engineering answer generation."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import (
    ANSWER_TYPE_ENGINEERING_ANSWER,
    REAL_EXECUTION_MODE,
    REQUEST_SCHEMA_VERSION,
)


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class AnswerType(StringEnum):
    MODEL_RECOMMENDATION = "model_recommendation"
    EQUATION_EXPLANATION = "equation_explanation"
    APPLICABILITY_ASSESSMENT = "applicability_assessment"
    IMPLEMENTATION_GUIDANCE = "implementation_guidance"
    MISSING_INPUT_ANALYSIS = "missing_input_analysis"
    MODEL_COMPARISON = "model_comparison"
    ENGINEERING_ANSWER = "engineering_answer"


class DetailLevel(StringEnum):
    BRIEF = "brief"
    STANDARD = "standard"
    DETAILED = "detailed"


class ExecutionMode(StringEnum):
    REAL_GOVERNED = "REAL_GOVERNED"
    SYNTHETIC_EVALUATION = "SYNTHETIC_EVALUATION"


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


def generate_request_id(original_user_query: str, retrieval_result_id: str, answer_type: str, execution_mode: str) -> str:
    return f"engr_answer_request_{_stable_hash([original_user_query.strip().lower(), retrieval_result_id, answer_type, execution_mode])}"


@dataclass(slots=True)
class EngineeringAnswerRequest:
    request_id: str
    original_user_query: str
    engineering_query: dict[str, Any]
    retrieval_result_id: str
    retrieval_result_path: str | None = None
    retrieval_result: dict[str, Any] | None = None
    requested_answer_type: str = ANSWER_TYPE_ENGINEERING_ANSWER
    requested_detail_level: str = DetailLevel.STANDARD.value
    implementation_requested: bool = False
    comparison_requested: bool = False
    evidence_requirement: str = "preferred"
    maximum_models_to_discuss: int = 2
    allow_pending_information_display: bool = False
    execution_mode: str = REAL_EXECUTION_MODE
    schema_version: str = REQUEST_SCHEMA_VERSION


def build_engineering_answer_request(
    original_user_query: str,
    retrieval_result: dict[str, Any],
    *,
    retrieval_result_path: str | None = None,
    requested_answer_type: str = ANSWER_TYPE_ENGINEERING_ANSWER,
    requested_detail_level: str = DetailLevel.STANDARD.value,
    implementation_requested: bool | None = None,
    comparison_requested: bool = False,
    evidence_requirement: str = "preferred",
    maximum_models_to_discuss: int = 2,
    allow_pending_information_display: bool = False,
    execution_mode: str = REAL_EXECUTION_MODE,
) -> EngineeringAnswerRequest:
    engineering_query = dict(retrieval_result.get("query", {}))
    if implementation_requested is None:
        implementation_requested = bool(engineering_query.get("implementation_requested", False))
    request_id = generate_request_id(
        original_user_query,
        retrieval_result.get("result_id", ""),
        requested_answer_type,
        execution_mode,
    )
    return EngineeringAnswerRequest(
        request_id=request_id,
        original_user_query=original_user_query,
        engineering_query=engineering_query,
        retrieval_result_id=retrieval_result.get("result_id", ""),
        retrieval_result_path=retrieval_result_path,
        retrieval_result=retrieval_result,
        requested_answer_type=requested_answer_type,
        requested_detail_level=requested_detail_level,
        implementation_requested=implementation_requested,
        comparison_requested=comparison_requested,
        evidence_requirement=evidence_requirement,
        maximum_models_to_discuss=maximum_models_to_discuss,
        allow_pending_information_display=allow_pending_information_display,
        execution_mode=execution_mode,
    )
