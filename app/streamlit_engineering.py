"""Phase 3B3 governed engineering Streamlit orchestration."""

from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Any
import json

from src.engineering_graph_retrieval import compare_with_legacy_retrieval, parse_engineering_query, retrieve_engineering_knowledge
from src.engineering_graph_retrieval.constants import DATA_MODE_REAL, DATA_MODE_SYNTHETIC, DEFAULT_RETRIEVAL_MODE
from src.engineering_graph_retrieval.serialization import write_retrieval_json
from src.governed_transparency import load_pending_candidates, rank_pending_candidates
from src.governed_transparency.serialization import write_json_document as write_transparency_json
from src.engineering_knowledge import model_to_dict, write_json_file
from src.engineering_knowledge_graph.constants import GRAPH_OUTPUT_ROOT
from src.engineering_knowledge_graph.serialization import load_current_engineering_graph
from src.grounded_engineering_answer import build_grounded_engineering_answer, compare_with_legacy_answer
from src.grounded_engineering_answer.answer_builder import render_grounded_engineering_answer_markdown
from src.grounded_engineering_answer.constants import (
    ANSWER_TYPE_APPLICABILITY_ASSESSMENT,
    ANSWER_TYPE_ENGINEERING_ANSWER,
    ANSWER_TYPE_EQUATION_EXPLANATION,
    ANSWER_TYPE_IMPLEMENTATION_GUIDANCE,
    ANSWER_TYPE_MISSING_INPUT_ANALYSIS,
    ANSWER_TYPE_MODEL_COMPARISON,
    REAL_EXECUTION_MODE,
    SYNTHETIC_EXECUTION_MODE,
)
from src.grounded_engineering_answer.request_models import build_engineering_answer_request
from src.grounded_engineering_answer.serialization import write_grounded_engineering_answer
from src.grounded_engineering_answer.validation import (
    validate_engineering_answer_request,
    validate_grounded_engineering_answer_document,
)
from src.research_chat import (
    append_message,
    build_assistant_message_content,
    build_assistant_message_metadata,
    build_engineering_query_from_chat,
    build_message,
    clear_conversation,
    conversation_to_dict,
    create_conversation,
    update_context_from_execution,
)

from .streamlit_components.engineering_query_form import DEFAULT_GOVERNED_FORM_STATE, build_governed_form_state
from .streamlit_components.mode_selector import DEFAULT_MODE, GOVERNED_ENGINEERING_MODE, HUMAN_REVIEW_WORKBENCH_MODE, LEGACY_MKG_MODE


LOGGER = logging.getLogger(__name__)
UI_RETRIEVAL_OUTPUT_ROOT = Path("outputs") / "engineering_graph_retrieval" / "streamlit_sessions"
UI_ANSWER_OUTPUT_ROOT = Path("outputs") / "grounded_engineering_answer" / "streamlit_sessions"
UI_TRANSPARENCY_OUTPUT_ROOT = Path("outputs") / "governed_transparency" / "streamlit_sessions"
RESEARCH_CHAT_OUTPUT_ROOT = Path("outputs") / "research_chat"

REQUESTED_ANSWER_TYPE_BY_TASK = {
    "general_engineering_answer": ANSWER_TYPE_ENGINEERING_ANSWER,
    "equation_explanation": ANSWER_TYPE_EQUATION_EXPLANATION,
    "applicability_assessment": ANSWER_TYPE_APPLICABILITY_ASSESSMENT,
    "implementation_guidance": ANSWER_TYPE_IMPLEMENTATION_GUIDANCE,
    "missing_input_analysis": ANSWER_TYPE_MISSING_INPUT_ANALYSIS,
    "model_comparison": ANSWER_TYPE_MODEL_COMPARISON,
}


class GovernedQueryExecutionError(RuntimeError):
    """Safe error wrapper for governed UI execution."""

    def __init__(self, user_message: str, *, details: str = "") -> None:
        super().__init__(user_message)
        self.user_message = user_message
        self.details = details


