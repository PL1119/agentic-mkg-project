import argparse
import json
import re
from pathlib import Path
from typing import Dict, List

try:
    from ..config import CODEX_EXTRACTION_DIR, CODEX_EXTRACTION_MATH_DIR, CODEX_EXTRACTION_PAGE_DIR, PROMPTS_DIR, PROJECT_ROOT
    from ..llm_client import LLMClient
    from ..validate_codex_outputs import validate_document
except ImportError:
    from config import CODEX_EXTRACTION_DIR, CODEX_EXTRACTION_MATH_DIR, CODEX_EXTRACTION_PAGE_DIR, PROMPTS_DIR, PROJECT_ROOT
    from llm_client import LLMClient
    from validate_codex_outputs import validate_document


def normalize_name(text: str) -> str:
    text = str(text).strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text)
    return text.strip("_")


def load_prompt() -> str:
    return (PROMPTS_DIR / "extractor_prompt.md").read_text(encoding="utf-8")


def detect_chunking_mode(packet: Dict) -> str:
    mode = packet.get("chunking_mode")
    if mode in {"page", "math"}:
        return mode
    if packet.get("source_chunk_manifest"):
        return "math"
    if any(page.get("mathematical_chunk") for page in packet.get("pages", [])):
        return "math"
    return "page"


def build_system_prompt(packet: Dict) -> str:
    mode = detect_chunking_mode(packet)
    mode_block = {
        "page": (
            "\n\nCurrent packet mode: page.\n"
            "Treat each entry in `pages` as a full scientific page. Preserve the normal page-oriented extraction behavior."
        ),
        "math": (
            "\n\nCurrent packet mode: math.\n"
            "Treat each entry in `pages` as one focused mathematical knowledge unit. "
            "Analyze units independently, use chunk metadata when present, and avoid merging unrelated units from the same page."
        ),
    }
    return load_prompt() + mode_block[mode]


def build_text_prompt(packet: Dict) -> str:
    mode = detect_chunking_mode(packet)
    prompt_payload = {
        "paper_id": packet["paper_id"],
        "file_name": packet["file_name"],
        "chunking_mode": mode,
        "source_chunk_manifest": packet.get("source_chunk_manifest", ""),
        "pages": [],
    }
    for page in packet["pages"]:
        if mode == "page":
            prompt_payload["pages"].append(
                {
                    "page": page["page"],
                    "text": page["text"][:6000],
                    "image_path": page["image_path"],
                }
            )
        else:
            prompt_payload["pages"].append(
                {
                    "page": page["page"],
                    "text": page.get("text", "")[:6000],
                    "image_path": page.get("image_path", ""),
                    "chunk_id": page.get("chunk_id", ""),
                    "chunk_index": page.get("chunk_index"),
                    "anchor_type": page.get("anchor_type", ""),
                    "equation_text": page.get("equation_text", ""),
                    "variable_definitions": page.get("variable_definitions", []),
                    "assumptions": page.get("assumptions", []),
                    "boundary_conditions": page.get("boundary_conditions", []),
                    "inputs": page.get("inputs", []),
                    "outputs": page.get("outputs", []),
                    "units": page.get("units", []),
                    "evidence": page.get("evidence", []),
                    "section_id": page.get("section_id", ""),
                    "section_name": page.get("section_name", ""),
                    "source_file": page.get("source_file", ""),
                    "source_provenance": page.get("source_provenance", {}),
                    "mathematical_chunk": bool(page.get("mathematical_chunk", True)),
                }
            )
    return json.dumps(prompt_payload, indent=2, ensure_ascii=False)


def collect_image_paths(packet: Dict) -> List[str]:
    seen = set()
    paths = []
    for page in packet.get("pages", []):
        image_path = page.get("image_path", "")
        if image_path and image_path not in seen:
            seen.add(image_path)
            paths.append(str(PROJECT_ROOT / image_path) if not Path(image_path).is_absolute() else image_path)
    return paths


