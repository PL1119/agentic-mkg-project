"""Read-only Graph-RAG retrieval over the governed engineering graph."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict, write_json_file
from src.engineering_knowledge_graph.serialization import load_graph_snapshot
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles

from .comparison import compare_with_legacy_retrieval
from .constants import (
    DATA_MODE_REAL,
    DATA_MODE_SYNTHETIC,
    DEFAULT_RETRIEVAL_MODE,
    OUTPUT_ROOT,
    REAL_RUN_LABEL,
    SYNTHETIC_RUN_LABEL,
)
from .diagnostics import build_diagnostics_markdown, build_review_report, summarize_retrieval_runs
from .indexing import EngineeringRetrievalIndex, build_engineering_retrieval_index
from .query_understanding import parse_engineering_query
from .result_models import EngineeringRetrievalResult, generate_result_id
from .serialization import write_retrieval_json
from .support_bundle import assemble_engineering_support_bundle
from .candidate_ranking import rank_engineering_candidates


def _result_signature(payload: dict[str, Any]) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def list_known_pending_matches(query, *, output_root: Path) -> list[dict[str, Any]]:
    index = build_engineering_retrieval_index(output_root=output_root, data_mode=DATA_MODE_REAL)
    bundle_by_record_id = {bundle.get("record_id"): bundle for bundle in load_real_proposal_bundles(graph_output_root=output_root)}
    query_terms = {
        str(constraint.normalized_value).lower()
        for constraint in query.parsed_constraints
        if constraint.constraint_type in {"target_quantity", "material", "regime", "input_quantity"}
    }
    matches = []
    for item in index.pending_items:
        bundle = bundle_by_record_id.get(item.get("source_record_id"))
        searchable_payload = item if bundle is None else {
            "pending_item": item,
            "record": bundle.get("record", {}),
            "reviewed_proposal": bundle.get("reviewed_proposal", {}),
            "verification_result": bundle.get("verification_result", {}),
            "controller_decision": bundle.get("controller_decision", {}),
        }
        haystack = json.dumps(searchable_payload, ensure_ascii=False).lower()
        if query_terms and any(term in haystack for term in query_terms if len(term) > 3):
            matches.append(item)
    return matches


def retrieve_engineering_candidates(query, graph=None, *, output_root: Path | None = None, data_mode: str = DATA_MODE_REAL, mode: str = DEFAULT_RETRIEVAL_MODE):
    index = build_engineering_retrieval_index(graph=graph, output_root=output_root, data_mode=data_mode)
    ranked = rank_engineering_candidates(query, index, retrieval_mode=mode)
    eligible = []
    for candidate in ranked:
        if candidate.disqualifying_conditions:
            continue
        eligible.append(candidate)
    return index, eligible[: query.maximum_candidates]


def retrieve_engineering_knowledge(
    query_text: str,
    *,
    graph=None,
    output_root: Path | None = None,
    data_mode: str = DATA_MODE_REAL,
    mode: str = DEFAULT_RETRIEVAL_MODE,
    include_pending: bool = False,
) -> EngineeringRetrievalResult:
    started = time.perf_counter()
    query = parse_engineering_query(query_text, retrieval_mode=mode)
    index, candidates = retrieve_engineering_candidates(query, graph=graph, output_root=output_root, data_mode=data_mode, mode=mode)

    snapshot = getattr(graph, "_snapshot", None) if graph is not None else None
    if snapshot is None:
        snapshot_root = output_root or (OUTPUT_ROOT.parents[0] / "engineering_knowledge_graph")
        snapshot_path = snapshot_root / "current" / "snapshot.json"
        if snapshot_path.exists():
            snapshot = load_graph_snapshot(snapshot_path)

    support_bundles = []
    if snapshot is not None:
        candidate_lookup = {candidate.candidate_node_id: candidate for candidate in index.candidates}
        for candidate_result in candidates:
            support_bundles.append(
                assemble_engineering_support_bundle(
                    query,
                    candidate_result,
                    candidate_lookup[candidate_result.candidate_node_id],
                    snapshot,
                )
            )

    warnings: list[str] = []
    pending_matches: list[dict[str, Any]] = []
    if data_mode == DATA_MODE_REAL and index.candidates == []:
        warnings.append("No Controller-accepted engineering knowledge is currently materialized in the real graph.")
        if include_pending:
            pending_matches = list_known_pending_matches(query, output_root=output_root or (OUTPUT_ROOT.parents[0] / "engineering_knowledge_graph"))
    if data_mode == DATA_MODE_SYNTHETIC:
        warnings.append("Synthetic evaluation mode is active. Results are not production knowledge.")

    payload = {
        "query_id": query.query_id,
        "candidate_ids": [candidate.candidate_node_id for candidate in candidates],
        "scores": [candidate.total_score for candidate in candidates],
        "graph_version": index.graph_version,
        "retrieval_mode": mode,
        "data_mode": data_mode,
    }
    ended = time.perf_counter()
    result = EngineeringRetrievalResult(
        result_id=generate_result_id(query.query_id, mode, index.graph_version),
        query=model_to_dict(query),
        graph_version=index.graph_version,
        retrieval_mode=mode,
        eligible_candidate_count=len(candidates),
        candidates=candidates,
        support_bundles=support_bundles,
        pending_matches=pending_matches,
        unresolved_query_requirements=list(query.unresolved_query_requirements),
        global_warnings=warnings,
        retrieval_explanation=(
            "Eligible governed engineering candidates were retrieved with ruled lexical ranking and bounded support-subgraph assembly."
            if candidates
            else "No eligible governed engineering candidates were available for the query under current governance constraints."
        ),
        timing={"elapsed_seconds": round(ended - started, 6)},
        deterministic_run_signature=_result_signature(payload),
    )
    return result


def _default_queries() -> list[dict[str, str]]:
    return [
        {"slug": "pressure_equation", "query": "Find a pressure equation for SYNTHETIC_ALLOY_A at 1200 K."},
        {"slug": "heat_source_model", "query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius."},
        {"slug": "required_inputs", "query": "What inputs are required to evaluate the Gaussian laser heat source model?"},
        {"slug": "material_applicability", "query": "Is the recoil pressure model applicable to SYNTHETIC_ALLOY_A?"},
        {"slug": "temperature_applicability", "query": "Is the recoil pressure model valid at 1800 K for SYNTHETIC_ALLOY_A?"},
        {"slug": "implementation", "query": "Retrieve the implementation procedure for the recoil pressure model."},
        {"slug": "missing_inputs", "query": "Identify missing inputs for the recoil pressure model."},
        {"slug": "invalidity", "query": "Show invalidity conditions for the recoil pressure model."},
        {"slug": "compare_models", "query": "Compare the available pressure and heat source models."},
        {"slug": "out_of_domain", "query": "Find a corrosion fatigue crack propagation model for titanium."},
        {"slug": "incompatible_material", "query": "Find a heat source model for SYNTHETIC_ALLOY_Z."},
        {"slug": "insufficient_evidence", "query": "Determine whether the recoil pressure model is valid at 3000 K."},
    ]


def _build_synthetic_graph_workspace(output_root: Path) -> Path:
    from src.engineering_knowledge_approval.workflow import run_phase3c3_workflow

    approval_root = output_root / "_synthetic_approval_workspace"
    run_phase3c3_workflow(approval_root)
    return approval_root / "synthetic_evaluation" / "graph"


def run_phase3b1_evaluation_suite(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or OUTPUT_ROOT
    for directory in ("queries", "results", "support_bundles", "comparisons", "diagnostics", "review_reports"):
        (root / directory).mkdir(parents=True, exist_ok=True)

    real_graph_root = OUTPUT_ROOT.parents[0] / "engineering_knowledge_graph"
    synthetic_graph_root = _build_synthetic_graph_workspace(root)
    summaries = {}
    for run_label, data_mode, graph_root in (
        (REAL_RUN_LABEL, DATA_MODE_REAL, real_graph_root),
        (SYNTHETIC_RUN_LABEL, DATA_MODE_SYNTHETIC, synthetic_graph_root),
    ):
        results = []
        comparisons = []
        for query_spec in _default_queries():
            query_path = root / "queries" / f"{run_label}_{query_spec['slug']}.json"
            write_json_file(query_spec, query_path)
            result = retrieve_engineering_knowledge(
                query_spec["query"],
                output_root=graph_root,
                data_mode=data_mode,
                mode=DEFAULT_RETRIEVAL_MODE,
                include_pending=(run_label == REAL_RUN_LABEL),
            )
            result_dict = model_to_dict(result)
            write_retrieval_json(result, root / "results" / f"{run_label}_{query_spec['slug']}.json")
            for bundle in result_dict.get("support_bundles", []):
                write_json_file(bundle, root / "support_bundles" / f"{run_label}_{query_spec['slug']}_{bundle['bundle_id']}.json")
            comparison = compare_with_legacy_retrieval(parse_engineering_query(query_spec["query"]), result_dict)
            write_json_file(comparison, root / "comparisons" / f"{run_label}_{query_spec['slug']}.json")
            results.append(result_dict)
            comparisons.append(model_to_dict(comparison))

        index = build_engineering_retrieval_index(output_root=graph_root, data_mode=data_mode)
        summary = summarize_retrieval_runs(
            graph_version=index.graph_version,
            index_summary={
                "candidate_count": len(index.candidates),
                "indexed_node_count": index.indexed_node_count,
                "indexed_field_count": index.indexed_field_count,
            },
            results=results,
            comparisons=comparisons,
            run_label=run_label,
        )
        write_json_file(summary, root / "diagnostics" / f"{run_label}_summary.json")
        (root / "diagnostics" / f"{run_label}_summary.md").write_text(build_diagnostics_markdown(summary), encoding="utf-8")
        (root / "review_reports" / f"{run_label}_review_report.md").write_text(build_review_report(results, comparisons, run_label), encoding="utf-8")
        summaries[run_label] = summary
    return summaries
