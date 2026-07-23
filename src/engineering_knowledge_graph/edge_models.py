"""Typed graph edge models for the engineering-knowledge graph."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import EDGE_SCHEMA_VERSION, GRAPH_ACTOR


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class RelationType(StringEnum):
    DERIVED_FROM = "DERIVED_FROM"
    LOCATED_IN = "LOCATED_IN"
    HAS_INPUT = "HAS_INPUT"
    HAS_OUTPUT = "HAS_OUTPUT"
    APPLIES_TO_MATERIAL = "APPLIES_TO_MATERIAL"
    REQUIRES_CONDITION = "REQUIRES_CONDITION"
    INVALID_WHEN = "INVALID_WHEN"
    HAS_PROCEDURE = "HAS_PROCEDURE"
    VERIFIED_BY = "VERIFIED_BY"
    ALTERNATIVE_TO = "ALTERNATIVE_TO"


def _normalize(value: Any) -> str:
    text = re.sub(r"\s+", " ", str(value or "").strip().lower())
    text = re.sub(r"[^a-z0-9]+", "_", text)
    return re.sub(r"_+", "_", text).strip("_")


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_graph_edge_id(
    *,
    source_node_id: str,
    target_node_id: str,
    relation: RelationType | str,
    source_record_ids: list[str],
) -> str:
    relation_value = relation.value if isinstance(relation, RelationType) else str(relation)
    return f"ege_{_stable_hash([_normalize(source_node_id), _normalize(target_node_id), _normalize(relation_value), [_normalize(item) for item in source_record_ids]])}"


@dataclass(slots=True)
class GraphEdge:
    edge_id: str
    source_node_id: str
    target_node_id: str
    relation: RelationType
    attributes: dict[str, Any] = field(default_factory=dict)
    source_record_ids: list[str] = field(default_factory=list)
    evidence_ids: list[str] = field(default_factory=list)
    provenance: dict[str, Any] = field(default_factory=dict)
    verification_status: str = "unverified"
    active: bool = True
    schema_version: str = EDGE_SCHEMA_VERSION
    introduced_in_version: str | None = None
    deprecated_in_version: str | None = None
    created_at: str = ""
    created_by: str = GRAPH_ACTOR
