"""Read-only comparisons for Phase 3B4 validation."""

from __future__ import annotations

from src.engineering_knowledge import model_to_dict
from src.engineering_graph_retrieval import retrieve_engineering_knowledge
from src.grounded_engineering_answer import build_answer_from_retrieval_result


def compare_governed_query_outcomes(query_text: str, *, graph=None, output_root=None) -> dict:
    retrieval_result = retrieve_engineering_knowledge(query_text, graph=graph, output_root=output_root)
    retrieval_document = retrieval_result if isinstance(retrieval_result, dict) else model_to_dict(retrieval_result)
    answer_document = build_answer_from_retrieval_result(retrieval_document, execution_mode="REAL_GOVERNED")
    return {
        "query": query_text,
        "eligible_candidate_count": retrieval_document.get("eligible_candidate_count", 0),
        "answer_outcome": answer_document.get("outcome"),
        "selected_model": (answer_document.get("selected_model") or {}).get("candidate_name"),
        "limitations_visible": bool(answer_document.get("limitations")),
    }
