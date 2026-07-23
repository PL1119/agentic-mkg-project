"""Grounded claim generation and validation."""

from __future__ import annotations

from typing import Any

from .answer_models import GroundedClaim, generate_claim_id


def _traceability_payload(bundle: dict) -> tuple[list[str], list[Any], list[str], list[str]]:
    node_trace = bundle.get("traceability", {}).get("node_traceability", {})
    paper_ids = sorted({item.get("paper_id") for item in node_trace.values() if item and item.get("paper_id")})
    pages = sorted({item.get("page") for item in node_trace.values() if item and item.get("page")})
    sections = sorted({item.get("section_name") or item.get("section_id") for item in node_trace.values() if item and (item.get("section_name") or item.get("section_id"))})
    chunk_ids = sorted({item.get("chunk_id") for item in node_trace.values() if item and item.get("chunk_id")})
    return paper_ids, pages, sections, chunk_ids


def build_grounded_claim(
    *,
    claim_type: str,
    claim_text: str,
    subject: str,
    predicate: str,
    obj: str,
    support_level: str,
    bundle: dict,
    evidence_ids: list[str],
    graph_node_ids: list[str],
    graph_edge_ids: list[str],
    direct_or_inferred: str = "direct",
    confidence: float = 1.0,
    limitations: list[str] | None = None,
    warnings: list[str] | None = None,
) -> GroundedClaim:
    paper_ids, pages, sections, chunk_ids = _traceability_payload(bundle)
    return GroundedClaim(
        claim_id=generate_claim_id(claim_type, subject, predicate, obj, [bundle.get("bundle_id", "")]),
        claim_type=claim_type,
        claim_text=claim_text,
        normalized_subject=subject,
        normalized_predicate=predicate,
        normalized_object=obj,
        support_level=support_level,
        source_bundle_ids=[bundle.get("bundle_id", "")],
        evidence_ids=evidence_ids,
        graph_node_ids=graph_node_ids,
        graph_edge_ids=graph_edge_ids,
        paper_ids=paper_ids,
        pages=pages,
        sections=sections,
        chunk_ids=chunk_ids,
        verification_status=bundle.get("verification_summary", {}).get("overall_status", ""),
        governance_status=bundle.get("governance_summary", {}).get("lifecycle_status", ""),
        direct_or_inferred=direct_or_inferred,
        confidence=confidence,
        limitations=list(limitations or []),
        warnings=list(warnings or []),
    )


