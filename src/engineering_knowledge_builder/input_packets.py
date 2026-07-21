"""Deterministic Builder input packet generation for Phase 3A2."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
BUILDER_INPUT_SCHEMA_VERSION = "phase3a2.builder_input.v1"

_PILOT_SELECTION = [
    ("paper_01", "paper_01_eq_001"),
    ("paper_01", "paper_01_eq_002"),
    ("paper_01", "paper_01_eq_003"),
    ("paper_01", "paper_01_eq_004"),
    ("paper_02", "paper_02_eq_001"),
    ("paper_02", "paper_02_eq_002"),
    ("paper_03", "paper_03_eq_001"),
    ("paper_03", "paper_03_eq_002"),
    ("paper_04", "paper_04_eq_001"),
    ("paper_04", "paper_04_eq_002"),
    ("paper_04", "paper_04_eq_003"),
    ("paper_05", "paper_05_eq_001"),
]


@dataclass(slots=True)
class PacketEvidence:
    evidence_id: str
    evidence_text: str
    evidence_kind: str
    page: int | None = None
    section_id: str | None = None
    chunk_id: str | None = None
    source_artifact_path: str | None = None
    direct_quotation: bool = False


@dataclass(slots=True)
class BuilderInputPacket:
    packet_id: str
    paper_id: str
    source_file: str
    page: int
    section_id: str | None
    section_name: str | None
    chunk_id: str | None
    raw_source_text: str
    equation_text: str
    existing_extracted_entities: list[dict[str, Any]] = field(default_factory=list)
    existing_extracted_relations: list[dict[str, Any]] = field(default_factory=list)
    variable_definitions: list[dict[str, Any]] = field(default_factory=list)
    assumptions: list[str] = field(default_factory=list)
    phenomena: list[str] = field(default_factory=list)
    evidence: list[PacketEvidence] = field(default_factory=list)
    page_image_reference: str | None = None
    source_artifact_path: str = ""
    schema_version: str = BUILDER_INPUT_SCHEMA_VERSION
    equation_id: str | None = None
    equation_name: str | None = None
    equation_kind: str | None = None


def _load_json(relative_path: str) -> dict[str, Any]:
    return json.loads((PROJECT_ROOT / relative_path).read_text(encoding="utf-8"))


def _normalize_text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "").strip().lower())


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_packet_id(
    *,
    paper_id: str,
    page: int,
    section_id: str | None,
    chunk_id: str | None,
    equation_id: str | None,
    equation_text: str,
) -> str:
    fingerprint = _stable_hash(
        [
            _normalize_text(paper_id),
            page,
            _normalize_text(section_id),
            _normalize_text(chunk_id),
            _normalize_text(equation_id),
            _normalize_text(equation_text),
        ]
    )
    return f"builder_packet_{fingerprint}"


def inspect_available_source_artifacts() -> dict[str, Any]:
    math_chunks = sorted((PROJECT_ROOT / "outputs" / "math_chunks").glob("paper_*_chunks.json"))
    verified = sorted((PROJECT_ROOT / "outputs" / "codex_verified").glob("paper_*_verified.json"))
    extractor_outputs = sorted((PROJECT_ROOT / "outputs" / "codex_extractions").glob("paper_*_extraction.json"))
    math_packets = sorted((PROJECT_ROOT / "outputs" / "codex_packets" / "math_mode").glob("paper_*_extractor_packet.json"))
    page_packets = sorted((PROJECT_ROOT / "outputs" / "codex_packets" / "page_mode").glob("paper_*_extractor_packet.json"))
    return {
        "artifact_counts": {
            "math_chunks": len(math_chunks),
            "verified_outputs": len(verified),
            "extractor_outputs": len(extractor_outputs),
            "math_packets": len(math_packets),
            "page_packets": len(page_packets),
        },
        "selected_primary_source": "outputs/codex_verified/*.json",
        "selection_rationale": [
            "Verified outputs provide the richest structured scientific fields already checked by the existing verifier stage.",
            "Math-mode packets and chunk artifacts preserve chunk IDs, raw equation context, and page-image provenance that the Builder packet needs.",
            "Page-mode packets provide reliable full-page raw source text when chunk matching is incomplete.",
            "synthesized_mkg.json is retrieval-oriented and loses too much per-equation evidence detail to serve as the primary Builder source.",
        ],
    }


def validate_builder_input_packet_document(document: dict[str, Any]) -> list[str]:
    schema = json.loads(
        (PROJECT_ROOT / "schemas" / "engineering_knowledge_builder" / "builder_input_packet.schema.json").read_text(
            encoding="utf-8"
        )
    )
    return _schema_errors(document, schema)


def _schema_errors(value: Any, rule: dict[str, Any], path: str = "$") -> list[str]:
    errors: list[str] = []
    expected = rule.get("type")
    type_checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "boolean": lambda item: isinstance(item, bool),
        "null": lambda item: item is None,
    }
    if isinstance(expected, list):
        if not any(type_checks[name](value) for name in expected if name in type_checks):
            return [f"{path}: expected one of {expected}, got {type(value).__name__}"]
    elif expected in type_checks and not type_checks[expected](value):
        return [f"{path}: expected {expected}, got {type(value).__name__}"]
    if "enum" in rule and value not in rule["enum"]:
        errors.append(f"{path}: {value!r} is not one of {rule['enum']}")
    if isinstance(value, dict):
        for name in rule.get("required", []):
            if name not in value:
                errors.append(f"{path}: missing required property {name!r}")
        for name, child_rule in rule.get("properties", {}).items():
            if name in value:
                errors.extend(_schema_errors(value[name], child_rule, f"{path}.{name}"))
    if isinstance(value, list) and "items" in rule:
        for index, item in enumerate(value):
            errors.extend(_schema_errors(item, rule["items"], f"{path}[{index}]"))
    return errors


def _best_math_packet_page(
    math_packet_pages: list[dict[str, Any]],
    *,
    page: int,
    equation_text: str,
    evidence_text: str,
) -> dict[str, Any] | None:
    candidates = [item for item in math_packet_pages if item.get("page") == page]
    if not candidates:
        return None
    equation_norm = _normalize_text(equation_text)
    evidence_norm = _normalize_text(evidence_text)

    def score(candidate: dict[str, Any]) -> tuple[int, int]:
        candidate_equation = _normalize_text(candidate.get("equation_text"))
        candidate_text = _normalize_text(candidate.get("text"))
        token_overlap = len(set(equation_norm.split()) & set(candidate_equation.split()))
        if evidence_norm:
            token_overlap += len(set(evidence_norm.split()) & set(candidate_text.split()))
        exact_hint = 1 if equation_norm and equation_norm in candidate_equation else 0
        return (exact_hint, token_overlap)

    ranked = sorted(candidates, key=score, reverse=True)
    winner = ranked[0]
    if score(winner) == (0, 0):
        return None
    return winner


def _collect_related_entities(
    entities: list[dict[str, Any]],
    *,
    page: int,
    section_id: str | None,
) -> list[dict[str, Any]]:
    return [
        entity
        for entity in entities
        if entity.get("page") == page and (not section_id or entity.get("section_id") == section_id)
    ]


def _collect_related_relations(
    triples: list[dict[str, Any]],
    *,
    page: int,
    section_id: str | None,
    equation_name: str,
) -> list[dict[str, Any]]:
    results = []
    for triple in triples:
        if triple.get("page") != page:
            continue
        if section_id and triple.get("section_id") != section_id:
            continue
        if triple.get("source") == equation_name or triple.get("target") == equation_name:
            results.append(triple)
            continue
        results.append(triple)
    return results


def _portable(relative_path: str | Path) -> str:
    path = Path(relative_path)
    if path.is_absolute():
        try:
            path = path.relative_to(PROJECT_ROOT)
        except ValueError:
            return path.as_posix()
    return path.as_posix()


def _build_packet(
    *,
    paper_id: str,
    equation_id: str,
    verified_artifact: dict[str, Any],
    page_packet: dict[str, Any],
    math_packet: dict[str, Any],
) -> BuilderInputPacket:
    extraction = verified_artifact["verified_extraction"]
    sections = {section["id"]: section for section in extraction.get("sections", [])}
    equations = {equation["id"]: equation for equation in extraction.get("equations", [])}
    equation = equations[equation_id]
    page = int(equation["page"])
    section_id = equation.get("section_id")
    section_name = sections.get(section_id, {}).get("name") if section_id else None
    page_entry = next(item for item in page_packet["pages"] if int(item["page"]) == page)
    math_entry = _best_math_packet_page(
        math_packet.get("pages", []),
        page=page,
        equation_text=equation.get("latex", ""),
        evidence_text=equation.get("evidence", ""),
    )

    raw_source_text = str(page_entry.get("text", "")).strip()
    packet_evidence: list[PacketEvidence] = [
        PacketEvidence(
            evidence_id=f"{equation_id}_evidence_statement",
            evidence_text=str(equation.get("evidence", "")).strip(),
            evidence_kind="verified_equation_evidence",
            page=page,
            section_id=section_id,
            chunk_id=math_entry.get("chunk_id") if math_entry else None,
            source_artifact_path=f"outputs/codex_verified/{paper_id}_verified.json",
            direct_quotation=False,
        ),
        PacketEvidence(
            evidence_id=f"{equation_id}_page_text",
            evidence_text=raw_source_text,
            evidence_kind="page_text",
            page=page,
            section_id=section_id,
            chunk_id=page_entry.get("chunk_id"),
            source_artifact_path=f"outputs/codex_packets/page_mode/{paper_id}_extractor_packet.json",
            direct_quotation=True,
        ),
    ]
    if math_entry and _normalize_text(math_entry.get("text")) != _normalize_text(raw_source_text):
        packet_evidence.append(
            PacketEvidence(
                evidence_id=f"{equation_id}_math_chunk",
                evidence_text=str(math_entry.get("text", "")).strip(),
                evidence_kind="math_chunk_context",
                page=page,
                section_id=section_id,
                chunk_id=math_entry.get("chunk_id"),
                source_artifact_path=f"outputs/codex_packets/math_mode/{paper_id}_extractor_packet.json",
                direct_quotation=True,
            )
        )

    variable_definitions = []
    for variable in equation.get("variables", []):
        variable_definitions.append(
            {
                "symbol": variable.get("symbol"),
                "meaning": variable.get("meaning"),
                "type": variable.get("type"),
            }
        )
    for variable_text in math_entry.get("variable_definitions", []) if math_entry else []:
        variable_definitions.append({"symbol": None, "meaning": variable_text, "type": "ContextDefinition"})

    chunk_id = math_entry.get("chunk_id") if math_entry else None
    packet_id = generate_packet_id(
        paper_id=paper_id,
        page=page,
        section_id=section_id,
        chunk_id=chunk_id,
        equation_id=equation_id,
        equation_text=equation.get("latex", ""),
    )
    return BuilderInputPacket(
        packet_id=packet_id,
        paper_id=paper_id,
        source_file=str(page_packet.get("file_name", "")),
        page=page,
        section_id=section_id,
        section_name=section_name,
        chunk_id=chunk_id,
        raw_source_text=raw_source_text,
        equation_text=str(equation.get("latex", "")).strip(),
        existing_extracted_entities=_collect_related_entities(
            extraction.get("entities", []),
            page=page,
            section_id=section_id,
        ),
        existing_extracted_relations=_collect_related_relations(
            extraction.get("triples", []),
            page=page,
            section_id=section_id,
            equation_name=str(equation.get("name") or equation.get("equation_name") or equation_id),
        ),
        variable_definitions=variable_definitions,
        assumptions=[str(item).strip() for item in equation.get("assumptions", []) if str(item).strip()],
        phenomena=[str(item).strip() for item in equation.get("phenomena", []) if str(item).strip()],
        evidence=packet_evidence,
        page_image_reference=(
            math_entry.get("image_path")
            if math_entry and math_entry.get("image_path")
            else page_entry.get("image_path")
        ),
        source_artifact_path=f"outputs/codex_verified/{paper_id}_verified.json",
        equation_id=equation_id,
        equation_name=str(equation.get("name") or equation.get("equation_name") or equation_id),
        equation_kind=str(equation.get("kind", "Equation")),
    )


def build_pilot_packets() -> list[BuilderInputPacket]:
    packets: list[BuilderInputPacket] = []
    for paper_id, equation_id in _PILOT_SELECTION:
        verified_artifact = _load_json(f"outputs/codex_verified/{paper_id}_verified.json")
        page_packet = _load_json(f"outputs/codex_packets/page_mode/{paper_id}_extractor_packet.json")
        math_packet = _load_json(f"outputs/codex_packets/math_mode/{paper_id}_extractor_packet.json")
        packets.append(
            _build_packet(
                paper_id=paper_id,
                equation_id=equation_id,
                verified_artifact=verified_artifact,
                page_packet=page_packet,
                math_packet=math_packet,
            )
        )
    return packets
