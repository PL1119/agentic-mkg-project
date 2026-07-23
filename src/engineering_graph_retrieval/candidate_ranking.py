"""Explainable multi-component candidate scoring."""

from __future__ import annotations

from typing import Any

from .applicability import evaluate_candidate_applicability
from .constants import COMPONENT_WEIGHTS, DEFAULT_RETRIEVAL_MODE, MODE_ENGINEERING_GRAPH
from .indexing import EngineeringCandidateRecord, EngineeringRetrievalIndex
from .lexical_retrieval import build_lexical_index, score_lexical_relevance
from .result_models import RetrievalCandidate


def _normalize_texts(items: list[str]) -> set[str]:
    return {" ".join(item.lower().split()) for item in items if item}


def _overlap_score(left: list[str], right: list[str]) -> tuple[float, list[str], list[str]]:
    left_set = _normalize_texts(left)
    right_set = _normalize_texts(right)
    if not left_set:
        return 0.5, [], []
    matched = sorted(left_set & right_set)
    unmatched = sorted(left_set - right_set)
    if not matched:
        return 0.0, [], unmatched
    return len(matched) / len(left_set), matched, unmatched


def _verification_score(candidate: EngineeringCandidateRecord) -> float:
    status = candidate.verification_summary.get("overall_status") or candidate.governance_summary.get("verification_status", "")
    return {
        "verified": 1.0,
        "supported": 0.9,
        "verified_with_limitations": 0.7,
        "under_review": 0.4,
    }.get(status, 0.5)


def _governance_score(candidate: EngineeringCandidateRecord) -> float:
    if candidate.governance_summary.get("active") and candidate.governance_summary.get("accepted_materialized"):
        return 1.0
    return 0.0


def _provenance_score(candidate: EngineeringCandidateRecord) -> float:
    required = ["controller_decision_id", "verification_result_id", "source_record_id", "paper_id", "page", "section_id", "chunk_id"]
    present = sum(1 for key in required if candidate.traceability.get(key))
    return present / len(required)


def _evidence_score(candidate: EngineeringCandidateRecord) -> float:
    return 1.0 if candidate.evidence else 0.0


def _implementation_score(candidate: EngineeringCandidateRecord, query) -> float:
    if not query.implementation_requested:
        return 0.5 if candidate.implementation_procedure else 0.0
    return 1.0 if candidate.implementation_procedure else 0.0


def _condition_score(query, candidate: EngineeringCandidateRecord) -> float:
    if not query.known_operating_conditions:
        return 0.5
    if candidate.validity_ranges:
        return 1.0
    if candidate.validity_conditions or candidate.invalidity_conditions:
        return 0.5
    return 0.0


def rank_engineering_candidates(query, index: EngineeringRetrievalIndex, *, retrieval_mode: str = DEFAULT_RETRIEVAL_MODE) -> list[RetrievalCandidate]:
    lexical_index = build_lexical_index(index)
    lexical_scores = score_lexical_relevance(query.natural_language_query, lexical_index)
    ranked: list[RetrievalCandidate] = []

    for candidate in index.candidates:
        lex_by_field = lexical_scores.get(candidate.candidate_node_id, {})
        lexical_total = sum(lex_by_field.get(field, 0.0) * weight for field, weight in COMPONENT_WEIGHTS.items() if False)
        lexical_total = 0.0
        for field_name, weight in {
            "name": 1.0,
            "equation": 0.8,
            "purpose": 1.0,
            "physical_meaning": 0.8,
            "target_quantities": 1.0,
            "inputs": 0.7,
            "outputs": 0.9,
            "materials": 0.7,
            "regimes": 0.5,
            "conditions": 0.6,
            "implementation": 0.5,
            "verification": 0.4,
            "evidence": 0.4,
            "source": 0.2,
        }.items():
            lexical_total += lex_by_field.get(field_name, 0.0) * weight
        lexical_total /= 8.5

        target_score, matched_targets, unmatched_targets = _overlap_score(query.requested_target_quantities, candidate.target_quantities)
        io_query_terms = list(query.known_inputs)
        io_candidate_terms = [item.get("label") or item.get("symbol") or "" for item in (candidate.inputs + candidate.variables + candidate.parameters)]
        io_score, matched_io, unmatched_io = _overlap_score(io_query_terms, io_candidate_terms)
        material_query_terms = list(query.known_materials)
        material_candidate_terms = [item.get("label", "") for item in candidate.applicable_materials]
        material_score, matched_materials, unmatched_materials = _overlap_score(material_query_terms, material_candidate_terms)
        regime_score, matched_regimes, unmatched_regimes = _overlap_score(query.known_regimes, candidate.applicable_regimes)
        applicability = evaluate_candidate_applicability(query, candidate)

        component_scores = {
            "lexical_relevance": round(lexical_total, 6),
            "target_quantity_match": round(target_score, 6),
            "input_output_match": round(io_score, 6),
            "material_applicability_match": round(material_score, 6),
            "regime_match": round(regime_score, 6),
            "operating_condition_match": round(_condition_score(query, candidate), 6),
            "implementation_availability": round(_implementation_score(candidate, query), 6),
            "evidence_completeness": round(_evidence_score(candidate), 6),
            "verification_quality": round(_verification_score(candidate), 6),
            "governance_eligibility": round(_governance_score(candidate), 6),
            "provenance_completeness": round(_provenance_score(candidate), 6),
        }
        if applicability.classification == "not_applicable":
            component_scores["material_applicability_match"] = 0.0
            component_scores["operating_condition_match"] = 0.0

        if retrieval_mode == MODE_ENGINEERING_GRAPH:
            component_scores["lexical_relevance"] *= 0.8
            component_scores["operating_condition_match"] = max(component_scores["operating_condition_match"], 0.5)

        total_score = 0.0
        for component, weight in COMPONENT_WEIGHTS.items():
            total_score += component_scores[component] * weight

        matched_fields = {
            "target_quantities": matched_targets,
            "inputs": matched_io,
            "materials": matched_materials,
            "regimes": matched_regimes,
        }
        unmatched_constraints = unmatched_targets + unmatched_io + unmatched_materials + unmatched_regimes + list(applicability.missing_information)
        warnings = list(applicability.warnings)
        warnings.extend(candidate.required_warnings)
        warnings.extend(candidate.approved_limitations)
        if query.implementation_requested and not candidate.implementation_procedure:
            warnings.append("Implementation procedure is not available for this candidate.")

        ranked.append(
            RetrievalCandidate(
                candidate_id=f"candidate_{candidate.candidate_node_id}",
                candidate_node_id=candidate.candidate_node_id,
                candidate_record_id=candidate.candidate_record_id,
                candidate_name=candidate.candidate_name,
                total_score=round(total_score, 6),
                component_scores=component_scores,
                matched_fields=matched_fields,
                unmatched_query_constraints=sorted(set(item for item in unmatched_constraints if item)),
                disqualifying_conditions=list(applicability.disqualifying_conditions),
                warnings=sorted(set(item for item in warnings if item)),
                ranking_explanation=(
                    f"{candidate.candidate_name} ranked with lexical={component_scores['lexical_relevance']:.3f}, "
                    f"target={component_scores['target_quantity_match']:.3f}, applicability={applicability.classification}."
                ),
                governance_summary=dict(candidate.governance_summary),
                verification_summary=dict(candidate.verification_summary),
                applicability_classification=applicability.classification,
            )
        )

    ranked.sort(key=lambda item: (-item.total_score, item.candidate_node_id))
    return ranked
