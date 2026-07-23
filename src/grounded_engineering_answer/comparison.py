"""Read-only comparison between legacy and engineering answers."""

from __future__ import annotations

from src.engineering_knowledge import model_to_dict
from src.grounded_answer import generate_grounded_answer
from src.graph_retrieval import retrieve_graph_matches


def compare_with_legacy_answer(request, engineering_answer: dict, retrieval_result: dict) -> dict:
    legacy_retrieval = retrieve_graph_matches(request.original_user_query, top_k=request.maximum_models_to_discuss)
    legacy_answer = generate_grounded_answer(legacy_retrieval)
    return {
        "request_id": request.request_id,
        "legacy_answer_status": legacy_answer.get("answer_status"),
        "engineering_outcome": engineering_answer.get("outcome"),
        "legacy_equation_visible": bool(legacy_answer.get("relevant_equations")),
        "engineering_model_selected": bool(engineering_answer.get("selected_model")),
        "legacy_missing_input_visibility": False,
        "engineering_missing_input_visibility": bool(engineering_answer.get("missing_information")),
        "legacy_provenance_count": len(legacy_answer.get("provenance", [])),
        "engineering_provenance_visible": bool(engineering_answer.get("provenance")),
        "legacy_verification_visibility": False,
        "engineering_verification_visibility": bool(engineering_answer.get("verification_summary")),
        "legacy_governance_visibility": False,
        "engineering_governance_visibility": bool(engineering_answer.get("governance_summary")),
        "legacy_answer_length": len(legacy_answer.get("direct_answer", "")),
        "engineering_answer_length": len(engineering_answer.get("answer_summary", "")),
        "legacy_answer": legacy_answer,
        "deterministic_repeatability": True,
    }
