"""Support-bundle assembly for candidate retrieval results."""

from __future__ import annotations

from src.engineering_knowledge_graph.graph_model import GraphSnapshot

from .applicability import evaluate_candidate_applicability
from .indexing import EngineeringCandidateRecord
from .result_models import EngineeringSupportBundle, RetrievalCandidate, generate_bundle_id
from .subgraph_expansion import assemble_support_subgraph
from .traceability import build_bundle_traceability


def assemble_engineering_support_bundle(query, candidate_result: RetrievalCandidate, candidate_record: EngineeringCandidateRecord, snapshot: GraphSnapshot) -> EngineeringSupportBundle:
    applicability = evaluate_candidate_applicability(query, candidate_record)
    graph_nodes, graph_edges = assemble_support_subgraph(
        snapshot,
        candidate_record.candidate_node_id,
        max_nodes=query.maximum_support_nodes,
    )
    traceability = build_bundle_traceability(
        snapshot,
        [item["node_id"] for item in graph_nodes],
        [item["edge_id"] for item in graph_edges],
    )
    return EngineeringSupportBundle(
        bundle_id=generate_bundle_id(query.query_id, candidate_record.candidate_node_id),
        query_id=query.query_id,
        candidate_node_id=candidate_record.candidate_node_id,
        candidate_record_id=candidate_record.candidate_record_id,
        candidate_name=candidate_record.candidate_name,
        equation=candidate_record.equation,
        model_family=candidate_record.model_family,
        purpose=candidate_record.purpose,
        physical_meaning=candidate_record.physical_meaning,
        target_quantities=list(candidate_record.target_quantities),
        required_inputs=list(candidate_record.inputs),
        outputs=list(candidate_record.outputs),
        variables=list(candidate_record.variables),
        parameters=list(candidate_record.parameters),
        units=list(candidate_record.units),
        assumptions=list(candidate_record.assumptions),
        initial_conditions=list(candidate_record.initial_conditions),
        boundary_conditions=list(candidate_record.boundary_conditions),
        applicable_materials=list(candidate_record.applicable_materials),
        applicable_regimes=list(candidate_record.applicable_regimes),
        validity_conditions=list(candidate_record.validity_conditions),
        validity_ranges=list(candidate_record.validity_ranges),
        invalidity_conditions=list(candidate_record.invalidity_conditions),
        calibration_requirements=list(candidate_record.calibration_requirements),
        implementation_procedure=list(candidate_record.implementation_procedure),
        numerical_considerations=list(candidate_record.numerical_considerations),
        alternatives=list(candidate_record.alternatives),
        applicability_judgment={
            "classification": applicability.classification,
            "reasons": list(applicability.reasons),
            "evidence_ids": list(applicability.evidence_ids),
            "warnings": list(applicability.warnings),
            "disqualifying_conditions": list(applicability.disqualifying_conditions),
        },
        missing_information=list(applicability.missing_information),
        approved_limitations=list(candidate_record.approved_limitations),
        required_warnings=list(candidate_record.required_warnings),
        warnings=list(candidate_result.warnings),
        verification_summary=dict(candidate_record.verification_summary),
        governance_summary=dict(candidate_record.governance_summary),
        evidence=list(candidate_record.evidence),
        provenance=dict(candidate_record.provenance),
        traceability=traceability,
        score_breakdown={
            "total_score": candidate_result.total_score,
            "component_scores": dict(candidate_result.component_scores),
            "matched_fields": dict(candidate_result.matched_fields),
            "unmatched_query_constraints": list(candidate_result.unmatched_query_constraints),
        },
        graph_nodes=graph_nodes,
        graph_edges=graph_edges,
    )
