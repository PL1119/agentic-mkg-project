"""Backfill equation_name/node_name into existing Codex artifacts.

This script upgrades previously generated Codex extraction, verification, and
synthesized JSON artifacts to the current schema without weakening contracts.
It preserves stable internal equation IDs such as ``paper_03_eq_003`` and uses
``equation_name`` / ``node_name`` strictly as human-readable display labels.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

try:
    from .config import CODEX_EXTRACTION_DIR, CODEX_SYNTHESIZED_DIR, CODEX_VERIFIED_DIR
except ImportError:
    from config import CODEX_EXTRACTION_DIR, CODEX_SYNTHESIZED_DIR, CODEX_VERIFIED_DIR


EQUATION_ID_RE = re.compile(r"^paper_\d+_eq_\d+$")
EQUATION_TYPES = {"Equation", "Model"}


@dataclass(frozen=True)
class EquationRecord:
    paper_id: str
    equation_id: str
    equation_name: str
    equation_type: str
    page: int


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def is_equation_id(value: str) -> bool:
    return bool(EQUATION_ID_RE.match(str(value)))


def migrate_equations(document: dict) -> list[EquationRecord]:
    records: list[EquationRecord] = []
    for equation in document.get("equations", []):
        equation_name = equation.get("equation_name") or equation.get("name") or equation.get("id", "")
        equation["equation_name"] = equation_name
        equation.pop("name", None)
        records.append(
            EquationRecord(
                paper_id=document.get("paper_id", ""),
                equation_id=equation.get("id", ""),
                equation_name=equation_name,
                equation_type=equation.get("kind", "Equation"),
                page=equation.get("page", 0),
            )
        )
    return records


def migrate_entities(document: dict, records: list[EquationRecord]) -> None:
    by_label = {(record.equation_name, record.paper_id, record.page): record for record in records}
    by_id = {record.equation_id: record for record in records}

    for entity in document.get("entities", []):
        entity_type = entity.get("type", "")
        entity["node_name"] = entity.get("node_name") or entity.get("name", "")
        if entity_type not in EQUATION_TYPES:
            continue

        page = entity.get("page", 0)
        paper_id = entity.get("paper_id", document.get("paper_id", ""))
        name = entity.get("name", "")

        if is_equation_id(name):
            record = by_id.get(name)
            if record:
                entity["node_name"] = record.equation_name
            continue

        record = by_label.get((name, paper_id, page))
        if record:
            entity["name"] = record.equation_id
            entity["node_name"] = record.equation_name


def migrate_triples(document: dict, records: list[EquationRecord]) -> None:
    by_label = {(record.equation_name, record.paper_id, record.page): record for record in records}

    for triple in document.get("triples", []):
        paper_id = triple.get("paper_id", document.get("paper_id", ""))
        page = triple.get("page", 0)
        if triple.get("source_type") in EQUATION_TYPES and not is_equation_id(triple.get("source", "")):
            record = by_label.get((triple.get("source", ""), paper_id, page))
            if record:
                triple["source"] = record.equation_id
        if triple.get("target_type") in EQUATION_TYPES and not is_equation_id(triple.get("target", "")):
            record = by_label.get((triple.get("target", ""), paper_id, page))
            if record:
                triple["target"] = record.equation_id


def migrate_extraction_document(document: dict) -> list[EquationRecord]:
    records = migrate_equations(document)
    migrate_entities(document, records)
    migrate_triples(document, records)
    return records


def migrate_verification_document(document: dict) -> list[EquationRecord]:
    extraction = document.get("verified_extraction", {})
    return migrate_extraction_document(extraction) if isinstance(extraction, dict) else []


def resolve_synthesized_equation(
    candidates: list[EquationRecord],
    label: str,
    paper_ids: list[str],
    pages: list[int],
) -> EquationRecord | None:
    matches = [record for record in candidates if record.equation_name == label]
    if paper_ids:
        matches = [record for record in matches if record.paper_id in paper_ids] or matches
    if pages:
        matches = [record for record in matches if record.page in pages] or matches
    return matches[0] if len(matches) == 1 else None


def migrate_synthesized_document(document: dict, records: list[EquationRecord]) -> None:
    by_id = {record.equation_id: record for record in records}

    for entity in document.get("entities", []):
        entity["node_name"] = entity.get("node_name") or entity.get("name", "")
        if entity.get("type") not in EQUATION_TYPES:
            continue

        name = entity.get("name", "")
        if is_equation_id(name):
            record = by_id.get(name)
            if record:
                entity["node_name"] = record.equation_name
            continue

        record = resolve_synthesized_equation(records, name, entity.get("papers", []), entity.get("pages", []))
        if record:
            entity["name"] = record.equation_id
            entity["node_name"] = record.equation_name

    for triple in document.get("triples", []):
        if triple.get("source_type") in EQUATION_TYPES and not is_equation_id(triple.get("source", "")):
            record = resolve_synthesized_equation(records, triple.get("source", ""), triple.get("paper_ids", []), triple.get("pages", []))
            if record:
                triple["source"] = record.equation_id
        if triple.get("target_type") in EQUATION_TYPES and not is_equation_id(triple.get("target", "")):
            record = resolve_synthesized_equation(records, triple.get("target", ""), triple.get("paper_ids", []), triple.get("pages", []))
            if record:
                triple["target"] = record.equation_id

    for paper in document.get("hierarchy", []):
        paper_id = paper.get("paper_id", "")
        for section in paper.get("sections", []):
            for equation in section.get("equations", []):
                display_label = equation.get("equation_name") or equation.get("name") or equation.get("id", "")
                equation["equation_name"] = display_label
                record = None
                if is_equation_id(equation.get("id", "")):
                    record = by_id.get(equation["id"])
                else:
                    page = equation.get("page", 0)
                    record = resolve_synthesized_equation(records, display_label, [paper_id], [page])
                    if record:
                        equation["id"] = record.equation_id
                if record:
                    equation["equation_name"] = record.equation_name
                equation.pop("name", None)


def collect_verified_records() -> list[EquationRecord]:
    records: list[EquationRecord] = []
    for path in sorted(CODEX_VERIFIED_DIR.glob("*_verified.json")):
        document = load_json(path)
        extraction = document.get("verified_extraction", {})
        if isinstance(extraction, dict):
            records.extend(migrate_equations(extraction))
    return records


def migrate_all() -> None:
    extraction_count = 0
    verification_count = 0

    for path in sorted(CODEX_EXTRACTION_DIR.glob("*_extraction.json")):
        document = load_json(path)
        migrate_extraction_document(document)
        write_json(path, document)
        extraction_count += 1

    for path in sorted(CODEX_VERIFIED_DIR.glob("*_verified.json")):
        document = load_json(path)
        migrate_verification_document(document)
        write_json(path, document)
        verification_count += 1

    records = collect_verified_records()
    synthesized_path = CODEX_SYNTHESIZED_DIR / "synthesized_mkg.json"
    if synthesized_path.exists():
        document = load_json(synthesized_path)
        migrate_synthesized_document(document, records)
        write_json(synthesized_path, document)
        synthesized_count = 1
    else:
        synthesized_count = 0

    print(
        f"Migrated {extraction_count} extraction artifact(s), "
        f"{verification_count} verification artifact(s), and "
        f"{synthesized_count} synthesized artifact(s)."
    )


def main() -> None:
    migrate_all()


if __name__ == "__main__":
    main()