def _slugify(text: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")
    return normalized or "query"


def _mode_state() -> dict[str, Any]:
    return {
        "latest_query": "",
        "latest_retrieval_result": None,
        "latest_answer": None,
        "selected_model": None,
        "expanded_sections": {},
        "form_inputs": {},
        "artifact_paths": {},
        "error": None,
        "developer_diagnostics": None,
        "comparison": None,
        "graph_status": None,
        "conversation": conversation_to_dict(create_conversation(GOVERNED_ENGINEERING_MODE)),
    }


def ensure_phase3_session_state(session_state: dict[str, Any]) -> None:
    session_state.setdefault("active_mode", DEFAULT_MODE)
    session_state.setdefault("legacy_state", _mode_state())
    session_state.setdefault("governed_state", _mode_state())
    session_state.setdefault("review_workbench_state", _mode_state())
    session_state["governed_state"].setdefault("form_inputs", dict(DEFAULT_GOVERNED_FORM_STATE))
    session_state["governed_state"].setdefault("conversation", conversation_to_dict(create_conversation(GOVERNED_ENGINEERING_MODE)))


def build_governed_query_text(form_state: dict[str, Any]) -> str:
    question = str(form_state.get("question", "")).strip()
    clauses = [question]
    if form_state.get("material"):
        clauses.append(f"Material: {str(form_state['material']).strip()}.")
    if form_state.get("operating_condition"):
        clauses.append(f"Operating condition: {str(form_state['operating_condition']).strip()}.")
    known_inputs = form_state.get("known_inputs") or []
    if known_inputs:
        clauses.append(f"Known inputs: {', '.join(str(item) for item in known_inputs)}.")
    if form_state.get("task_type"):
        clauses.append(f"Requested task: {str(form_state['task_type']).strip()}.")
    if form_state.get("implementation_requested"):
        clauses.append("Implementation guidance is requested.")
    return " ".join(part for part in clauses if part).strip()


def merge_structured_fields_into_query(engineering_query: dict[str, Any], form_state: dict[str, Any]) -> dict[str, Any]:
    enriched = dict(engineering_query)
    known_materials = list(enriched.get("known_materials", []))
    if form_state.get("material") and form_state["material"] not in known_materials:
        known_materials.append(str(form_state["material"]).strip())
    enriched["known_materials"] = known_materials

    known_conditions = list(enriched.get("known_operating_conditions", []))
    if form_state.get("operating_condition"):
        condition = str(form_state["operating_condition"]).strip()
        if condition not in known_conditions:
            known_conditions.append(condition)
    enriched["known_operating_conditions"] = known_conditions

    known_inputs = list(enriched.get("known_inputs", []))
    for item in form_state.get("known_inputs", []):
        if item not in known_inputs:
            known_inputs.append(item)
    enriched["known_inputs"] = known_inputs

    enriched["requested_task_type"] = form_state.get("task_type") or enriched.get("requested_task_type")
    enriched["implementation_requested"] = bool(form_state.get("implementation_requested"))
    return enriched


def create_new_governed_conversation() -> dict[str, Any]:
    return conversation_to_dict(create_conversation(GOVERNED_ENGINEERING_MODE))


def clear_governed_conversation(conversation) -> dict[str, Any]:
    return conversation_to_dict(clear_conversation(conversation))


def write_research_chat_diagnostic(conversation, assistant_message) -> None:
    root = RESEARCH_CHAT_OUTPUT_ROOT / "diagnostics"
    root.mkdir(parents=True, exist_ok=True)
    payload = {
        "conversation": conversation_to_dict(conversation),
        "assistant_message_id": assistant_message.message_id,
    }
    path = root / f"{conversation.conversation_id}_{assistant_message.message_id}.json"
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def describe_governed_graph_status(*, graph_output_root: Path = GRAPH_OUTPUT_ROOT) -> dict[str, Any]:
    graph_view = load_current_engineering_graph(output_root=graph_output_root)
    snapshot = getattr(graph_view, "_snapshot")
    accepted_nodes = [
        node
        for node in snapshot.nodes
        if getattr(node, "active", True) and getattr(node.node_type, "value", "") == "EquationModel"
    ]
    accepted_model_count = len(accepted_nodes)
    lifecycle_candidates = load_pending_candidates(graph_output_root=graph_output_root, data_mode="REAL")
    approved_count = sum(1 for item in lifecycle_candidates if item.get("lifecycle_status") == "APPROVED")
    rejected_count = sum(1 for item in lifecycle_candidates if item.get("lifecycle_status") == "REJECTED")
    revision_requested_count = sum(1 for item in lifecycle_candidates if item.get("lifecycle_status") == "REVISION_REQUESTED")
    pending_review_count = sum(1 for item in lifecycle_candidates if item.get("approval_status") == "awaiting_human_approval")
    return {
        "graph_version": snapshot.graph_version,
        "snapshot_available": bool(snapshot.nodes or snapshot.edges or snapshot.graph_version),
        "accepted_model_count": accepted_model_count,
        "pending_count": len(graph_view.list_pending_items()),
        "rejected_count": len(graph_view.list_rejected_items()),
        "pending_review_count": pending_review_count,
        "approved_review_count": approved_count,
        "rejected_review_count": rejected_count,
        "revision_requested_review_count": revision_requested_count,
        "materialized_count": accepted_model_count,
        "approved_model_names": sorted({getattr(node, "label", "") for node in accepted_nodes if getattr(node, "label", "")}),
        "normal_empty_state": accepted_model_count == 0,
    }


def _write_governed_artifacts(
    *,
    original_user_query: str,
    enriched_query_text: str,
    form_state: dict[str, Any],
    retrieval_result: dict[str, Any],
    request_document: dict[str, Any],
    answer_document: dict[str, Any],
    comparison_document: dict[str, Any] | None,
    transparency_document: dict[str, Any] | None,
    retrieval_output_root: Path,
    answer_output_root: Path,
    transparency_output_root: Path,
) -> dict[str, str]:
    slug = _slugify(original_user_query)
    retrieval_paths = {
        "query_path": retrieval_output_root / "queries" / f"{retrieval_result['query']['query_id']}_{slug}.json",
        "result_path": retrieval_output_root / "results" / f"{retrieval_result['result_id']}_{slug}.json",
    }
    answer_paths = {
        "request_path": answer_output_root / "requests" / f"{request_document['request_id']}_{slug}.json",
        "answer_path": answer_output_root / "answers" / f"{answer_document['answer_id']}_{slug}.json",
        "answer_markdown_path": answer_output_root / "review_reports" / f"{answer_document['answer_id']}_{slug}.md",
    }
    query_document = {
        "original_user_query": original_user_query,
        "enriched_query_text": enriched_query_text,
        "form_state": form_state,
        "retrieval_mode": DEFAULT_RETRIEVAL_MODE,
        "data_mode": retrieval_result.get("query", {}).get("execution_mode", DATA_MODE_REAL),
    }
    write_json_file(query_document, retrieval_paths["query_path"])
    write_retrieval_json(retrieval_result, retrieval_paths["result_path"])
    write_json_file(request_document, answer_paths["request_path"])
    write_grounded_engineering_answer(answer_document, answer_paths["answer_path"])
    answer_paths["answer_markdown_path"].parent.mkdir(parents=True, exist_ok=True)
    answer_paths["answer_markdown_path"].write_text(
        render_grounded_engineering_answer_markdown(answer_document),
        encoding="utf-8",
    )
    if comparison_document is not None:
        comparison_path = answer_output_root / "comparisons" / f"{request_document['request_id']}_{slug}.json"
        write_json_file(comparison_document, comparison_path)
        answer_paths["comparison_path"] = str(comparison_path)
    if transparency_document is not None:
        transparency_paths = {
            "transparency_summary_path": transparency_output_root / "summaries" / f"{retrieval_result['query']['query_id']}_{slug}.json",
            "transparency_candidates_path": transparency_output_root / "candidates" / f"{retrieval_result['query']['query_id']}_{slug}.json",
        }
        write_transparency_json(
            {
                "query_id": retrieval_result["query"]["query_id"],
                "original_user_query": original_user_query,
                "enriched_query_text": enriched_query_text,
                "selected_candidate_ids": transparency_document.get("selected_candidate_ids", []),
                "source_hierarchy": transparency_document.get("source_hierarchy", []),
                "ranking_explanations": transparency_document.get("ranking_explanations", {}),
                "status_and_provenance_summary": transparency_document.get("status_and_provenance_summary", []),
                "source_artifact_paths": transparency_document.get("source_artifact_paths", {}),
            },
            transparency_paths["transparency_summary_path"],
        )
        write_transparency_json(transparency_document, transparency_paths["transparency_candidates_path"])
        answer_paths.update({key: str(value) for key, value in transparency_paths.items()})
    return {key: str(value) for key, value in {**retrieval_paths, **answer_paths}.items()}


def _normalized_pending_status(value: str) -> str:
    normalized = str(value or "").strip().lower()
    return normalized.replace(" ", "_")


def _select_pending_candidates(
    *,
    query_text: str,
    graph_output_root: Path,
    state: dict[str, Any],
    graph_status: dict[str, Any],
    data_mode: str,
) -> dict[str, Any] | None:
    if data_mode != DATA_MODE_REAL:
        return None
    if graph_status.get("accepted_model_count", 0) != 0:
        return None
    if not state.get("show_pending_knowledge", False):
        return None
    candidates = load_pending_candidates(graph_output_root=graph_output_root, data_mode="REAL")
    if not candidates:
        return None
    status_filter = _normalized_pending_status(state.get("pending_status_filter", "all"))
    if status_filter != "all":
        filtered = []
        for item in candidates:
            statuses = {
                _normalized_pending_status(item.get("lifecycle_status", "")),
                _normalized_pending_status(item.get("controller_decision", "")),
                _normalized_pending_status(item.get("repair_status", "")),
                _normalized_pending_status(item.get("approval_status", "")),
            }
            if status_filter in statuses:
                filtered.append(item)
        candidates = filtered
    total_candidate_count = len(candidates)
    ranked = rank_pending_candidates(candidates, query_text)
    maximum = max(1, int(state.get("maximum_pending_candidates", 3)))
    selected = ranked[:maximum]
    if not selected:
        return None
    return {
        "total_candidate_count": total_candidate_count,
        "selected_candidate_ids": [item["candidate_id"] for item in selected],
        "selected_candidates": selected,
        "ranking_explanations": {item["candidate_id"]: list(item.get("ranking_explanation", [])) for item in selected},
        "status_and_provenance_summary": [
            {
                "candidate_id": item["candidate_id"],
                "candidate_name": item["candidate_name"],
                "lifecycle_status": item.get("lifecycle_status"),
                "controller_decision": item.get("controller_decision"),
                "verification_status": item.get("verification_status"),
                "paper_id": item.get("paper_id"),
                "page": item.get("page"),
                "section_name": item.get("section_name"),
                "chunk_id": item.get("chunk_id"),
            }
            for item in selected
        ],
        "source_artifact_paths": {item["candidate_id"]: list(item.get("source_artifacts", [])) for item in selected},
        "source_hierarchy": [
            "phase3c3_approval_packet",
            "phase3b5_repair_review_packet",
            "phase3b4_promotion_audit",
            "phase3a5_pending_item",
        ],
    }


def execute_governed_query(
    form_state: dict[str, Any],
    *,
    graph_output_root: Path = GRAPH_OUTPUT_ROOT,
    retrieval_output_root: Path = UI_RETRIEVAL_OUTPUT_ROOT,
    answer_output_root: Path = UI_ANSWER_OUTPUT_ROOT,
    transparency_output_root: Path = UI_TRANSPARENCY_OUTPUT_ROOT,
    data_mode: str = DATA_MODE_REAL,
    developer_allow_synthetic: bool = False,
) -> dict[str, Any]:
    state = build_governed_form_state(**form_state)
    raw_question = str(form_state.get("raw_user_message") or state.get("question", "")).strip()
    if not raw_question:
        raise GovernedQueryExecutionError("Please enter a governed engineering question before running the query.")
    if data_mode == DATA_MODE_SYNTHETIC and not developer_allow_synthetic:
        raise GovernedQueryExecutionError("Synthetic governed evaluation is disabled in the normal Streamlit workflow.")

    question = str(form_state.get("contextualized_question_override") or build_governed_query_text(state)).strip()
    enriched_query_text = question
    execution_mode = SYNTHETIC_EXECUTION_MODE if data_mode == DATA_MODE_SYNTHETIC else REAL_EXECUTION_MODE

    try:
        graph_status = describe_governed_graph_status(graph_output_root=graph_output_root)
        graph_view = load_current_engineering_graph(output_root=graph_output_root)
    except Exception as exc:  # pragma: no cover - defensive path
        LOGGER.exception("Failed to load governed engineering graph.")
        raise GovernedQueryExecutionError("The governed engineering graph snapshot could not be loaded.", details=str(exc)) from exc

    try:
        retrieval_result = model_to_dict(
            retrieve_engineering_knowledge(
                enriched_query_text,
                graph=graph_view,
                output_root=graph_output_root,
                data_mode=data_mode,
                mode=DEFAULT_RETRIEVAL_MODE,
                include_pending=bool(state.get("show_pending_knowledge", False)),
            )
        )
    except Exception as exc:  # pragma: no cover - defensive path
        LOGGER.exception("Governed engineering retrieval failed.")
        raise GovernedQueryExecutionError("Governed engineering retrieval failed for this question.", details=str(exc)) from exc

    try:
        request = build_engineering_answer_request(
            raw_question,
            retrieval_result,
            retrieval_result_path=str((retrieval_output_root / "results" / f"{retrieval_result['result_id']}_{_slugify(raw_question)}.json")),
            requested_answer_type=REQUESTED_ANSWER_TYPE_BY_TASK.get(str(state.get("task_type")), ANSWER_TYPE_ENGINEERING_ANSWER),
            implementation_requested=bool(state.get("implementation_requested", False)),
            comparison_requested=bool(state.get("comparison_requested", False)),
            maximum_models_to_discuss=int(state.get("maximum_models", 2)),
            allow_pending_information_display=bool(state.get("show_pending_knowledge", False)),
            execution_mode=execution_mode,
        )
        request.engineering_query = merge_structured_fields_into_query(request.engineering_query, state)
        request_document = model_to_dict(request)
        request_document.pop("retrieval_result", None)
        request_errors = validate_engineering_answer_request(request_document)
        if request_errors:
            raise GovernedQueryExecutionError(
                "The governed engineering answer request was invalid.",
                details="; ".join(request_errors),
            )
        answer_document = model_to_dict(build_grounded_engineering_answer(request, retrieval_result))
        answer_document["source_bundles"] = [
            bundle
            for bundle in retrieval_result.get("support_bundles", [])
            if bundle.get("bundle_id") in answer_document.get("support_bundle_ids", [])
        ]
        answer_errors = validate_grounded_engineering_answer_document(answer_document)
        if answer_errors:
            raise GovernedQueryExecutionError(
                "The grounded engineering answer failed validation.",
                details="; ".join(answer_errors),
            )
    except GovernedQueryExecutionError:
        raise
    except Exception as exc:  # pragma: no cover - defensive path
        LOGGER.exception("Governed engineering answer generation failed.")
        raise GovernedQueryExecutionError("Grounded engineering answer generation failed.", details=str(exc)) from exc

    comparison_document = None
    legacy_retrieval_comparison = None
    if state.get("comparison_requested"):
        comparison_document = compare_with_legacy_answer(request, answer_document, retrieval_result)
        legacy_retrieval_comparison = model_to_dict(
            compare_with_legacy_retrieval(
                parse_engineering_query(enriched_query_text, retrieval_mode=DEFAULT_RETRIEVAL_MODE),
                retrieval_result,
            )
        )

    transparency_document = _select_pending_candidates(
        query_text=enriched_query_text,
        graph_output_root=graph_output_root,
        state=state,
        graph_status=graph_status,
        data_mode=data_mode,
    )

    artifact_paths = _write_governed_artifacts(
        original_user_query=raw_question,
        enriched_query_text=enriched_query_text,
        form_state=state,
        retrieval_result=retrieval_result,
        request_document=request_document,
        answer_document=answer_document,
        comparison_document=comparison_document,
        transparency_document=transparency_document,
        retrieval_output_root=retrieval_output_root,
        answer_output_root=answer_output_root,
        transparency_output_root=transparency_output_root,
    )
    selected_model = answer_document.get("selected_model")
    return {
        "graph_status": graph_status,
        "retrieval_result": retrieval_result,
        "answer": answer_document,
        "comparison": comparison_document,
        "pending_candidates": transparency_document["selected_candidates"] if transparency_document else [],
        "transparency": transparency_document,
        "legacy_retrieval_comparison": legacy_retrieval_comparison,
        "selected_model": selected_model,
        "artifact_paths": artifact_paths,
        "developer_diagnostics": {
            "active_mode": GOVERNED_ENGINEERING_MODE,
            "graph_version": graph_status.get("graph_version"),
            "retrieval_mode": DEFAULT_RETRIEVAL_MODE,
            "result_id": retrieval_result.get("result_id"),
            "answer_id": answer_document.get("answer_id"),
            "candidate_count": retrieval_result.get("eligible_candidate_count"),
            "support_bundle_count": len(retrieval_result.get("support_bundles", [])),
            "pending_candidate_count": len(transparency_document["selected_candidates"]) if transparency_document else 0,
            "deterministic_signature": answer_document.get("deterministic_run_signature"),
            "timing": retrieval_result.get("timing", {}),
            "output_paths": artifact_paths,
        },
    }


def execute_governed_chat_turn(
    *,
    conversation,
    user_message_text: str,
    advanced_context: dict[str, Any],
    graph_output_root: Path = GRAPH_OUTPUT_ROOT,
    retrieval_output_root: Path = UI_RETRIEVAL_OUTPUT_ROOT,
    answer_output_root: Path = UI_ANSWER_OUTPUT_ROOT,
    transparency_output_root: Path = UI_TRANSPARENCY_OUTPUT_ROOT,
    data_mode: str = DATA_MODE_REAL,
    developer_allow_synthetic: bool = False,
):
    user_message = build_message(
        conversation,
        role="user",
        content=user_message_text,
        message_type="user_query",
        metadata={"raw_user_message": user_message_text},
    )
    adapter_result = build_engineering_query_from_chat(
        conversation=conversation,
        latest_user_message=user_message,
        advanced_context=advanced_context,
    )
    append_message(conversation, user_message)
    execution = execute_governed_query(
        adapter_result.form_state,
        graph_output_root=graph_output_root,
        retrieval_output_root=retrieval_output_root,
        answer_output_root=answer_output_root,
        transparency_output_root=transparency_output_root,
        data_mode=data_mode,
        developer_allow_synthetic=developer_allow_synthetic,
    )
    answer = execution["answer"]
    retrieval_query = execution["retrieval_result"].get("query", {})
    assistant_message = build_message(
        conversation,
        role="assistant",
        content=build_assistant_message_content(execution),
        message_type="abstention" if answer.get("outcome") == "NO_APPROVED_KNOWLEDGE" else "governed_answer",
        metadata=build_assistant_message_metadata(execution, adapter_result),
        engineering_query_id=str(retrieval_query.get("query_id", "")),
        retrieval_result_id=str(execution["retrieval_result"].get("result_id", "")),
        answer_id=str(answer.get("answer_id", "")),
        source_artifact_paths=list(execution.get("artifact_paths", {}).values()),
    )
    append_message(conversation, assistant_message)
    update_context_from_execution(
        conversation.active_context,
        adapter_result=adapter_result,
        execution=execution,
        assistant_message_id=assistant_message.message_id,
    )
    write_research_chat_diagnostic(conversation, assistant_message)
    return {
        "conversation": conversation,
        "execution": execution,
        "user_message": user_message,
        "assistant_message": assistant_message,
        "adapter_result": adapter_result,
    }


def run_mode_execution(
    mode: str,
    *,
    legacy_query: str | None = None,
    top_k: int = 5,
    governed_form_state: dict[str, Any] | None = None,
    review_workbench_runner=None,
    legacy_runner=None,
    governed_runner=None,
) -> Any:
    if mode == LEGACY_MKG_MODE:
        if legacy_runner is None:
            raise ValueError("A legacy runner is required for legacy mode.")
        return legacy_runner(str(legacy_query or ""), top_k)
    if mode == GOVERNED_ENGINEERING_MODE:
        if governed_runner is None:
            raise ValueError("A governed runner is required for governed mode.")
        return governed_runner(governed_form_state or {})
    if mode == HUMAN_REVIEW_WORKBENCH_MODE:
        if review_workbench_runner is None:
            raise ValueError("A review workbench runner is required for workbench mode.")
        return review_workbench_runner()
    raise ValueError(f"Unknown Streamlit mode {mode!r}.")
