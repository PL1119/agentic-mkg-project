"""Read-only comparison between legacy and engineering retrieval."""

from __future__ import annotations

from src.engineering_knowledge import model_to_dict
from src.graph_retrieval import retrieve_graph_matches

from .result_models import ComparisonResult, generate_comparison_id


def compare_with_legacy_retrieval(query, engineering_result) -> ComparisonResult:
    if hasattr(engineering_result, "eligible_candidate_count"):
        engineering_result = {
            "eligible_candidate_count": engineering_result.eligible_candidate_count,
            "candidates": [model_to_dict(candidate) for candidate in engineering_result.candidates],
            "support_bundles": [model_to_dict(bundle) for bundle in engineering_result.support_bundles],
            "global_warnings": list(engineering_result.global_warnings),
            "retrieval_mode": engineering_result.retrieval_mode,
            "graph_version": engineering_result.graph_version,
        }
    legacy = retrieve_graph_matches(query.natural_language_query, top_k=query.maximum_candidates)
    comparison_metrics = {
        "eligible_candidate_count": {
            "engineering": engineering_result["eligible_candidate_count"],
            "legacy": len(legacy.get("matches", [])),
        },
        "top_candidate": {
            "engineering": engineering_result["candidates"][0]["candidate_name"] if engineering_result["candidates"] else None,
            "legacy": legacy.get("matches", [{}])[0].get("display_label") if legacy.get("matches") else None,
        },
        "implementation_visibility": {
            "engineering": any(bundle.get("implementation_procedure") for bundle in engineering_result["support_bundles"]),
            "legacy": False,
        },
        "governance_visibility": {
            "engineering": any(bundle.get("governance_summary") for bundle in engineering_result["support_bundles"]),
            "legacy": False,
        },
        "verification_visibility": {
            "engineering": any(bundle.get("verification_summary") for bundle in engineering_result["support_bundles"]),
            "legacy": False,
        },
        "provenance_completeness": {
            "engineering": sum(1 for bundle in engineering_result["support_bundles"] if bundle.get("traceability", {}).get("node_traceability")),
            "legacy": sum(1 for match in legacy.get("matches", []) if match.get("paper_id")),
        },
    }
    return ComparisonResult(
        comparison_id=generate_comparison_id(query.query_id, engineering_result["retrieval_mode"], engineering_result["graph_version"]),
        query_id=query.query_id,
        graph_version=engineering_result["graph_version"],
        retrieval_mode=engineering_result["retrieval_mode"],
        engineering_summary={
            "eligible_candidate_count": engineering_result["eligible_candidate_count"],
            "support_bundle_count": len(engineering_result["support_bundles"]),
            "warnings": list(engineering_result["global_warnings"]),
        },
        legacy_summary={
            "match_count": len(legacy.get("matches", [])),
            "retrieval_method": legacy.get("retrieval_method"),
            "top_match_ids": [match.get("node_id") for match in legacy.get("matches", [])],
        },
        comparison_metrics=comparison_metrics,
    )