def resolve_output_path(packet: Dict, output_dir: Path | None = None) -> Path:
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir / f"{packet['paper_id']}_extraction.json"
    output_file = packet.get("output_file")
    if output_file:
        path = PROJECT_ROOT / output_file
        path.parent.mkdir(parents=True, exist_ok=True)
        return path
    path = CODEX_EXTRACTION_DIR / f"{packet['paper_id']}_extraction.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def concise_text(text: str, limit: int = 220) -> str:
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text[:limit].rstrip() if len(text) > limit else text


def infer_section_map(packet: Dict) -> list[dict]:
    sections = {}
    for page in packet.get("pages", []):
        section_id = page.get("section_id") or f"{packet['paper_id']}_section_page_{page['page']:03d}"
        section_name = page.get("section_name") or f"Page {page['page']}"
        item = sections.setdefault(section_id, {"id": section_id, "name": section_name, "pages": set()})
        item["pages"].add(page["page"])
    return [
        {"id": section["id"], "name": section["name"], "pages": sorted(section["pages"])}
        for section in sections.values()
    ]


def provenance_suffix(page: Dict, mode: str) -> str:
    if mode != "math":
        return f"[page={page['page']}]"
    chunk_id = page.get("chunk_id", "")
    section_id = page.get("section_id", "")
    source_file = page.get("source_file", "")
    image_path = page.get("image_path", "")
    return f"[page={page['page']}; chunk_id={chunk_id}; section_id={section_id}; source_file={source_file}; image_path={image_path}]"


def parse_variable_definitions(definitions: List[str]) -> list[dict]:
    variables = []
    seen = set()
    for definition in definitions or []:
        segments = re.split(r";|,| and ", definition)
        for segment in segments:
            segment = segment.strip()
            if not segment:
                continue
            patterns = [
                r"([A-Za-z][A-Za-z0-9_]*)\s+denotes?\s+(.+)",
                r"([A-Za-z][A-Za-z0-9_]*)\s+represents?\s+(.+)",
                r"([A-Za-z][A-Za-z0-9_]*)\s+is\s+(.+)",
            ]
            for pattern in patterns:
                match = re.search(pattern, segment, re.IGNORECASE)
                if match:
                    symbol = match.group(1).strip()
                    meaning = concise_text(match.group(2).strip(), limit=120)
                    key = (symbol, meaning)
                    if key not in seen:
                        seen.add(key)
                        variables.append({"symbol": symbol, "meaning": meaning, "type": "Variable"})
                    break
    return variables


def infer_anchor_name(page: Dict) -> str:
    anchor_type = page.get("anchor_type", "")
    equation_text = page.get("equation_text", "")
    text = page.get("text", "")
    if anchor_type:
        return anchor_type.replace("_", " ").title()
    if equation_text:
        return concise_text(equation_text, limit=60)
    return concise_text(text, limit=60) or "Mathematical unit"


def looks_like_equation_unit(page: Dict) -> bool:
    anchor_type = page.get("anchor_type", "")
    if anchor_type in {"displayed_equation", "inline_equation", "optimization_objective", "algorithm_update_rule", "boundary_condition_block"}:
        return True
    equation_text = page.get("equation_text", "")
    return bool("=" in equation_text or "\\" in equation_text or re.search(r"[∂∇]", equation_text))


def find_terms(text: str, candidates: List[str]) -> List[str]:
    lowered = text.lower()
    return [candidate for candidate in candidates if candidate in lowered]


def make_entity(name: str, node_name: str, entity_type: str, description: str, packet: Dict, page: Dict) -> dict:
    return {
        "name": normalize_name(name),
        "node_name": node_name,
        "type": entity_type,
        "description": description,
        "paper_id": packet["paper_id"],
        "page": page["page"],
        "section_id": page.get("section_id", ""),
    }


