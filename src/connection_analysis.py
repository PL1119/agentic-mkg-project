"""Cross-paper equation/model connection analysis and synthesis helpers."""

from __future__ import annotations

import json
import re
from itertools import combinations
from pathlib import Path

try:
    from .config import CODEX_ANALYSIS_DIR, CODEX_VERIFIED_DIR
except ImportError:
    from config import CODEX_ANALYSIS_DIR, CODEX_VERIFIED_DIR


GENERIC_TERMS = {
    "equation",
    "model",
    "variable",
    "process",
    "parameter",
    "output",
    "input",
    "assumption",
    "phenomenon",
    "field",
    "properties",
    "property",
    "material",
    "energy",
}


def normalize_text(value: str) -> str:
    text = re.sub(r"[^a-z0-9]+", " ", str(value).lower()).strip()
    return re.sub(r"\s+", " ", text)


def normalize_set(values: list[str]) -> set[str]:
    return {normalize_text(value) for value in values if normalize_text(value)}


def meaningful_overlap(left: set[str], right: set[str]) -> set[str]:
    return {
        item for item in left & right
        if len(item) > 2 and item not in GENERIC_TERMS and "paper" not in item
    }


def latex_signature(text: str) -> set[str]:
    return {
        token.lower()
        for token in re.findall(r"[A-Za-z]+(?:_[A-Za-z0-9]+)?|\\[A-Za-z]+", str(text))
        if len(token) > 1
    }


def shared_context(left: dict, right: dict) -> dict[str, set[str]]:
    return {
        "inputs": meaningful_overlap(normalize_set(left.get("inputs", [])), normalize_set(right.get("inputs", []))),
        "outputs": meaningful_overlap(normalize_set(left.get("outputs", [])), normalize_set(right.get("outputs", []))),
        "assumptions": meaningful_overlap(normalize_set(left.get("assumptions", [])), normalize_set(right.get("assumptions", []))),
        "phenomena": meaningful_overlap(normalize_set(left.get("phenomena", [])), normalize_set(right.get("phenomena", []))),
        "latex": latex_signature(left.get("latex") or left.get("equation_text") or "")
        & latex_signature(right.get("latex") or right.get("equation_text") or ""),
    }


def equation_records(verified_documents: list[dict]) -> list[dict]:
    records = []
    for document in verified_documents:
        extraction = document.get("verified_extraction", {})
        sections = {
            section.get("id", ""): section.get("name", "")
            for section in extraction.get("sections", [])
        }
        for equation in extraction.get("equations", []):
            records.append(
                {
                    "id": equation.get("id", ""),
                    "paper_id": extraction.get("paper_id", ""),
                    "name": equation.get("name") or equation.get("equation_name") or equation.get("id", ""),
                    "type": equation.get("kind", "Equation"),
                    "latex": equation.get("latex", ""),
                    "equation_text": equation.get("equation_text", ""),
                    "computes": equation.get("computes", ""),
                    "inputs": equation.get("inputs", []),
                    "outputs": equation.get("outputs", []),
                    "assumptions": equation.get("assumptions", []),
                    "phenomena": equation.get("phenomena", []),
                    "evidence": equation.get("evidence", ""),
                    "page": equation.get("page"),
                    "section_id": equation.get("section_id", ""),
                    "section_name": sections.get(equation.get("section_id", ""), ""),
                    "context": normalize_text(
                        " ".join(
                            [
                                equation.get("name", ""),
                                equation.get("computes", ""),
                                sections.get(equation.get("section_id", ""), ""),
                                extraction.get("markdown", ""),
                                equation.get("evidence", ""),
                            ]
                        )
                    ),
                }
            )
    return [record for record in records if record["id"] and record["paper_id"]]


