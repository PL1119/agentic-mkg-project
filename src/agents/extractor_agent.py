import json
import re
from pathlib import Path
from typing import Dict, List

from config import PROMPTS_DIR, EXTRACTION_DIR
from llm_client import LLMClient


def normalize_name(text: str) -> str:
    text = str(text).strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text)
    return text.strip("_")


def load_prompt() -> str:
    return (PROMPTS_DIR / "extractor_prompt.md").read_text(encoding="utf-8")


def rule_based_fallback_extract(paper: Dict) -> Dict:
    entities = []
    triples = []
    equations = []

    equation_id = 0

    for page in paper["pages"]:
        text = page["text"]
        lines = [line.strip() for line in text.splitlines() if line.strip()]

        for line in lines:
            if "=" in line or "∇" in line or "ρ" in line or "Eq." in line:
                equation_id += 1
                eq_name = f"{paper['paper_id']}_eq_{equation_id:03d}"

                equations.append(
                    {
                        "id": eq_name,
                        "page": page["page"],
                        "latex": line,
                        "name": eq_name,
                        "computes": "",
                        "variables": [],
                        "inputs": [],
                        "outputs": [],
                        "assumptions": [],
                        "phenomena": [],
                        "evidence": line,
                    }
                )

                entities.append(
                    {
                        "name": eq_name,
                        "type": "Equation",
                        "description": line,
                        "paper_id": paper["paper_id"],
                        "page": page["page"],
                    }
                )

                for term in ["laser power", "scan speed", "hatch distance", "layer thickness"]:
                    if term in text.lower():
                        node = normalize_name(term)
                        triples.append(
                            {
                                "source": eq_name,
                                "source_type": "Equation",
                                "relation": "has_input",
                                "target": node,
                                "target_type": "ProcessParameter",
                                "evidence": line,
                                "paper_id": paper["paper_id"],
                                "page": page["page"],
                            }
                        )

                for term in ["melt pool depth", "melt pool width", "porosity", "temperature field"]:
                    if term in text.lower():
                        node = normalize_name(term)
                        triples.append(
                            {
                                "source": eq_name,
                                "source_type": "Equation",
                                "relation": "has_output",
                                "target": node,
                                "target_type": "PerformanceMetric",
                                "evidence": line,
                                "paper_id": paper["paper_id"],
                                "page": page["page"],
                            }
                        )

    return {
        "markdown": f"Rule-based fallback extraction for {paper['paper_id']}",
        "equations": equations,
        "entities": entities,
        "triples": triples,
    }


def run_extractor(paper: Dict, client: LLMClient | None = None) -> Dict:
    client = client or LLMClient()

    if client.provider == "mock":
        result = rule_based_fallback_extract(paper)
    else:
        prompt = load_prompt()

        paper_text = json.dumps(
            {
                "paper_id": paper["paper_id"],
                "file_name": paper["file_name"],
                "pages": [
                    {
                        "page": p["page"],
                        "text": p["text"][:6000],
                        "image_path": p["image_path"],
                    }
                    for p in paper["pages"]
                ],
            },
            indent=2,
        )

        image_paths = [p["image_path"] for p in paper["pages"]]
        result = client.complete_json_with_images(
            system_prompt=prompt,
            text_prompt=paper_text,
            image_paths=image_paths,
        )
        

    out_path = EXTRACTION_DIR / f"{paper['paper_id']}_extraction.json"
    out_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"Agent 1 extraction saved: {out_path}")
    return result
