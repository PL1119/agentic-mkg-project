"""Diagnostics and review reporting for engineering retrieval."""

from __future__ import annotations

from statistics import mean
from typing import Any


def summarize_retrieval_runs(*, graph_version: str | None, index_summary: dict[str, Any], results: list[dict[str, Any]], comparisons: list[dict[str, Any]], run_label: str) -> dict[str, Any]:
    queries_with_results = sum(1 for result in results if result.get("eligible_candidate_count", 0) > 0)
    support_bundle_counts = [len(result.get("support_bundles", [])) for result in results]
    support_bundle_node_counts = [len(bundle.get("graph_nodes", [])) for result in results for bundle in result.get("support_bundles", [])]
    support_bundle_edge_counts = [len(bundle.get("graph_edges", [])) for result in results for bundle in result.get("support_bundles", [])]
    candidate_counts = [result.get("eligible_candidate_count", 0) for result in results]
    classifications: dict[str, int] = {}
    missing_input_detections = 0
    evidence_coverage = 0
    provenance_complete = 0
    traceability_complete = 0
    verification_visible = 0
    governance_visible = 0
    material_mismatch_detections = 0
    regime_mismatch_detections = 0
    range_incompatibility_detections = 0
    for result in results:
        for bundle in result.get("support_bundles", []):
            classification = bundle.get("applicability_judgment", {}).get("classification", "unknown")
            classifications[classification] = classifications.get(classification, 0) + 1
            if bundle.get("missing_information"):
                missing_input_detections += sum(1 for item in bundle["missing_information"] if "input" in item.lower())
            if bundle.get("evidence"):
                evidence_coverage += 1
            if bundle.get("provenance"):
                provenance_complete += 1
            if bundle.get("traceability", {}).get("node_traceability"):
                traceability_complete += 1
            if bundle.get("verification_summary"):
                verification_visible += 1
            if bundle.get("governance_summary"):
                governance_visible += 1
            for reason in bundle.get("applicability_judgment", {}).get("disqualifying_conditions", []):
                lowered = reason.lower()
                if "material" in lowered:
                    material_mismatch_detections += 1
                if "regime" in lowered:
                    regime_mismatch_detections += 1
                if "range" in lowered or "minimum" in lowered or "maximum" in lowered:
                    range_incompatibility_detections += 1
    return {
        "run_label": run_label,
        "graph_version": graph_version,
        "active_accepted_equation_count": index_summary.get("candidate_count", 0),
        "indexed_node_count": index_summary.get("indexed_node_count", 0),
        "indexed_field_count": index_summary.get("indexed_field_count", 0),
        "query_count": len(results),
        "queries_with_results": queries_with_results,
        "queries_without_results": len(results) - queries_with_results,
        "average_eligible_candidates": mean(candidate_counts) if candidate_counts else 0.0,
        "support_bundle_count_average": mean(support_bundle_counts) if support_bundle_counts else 0.0,
        "support_bundle_node_average": mean(support_bundle_node_counts) if support_bundle_node_counts else 0.0,
        "support_bundle_edge_average": mean(support_bundle_edge_counts) if support_bundle_edge_counts else 0.0,
        "applicability_classifications": classifications,
        "material_mismatch_detections": material_mismatch_detections,
        "regime_mismatch_detections": regime_mismatch_detections,
        "range_incompatibility_detections": range_incompatibility_detections,
        "insufficient_information_count": classifications.get("insufficient_information", 0),
        "missing_input_detections": missing_input_detections,
        "pending_matches": sum(len(result.get("pending_matches", [])) for result in results),
        "evidence_coverage": evidence_coverage,
        "provenance_completeness": provenance_complete,
        "traceability_completeness": traceability_complete,
        "verification_visibility": verification_visible,
        "governance_visibility": governance_visible,
        "comparison_count": len(comparisons),
        "deterministic_repeatability": all(bool(result.get("deterministic_run_signature")) for result in results),
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    return "\n".join(
        [
            f"# Retrieval Diagnostics: {summary['run_label']}",
            "",
            f"- Graph version: {summary['graph_version']}",
            f"- Active accepted EquationModel count: {summary['active_accepted_equation_count']}",
            f"- Indexed node count: {summary['indexed_node_count']}",
            f"- Indexed field count: {summary['indexed_field_count']}",
            f"- Query count: {summary['query_count']}",
            f"- Queries with results: {summary['queries_with_results']}",
            f"- Queries without results: {summary['queries_without_results']}",
            f"- Average eligible candidates: {summary['average_eligible_candidates']}",
            f"- Average support bundles per query: {summary['support_bundle_count_average']}",
            f"- Average support-bundle nodes: {summary['support_bundle_node_average']}",
            f"- Average support-bundle edges: {summary['support_bundle_edge_average']}",
            f"- Material mismatch detections: {summary['material_mismatch_detections']}",
            f"- Regime mismatch detections: {summary['regime_mismatch_detections']}",
            f"- Range incompatibility detections: {summary['range_incompatibility_detections']}",
            f"- Missing-input detections: {summary['missing_input_detections']}",
            f"- Pending matches: {summary['pending_matches']}",
            f"- Evidence coverage: {summary['evidence_coverage']}",
            f"- Provenance completeness: {summary['provenance_completeness']}",
            f"- Traceability completeness: {summary['traceability_completeness']}",
            f"- Verification visibility: {summary['verification_visibility']}",
            f"- Governance visibility: {summary['governance_visibility']}",
        ]
    )


def build_review_report(results: list[dict[str, Any]], comparisons: list[dict[str, Any]], run_label: str) -> str:
    lines = [f"# Engineering Retrieval Review Report: {run_label}", ""]
    comparison_by_query = {item["query_id"]: item for item in comparisons}
    for result in results:
        query = result["query"]["natural_language_query"]
        lines.append(f"## Query: {query}")
        lines.append(f"- Retrieval mode: {result['retrieval_mode']}")
        lines.append(f"- Eligible candidates: {result['eligible_candidate_count']}")
        for candidate in result.get("candidates", []):
            lines.append(f"- Candidate: {candidate['candidate_name']} ({candidate['total_score']})")
            lines.append(f"- Applicability: {candidate['applicability_classification']}")
            lines.append(f"- Score breakdown: {candidate['component_scores']}")
        comparison = comparison_by_query.get(result["query"]["query_id"])
        if comparison:
            lines.append(f"- Legacy comparison: {comparison['comparison_metrics']}")
        lines.append("")
    return "\n".join(lines)