def claims_from_bundle(bundle: dict, *, recommendation_state: str) -> list[GroundedClaim]:
    claims: list[GroundedClaim] = []
    bundle_id = bundle.get("bundle_id", "")
    candidate_node_id = bundle.get("candidate_node_id", "")
    evidence_ids = [item.get("node_id") for item in bundle.get("evidence", []) if item.get("node_id")]
    graph_node_ids = [item.get("node_id") for item in bundle.get("graph_nodes", []) if item.get("node_id")]
    graph_edge_ids = [item.get("edge_id") for item in bundle.get("graph_edges", []) if item.get("edge_id")]
    claims.append(
        build_grounded_claim(
            claim_type="equation_identity",
            claim_text=f"{bundle.get('candidate_name')} is the selected engineering model under discussion.",
            subject=bundle.get("candidate_name", ""),
            predicate="is_model",
            obj=bundle.get("equation") or "",
            support_level="directly_supported",
            bundle=bundle,
            evidence_ids=evidence_ids,
            graph_node_ids=[candidate_node_id],
            graph_edge_ids=[],
        )
    )
    if bundle.get("what_it_predicts") or bundle.get("target_quantities"):
        target = ", ".join(bundle.get("target_quantities", []))
        claims.append(
            build_grounded_claim(
                claim_type="prediction_target",
                claim_text=f"{bundle.get('candidate_name')} predicts {target}.",
                subject=bundle.get("candidate_name", ""),
                predicate="predicts",
                obj=target,
                support_level="directly_supported",
                bundle=bundle,
                evidence_ids=evidence_ids,
                graph_node_ids=[candidate_node_id],
                graph_edge_ids=graph_edge_ids,
            )
        )
    for item in bundle.get("required_inputs", []):
        name = item.get("label") or item.get("name") or item.get("symbol") or "required input"
        claims.append(
            build_grounded_claim(
                claim_type="required_input",
                claim_text=f"{name} is a required input for {bundle.get('candidate_name')}.",
                subject=bundle.get("candidate_name", ""),
                predicate="requires_input",
                obj=name,
                support_level="directly_supported",
                bundle=bundle,
                evidence_ids=evidence_ids,
                graph_node_ids=[candidate_node_id, item.get("node_id", "")],
                graph_edge_ids=graph_edge_ids,
            )
        )
    for item in bundle.get("invalidity_conditions", []):
        text = item.get("label") or item.get("description") or "invalidity condition"
        claims.append(
            build_grounded_claim(
                claim_type="invalidity_condition",
                claim_text=f"{bundle.get('candidate_name')} is invalid when {text}.",
                subject=bundle.get("candidate_name", ""),
                predicate="invalid_when",
                obj=text,
                support_level="supported_with_limitations",
                bundle=bundle,
                evidence_ids=evidence_ids,
                graph_node_ids=[candidate_node_id, item.get("node_id", "")],
                graph_edge_ids=graph_edge_ids,
                direct_or_inferred="direct",
                confidence=0.8,
            )
        )
    if recommendation_state:
        claims.append(
            build_grounded_claim(
                claim_type="recommendation",
                claim_text=f"{bundle.get('candidate_name')} recommendation state is {recommendation_state}.",
                subject=bundle.get("candidate_name", ""),
                predicate="recommendation_state",
                obj=recommendation_state,
                support_level="inferred_from_supported_structure",
                bundle=bundle,
                evidence_ids=evidence_ids,
                graph_node_ids=[candidate_node_id],
                graph_edge_ids=[],
                direct_or_inferred="inferred",
                confidence=0.7,
            )
        )
    return claims


def validate_grounded_claims(answer: dict) -> list[str]:
    errors: list[str] = []
    bundles = {bundle["bundle_id"]: bundle for bundle in answer.get("source_bundles", [])}
    for index, claim in enumerate(answer.get("grounded_claims", [])):
        bundle_ids = claim.get("source_bundle_ids", [])
        if not bundle_ids:
            errors.append(f"grounded_claims[{index}] must include at least one source bundle id")
            continue
        for bundle_id in bundle_ids:
            bundle = bundles.get(bundle_id)
            if bundle is None:
                errors.append(f"grounded_claims[{index}] references missing bundle {bundle_id}")
                continue
            valid_evidence = {item.get("node_id") for item in bundle.get("evidence", []) if item.get("node_id")}
            valid_nodes = {item.get("node_id") for item in bundle.get("graph_nodes", []) if item.get("node_id")}
            valid_edges = {item.get("edge_id") for item in bundle.get("graph_edges", []) if item.get("edge_id")}
            for evidence_id in claim.get("evidence_ids", []):
                if evidence_id not in valid_evidence:
                    errors.append(f"grounded_claims[{index}] references nonexistent evidence id {evidence_id}")
            for graph_id in claim.get("graph_node_ids", []):
                if graph_id and graph_id not in valid_nodes:
                    errors.append(f"grounded_claims[{index}] references nonexistent graph node id {graph_id}")
            for edge_id in claim.get("graph_edge_ids", []):
                if edge_id and edge_id not in valid_edges:
                    errors.append(f"grounded_claims[{index}] references nonexistent graph edge id {edge_id}")
            support_level = claim.get("support_level")
            direct_or_inferred = claim.get("direct_or_inferred")
            if support_level == "directly_supported" and direct_or_inferred == "inferred":
                errors.append(f"grounded_claims[{index}] cannot mark inferred content as directly_supported")
            for page in claim.get("pages", []):
                bundle_pages = set()
                for trace in bundle.get("traceability", {}).get("node_traceability", {}).values():
                    if trace and trace.get("page") is not None:
                        bundle_pages.add(trace.get("page"))
                if page not in bundle_pages:
                    errors.append(f"grounded_claims[{index}] references unsupported page {page}")
    return errors