def rule_based_fallback_extract(packet: Dict) -> Dict:
    mode = detect_chunking_mode(packet)
    sections = infer_section_map(packet)
    entities = []
    triples = []
    equations = []
    entity_seen = set()
    triple_seen = set()
    equation_id = 0
    candidate_inputs = ["laser power", "scan speed", "hatch distance", "layer thickness", "temperature", "enthalpy", "density"]
    candidate_outputs = ["melt pool depth", "melt pool width", "porosity", "temperature field", "recoil pressure", "absorptivity"]
    candidate_phenomena = ["recoil pressure", "heat transfer", "conduction", "evaporation", "keyhole", "melt pool"]

    if mode == "page":
        for page in packet["pages"]:
            text = str(page.get("text", "")).strip()
            if not text:
                continue
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            for line in lines:
                if "=" not in line and "∇" not in line and "ρ" not in line and "\\" not in line and "Eq." not in line:
                    continue
                equation_id += 1
                eq_id = f"{packet['paper_id']}_eq_{equation_id:03d}"
                section_id = page.get("section_id") or f"{packet['paper_id']}_section_page_{page['page']:03d}"
                evidence = f"{concise_text(line, limit=260)} {provenance_suffix(page, mode)}".strip()
                inputs = dedupe(find_terms(text, candidate_inputs))
                outputs = dedupe(find_terms(text, candidate_outputs))
                phenomena = dedupe(find_terms(text, candidate_phenomena))
                equations.append(
                    {
                        "id": eq_id,
                        "page": page["page"],
                        "section_id": section_id,
                        "latex": line,
                        "equation_name": f"Equation {equation_id}",
                        "kind": "Equation",
                        "computes": outputs[0] if outputs else "",
                        "variables": [],
                        "inputs": inputs,
                        "outputs": outputs,
                        "assumptions": [],
                        "phenomena": phenomena,
                        "evidence": evidence,
                    }
                )
                entity_seen.add(("Equation", eq_id))
                entities.append(
                    {
                        "name": eq_id,
                        "node_name": f"Equation {equation_id}",
                        "type": "Equation",
                        "description": f"{concise_text(line, limit=180)} {provenance_suffix(page, mode)}".strip(),
                        "paper_id": packet["paper_id"],
                        "page": page["page"],
                        "section_id": section_id,
                    }
                )
                for term in inputs:
                    key = ("ProcessParameter", term.lower())
                    if key not in entity_seen:
                        entity_seen.add(key)
                        entities.append(make_entity(term, term, "ProcessParameter", f"Detected from page text {provenance_suffix(page, mode)}", packet, page))
                    triple = (eq_id, "has_input", normalize_name(term), page["page"])
                    if triple not in triple_seen:
                        triple_seen.add(triple)
                        triples.append(
                            {
                                "source": eq_id,
                                "source_type": "Equation",
                                "relation": "has_input",
                                "target": normalize_name(term),
                                "target_type": "ProcessParameter",
                                "evidence": evidence,
                                "paper_id": packet["paper_id"],
                                "page": page["page"],
                                "section_id": section_id,
                            }
                        )
                for term in outputs:
                    key = ("PerformanceMetric", term.lower())
                    if key not in entity_seen:
                        entity_seen.add(key)
                        entities.append(make_entity(term, term, "PerformanceMetric", f"Detected from page text {provenance_suffix(page, mode)}", packet, page))
                    triple = (eq_id, "has_output", normalize_name(term), page["page"])
                    if triple not in triple_seen:
                        triple_seen.add(triple)
                        triples.append(
                            {
                                "source": eq_id,
                                "source_type": "Equation",
                                "relation": "has_output",
                                "target": normalize_name(term),
                                "target_type": "PerformanceMetric",
                                "evidence": evidence,
                                "paper_id": packet["paper_id"],
                                "page": page["page"],
                                "section_id": section_id,
                            }
                        )
        return {
            "paper_id": packet["paper_id"],
            "markdown": f"Rule-based fallback extraction for {packet['paper_id']} in {mode} mode.",
            "sections": sections,
            "equations": equations,
            "entities": entities,
            "triples": triples,
        }

    for page in packet["pages"]:
        text = str(page.get("text", "")).strip()
        if not text:
            continue

        variables = parse_variable_definitions(page.get("variable_definitions", []))
        provenance = provenance_suffix(page, mode)
        assumptions = list(page.get("assumptions", []))
        boundary_conditions = list(page.get("boundary_conditions", []))
        if re.search(r"\bassum", text, re.IGNORECASE):
            assumptions.append("assumption mentioned in source text")
        if re.search(r"\bboundary condition|\binitial condition", text, re.IGNORECASE):
            boundary_conditions.append("boundary or initial condition mentioned in source text")

        if looks_like_equation_unit(page):
            equation_id += 1
            eq_id = f"{packet['paper_id']}_eq_{equation_id:03d}"
            equation_name = infer_anchor_name(page)
            equation_text = page.get("equation_text") or concise_text(text, limit=240)
            phenomena = dedupe(find_terms(f"{text} {equation_text}", candidate_phenomena))
            inputs = dedupe(page.get("inputs", []) + find_terms(f"{text} {equation_text}", candidate_inputs))
            outputs = dedupe(page.get("outputs", []) + find_terms(f"{text} {equation_text}", candidate_outputs))
            evidence = f"{concise_text(text, limit=260)} {provenance}".strip()
            equations.append(
                {
                    "id": eq_id,
                    "page": page["page"],
                    "section_id": page.get("section_id", ""),
                    "latex": equation_text,
                    "equation_name": equation_name,
                    "kind": "Model" if page.get("anchor_type") in {"optimization_objective", "algorithm_update_rule"} else "Equation",
                    "computes": outputs[0] if outputs else "",
                    "variables": variables,
                    "inputs": inputs,
                    "outputs": outputs,
                    "assumptions": dedupe(assumptions + boundary_conditions),
                    "phenomena": phenomena,
                    "evidence": evidence,
                }
            )
            entity_key = ("Equation", eq_id)
            if entity_key not in entity_seen:
                entity_seen.add(entity_key)
                entities.append(
                    {
                        "name": eq_id,
                        "node_name": equation_name,
                        "type": "Equation" if page.get("anchor_type") != "optimization_objective" else "Model",
                        "description": f"{concise_text(equation_text, limit=180)} {provenance}".strip(),
                        "paper_id": packet["paper_id"],
                        "page": page["page"],
                        "section_id": page.get("section_id", ""),
                    }
                )
            for variable in variables:
                variable_name = variable["meaning"] or variable["symbol"]
                key = ("Variable", variable_name.lower())
                if key not in entity_seen:
                    entity_seen.add(key)
                    entities.append(make_entity(variable_name, variable_name, "Variable", f"{variable['symbol']}: {variable['meaning']} {provenance}".strip(), packet, page))
                triple = (eq_id, "has_input", normalize_name(variable_name), page["page"])
                if triple not in triple_seen:
                    triple_seen.add(triple)
                    triples.append(
                        {
                            "source": eq_id,
                            "source_type": "Equation",
                            "relation": "has_input",
                            "target": normalize_name(variable_name),
                            "target_type": "Variable",
                            "evidence": evidence,
                            "paper_id": packet["paper_id"],
                            "page": page["page"],
                            "section_id": page.get("section_id", ""),
                        }
                    )
            for output in outputs:
                key = ("PerformanceMetric", output.lower())
                if key not in entity_seen:
                    entity_seen.add(key)
                    entities.append(make_entity(output, output, "PerformanceMetric", f"Output inferred from unit {provenance}", packet, page))
                triple = (eq_id, "has_output", normalize_name(output), page["page"])
                if triple not in triple_seen:
                    triple_seen.add(triple)
                    triples.append(
                        {
                            "source": eq_id,
                            "source_type": "Equation",
                            "relation": "has_output",
                            "target": normalize_name(output),
                            "target_type": "PerformanceMetric",
                            "evidence": evidence,
                            "paper_id": packet["paper_id"],
                            "page": page["page"],
                            "section_id": page.get("section_id", ""),
                        }
                    )

        for boundary in boundary_conditions:
            key = ("Assumption", boundary.lower())
            if key not in entity_seen:
                entity_seen.add(key)
                entities.append(make_entity(boundary, boundary, "Assumption", f"{boundary} {provenance}".strip(), packet, page))

    return {
        "paper_id": packet["paper_id"],
        "markdown": f"Rule-based fallback extraction for {packet['paper_id']} in {mode} mode.",
        "sections": sections,
        "equations": equations,
        "entities": entities,
        "triples": triples,
    }


