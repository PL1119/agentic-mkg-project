"""Deterministic packet construction for Phase 3C2 verification."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_graph_retrieval.serialization import load_retrieval_result
from src.engineering_knowledge import model_to_dict
from src.grounded_engineering_answer.serialization import load_grounded_engineering_answer

from .constants import REAL_EXECUTION_MODE, SYNTHETIC_EXECUTION_MODE
from .models import EngineeringImplementationVerificationPacket, generate_packet_id
from .serialization import load_verification_document


def _proposal_mode_dir(execution_mode: str) -> str:
    return "real_evaluation" if execution_mode == REAL_EXECUTION_MODE else "synthetic_evaluation"


def _answer_path(project_root: Path, base_name: str, execution_mode: str) -> Path:
    if execution_mode == REAL_EXECUTION_MODE:
        return project_root / "outputs" / "grounded_engineering_answer" / "answers" / f"{base_name}_answer.json"
    return project_root / "outputs" / "grounded_engineering_answer" / "synthetic_evaluation" / "answers" / f"{base_name}_answer.json"


def _selected_bundle(proposal: dict[str, Any], retrieval_result: dict[str, Any]) -> dict[str, Any] | None:
    selected = proposal.get("selected_model") or {}
    bundle_id = selected.get("bundle_id")
    if not bundle_id:
        return None
    for bundle in retrieval_result.get("support_bundles", []):
        if bundle.get("bundle_id") == bundle_id:
            return bundle
    return None


def _governed_equation_record(bundle: dict[str, Any] | None) -> dict[str, Any] | None:
    if not bundle:
        return None
    candidate_node_id = bundle.get("candidate_node_id")
    for node in bundle.get("graph_nodes", []):
        if node.get("node_id") == candidate_node_id:
            return node
    for node in bundle.get("graph_nodes", []):
        if node.get("node_type") == "EquationModel":
            return node
    return None


def _graph_references(bundle: dict[str, Any] | None) -> list[dict[str, Any]]:
    if not bundle:
        return []
    references: list[dict[str, Any]] = []
    for node in bundle.get("graph_nodes", []):
        references.append({"node_id": node.get("node_id"), "node_type": node.get("node_type"), "label": node.get("label")})
    for edge in bundle.get("graph_edges", []):
        references.append({"edge_id": edge.get("edge_id"), "relation": edge.get("relation")})
    return references


def build_verification_packet_from_paths(proposal_path: str | Path) -> dict[str, Any]:
    path = Path(proposal_path)
    proposal = load_verification_document(path)
    base_name = path.stem.removesuffix("_proposal")
    execution_mode = SYNTHETIC_EXECUTION_MODE if "synthetic_evaluation" in path.parts else REAL_EXECUTION_MODE
    project_root = path.resolve().parents[4]
    request_path = project_root / "outputs" / "engineering_implementer" / _proposal_mode_dir(execution_mode) / "requests" / f"{base_name}_request.json"
    retrieval_path = project_root / "outputs" / "engineering_graph_retrieval" / "results" / f"{base_name}.json"
    answer_path = _answer_path(project_root, base_name, execution_mode)

    engineering_request = load_verification_document(request_path)
    retrieval_result = load_retrieval_result(retrieval_path)
    grounded_answer = load_grounded_engineering_answer(answer_path) if answer_path.exists() else None
    bundle = _selected_bundle(proposal, retrieval_result)
    packet = EngineeringImplementationVerificationPacket(
        packet_id=generate_packet_id(proposal.get("proposal_id", ""), retrieval_result.get("result_id", ""), execution_mode),
        implementation_proposal=proposal,
        engineering_request=engineering_request,
        retrieval_result=retrieval_result,
        support_bundles=list(retrieval_result.get("support_bundles", [])),
        selected_support_bundle=bundle,
        grounded_answer=grounded_answer,
        governed_equation_record=_governed_equation_record(bundle),
        related_graph_nodes=list((bundle or {}).get("graph_nodes", [])),
        related_graph_edges=list((bundle or {}).get("graph_edges", [])),
        verification_metadata=dict(proposal.get("verification_summary", {})),
        governance_metadata=dict(proposal.get("governance_summary", {})),
        provenance_metadata=dict(proposal.get("provenance", {})),
        traceability=dict((grounded_answer or {}).get("traceability", {}) or proposal.get("provenance", {})),
        known_inputs_supplied=list(proposal.get("known_inputs_supplied", [])),
        missing_required_inputs=list(proposal.get("missing_required_inputs", [])),
        approved_limitations=list(proposal.get("approved_limitations", [])),
        required_warnings=list(proposal.get("required_warnings", [])),
        evidence_references=list(proposal.get("evidence_references", [])),
        graph_references=_graph_references(bundle),
        synthetic_evaluation=bool(proposal.get("synthetic_evaluation", False)),
        execution_mode=execution_mode,
        source_artifacts={
            "implementation_proposal_path": str(path),
            "engineering_request_path": str(request_path),
            "retrieval_result_path": str(retrieval_path),
            "grounded_answer_path": str(answer_path) if answer_path.exists() else "",
        },
    )
    return model_to_dict(packet)
