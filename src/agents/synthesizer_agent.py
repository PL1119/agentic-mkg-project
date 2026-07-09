import json
import re
from typing import Dict, List

from config import PROMPTS_DIR, CODEX_SYNTHESIZED_DIR
from connection_analysis import merge_connections_into_synthesized
from llm_client import LLMClient
from ontology import valid_entity_type, valid_relation_type


def normalize_name(text: str) -> str:
    text = str(text).strip().lower()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text)
    return text.strip("_")


def load_prompt() -> str:
    return (PROMPTS_DIR / "synthesizer_prompt.md").read_text(encoding="utf-8")


def rule_based_synthesize(verified_outputs: List[Dict], connection_analysis: Dict | None = None) -> Dict:
    entities = {}
    triples = []

    for verified in verified_outputs:
        for triple in verified.get("verified_triples", []):
            source = normalize_name(triple.get("source", ""))
            target = normalize_name(triple.get("target", ""))

            if not source or not target:
                continue

            source_type = triple.get("source_type", "")
            target_type = triple.get("target_type", "")
            relation = triple.get("relation", "")

            if not valid_entity_type(source_type):
                continue
            if not valid_entity_type(target_type):
                continue
            if not valid_relation_type(relation):
                continue

            entities[source] = {
                "name": source,
                "type": source_type,
                "description": "",
                "papers": [triple.get("paper_id", "")],
                "pages": [triple.get("page", "")],
            }

            entities[target] = {
                "name": target,
                "type": target_type,
                "description": "",
                "papers": [triple.get("paper_id", "")],
                "pages": [triple.get("page", "")],
            }

            triples.append(
                {
                    "source": source,
                    "source_type": source_type,
                    "relation": relation,
                    "target": target,
                    "target_type": target_type,
                    "evidence": triple.get("evidence", ""),
                    "paper_ids": [triple.get("paper_id", "")],
                    "pages": [triple.get("page", "")],
                }
            )

    result = {
        "entities": list(entities.values()),
        "triples": triples,
    }
    if connection_analysis:
        result = merge_connections_into_synthesized(result, connection_analysis)
    return result


def run_synthesizer(
    verified_outputs: List[Dict],
    connection_analysis: Dict | None = None,
    client: LLMClient | None = None,
) -> Dict:
    client = client or LLMClient()

    if client.provider == "mock":
        result = rule_based_synthesize(verified_outputs, connection_analysis=connection_analysis)
    else:
        prompt = load_prompt()
        payload = {
            "verified_papers": verified_outputs,
            "connection_analysis": connection_analysis or {},
        }
        result = client.complete_json(
            system_prompt=prompt,
            user_prompt=json.dumps(payload, indent=2),
        )

    out_path = CODEX_SYNTHESIZED_DIR / "synthesized_mkg.json"
    out_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"Agent 3 synthesized MKG saved: {out_path}")
    return result
