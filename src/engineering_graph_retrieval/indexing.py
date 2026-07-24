"""Index construction over accepted engineering graph knowledge."""

from __future__ import annotations

import json
from copy import deepcopy
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.graph_model import EngineeringGraphView, GraphSnapshot
from src.engineering_knowledge_graph.serialization import load_current_engineering_graph, load_graph_snapshot

from .constants import DATA_MODE_REAL, OUTPUT_ROOT


def _as_text(value: Any) -> str:
    if value in (None, "", [], {}):
        return ""
    if isinstance(value, list):
        return " ".join(_as_text(item) for item in value if _as_text(item))
    if isinstance(value, dict):
        return " ".join(_as_text(item) for item in value.values() if _as_text(item))
    return str(value).strip()


def _condition_bucket(condition_type: str) -> str:
    mapping = {
        "assumption": "assumptions",
        "initial_condition": "initial_conditions",
        "boundary_condition": "boundary_conditions",
        "validity_condition": "validity_conditions",
        "invalidity_condition": "invalidity_conditions",
    }
    return mapping.get(condition_type, "assumptions")


@dataclass(slots=True)
class EngineeringCandidateRecord:
    candidate_node_id: str
    candidate_record_id: str
    candidate_name: str
    equation: str | None
    normalized_equation: str | None
    model_family: str | None
    purpose: str | None
    physical_meaning: str | None
    target_quantities: list[str] = field(default_factory=list)
    inputs: list[dict[str, Any]] = field(default_factory=list)
    outputs: list[dict[str, Any]] = field(default_factory=list)
    variables: list[dict[str, Any]] = field(default_factory=list)
    parameters: list[dict[str, Any]] = field(default_factory=list)
    units: list[str] = field(default_factory=list)
    assumptions: list[dict[str, Any]] = field(default_factory=list)
    initial_conditions: list[dict[str, Any]] = field(default_factory=list)
    boundary_conditions: list[dict[str, Any]] = field(default_factory=list)
    validity_conditions: list[dict[str, Any]] = field(default_factory=list)
    validity_ranges: list[dict[str, Any]] = field(default_factory=list)
    invalidity_conditions: list[dict[str, Any]] = field(default_factory=list)
    calibration_requirements: list[str] = field(default_factory=list)
    applicable_materials: list[dict[str, Any]] = field(default_factory=list)
    applicable_regimes: list[str] = field(default_factory=list)
    implementation_procedure: list[dict[str, Any]] = field(default_factory=list)
    numerical_considerations: list[str] = field(default_factory=list)
    alternatives: list[dict[str, Any]] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    approved_limitations: list[str] = field(default_factory=list)
    required_warnings: list[str] = field(default_factory=list)
    verification_summary: dict[str, Any] = field(default_factory=dict)
    governance_summary: dict[str, Any] = field(default_factory=dict)
    provenance: dict[str, Any] = field(default_factory=dict)
    traceability: dict[str, Any] = field(default_factory=dict)
    field_texts: dict[str, str] = field(default_factory=dict)
    graph_node_ids: list[str] = field(default_factory=list)
    graph_edge_ids: list[str] = field(default_factory=list)
    synthetic: bool = False


@dataclass(slots=True)
class EngineeringRetrievalIndex:
    graph_version: str | None
    candidates: list[EngineeringCandidateRecord] = field(default_factory=list)
    indexed_node_count: int = 0
    indexed_field_count: int = 0
    pending_items: list[dict[str, Any]] = field(default_factory=list)
    rejected_items: list[dict[str, Any]] = field(default_factory=list)
    data_mode: str = DATA_MODE_REAL


def _load_snapshot_from_root(output_root: Path) -> tuple[GraphSnapshot, list[dict[str, Any]], list[dict[str, Any]]]:
    view = load_current_engineering_graph(output_root=output_root)
    snapshot = getattr(view, "_snapshot")
    pending = view.list_pending_items()
    rejected = view.list_rejected_items()
    return snapshot, pending, rejected


def _coerce_snapshot(graph: GraphSnapshot | EngineeringGraphView | None, output_root: Path | None) -> tuple[GraphSnapshot, list[dict[str, Any]], list[dict[str, Any]]]:
    if isinstance(graph, GraphSnapshot):
        return graph, [], []
    if isinstance(graph, EngineeringGraphView):
        return getattr(graph, "_snapshot"), graph.list_pending_items(), graph.list_rejected_items()
    if output_root is not None:
        return _load_snapshot_from_root(output_root)
    return _load_snapshot_from_root(OUTPUT_ROOT.parents[0] / "engineering_knowledge_graph")