def dedupe(values: List[str]) -> List[str]:
    seen = set()
    output = []
    for value in values:
        cleaned = str(value).strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            output.append(cleaned)
    return output


def compute_output_stats(packet: Dict, result: Dict, prompt_size: int) -> dict:
    total_variables = sum(len(eq.get("variables", [])) for eq in result.get("equations", []))
    total_assumptions = sum(len(eq.get("assumptions", [])) for eq in result.get("equations", []))
    total_boundary_conditions = sum(
        sum(1 for assumption in eq.get("assumptions", []) if "boundary" in assumption.lower() or "initial condition" in assumption.lower())
        for eq in result.get("equations", [])
    )
    total_parameter_definitions = total_variables
    chunk_ids = [page.get("chunk_id") for page in packet.get("pages", []) if page.get("chunk_id")]
    serialized = json.dumps(result, ensure_ascii=False)
    preserved_chunk_ids = sum(1 for chunk_id in chunk_ids if chunk_id in serialized)
    output_pages = {eq.get("page") for eq in result.get("equations", [])}
    output_pages.update(entity.get("page") for entity in result.get("entities", []))
    output_pages.update(triple.get("page") for triple in result.get("triples", []))
    duplicate_indicators = len(result.get("entities", [])) - len({entity["name"] for entity in result.get("entities", [])})
    return {
        "input_units_processed": len(packet.get("pages", [])),
        "entities": len(result.get("entities", [])),
        "relations": len(result.get("triples", [])),
        "equations": len(result.get("equations", [])),
        "variables": total_variables,
        "assumptions": total_assumptions,
        "boundary_conditions": total_boundary_conditions,
        "parameter_definitions": total_parameter_definitions,
        "chunk_ids_preserved": preserved_chunk_ids,
        "source_pages_represented": len({page for page in output_pages if page}),
        "duplicate_extraction_indicators": max(duplicate_indicators, 0),
        "prompt_input_size": prompt_size,
        "output_size": len(serialized),
        "empty_extraction_units": max(len(packet.get("pages", [])) - len(output_pages), 0),
        "ocr_limited_units": sum(1 for page in packet.get("pages", []) if "�" in page.get("text", "") or "OCR" in page.get("text", "")),
    }


