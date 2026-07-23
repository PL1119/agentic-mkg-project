"""Typed query models for engineering graph retrieval."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import DEFAULT_MAX_CANDIDATES, DEFAULT_MAX_SUPPORT_NODES, DEFAULT_RETRIEVAL_MODE, QUERY_SCHEMA_VERSION


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class QueryTaskType(StringEnum):
    FIND_EQUATION = "find_equation"
    SELECT_MODEL = "select_model"
    EXPLAIN_MODEL = "explain_model"
    DETERMINE_APPLICABILITY = "determine_applicability"
    RETRIEVE_IMPLEMENTATION = "retrieve_implementation"
    COMPARE_MODELS = "compare_models"
    IDENTIFY_MISSING_INPUTS = "identify_missing_inputs"
    ENGINEERING_QUESTION = "engineering_question"


@dataclass(slots=True)
class QueryConstraint:
    constraint_type: str
    source_phrase: str
    normalized_value: Any
    confidence: float
    method: str
    user_supplied: bool


def _normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().lower())


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


def generate_query_id(natural_language_query: str, *, requested_task_type: str, retrieval_mode: str) -> str:
    return f"engr_query_{_stable_hash([_normalize_text(natural_language_query), requested_task_type, retrieval_mode])}"


@dataclass(slots=True)
class EngineeringQuery:
    query_id: str
    natural_language_query: str
    requested_target_quantities: list[str] = field(default_factory=list)
    known_inputs: list[str] = field(default_factory=list)
    known_materials: list[str] = field(default_factory=list)
    known_operating_conditions: list[dict[str, Any]] = field(default_factory=list)
    known_regimes: list[str] = field(default_factory=list)
    requested_output: str | None = None
    requested_task_type: str = QueryTaskType.ENGINEERING_QUESTION.value
    implementation_requested: bool = False
    evidence_requirement: str = "preferred"
    maximum_candidates: int = DEFAULT_MAX_CANDIDATES
    maximum_support_nodes: int = DEFAULT_MAX_SUPPORT_NODES
    retrieval_mode: str = DEFAULT_RETRIEVAL_MODE
    parsed_constraints: list[QueryConstraint] = field(default_factory=list)
    unresolved_query_requirements: list[str] = field(default_factory=list)
    schema_version: str = QUERY_SCHEMA_VERSION


def make_engineering_query(
    natural_language_query: str,
    *,
    requested_target_quantities: list[str] | None = None,
    known_inputs: list[str] | None = None,
    known_materials: list[str] | None = None,
    known_operating_conditions: list[dict[str, Any]] | None = None,
    known_regimes: list[str] | None = None,
    requested_output: str | None = None,
    requested_task_type: str = QueryTaskType.ENGINEERING_QUESTION.value,
    implementation_requested: bool = False,
    evidence_requirement: str = "preferred",
    maximum_candidates: int = DEFAULT_MAX_CANDIDATES,
    maximum_support_nodes: int = DEFAULT_MAX_SUPPORT_NODES,
    retrieval_mode: str = DEFAULT_RETRIEVAL_MODE,
    parsed_constraints: list[QueryConstraint] | None = None,
    unresolved_query_requirements: list[str] | None = None,
) -> EngineeringQuery:
    return EngineeringQuery(
        query_id=generate_query_id(
            natural_language_query,
            requested_task_type=requested_task_type,
            retrieval_mode=retrieval_mode,
        ),
        natural_language_query=natural_language_query,
        requested_target_quantities=list(requested_target_quantities or []),
        known_inputs=list(known_inputs or []),
        known_materials=list(known_materials or []),
        known_operating_conditions=list(known_operating_conditions or []),
        known_regimes=list(known_regimes or []),
        requested_output=requested_output,
        requested_task_type=requested_task_type,
        implementation_requested=implementation_requested,
        evidence_requirement=evidence_requirement,
        maximum_candidates=maximum_candidates,
        maximum_support_nodes=maximum_support_nodes,
        retrieval_mode=retrieval_mode,
        parsed_constraints=list(parsed_constraints or []),
        unresolved_query_requirements=list(unresolved_query_requirements or []),
    )