def build_engineering_retrieval_index(
    graph: GraphSnapshot | EngineeringGraphView | None = None,
    *,
    output_root: Path | None = None,
    data_mode: str = DATA_MODE_REAL,
) -> EngineeringRetrievalIndex:
    snapshot, pending_items, rejected_items = _coerce_snapshot(graph, output_root)
    nodes = {node.node_id: model_to_dict(node) for node in snapshot.nodes}
    edges = [model_to_dict(edge) for edge in snapshot.edges if getattr(edge, "active", True)]

    outgoing: dict[str, list[dict[str, Any]]] = {}
    incoming: dict[str, list[dict[str, Any]]] = {}
    for edge in edges:
        outgoing.setdefault(edge["source_node_id"], []).append(edge)
        incoming.setdefault(edge["target_node_id"], []).append(edge)

    candidates: list[EngineeringCandidateRecord] = []
    for node in snapshot.nodes:
        document = model_to_dict(node)
        if document["node_type"] != "EquationModel":
            continue
        if not document.get("active", True):
            continue
        if document.get("lifecycle_status") == "rejected":
            continue

        related_nodes: dict[str, list[dict[str, Any]]] = {
            "HAS_INPUT": [],
            "HAS_OUTPUT": [],
            "APPLIES_TO_MATERIAL": [],
            "REQUIRES_CONDITION": [],
            "INVALID_WHEN": [],
            "HAS_PROCEDURE": [],
            "VERIFIED_BY": [],
            "DERIVED_FROM": [],
            "ALTERNATIVE_TO": [],
            "LOCATED_IN": [],
        }
        related_edge_ids: list[str] = []
        node_ids = {document["node_id"]}
        for edge in outgoing.get(document["node_id"], []):
            relation = edge["relation"]
            if relation not in related_nodes:
                continue
            target = nodes.get(edge["target_node_id"])
            if target is None or not target.get("active", True):
                continue
            related_nodes[relation].append(deepcopy(target))
            related_edge_ids.append(edge["edge_id"])
            node_ids.add(target["node_id"])

        section_node = related_nodes["LOCATED_IN"][0] if related_nodes["LOCATED_IN"] else None
        paper_nodes = []
        if section_node is not None:
            node_ids.add(section_node["node_id"])
            for edge in outgoing.get(section_node["node_id"], []):
                if edge["relation"] != "LOCATED_IN":
                    continue
                paper = nodes.get(edge["target_node_id"])
                if paper is not None:
                    paper_nodes.append(deepcopy(paper))
                    related_edge_ids.append(edge["edge_id"])
                    node_ids.add(paper["node_id"])

        conditions = {
            "assumptions": [],
            "initial_conditions": [],
            "boundary_conditions": [],
            "validity_conditions": [],
            "invalidity_conditions": [],
        }
        validity_ranges: list[dict[str, Any]] = []
        for condition in related_nodes["REQUIRES_CONDITION"] + related_nodes["INVALID_WHEN"]:
            attrs = deepcopy(condition.get("attributes", {}))
            condition_type = attrs.get("condition_type", "")
            bucket = _condition_bucket(condition_type)
            record = {
                "node_id": condition["node_id"],
                "label": condition["label"],
                **attrs,
            }
            if bucket == "invalidity_conditions":
                conditions["invalidity_conditions"].append(record)
            else:
                conditions[bucket].append(record)
            structured_range = attrs.get("structured_range")
            if structured_range:
                validity_ranges.append({"condition_id": condition["node_id"], **structured_range})

        implementation_steps: list[dict[str, Any]] = []
        calibration_requirements: list[str] = []
        numerical_considerations: list[str] = []
        for procedure in related_nodes["HAS_PROCEDURE"]:
            attrs = deepcopy(procedure.get("attributes", {}))
            steps = attrs.get("steps", [])
            implementation_steps.extend(steps)
            for step in steps:
                calibration_requirements.extend(step.get("calibration_requirements", []))
                numerical_considerations.extend(step.get("warnings", []))

        quantities = {
            "inputs": [],
            "outputs": [],
            "variables": [],
            "parameters": [],
        }
        units: list[str] = []
        for bucket, relation in (("inputs", "HAS_INPUT"), ("outputs", "HAS_OUTPUT")):
            for quantity in related_nodes[relation]:
                attrs = deepcopy(quantity.get("attributes", {}))
                payload = {"node_id": quantity["node_id"], "label": quantity["label"], **attrs}
                role = attrs.get("role") or bucket[:-1]
                if role == "parameter":
                    quantities["parameters"].append(payload)
                elif role == "variable":
                    quantities["variables"].append(payload)
                elif role == "output":
                    quantities["outputs"].append(payload)
                else:
                    quantities["inputs"].append(payload)
                unit = attrs.get("unit")
                if isinstance(unit, dict) and unit.get("unit_text"):
                    units.append(unit["unit_text"])

        materials = []
        for material in related_nodes["APPLIES_TO_MATERIAL"]:
            attrs = deepcopy(material.get("attributes", {}))
            materials.append({"node_id": material["node_id"], "label": material["label"], **attrs})

        evidence = []
        for evidence_node in related_nodes["DERIVED_FROM"]:
            attrs = deepcopy(evidence_node.get("attributes", {}))
            evidence.append({"node_id": evidence_node["node_id"], "label": evidence_node["label"], **attrs})

        verification_summary = {}
        if related_nodes["VERIFIED_BY"]:
            verification_node = related_nodes["VERIFIED_BY"][0]
            verification_summary = deepcopy(verification_node.get("attributes", {}))
            verification_summary["node_id"] = verification_node["node_id"]
            verification_summary["label"] = verification_node["label"]

        governance_summary = {
            "active": document.get("active", True),
            "lifecycle_status": document.get("lifecycle_status"),
            "verification_status": document.get("verification_status"),
            "accepted_materialized": True,
            "graph_version_introduced": document.get("introduced_in_version"),
            "promotion_decision_id": document.get("attributes", {}).get("promotion_decision_id"),
            "promotion_reviewer": document.get("attributes", {}).get("promotion_reviewer"),
            "promotion_reviewer_role": document.get("attributes", {}).get("promotion_reviewer_role"),
            "approval_packet_id": document.get("attributes", {}).get("approval_packet_id"),
            "approval_decision_id": document.get("attributes", {}).get("approval_decision_id"),
            "approval_decision": document.get("attributes", {}).get("approval_decision"),
            "approval_reviewer_name": document.get("attributes", {}).get("approval_reviewer_name"),
            "approval_reviewer_role": document.get("attributes", {}).get("approval_reviewer_role"),
            "approval_decision_timestamp": document.get("attributes", {}).get("approval_decision_timestamp"),
        }
        traceability = deepcopy(snapshot.traceability_index.get(document["node_id"], document.get("provenance", {})))
        provenance = deepcopy(document.get("provenance", {}))
        paper_id = provenance.get("paper_id") or (paper_nodes[0]["label"] if paper_nodes else "")
        section_name = section_node["label"] if section_node else ""

        target_quantities = [item.get("label") or item.get("name") for item in quantities["outputs"] if item.get("label") or item.get("name")]
        field_texts = {
            "name": _as_text(document.get("label")),
            "equation": _as_text(document.get("attributes", {}).get("original_equation") or document.get("attributes", {}).get("normalized_equation")),
            "purpose": _as_text(document.get("attributes", {}).get("purpose")),
            "physical_meaning": _as_text(document.get("attributes", {}).get("physical_meaning")),
            "target_quantities": _as_text(target_quantities),
            "inputs": _as_text(quantities["inputs"] + quantities["variables"] + quantities["parameters"]),
            "outputs": _as_text(quantities["outputs"]),
            "materials": _as_text(materials),
            "regimes": _as_text(document.get("attributes", {}).get("applicable_regimes", [])),
            "conditions": _as_text(list(conditions.values())),
            "implementation": _as_text(implementation_steps),
            "verification": _as_text(verification_summary),
            "evidence": _as_text(evidence),
            "source": _as_text([paper_id, section_name]),
            "limitations": _as_text(document.get("attributes", {}).get("limitations", [])),
        }

        candidates.append(
            EngineeringCandidateRecord(
                candidate_node_id=document["node_id"],
                candidate_record_id=(document.get("source_record_ids") or [""])[0],
                candidate_name=document["label"],
                equation=document.get("attributes", {}).get("original_equation"),
                normalized_equation=document.get("attributes", {}).get("normalized_equation"),
                model_family=document.get("attributes", {}).get("record_type"),
                purpose=document.get("attributes", {}).get("purpose"),
                physical_meaning=document.get("attributes", {}).get("physical_meaning"),
                target_quantities=target_quantities,
                inputs=quantities["inputs"],
                outputs=quantities["outputs"],
                variables=quantities["variables"],
                parameters=quantities["parameters"],
                units=sorted(set(unit for unit in units if unit)),
                assumptions=conditions["assumptions"],
                initial_conditions=conditions["initial_conditions"],
                boundary_conditions=conditions["boundary_conditions"],
                validity_conditions=conditions["validity_conditions"],
                validity_ranges=validity_ranges,
                invalidity_conditions=conditions["invalidity_conditions"],
                calibration_requirements=sorted(set(item for item in calibration_requirements if item)),
                applicable_materials=materials,
                applicable_regimes=list(document.get("attributes", {}).get("applicable_regimes", [])),
                implementation_procedure=implementation_steps,
                numerical_considerations=sorted(set(item for item in numerical_considerations if item)),
                alternatives=[
                    {"node_id": alt["node_id"], "label": alt["label"], **deepcopy(alt.get("attributes", {}))}
                    for alt in related_nodes["ALTERNATIVE_TO"]
                ],
                evidence=evidence,
                approved_limitations=list(document.get("attributes", {}).get("limitations", [])),
                required_warnings=list(document.get("attributes", {}).get("promotion_required_warnings", [])),
                verification_summary=verification_summary,
                governance_summary=governance_summary,
                provenance=provenance,
                traceability=traceability,
                field_texts=field_texts,
                graph_node_ids=sorted(node_ids),
                graph_edge_ids=sorted(set(related_edge_ids)),
                synthetic=data_mode == "SYNTHETIC",
            )
        )

    return EngineeringRetrievalIndex(
        graph_version=snapshot.graph_version,
        candidates=sorted(candidates, key=lambda item: item.candidate_node_id),
        indexed_node_count=len(snapshot.nodes),
        indexed_field_count=sum(len(item.field_texts) for item in candidates),
        pending_items=pending_items,
        rejected_items=rejected_items,
        data_mode=data_mode,
    )