def run_extractor(packet: Dict, client: LLMClient | None = None, output_dir: Path | None = None) -> Dict:
    client = client or LLMClient()
    system_prompt = build_system_prompt(packet)
    text_prompt = build_text_prompt(packet)
    image_paths = collect_image_paths(packet)

    if client.provider == "mock":
        result = rule_based_fallback_extract(packet)
    else:
        result = client.complete_json_with_images(
            system_prompt=system_prompt,
            text_prompt=text_prompt,
            image_paths=image_paths,
        )

    out_path = resolve_output_path(packet, output_dir=output_dir)
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Agent 1 extraction saved: {out_path}")
    return result


def run_packet_directory(packet_dir: Path, output_dir: Path | None = None, client: LLMClient | None = None) -> dict:
    client = client or LLMClient()
    packet_paths = sorted(packet_dir.glob("*_extractor_packet.json"))
    if not packet_paths:
        raise FileNotFoundError(f"No extractor packets found in {packet_dir}")

    diagnostics = {
        "mode": "",
        "papers_processed": 0,
        "input_units_processed": 0,
        "extraction_files_created": 0,
        "total_extracted_entities": 0,
        "total_extracted_relations": 0,
        "total_equations_extracted": 0,
        "total_variables_extracted": 0,
        "total_assumptions_extracted": 0,
        "total_boundary_conditions_extracted": 0,
        "total_parameter_definitions_extracted": 0,
        "chunk_ids_preserved": 0,
        "source_pages_represented": 0,
        "extraction_failures": [],
        "invalid_outputs": 0,
        "duplicate_extraction_indicators": 0,
        "average_extracted_items_per_input_unit": 0.0,
        "average_prompt_input_payload_size": 0.0,
        "average_output_size": 0.0,
        "empty_extraction_units": 0,
        "low_confidence_or_ocr_limited_units": 0,
        "per_paper": {},
    }
    total_items = 0
    total_prompt_size = 0
    total_output_size = 0

    for packet_path in packet_paths:
        packet = json.loads(packet_path.read_text(encoding="utf-8"))
        diagnostics["mode"] = diagnostics["mode"] or detect_chunking_mode(packet)
        prompt_size = len(build_text_prompt(packet))
        try:
            result = run_extractor(packet, client=client, output_dir=output_dir)
        except Exception as exc:
            diagnostics["extraction_failures"].append({"paper_id": packet.get("paper_id", ""), "error": str(exc)})
            continue

        errors = validate_document(result, "extraction.schema.json", packet["paper_id"])
        if errors:
            diagnostics["invalid_outputs"] += 1

        stats = compute_output_stats(packet, result, prompt_size)
        diagnostics["papers_processed"] += 1
        diagnostics["input_units_processed"] += stats["input_units_processed"]
        diagnostics["extraction_files_created"] += 1
        diagnostics["total_extracted_entities"] += stats["entities"]
        diagnostics["total_extracted_relations"] += stats["relations"]
        diagnostics["total_equations_extracted"] += stats["equations"]
        diagnostics["total_variables_extracted"] += stats["variables"]
        diagnostics["total_assumptions_extracted"] += stats["assumptions"]
        diagnostics["total_boundary_conditions_extracted"] += stats["boundary_conditions"]
        diagnostics["total_parameter_definitions_extracted"] += stats["parameter_definitions"]
        diagnostics["chunk_ids_preserved"] += stats["chunk_ids_preserved"]
        diagnostics["source_pages_represented"] += stats["source_pages_represented"]
        diagnostics["duplicate_extraction_indicators"] += stats["duplicate_extraction_indicators"]
        diagnostics["empty_extraction_units"] += stats["empty_extraction_units"]
        diagnostics["low_confidence_or_ocr_limited_units"] += stats["ocr_limited_units"]
        total_items += stats["entities"] + stats["relations"] + stats["equations"]
        total_prompt_size += stats["prompt_input_size"]
        total_output_size += stats["output_size"]
        diagnostics["per_paper"][packet["paper_id"]] = {
            "entities": stats["entities"],
            "relations": stats["relations"],
            "equations": stats["equations"],
            "variables": stats["variables"],
            "assumptions": stats["assumptions"],
            "prompt_input_size": stats["prompt_input_size"],
            "output_size": stats["output_size"],
        }

    if diagnostics["input_units_processed"]:
        diagnostics["average_extracted_items_per_input_unit"] = round(total_items / diagnostics["input_units_processed"], 2)
    if diagnostics["papers_processed"]:
        diagnostics["average_prompt_input_payload_size"] = round(total_prompt_size / diagnostics["papers_processed"], 2)
        diagnostics["average_output_size"] = round(total_output_size / diagnostics["papers_processed"], 2)

    diagnostics_path = (output_dir or CODEX_EXTRACTION_DIR) / "diagnostics.json"
    diagnostics_path.parent.mkdir(parents=True, exist_ok=True)
    diagnostics_path.write_text(json.dumps(diagnostics, indent=2), encoding="utf-8")
    return diagnostics


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet-dir", type=Path, help="Directory containing extractor packet JSON files")
    parser.add_argument("--output-dir", type=Path, help="Override extraction output directory")
    args = parser.parse_args()
    if not args.packet_dir:
        raise SystemExit("--packet-dir is required")
    diagnostics = run_packet_directory(packet_dir=args.packet_dir, output_dir=args.output_dir)
    print(json.dumps(diagnostics, indent=2))


if __name__ == "__main__":
    main()
