import json
from typing import Dict

from config import PROMPTS_DIR, VERIFIED_DIR
from llm_client import LLMClient


def load_prompt() -> str:
    return (PROMPTS_DIR / "verifier_prompt.md").read_text(encoding="utf-8")


def rule_based_verify(extraction: Dict) -> Dict:
    verified_triples = []

    for triple in extraction.get("triples", []):
        triple = dict(triple)
        triple["status"] = "confirmed"
        verified_triples.append(triple)

    verified_equations = []

    for eq in extraction.get("equations", []):
        verified_equations.append(
            {
                "id": eq.get("id", ""),
                "status": "confirmed" if eq.get("latex") else "uncertain",
                "original_latex": eq.get("latex", ""),
                "corrected_latex": eq.get("latex", ""),
                "issue": "",
                "evidence": eq.get("evidence", ""),
            }
        )

    return {
        "corrected_markdown": extraction.get("markdown", ""),
        "verified_equations": verified_equations,
        "verified_triples": verified_triples,
        "report": "Rule-based verification completed. No independent vision/OCR verification was run.",
    }


def run_verifier(paper_id: str, extraction: Dict, client: LLMClient | None = None) -> Dict:
    client = client or LLMClient()

    if client.provider == "mock":
        result = rule_based_verify(extraction)
    else:
        prompt = load_prompt()
        result = client.complete_json(
            system_prompt=prompt,
            user_prompt=json.dumps(extraction, indent=2),
        )

    out_path = VERIFIED_DIR / f"{paper_id}_verified.json"
    out_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"Agent 2 verification saved: {out_path}")
    return result
