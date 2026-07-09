"""Validate Codex agent artifacts against schemas and MKG ontology rules."""

import argparse
import json
import sys
from pathlib import Path

try:
    from .config import (
        CODEX_ANALYSIS_DIR,
        CODEX_EXTRACTION_DIR,
        CODEX_SYNTHESIZED_DIR,
        CODEX_VERIFIED_DIR,
        PROJECT_ROOT,
    )
    from .ontology import valid_entity_type, valid_relation_type
except ImportError:
    from config import CODEX_ANALYSIS_DIR, CODEX_EXTRACTION_DIR, CODEX_SYNTHESIZED_DIR, CODEX_VERIFIED_DIR, PROJECT_ROOT
    from ontology import valid_entity_type, valid_relation_type


STAGES = {
    "extraction": (CODEX_EXTRACTION_DIR, "*_extraction.json", "extraction.schema.json"),
    "verification": (CODEX_VERIFIED_DIR, "*_verified.json", "verification.schema.json"),
    "analysis": (CODEX_ANALYSIS_DIR, "connection_analysis.json", "connection_analysis.schema.json"),
    "synthesis": (CODEX_SYNTHESIZED_DIR, "synthesized_mkg.json", "synthesized_mkg.schema.json"),
}


def schema(name: str) -> dict:
    return json.loads((PROJECT_ROOT / "schemas" / name).read_text(encoding="utf-8"))


def json_path(parts) -> str:
    return "$" + "".join(f"[{part}]" if isinstance(part, int) else f".{part}" for part in parts)


def _schema_errors(value, rule: dict, path: str = "$") -> list[str]:
    """Validate the JSON Schema subset used by this repository's contracts."""
    errors = []
    expected = rule.get("type")
    type_checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
    }
    if expected in type_checks and not type_checks[expected](value):
        return [f"{path}: expected {expected}, got {type(value).__name__}"]
    if "enum" in rule and value not in rule["enum"]:
        errors.append(f"{path}: {value!r} is not one of {rule['enum']}")
    if isinstance(value, str) and len(value) < rule.get("minLength", 0):
        errors.append(f"{path}: string is shorter than {rule['minLength']}")
    if isinstance(value, int) and not isinstance(value, bool) and value < rule.get("minimum", value):
        errors.append(f"{path}: value is less than {rule['minimum']}")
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


def validate_document(document: dict, schema_name: str, label: str) -> list[str]:
    errors = [f"{label} {error}" for error in _schema_errors(document, schema(schema_name))]

    # Verification deliberately embeds the extraction schema as a second validation pass.
    if schema_name == "verification.schema.json" and isinstance(document.get("verified_extraction"), dict):
        errors.extend(validate_document(document["verified_extraction"], "extraction.schema.json", f"{label}.verified_extraction"))

    graph_doc = document.get("verified_extraction", document)
    if schema_name == "connection_analysis.schema.json":
        for index, connection in enumerate(document.get("cross_paper_connections", [])):
            if not valid_relation_type(connection.get("relation_type", "")):
                errors.append(
                    f"{label} $.cross_paper_connections[{index}].relation_type: "
                    f"unknown ontology relation {connection.get('relation_type')!r}"
                )
            if connection.get("source_equation_id") == connection.get("target_equation_id"):
                errors.append(
                    f"{label} $.cross_paper_connections[{index}]: source and target equation IDs must differ"
                )
    for index, entity in enumerate(graph_doc.get("entities", [])):
        if not valid_entity_type(entity.get("type", "")):
            errors.append(f"{label} $.entities[{index}].type: unknown ontology type {entity.get('type')!r}")
    for index, triple in enumerate(graph_doc.get("triples", [])):
        if not valid_entity_type(triple.get("source_type", "")):
            errors.append(f"{label} $.triples[{index}].source_type: unknown ontology type")
        if not valid_entity_type(triple.get("target_type", "")):
            errors.append(f"{label} $.triples[{index}].target_type: unknown ontology type")
        if not valid_relation_type(triple.get("relation", "")):
            errors.append(f"{label} $.triples[{index}].relation: unknown ontology relation {triple.get('relation')!r}")
    return errors


def validate_stage(stage: str) -> tuple[int, list[str]]:
    directory, pattern, schema_name = STAGES[stage]
    files = sorted(directory.glob(pattern))
    if not files:
        return 0, [f"No {stage} artifacts found at {directory / pattern}"]

    errors = []
    for path in files:
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.name}: invalid JSON: {exc}")
            continue
        errors.extend(validate_document(document, schema_name, path.name))
    return len(files), errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=[*STAGES, "all"])
    args = parser.parse_args()
    stages = STAGES if args.stage == "all" else [args.stage]
    total = 0
    errors = []
    for stage in stages:
        count, stage_errors = validate_stage(stage)
        total += count
        errors.extend(stage_errors)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Validated {total} Codex artifact(s).")


if __name__ == "__main__":
    main()
