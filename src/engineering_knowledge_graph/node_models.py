"""Typed graph node models for the engineering-knowledge graph."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import GRAPH_ACTOR, NODE_SCHEMA_VERSION


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class NodeType(StringEnum):
    PAPER = "Paper"
    SECTION = "Section"
    EVIDENCE = "Evidence"
    EQUATION_MODEL = "EquationModel"
    QUANTITY = "Quantity"
    CONDITION = "Condition"
    MATERIAL = "Material"
    IMPLEMENTATION_PROCEDURE = "ImplementationProcedure"
    VERIFICATION_RESULT = "VerificationResult"


def _normalize(value: Any) -> str:
    text = re.sub(r"\s+", " ", str(value or "").strip().lower())
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return re.sub(r"_+", "_", text).strip("_")


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_graph_node_id(*, node_type: NodeType | str, identity_parts: list[Any]) -> str:
    node_type_value = node_type.value if isinstance(node_type, NodeType) else str(node_type)
    prefix = {
        "Paper": "egn_paper",
        "Section": "egn_section",
        "Evidence": "egn_evidence",
        "EquationModel": "egn_eqmodel",
        "Quantity": "egn_quantity",
        "Condition": "egn_condition",
        "Material": "egn_material",
        "ImplementationProcedure": "egn_procedure",
        "VerificationResult": "egn_verification",
    }.get(node_type_value, "egn_node")
    return f"{prefix}_{_stable_hash([_normalize(node_type_value), *[_normalize(part) for part in identity_parts]])}"


@dataclass(slots=True)
class GraphNode:
    node_id: str
    node_type: NodeType
    label: str
    attributes: dict[str, Any] = field(default_factory=dict)
    source_record_ids: list[str] = field(default_factory=list)
    evidence_ids: list[str] = field(default_factory=list)
    provenance: dict[str, Any] = field(default_factory=dict)
    verification_status: str = "unverified"
    lifecycle_status: str = "proposed"
    active: bool = True
    schema_version: str = NODE_SCHEMA_VERSION
    introduced_in_version: str | None = None
    deprecated_in_version: str | None = None
    created_at: str = ""
    created_by: str = GRAPH_ACTOR