def classify_connection(left: dict, right: dict) -> dict | None:
    if left["paper_id"] == right["paper_id"]:
        return None

    overlap = shared_context(left, right)
    input_count = len(overlap["inputs"])
    output_count = len(overlap["outputs"])
    assumption_count = len(overlap["assumptions"])
    phenomenon_count = len(overlap["phenomena"])
    latex_count = len(overlap["latex"])

    relation = None
    confidence = None
    reasons = []

    if phenomenon_count:
        relation = "models_same_phenomenon"
        confidence = "high"
        reasons.append(f"shared phenomenon: {', '.join(sorted(overlap['phenomena']))}")
    elif output_count:
        relation = "shares_output"
        confidence = "high"
        reasons.append(f"shared output: {', '.join(sorted(overlap['outputs']))}")
    elif assumption_count and (phenomenon_count or output_count or input_count):
        relation = "similar_assumption"
        confidence = "medium"
        reasons.append(f"shared assumption: {', '.join(sorted(overlap['assumptions']))}")
    elif input_count >= 2 and (phenomenon_count or output_count or latex_count):
        relation = "shares_variable"
        confidence = "medium"
        reasons.append(f"shared variables/parameters: {', '.join(sorted(overlap['inputs']))}")
    elif sum(bool(overlap[key]) for key in ("inputs", "outputs", "assumptions", "phenomena")) >= 2:
        relation = "related_to"
        confidence = "medium"

    if not relation:
        return None

    if output_count and relation != "shares_output":
        reasons.append(f"shared output: {', '.join(sorted(overlap['outputs']))}")
    if input_count and relation != "shares_variable":
        reasons.append(f"shared variables/parameters: {', '.join(sorted(overlap['inputs']))}")
    if assumption_count and relation != "similar_assumption":
        reasons.append(f"shared assumption: {', '.join(sorted(overlap['assumptions']))}")
    if latex_count:
        reasons.append("overlapping mathematical notation")
    if left["context"] and right["context"]:
        if any(term in right["context"] for term in overlap["phenomena"] | overlap["outputs"] | overlap["inputs"]):
            reasons.append("surrounding context supports the semantic match")

    if relation == "related_to" and not reasons:
        reasons.append("multiple semantic fields align across the two artifacts")

    evidence = (
        f"{left['name']} ({left['paper_id']}) and {right['name']} ({right['paper_id']}) "
        + "; ".join(reasons)
        + "."
    )

    return {
        "source_equation_id": left["id"],
        "target_equation_id": right["id"],
        "relation_type": relation,
        "confidence": confidence,
        "evidence": evidence,
        "source_paper_id": left["paper_id"],
        "target_paper_id": right["paper_id"],
    }


def build_connection_analysis(verified_documents: list[dict]) -> dict:
    records = equation_records(verified_documents)
    connections = []
    for left, right in combinations(records, 2):
        connection = classify_connection(left, right)
        if connection:
            connections.append(connection)
    return {"cross_paper_connections": connections}


def load_verified_documents(directory: Path | None = None) -> list[dict]:
    directory = directory or CODEX_VERIFIED_DIR
    return [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(directory.glob("*_verified.json"))
    ]


def write_connection_analysis(document: dict, output_path: Path | None = None) -> Path:
    output_path = output_path or (CODEX_ANALYSIS_DIR / "connection_analysis.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(document, indent=2), encoding="utf-8")
    return output_path


def merge_connections_into_synthesized(synthesized: dict, analysis: dict) -> dict:
    entity_types = {
        entity.get("name"): entity.get("type", "")
        for entity in synthesized.get("entities", [])
    }
    existing = {
        (
            triple.get("source"),
            triple.get("target"),
            triple.get("relation"),
        )
        for triple in synthesized.get("triples", [])
    }

    for connection in analysis.get("cross_paper_connections", []):
        key = (
            connection.get("source_equation_id"),
            connection.get("target_equation_id"),
            connection.get("relation_type"),
        )
        if key in existing:
            continue

        source_id = connection["source_equation_id"]
        target_id = connection["target_equation_id"]
        synthesized.setdefault("triples", []).append(
            {
                "source": source_id,
                "source_type": entity_types.get(source_id, "Equation"),
                "relation": connection["relation_type"],
                "target": target_id,
                "target_type": entity_types.get(target_id, "Equation"),
                "evidence": connection["evidence"],
                "paper_ids": [
                    connection.get("source_paper_id", ""),
                    connection.get("target_paper_id", ""),
                ],
                "pages": [],
                "confidence": connection.get("confidence", ""),
            }
        )
        existing.add(key)

    return synthesized
