"""Deterministic engineering implementer for Phase 3C1."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_graph_retrieval.serialization import load_retrieval_result
from src.engineering_knowledge import model_to_dict

from .constants import (
    IMPLEMENTER_ACTOR,
    INPUT_PACKET_SCHEMA_VERSION,
    OUTPUT_ROOT,
    REAL_EXECUTION_MODE,
    REAL_RUN_LABEL,
    SYNTHETIC_EXECUTION_MODE,
    SYNTHETIC_RUN_LABEL,
)
from .diagnostics import build_diagnostics_markdown, summarize_runs
from .implementation_planning import build_implementation_proposal
from .intent_analysis import classify_intent
from .model_selection import select_models
from .prompt_builder import build_task_prompt, load_system_prompt
from .request_models import build_implementer_request
from .serialization import write_implementation_document
from .validation import (
    validate_implementation_proposal_document,
    validate_implementer_input_packet,
    validate_implementer_request,
)


def build_implementer_input_packet(request) -> dict[str, Any]:
    retrieval_result = request.retrieval_result or {}
    intent = model_to_dict(classify_intent(request.original_query, request.engineering_query))
    packet = {
        "packet_id": f"{request.request_id}_packet",
        "actor": IMPLEMENTER_ACTOR,
        "request": model_to_dict(request),
        "interpreted_intent": intent,
        "approved_support_bundles": list(retrieval_result.get("support_bundles", [])),
        "global_warnings": list(retrieval_result.get("global_warnings", [])),
        "pending_matches": list(retrieval_result.get("pending_matches", [])),
        "governed_graph_version": retrieval_result.get("graph_version"),
        "instructions": [
            "Use only the supplied governed support bundles.",
            "Do not use outside knowledge or browse for missing facts.",
            "Do not invent variables, units, ranges, or measurement procedures.",
            "Remain non-authoritative and non-executable.",
        ],
        "schema_version": INPUT_PACKET_SCHEMA_VERSION,
    }
    return packet


def build_engineering_implementation_proposal(request, retrieval_result: dict[str, Any]) -> dict[str, Any]:
    intent = classify_intent(request.original_query, request.engineering_query)
    selection = select_models(request, retrieval_result, model_to_dict(intent))
    proposal = build_implementation_proposal(request, retrieval_result, intent, selection)
    document = model_to_dict(proposal)
    errors = validate_implementation_proposal_document(document)
    if errors:
        raise ValueError("Invalid implementation proposal:\n- " + "\n- ".join(errors))
    return document


def render_implementation_proposal_markdown(proposal: dict[str, Any]) -> str:
    lines = []
    if proposal.get("synthetic_evaluation"):
        lines.extend(["# SYNTHETIC EVALUATION ONLY", ""])
    lines.extend(
        [
            "# Engineering Implementation Proposal",
            "",
            "## Recommendation state",
            proposal.get("recommendation_state", ""),
            "",
            "## Intent",
            proposal.get("interpreted_intent", {}).get("primary_intent", ""),
        ]
    )
    if proposal.get("selected_model"):
        lines.extend(["", "## Selected model", proposal["selected_model"].get("candidate_name", "")])
    if proposal.get("equation"):
        lines.extend(["", "## Governing relation", proposal["equation"]])
    if proposal.get("missing_required_inputs"):
        lines.extend(["", "## Missing required inputs"] + [f"- {item.get('label')}" for item in proposal["missing_required_inputs"]])
    if proposal.get("ordered_implementation_steps"):
        lines.extend(["", "## Ordered implementation steps"] + [f"- Step {item.get('order')}: {item.get('instruction')}" for item in proposal["ordered_implementation_steps"]])
    if proposal.get("required_warnings"):
        lines.extend(["", "## Warnings"] + [f"- {item}" for item in proposal["required_warnings"]])
    if proposal.get("questions_for_user"):
        lines.extend(["", "## Questions for the user"] + [f"- {item}" for item in proposal["questions_for_user"]])
    return "\n".join(lines)


def build_proposal_from_retrieval_result(
    retrieval_result: dict[str, Any],
    *,
    retrieval_result_path: str | None = None,
    execution_mode: str = REAL_EXECUTION_MODE,
) -> tuple[dict[str, Any], dict[str, Any], dict[str, str]]:
    request = build_implementer_request(
        retrieval_result.get("query", {}).get("natural_language_query", ""),
        retrieval_result,
        retrieval_result_path=retrieval_result_path,
        execution_mode=execution_mode,
    )
    request_document = model_to_dict(request)
    request_errors = validate_implementer_request(request_document)
    if request_errors:
        raise ValueError("Invalid implementer request:\n- " + "\n- ".join(request_errors))
    packet = build_implementer_input_packet(request)
    packet_errors = validate_implementer_input_packet(packet)
    if packet_errors:
        raise ValueError("Invalid implementer packet:\n- " + "\n- ".join(packet_errors))
    proposal = build_engineering_implementation_proposal(request, retrieval_result)
    prompts = {
        "system_prompt": load_system_prompt(),
        "task_prompt": build_task_prompt(packet),
    }
    return request_document, packet, {"proposal": json.dumps(proposal, indent=2, ensure_ascii=True), **prompts}


def _iter_result_paths(results_dir: Path, prefix: str) -> list[Path]:
    return sorted(results_dir.glob(f"{prefix}_*.json"))


def run_phase3c1_evaluation_suite(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or OUTPUT_ROOT
    for directory in (
        "requests",
        "input_packets",
        "proposals",
        "diagnostics",
        "review_reports",
        "real_evaluation",
        "synthetic_evaluation",
    ):
        (root / directory).mkdir(parents=True, exist_ok=True)

    retrieval_results_dir = OUTPUT_ROOT.parents[0] / "engineering_graph_retrieval" / "results"
    summaries: dict[str, Any] = {}
    for run_label, execution_mode, output_subdir in (
        (REAL_RUN_LABEL, REAL_EXECUTION_MODE, root / "real_evaluation"),
        (SYNTHETIC_RUN_LABEL, SYNTHETIC_EXECUTION_MODE, root / "synthetic_evaluation"),
    ):
        for directory in ("requests", "input_packets", "proposals", "review_reports", "prompts"):
            (output_subdir / directory).mkdir(parents=True, exist_ok=True)
        proposals: list[dict[str, Any]] = []
        for result_path in _iter_result_paths(retrieval_results_dir, run_label):
            retrieval_result = load_retrieval_result(result_path)
            request_document, packet, renderables = build_proposal_from_retrieval_result(
                retrieval_result,
                retrieval_result_path=str(result_path),
                execution_mode=execution_mode,
            )
            proposal = json.loads(renderables["proposal"])
            base_name = result_path.stem
            proposals.append(proposal)
            write_implementation_document(request_document, output_subdir / "requests" / f"{base_name}_request.json")
            write_implementation_document(packet, output_subdir / "input_packets" / f"{base_name}_packet.json")
            write_implementation_document(proposal, output_subdir / "proposals" / f"{base_name}_proposal.json")
            (output_subdir / "review_reports" / f"{base_name}_proposal.md").write_text(
                render_implementation_proposal_markdown(proposal),
                encoding="utf-8",
            )
            (output_subdir / "prompts" / f"{base_name}_system_prompt.md").write_text(renderables["system_prompt"], encoding="utf-8")
            (output_subdir / "prompts" / f"{base_name}_task_prompt.md").write_text(renderables["task_prompt"], encoding="utf-8")
        summary = summarize_runs(proposals, run_label=run_label)
        write_implementation_document(summary, root / "diagnostics" / f"{run_label}_summary.json")
        (root / "diagnostics" / f"{run_label}_summary.md").write_text(build_diagnostics_markdown(summary), encoding="utf-8")
        summaries[run_label] = summary
    return summaries
