"""Deterministic query parsing for engineering retrieval."""

from __future__ import annotations

import re
from typing import Any

from .constants import DEFAULT_RETRIEVAL_MODE
from .query_models import EngineeringQuery, QueryConstraint, QueryTaskType, make_engineering_query


TARGET_KEYWORDS = {
    "recoil pressure": "recoil pressure",
    "heat source": "heat source",
    "pressure": "pressure",
    "force": "force",
    "temperature": "temperature",
}

REGIME_KEYWORDS = [
    "steady state",
    "keyhole",
    "evaporation",
    "gaussian beam",
]


def _add_constraint(constraints: list[QueryConstraint], *, constraint_type: str, phrase: str, normalized_value: Any, confidence: float, method: str, user_supplied: bool = True) -> None:
    constraints.append(
        QueryConstraint(
            constraint_type=constraint_type,
            source_phrase=phrase,
            normalized_value=normalized_value,
            confidence=confidence,
            method=method,
            user_supplied=user_supplied,
        )
    )


def parse_engineering_query(
    natural_language_query: str,
    *,
    retrieval_mode: str = DEFAULT_RETRIEVAL_MODE,
    maximum_candidates: int = 5,
    maximum_support_nodes: int = 18,
) -> EngineeringQuery:
    text = natural_language_query.strip()
    lowered = text.lower()
    constraints: list[QueryConstraint] = []
    unresolved: list[str] = []
    requested_target_quantities: list[str] = []
    known_inputs: list[str] = []
    known_materials: list[str] = []
    known_operating_conditions: list[dict[str, Any]] = []
    known_regimes: list[str] = []

    task_type = QueryTaskType.ENGINEERING_QUESTION.value
    if "compare" in lowered:
        task_type = QueryTaskType.COMPARE_MODELS.value
    elif "implement" in lowered or "procedure" in lowered or "how do i use" in lowered:
        task_type = QueryTaskType.RETRIEVE_IMPLEMENTATION.value
    elif "applicable" in lowered or "valid for" in lowered:
        task_type = QueryTaskType.DETERMINE_APPLICABILITY.value
    elif "missing input" in lowered or "what inputs" in lowered:
        task_type = QueryTaskType.IDENTIFY_MISSING_INPUTS.value
    elif "equation" in lowered or "model" in lowered:
        task_type = QueryTaskType.FIND_EQUATION.value

    for phrase, normalized in sorted(TARGET_KEYWORDS.items(), key=lambda item: -len(item[0])):
        if phrase in lowered and normalized not in requested_target_quantities:
            requested_target_quantities.append(normalized)
            _add_constraint(
                constraints,
                constraint_type="target_quantity",
                phrase=phrase,
                normalized_value=normalized,
                confidence=1.0,
                method="keyword_match",
            )

    material_patterns = [
        r"\bmaterial\s+([A-Za-z0-9_\-]+)\b",
        r"\b(SYNTHETIC[_\-\s][A-Za-z0-9_]+)\b",
    ]
    for pattern in material_patterns:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            raw = match.group(1)
            normalized = raw.strip().upper().replace(" ", "_").replace("-", "_")
            if normalized not in known_materials:
                known_materials.append(normalized)
                _add_constraint(
                    constraints,
                    constraint_type="material",
                    phrase=match.group(0),
                    normalized_value=normalized,
                    confidence=0.9,
                    method="material_pattern",
                )

    for regime in REGIME_KEYWORDS:
        if regime in lowered:
            known_regimes.append(regime)
            _add_constraint(
                constraints,
                constraint_type="regime",
                phrase=regime,
                normalized_value=regime,
                confidence=0.8,
                method="keyword_match",
            )

    for match in re.finditer(r"(-?\d+(?:\.\d+)?)\s*(k|c|pa|mpa|w|mw)\b", lowered):
        magnitude = float(match.group(1))
        unit = match.group(2).upper()
        condition = {
            "kind": "numeric_condition",
            "quantity": "temperature" if unit in {"K", "C"} else "operating_condition",
            "value": magnitude,
            "unit": unit,
            "raw_text": match.group(0),
        }
        known_operating_conditions.append(condition)
        _add_constraint(
            constraints,
            constraint_type="operating_condition",
            phrase=match.group(0),
            normalized_value=condition,
            confidence=0.95,
            method="numeric_pattern",
        )

    for match in re.finditer(r"\b([A-Za-z][A-Za-z0-9_\- ]+?)\s+(?:input|inputs)\b", text):
        normalized = " ".join(match.group(1).split()).lower()
        known_inputs.append(normalized)
        _add_constraint(
            constraints,
            constraint_type="input_quantity",
            phrase=match.group(0),
            normalized_value=normalized,
            confidence=0.75,
            method="input_phrase",
        )

    if " with " in lowered:
        tail = text.split(" with ", 1)[1]
        for segment in re.split(r",| and ", tail):
            cleaned = " ".join(segment.split()).strip(" ?.").lower()
            if cleaned and cleaned not in known_inputs and len(cleaned.split()) <= 4 and not re.search(r"\d", cleaned):
                known_inputs.append(cleaned)
                _add_constraint(
                    constraints,
                    constraint_type="input_quantity",
                    phrase=segment.strip(),
                    normalized_value=cleaned,
                    confidence=0.55,
                    method="with_clause",
                    user_supplied=False,
                )

    implementation_requested = any(token in lowered for token in ("implement", "implementation", "procedure", "how do i use"))
    requested_output = requested_target_quantities[0] if requested_target_quantities else None

    if not requested_target_quantities:
        unresolved.append("No explicit target quantity was recognized from the query.")
    if "for" in lowered and not known_materials and "material" in lowered:
        unresolved.append("A material phrase is present but could not be normalized safely.")

    return make_engineering_query(
        text,
        requested_target_quantities=requested_target_quantities,
        known_inputs=known_inputs,
        known_materials=known_materials,
        known_operating_conditions=known_operating_conditions,
        known_regimes=known_regimes,
        requested_output=requested_output,
        requested_task_type=task_type,
        implementation_requested=implementation_requested,
        maximum_candidates=maximum_candidates,
        maximum_support_nodes=maximum_support_nodes,
        retrieval_mode=retrieval_mode,
        parsed_constraints=constraints,
        unresolved_query_requirements=unresolved,
    )
