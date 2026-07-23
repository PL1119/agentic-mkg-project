"""Conservative applicability evaluation for engineering candidates."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .result_models import ApplicabilityClass


def _normalize_material(value: str) -> str:
    return value.strip().upper().replace("-", "_").replace(" ", "_")


@dataclass(slots=True)
class ApplicabilityEvaluation:
    classification: str
    reasons: list[str] = field(default_factory=list)
    evidence_ids: list[str] = field(default_factory=list)
    missing_information: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    disqualifying_conditions: list[str] = field(default_factory=list)


def _evaluate_materials(query_materials: list[str], candidate_materials: list[dict[str, Any]]) -> tuple[float, list[str], list[str], list[str]]:
    if not query_materials:
        return 0.5, [], [], []
    known = {_normalize_material(item.get("label", "")) for item in candidate_materials if item.get("label")}
    if not known:
        return 0.0, [], ["Material applicability is not documented for this candidate."], []
    matched = [material for material in query_materials if _normalize_material(material) in known]
    if matched:
        return 1.0, [f"Candidate explicitly applies to requested material {matched[0]}."], [], []
    return 0.0, [], [], [f"Candidate materials {sorted(known)} do not include requested material(s) {query_materials}."]


def _evaluate_ranges(query_conditions: list[dict[str, Any]], validity_ranges: list[dict[str, Any]]) -> tuple[float, list[str], list[str], list[str]]:
    if not query_conditions:
        return 0.5, [], [], []
    if not validity_ranges:
        return 0.0, [], ["No compatible structured validity range is documented."], []
    reasons: list[str] = []
    warnings: list[str] = []
    disqualifications: list[str] = []
    matched = False
    for condition in query_conditions:
        if condition.get("kind") != "numeric_condition":
            continue
        query_unit = condition.get("unit")
        query_value = condition.get("value")
        for validity in validity_ranges:
            if validity.get("unit") and validity.get("unit") != query_unit:
                warnings.append(f"Range unit {validity.get('unit')} is incompatible with query unit {query_unit}.")
                continue
            minimum = validity.get("min_value")
            maximum = validity.get("max_value")
            if minimum is not None and query_value < minimum:
                disqualifications.append(f"Requested value {query_value} {query_unit} is below validity minimum {minimum} {query_unit}.")
                continue
            if maximum is not None and query_value > maximum:
                disqualifications.append(f"Requested value {query_value} {query_unit} exceeds validity maximum {maximum} {query_unit}.")
                continue
            reasons.append(f"Requested value {query_value} {query_unit} falls within documented range.")
            matched = True
    if matched:
        return 1.0, reasons, warnings, []
    return 0.0, [], warnings, disqualifications


def evaluate_candidate_applicability(query, candidate) -> ApplicabilityEvaluation:
    reasons: list[str] = []
    evidence_ids = [item.get("node_id", "") for item in candidate.evidence if item.get("node_id")]
    missing_information: list[str] = []
    warnings: list[str] = []
    disqualifying_conditions: list[str] = []

    material_score, material_reasons, material_missing, material_disqualifications = _evaluate_materials(
        query.known_materials,
        candidate.applicable_materials,
    )
    reasons.extend(material_reasons)
    missing_information.extend(material_missing)
    disqualifying_conditions.extend(material_disqualifications)

    range_score, range_reasons, range_warnings, range_disqualifications = _evaluate_ranges(
        query.known_operating_conditions,
        candidate.validity_ranges,
    )
    reasons.extend(range_reasons)
    warnings.extend(range_warnings)
    disqualifying_conditions.extend(range_disqualifications)

    for condition in candidate.invalidity_conditions:
        label = (condition.get("label") or "").lower()
        for regime in query.known_regimes:
            if regime.lower() in label:
                disqualifying_conditions.append(f"Invalidity condition conflicts with requested regime {regime}.")
        for material in query.known_materials:
            if material.lower() in label:
                disqualifying_conditions.append(f"Invalidity condition conflicts with requested material {material}.")

    if disqualifying_conditions:
        return ApplicabilityEvaluation(
            classification=ApplicabilityClass.NOT_APPLICABLE.value,
            reasons=reasons,
            evidence_ids=evidence_ids,
            missing_information=missing_information,
            warnings=warnings,
            disqualifying_conditions=disqualifying_conditions,
        )

    if material_score == 1.0 and (not query.known_operating_conditions or range_score == 1.0):
        return ApplicabilityEvaluation(
            classification=ApplicabilityClass.APPLICABLE.value,
            reasons=reasons,
            evidence_ids=evidence_ids,
            missing_information=missing_information,
            warnings=warnings,
            disqualifying_conditions=disqualifying_conditions,
        )

    if missing_information or range_warnings or (query.known_operating_conditions and range_score == 0.0):
        return ApplicabilityEvaluation(
            classification=ApplicabilityClass.INSUFFICIENT_INFORMATION.value,
            reasons=reasons,
            evidence_ids=evidence_ids,
            missing_information=missing_information or ["Applicability evidence is incomplete for at least one requested constraint."],
            warnings=warnings,
            disqualifying_conditions=disqualifying_conditions,
        )

    if reasons:
        return ApplicabilityEvaluation(
            classification=ApplicabilityClass.POTENTIALLY_APPLICABLE.value,
            reasons=reasons,
            evidence_ids=evidence_ids,
            missing_information=missing_information,
            warnings=warnings,
            disqualifying_conditions=disqualifying_conditions,
        )

    return ApplicabilityEvaluation(
        classification=ApplicabilityClass.INSUFFICIENT_INFORMATION.value,
        reasons=reasons,
        evidence_ids=evidence_ids,
        missing_information=["No explicit applicability evidence matched the query."],
        warnings=warnings,
        disqualifying_conditions=disqualifying_conditions,
    )
