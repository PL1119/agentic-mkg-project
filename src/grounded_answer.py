"""Deterministic grounded scientific answers over retrieved graph results."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

try:
    from .config import ANSWER_DIR, PROJECT_ROOT
    from .validate_codex_outputs import _schema_errors
except ImportError:  # pragma: no cover - fallback for module-style execution
    from src.config import ANSWER_DIR, PROJECT_ROOT
    from src.validate_codex_outputs import _schema_errors


ANSWER_SCHEMA_PATH = PROJECT_ROOT / "schemas" / "answer.schema.json"
EQUATION_NODE_TYPES = {"Equation", "Model"}
VARIABLE_NODE_TYPES = {
    "Variable",
    "MaterialProperty",
    "BoundaryCondition",
    "ProcessParameter",
    "PerformanceMetric",
    "Phenomenon",
    "Assumption",
}


def _slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("_")
    return text or "query"


def _clean_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and math.isnan(value):
        return ""
    return str(value).strip()


def _listify(values: Any) -> list[str]:
    if values in (None, "", []):
        return []
    if isinstance(values, list):
        return [_clean_text(value) for value in values if _clean_text(value)]
    return [_clean_text(values)] if _clean_text(values) else []


def _node_index(retrieval_result: dict[str, Any]) -> dict[str, dict[str, Any]]:
    nodes: dict[str, dict[str, Any]] = {}
    for match in retrieval_result.get("matches", []):
        node_id = _clean_text(match.get("node_id"))
        if node_id:
            nodes[node_id] = match
        for neighbor in match.get("neighbors", []):
            neighbor_id = _clean_text(neighbor.get("node_id"))
            if neighbor_id and neighbor_id not in nodes:
                nodes[neighbor_id] = neighbor
    for node in retrieval_result.get("subgraph", {}).get("nodes", []):
        node_id = _clean_text(node.get("node_id"))
        if node_id and node_id not in nodes:
            nodes[node_id] = node
    return nodes


def _edge_index(retrieval_result: dict[str, Any]) -> set[tuple[str, str, str, str]]:
    edge_signatures: set[tuple[str, str, str, str]] = set()
    for edge in retrieval_result.get("subgraph", {}).get("edges", []):
        edge_signatures.add(
            (
                _clean_text(edge.get("source")),
                _clean_text(edge.get("relation")),
                _clean_text(edge.get("target")),
                _clean_text(edge.get("evidence")),
            )
        )
    for match in retrieval_result.get("matches", []):
        for edge in match.get("edges", []):
            edge_signatures.add(
                (
                    _clean_text(edge.get("source")),
                    _clean_text(edge.get("relation")),
                    _clean_text(edge.get("target")),
                    _clean_text(edge.get("evidence")),
                )
            )
    return edge_signatures


def _is_equation_node(node: dict[str, Any]) -> bool:
    node_type = _clean_text(node.get("node_type"))
    equation = _clean_text(node.get("equation"))
    return node_type in EQUATION_NODE_TYPES and bool(equation)


def _dedupe_by_node_id(nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    deduped: list[dict[str, Any]] = []
    for node in nodes:
        node_id = _clean_text(node.get("node_id"))
        if node_id and node_id not in seen:
            seen.add(node_id)
            deduped.append(node)
    return deduped


def _collect_equation_nodes(retrieval_result: dict[str, Any]) -> list[dict[str, Any]]:
    nodes = _node_index(retrieval_result)
    ordered: list[dict[str, Any]] = []
    for match in retrieval_result.get("matches", []):
        if _is_equation_node(match):
            ordered.append(match)
        for neighbor in match.get("neighbors", []):
            if _is_equation_node(neighbor):
                ordered.append(nodes[neighbor["node_id"]])
    for node in retrieval_result.get("subgraph", {}).get("nodes", []):
        if _is_equation_node(node):
            ordered.append(nodes[node["node_id"]])
    return _dedupe_by_node_id(ordered)


def _build_equation_explanation(node: dict[str, Any]) -> str:
    parts: list[str] = []
    outputs = _listify(node.get("outputs"))
    phenomena = _listify(node.get("phenomena"))
    assumptions = _listify(node.get("assumptions"))
    if outputs:
        parts.append(f"Retrieved metadata says this {node.get('node_type', '').lower()} outputs {', '.join(outputs)}.")
    if phenomena:
        parts.append(f"It is associated with {', '.join(phenomena)}.")
    if assumptions:
        parts.append(f"Retrieved assumptions include {', '.join(assumptions)}.")
    if not parts and _clean_text(node.get("description")):
        parts.append(_clean_text(node.get("description")))
    return " ".join(parts).strip()


def _build_relevant_equation_entry(node: dict[str, Any]) -> dict[str, Any]:
    return {
        "node_id": _clean_text(node.get("node_id")),
        "name": _clean_text(node.get("display_label") or node.get("node_name")),
        "equation": _clean_text(node.get("equation")),
        "explanation": _build_equation_explanation(node),
        "inputs": _listify(node.get("inputs")),
        "outputs": _listify(node.get("outputs")),
        "assumptions": _listify(node.get("assumptions")),
        "phenomena": _listify(node.get("phenomena")),
        "evidence": _listify(node.get("evidence")),
        "paper_id": _clean_text(node.get("paper_id")),
        "page": _clean_text(node.get("page")),
        "section": _clean_text(node.get("section_name")),
    }


def _collect_supporting_graph_facts(
    retrieval_result: dict[str, Any],
    equation_nodes: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    equation_ids = {_clean_text(node.get("node_id")) for node in equation_nodes}
    facts: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str, str]] = set()
    for edge in retrieval_result.get("subgraph", {}).get("edges", []):
        source = _clean_text(edge.get("source"))
        target = _clean_text(edge.get("target"))
        relation = _clean_text(edge.get("relation"))
        evidence = _clean_text(edge.get("evidence"))
        signature = (source, relation, target, evidence)
        if signature in seen:
            continue
        if source not in equation_ids and target not in equation_ids:
            continue
        seen.add(signature)
        facts.append(
            {
                "source": source,
                "relation": relation,
                "target": target,
                "evidence": evidence,
            }
        )
    return facts


def _collect_variables(
    retrieval_result: dict[str, Any],
    equation_nodes: list[dict[str, Any]],
    supporting_graph_facts: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    nodes = _node_index(retrieval_result)
    equation_ids = {_clean_text(node.get("node_id")) for node in equation_nodes}
    variables: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for fact in supporting_graph_facts:
        if fact["source"] in equation_ids:
            other_id = fact["target"]
            role = fact["relation"]
        elif fact["target"] in equation_ids:
            other_id = fact["source"]
            role = f"connected_via_{fact['relation']}"
        else:
            continue
        node = nodes.get(other_id)
        if not node:
            continue
        node_type = _clean_text(node.get("node_type"))
        if node_type not in VARIABLE_NODE_TYPES:
            continue
        signature = (other_id, role)
        if signature in seen:
            continue
        seen.add(signature)
        variables.append(
            {
                "node_id": other_id,
                "name": _clean_text(node.get("display_label") or node.get("node_name")),
                "role": role,
                "node_type": node_type,
                "description": _clean_text(node.get("description")),
                "paper_id": _clean_text(node.get("paper_id")),
                "page": _clean_text(node.get("page")),
                "section": _clean_text(node.get("section_name")),
            }
        )
    return variables


def _collect_evidence(
    equation_nodes: list[dict[str, Any]],
    supporting_graph_facts: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    evidence_items: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    for node in equation_nodes:
        for evidence in _listify(node.get("evidence")):
            signature = (_clean_text(node.get("node_id")), "node", evidence)
            if signature in seen:
                continue
            seen.add(signature)
            evidence_items.append(
                {
                    "kind": "node",
                    "node_id": _clean_text(node.get("node_id")),
                    "text": evidence,
                    "paper_id": _clean_text(node.get("paper_id")),
                    "page": _clean_text(node.get("page")),
                    "section": _clean_text(node.get("section_name")),
                }
            )
    for fact in supporting_graph_facts:
        signature = (fact["source"], "edge", fact["evidence"])
        if signature in seen or not fact["evidence"]:
            continue
        seen.add(signature)
        evidence_items.append(
            {
                "kind": "edge",
                "source": fact["source"],
                "relation": fact["relation"],
                "target": fact["target"],
                "text": fact["evidence"],
            }
        )
    return evidence_items


def _collect_provenance(equation_nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    provenance: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str, str]] = set()
    for node in equation_nodes:
        record = (
            _clean_text(node.get("node_id")),
            _clean_text(node.get("paper_id")),
            _clean_text(node.get("page")),
            _clean_text(node.get("section_name")),
        )
        if record in seen:
            continue
        seen.add(record)
        provenance.append(
            {
                "node_id": record[0],
                "paper_id": record[1],
                "page": record[2],
                "section": record[3],
            }
        )
    return provenance


def _build_direct_answer(
    equation_nodes: list[dict[str, Any]],
    supporting_graph_facts: list[dict[str, Any]],
) -> str:
    if not equation_nodes:
        return "Insufficient retrieved evidence to assemble a grounded scientific answer."

    fact_map: dict[str, list[dict[str, Any]]] = {}
    for fact in supporting_graph_facts:
        fact_map.setdefault(fact["source"], []).append(fact)
        fact_map.setdefault(fact["target"], []).append(fact)

    sentences: list[str] = []
    for node in equation_nodes[:3]:
        node_id = _clean_text(node.get("node_id"))
        name = _clean_text(node.get("display_label") or node.get("node_name"))
        outputs = _listify(node.get("outputs"))
        inputs = _listify(node.get("inputs"))
        assumptions = _listify(node.get("assumptions"))
        sentence = f"{node_id} ({name})"
        if outputs:
            sentence += f" outputs {', '.join(outputs)}"
        if inputs:
            sentence += f" from retrieved inputs {', '.join(inputs)}"
        related_facts = [
            fact
            for fact in fact_map.get(node_id, [])
            if fact["source"] == node_id or fact["target"] == node_id
        ]
        if related_facts:
            fact_text = "; ".join(
                f"{fact['source']} {fact['relation']} {fact['target']}"
                for fact in related_facts[:2]
            )
            sentence += f", supported by retrieved graph facts {fact_text}"
        if assumptions:
            sentence += f", under retrieved assumptions {', '.join(assumptions)}"
        sentences.append(sentence + ".")
    return " ".join(sentences)


def _retrieval_support_confidence(
    retrieval_result: dict[str, Any],
    equation_nodes: list[dict[str, Any]],
    supporting_graph_facts: list[dict[str, Any]],
    evidence: list[dict[str, Any]],
) -> float:
    if not equation_nodes:
        return 0.0
    scores = [
        float(match.get("score"))
        for match in retrieval_result.get("matches", [])
        if _clean_text(match.get("node_id")) in {_clean_text(node.get("node_id")) for node in equation_nodes}
        and isinstance(match.get("score"), (int, float))
    ]
    average_score = sum(scores) / len(scores) if scores else 0.2
    structure_bonus = min(0.2, 0.05 * len(supporting_graph_facts))
    evidence_bonus = min(0.2, 0.03 * len(evidence))
    confidence = max(0.0, min(1.0, average_score + structure_bonus + evidence_bonus))
    return round(confidence, 4)


def _insufficient_evidence_answer(query: str, retrieval_result: dict[str, Any], reason: str) -> dict[str, Any]:
    limitations = [
        "Insufficient retrieved equation/model support was available for a grounded answer.",
        reason,
        "Confidence reflects retrieval support only, not scientific truth.",
    ]
    answer = {
        "query": query,
        "answer_status": "insufficient_evidence",
        "direct_answer": "Insufficient retrieved evidence to answer this query without unsupported claims.",
        "relevant_equations": [],
        "variables": [],
        "supporting_graph_facts": [],
        "evidence": [],
        "provenance": [],
        "limitations": limitations,
        "confidence": 0.0,
    }
    ensure_grounded_answer(answer, retrieval_result)
    return answer


def generate_grounded_answer(retrieval_result: dict[str, Any]) -> dict[str, Any]:
    query = _clean_text(retrieval_result.get("query"))
    if not query:
        raise ValueError("Retrieval result must include a query.")

    matches = retrieval_result.get("matches", [])
    if not matches:
        return _insufficient_evidence_answer(query, retrieval_result, "The retrieval result returned no ranked matches.")

    equation_nodes = _collect_equation_nodes(retrieval_result)
    if not equation_nodes:
        return _insufficient_evidence_answer(
            query,
            retrieval_result,
            "The retrieval result did not include any retrieved equation/model node with stored equation text or LaTeX.",
        )

    supporting_graph_facts = _collect_supporting_graph_facts(retrieval_result, equation_nodes)
    if not supporting_graph_facts:
        return _insufficient_evidence_answer(
            query,
            retrieval_result,
            "The retrieval result lacked retrieved supporting edges connecting the grounded equation/model nodes.",
        )

    relevant_equations = [_build_relevant_equation_entry(node) for node in equation_nodes]
    variables = _collect_variables(retrieval_result, equation_nodes, supporting_graph_facts)
    evidence = _collect_evidence(equation_nodes, supporting_graph_facts)
    provenance = _collect_provenance(equation_nodes)
    confidence = _retrieval_support_confidence(retrieval_result, equation_nodes, supporting_graph_facts, evidence)

    answer = {
        "query": query,
        "answer_status": "grounded",
        "direct_answer": _build_direct_answer(equation_nodes, supporting_graph_facts),
        "relevant_equations": relevant_equations,
        "variables": variables,
        "supporting_graph_facts": supporting_graph_facts,
        "evidence": evidence,
        "provenance": provenance,
        "limitations": [
            "This answer is a deterministic summary of retrieved graph content only.",
            "Confidence reflects retrieval support only, not scientific truth.",
            "Claims without retrieved node, edge, equation, evidence, or provenance support are excluded.",
        ],
        "confidence": confidence,
    }
    ensure_grounded_answer(answer, retrieval_result)
    return answer


def schema() -> dict[str, Any]:
    return json.loads(ANSWER_SCHEMA_PATH.read_text(encoding="utf-8"))


def validate_grounded_answer(answer: dict[str, Any], retrieval_result: dict[str, Any]) -> list[str]:
    errors = [f"answer {error}" for error in _schema_errors(answer, schema())]
    query = _clean_text(retrieval_result.get("query"))
    if _clean_text(answer.get("query")) != query:
        errors.append("answer.query must exactly match retrieval_result.query")

    node_index = _node_index(retrieval_result)
    edge_index = _edge_index(retrieval_result)

    for index, equation in enumerate(answer.get("relevant_equations", [])):
        node_id = _clean_text(equation.get("node_id"))
        node = node_index.get(node_id)
        if node is None:
            errors.append(f"answer.relevant_equations[{index}].node_id {node_id!r} is not present in the retrieved result")
            continue
        if _clean_text(node.get("node_type")) not in EQUATION_NODE_TYPES:
            errors.append(f"answer.relevant_equations[{index}].node_id {node_id!r} is not a retrieved equation/model node")
        if _clean_text(equation.get("equation")) != _clean_text(node.get("equation")):
            errors.append(f"answer.relevant_equations[{index}].equation must match retrieved equation text for {node_id!r}")
        if _clean_text(equation.get("paper_id")) != _clean_text(node.get("paper_id")):
            errors.append(f"answer.relevant_equations[{index}].paper_id must match retrieved metadata for {node_id!r}")
        if _clean_text(equation.get("page")) != _clean_text(node.get("page")):
            errors.append(f"answer.relevant_equations[{index}].page must match retrieved metadata for {node_id!r}")
        if _clean_text(equation.get("section")) != _clean_text(node.get("section_name")):
            errors.append(f"answer.relevant_equations[{index}].section must match retrieved metadata for {node_id!r}")

    for index, variable in enumerate(answer.get("variables", [])):
        node_id = _clean_text(variable.get("node_id"))
        node = node_index.get(node_id)
        if node is None:
            errors.append(f"answer.variables[{index}].node_id {node_id!r} is not present in the retrieved result")
            continue
        if _clean_text(variable.get("paper_id")) != _clean_text(node.get("paper_id")):
            errors.append(f"answer.variables[{index}].paper_id must match retrieved metadata for {node_id!r}")
        if _clean_text(variable.get("page")) != _clean_text(node.get("page")):
            errors.append(f"answer.variables[{index}].page must match retrieved metadata for {node_id!r}")
        if _clean_text(variable.get("section")) != _clean_text(node.get("section_name")):
            errors.append(f"answer.variables[{index}].section must match retrieved metadata for {node_id!r}")

    for index, fact in enumerate(answer.get("supporting_graph_facts", [])):
        signature = (
            _clean_text(fact.get("source")),
            _clean_text(fact.get("relation")),
            _clean_text(fact.get("target")),
            _clean_text(fact.get("evidence")),
        )
        if signature not in edge_index:
            errors.append(
                "answer.supporting_graph_facts["
                f"{index}] must match an exact retrieved source-relation-target-evidence edge"
            )

    for index, provenance in enumerate(answer.get("provenance", [])):
        node_id = _clean_text(provenance.get("node_id"))
        node = node_index.get(node_id)
        if node is None:
            errors.append(f"answer.provenance[{index}].node_id {node_id!r} is not present in the retrieved result")
            continue
        if _clean_text(provenance.get("paper_id")) != _clean_text(node.get("paper_id")):
            errors.append(f"answer.provenance[{index}].paper_id must match retrieved metadata for {node_id!r}")
        if _clean_text(provenance.get("page")) != _clean_text(node.get("page")):
            errors.append(f"answer.provenance[{index}].page must match retrieved metadata for {node_id!r}")
        if _clean_text(provenance.get("section")) != _clean_text(node.get("section_name")):
            errors.append(f"answer.provenance[{index}].section must match retrieved metadata for {node_id!r}")

    confidence = answer.get("confidence")
    if not isinstance(confidence, (int, float)):
        errors.append("answer.confidence must be numeric")
    elif confidence < 0 or confidence > 1:
        errors.append("answer.confidence must be between 0 and 1")

    if answer.get("answer_status") == "insufficient_evidence":
        if answer.get("relevant_equations") or answer.get("supporting_graph_facts"):
            errors.append("answer_status insufficient_evidence requires empty relevant_equations and supporting_graph_facts")

    return errors


def ensure_grounded_answer(answer: dict[str, Any], retrieval_result: dict[str, Any]) -> None:
    errors = validate_grounded_answer(answer, retrieval_result)
    if errors:
        raise ValueError("Invalid grounded answer:\n- " + "\n- ".join(errors))


def resolve_answer_output_path(query: str, output_path: str | Path | None = None) -> Path:
    if output_path is None:
        ANSWER_DIR.mkdir(parents=True, exist_ok=True)
        return ANSWER_DIR / f"{_slugify(query)}_answer.json"
    path = Path(output_path)
    if path.suffix.lower() != ".json":
        path.mkdir(parents=True, exist_ok=True)
        return path / f"{_slugify(query)}_answer.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def write_grounded_answer(answer: dict[str, Any], output_path: str | Path | None = None) -> Path:
    path = resolve_answer_output_path(_clean_text(answer.get("query")), output_path=output_path)
    path.write_text(json.dumps(answer, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def generate_and_write_grounded_answer(
    retrieval_result: dict[str, Any],
    output_path: str | Path | None = None,
) -> tuple[dict[str, Any], Path]:
    answer = generate_grounded_answer(retrieval_result)
    path = write_grounded_answer(answer, output_path=output_path)
    return answer, path
