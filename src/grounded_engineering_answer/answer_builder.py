"""Deterministic grounded engineering answer builder."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict
from src.engineering_graph_retrieval.serialization import load_retrieval_result

from .answer_models import GroundedEngineeringAnswer, generate_answer_id
from .applicability_summary import build_applicability_summary
from .bundle_selection import select_engineering_support_bundles
from .claim_grounding import claims_from_bundle, validate_grounded_claims
from .comparison import compare_with_legacy_answer
from .constants import (
    OUTPUT_ROOT,
    OUTCOME_ANSWER_AVAILABLE,
    OUTCOME_MORE_INFORMATION_REQUIRED,
    OUTCOME_NO_APPLICABLE_MODEL,
    OUTCOME_NO_APPROVED_KNOWLEDGE,
    OUTCOME_PARTIAL_ANSWER,
    OUTCOME_SYNTHETIC_EVALUATION_ONLY,
    REAL_EXECUTION_MODE,
    REAL_RUN_LABEL,
    SYNTHETIC_EXECUTION_MODE,
    SYNTHETIC_RUN_LABEL,
)
from .diagnostics import build_diagnostics_markdown, build_review_report, summarize_answer_runs
from .implementation_plan import build_engineering_implementation_plan
from .missing_information import analyze_missing_information
from .request_models import ANSWER_TYPE_ENGINEERING_ANSWER, build_engineering_answer_request
from .serialization import write_grounded_engineering_answer
from .validation import (
    validate_engineering_answer_request,
    validate_grounded_claim_document,
    validate_grounded_engineering_answer_document,
    validate_implementation_plan_document,
)


def _now_timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _signature(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def _bundle_lookup(retrieval_result: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {bundle["bundle_id"]: bundle for bundle in retrieval_result.get("support_bundles", [])}


def _answer_outcome(request, retrieval_result: dict[str, Any], selection: dict[str, Any], missing_information: list[dict], selected_bundle: dict[str, Any] | None) -> str:
    if request.execution_mode == SYNTHETIC_EXECUTION_MODE:
        return OUTCOME_SYNTHETIC_EVALUATION_ONLY
    if retrieval_result.get("eligible_candidate_count", 0) == 0:
        return OUTCOME_NO_APPROVED_KNOWLEDGE
    if selected_bundle is None:
        alternatives = selection.get("alternatives", [])
        if alternatives:
            state = alternatives[0].get("recommendation_state")
            if state == "INSUFFICIENT_INFORMATION":
                return OUTCOME_MORE_INFORMATION_REQUIRED
        return OUTCOME_NO_APPLICABLE_MODEL
    if any(item.get("blocks_use") for item in missing_information):
        return OUTCOME_MORE_INFORMATION_REQUIRED
    if missing_information:
        return OUTCOME_PARTIAL_ANSWER
    return OUTCOME_ANSWER_AVAILABLE


def _summary_for_outcome(outcome: str, *, selected_bundle: dict[str, Any] | None, original_query: str) -> str:
    if outcome == OUTCOME_NO_APPROVED_KNOWLEDGE:
        return "No Controller-approved engineering knowledge is currently available for this question."
    if outcome == OUTCOME_NO_APPLICABLE_MODEL:
        return "No applicable governed engineering model could be recommended from the retrieved support bundles."
    if outcome == OUTCOME_MORE_INFORMATION_REQUIRED:
        return "A potentially relevant governed model was found, but more information is required before safe use."
    if outcome == OUTCOME_PARTIAL_ANSWER:
        return "A grounded partial answer is available, but important prerequisites or applicability details remain unresolved."
    if outcome == OUTCOME_SYNTHETIC_EVALUATION_ONLY:
        return "SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE."
    if selected_bundle is not None:
        return f"{selected_bundle.get('candidate_name')} is the leading governed model for the current request."
    return f"No supported grounded engineering answer could be assembled for: {original_query}"


def build_grounded_engineering_answer(request, retrieval_result: dict[str, Any]) -> GroundedEngineeringAnswer:
    selection = select_engineering_support_bundles(request, retrieval_result)
    bundle_lookup = _bundle_lookup(retrieval_result)
    selected_meta = selection.get("selected", [])
    selected_bundle = bundle_lookup.get(selected_meta[0]["bundle_id"]) if selected_meta else None
    if selected_bundle is None and selection.get("alternatives"):
        alt = selection["alternatives"][0]
        selected_bundle = bundle_lookup.get(alt["bundle_id"])

    missing_information = analyze_missing_information(request, selected_bundle) if selected_bundle else []
    implementation_plan = build_engineering_implementation_plan(request, selected_bundle, missing_information) if selected_bundle else None
    outcome = _answer_outcome(request, retrieval_result, selection, missing_information, selected_bundle)
    applicability_summary = build_applicability_summary(selected_bundle, selection["selected"][0]["recommendation_state"] if selection.get("selected") else selection.get("selection_outcome", "")) if selected_bundle else {
        "overall_applicability": "insufficient_information",
        "missing_information": [],
        "disqualifying_conditions": [],
        "warnings": [],
    }
    grounded_claims = []
    if selected_bundle is not None:
        recommendation_state = selection["selected"][0]["recommendation_state"] if selection.get("selected") else selection.get("alternatives", [{}])[0].get("recommendation_state", "")
        grounded_claims = claims_from_bundle(selected_bundle, recommendation_state=recommendation_state)

    support_bundle_ids = [item["bundle_id"] for item in selection.get("selected", [])]
    if not support_bundle_ids:
        support_bundle_ids = [item["bundle_id"] for item in selection.get("alternatives", [])[: request.maximum_models_to_discuss]]
    alternative_models = []
    for item in selection.get("alternatives", []):
        bundle = bundle_lookup.get(item["bundle_id"])
        if bundle:
            alternative_models.append(
                {
                    "bundle_id": item["bundle_id"],
                    "candidate_name": bundle.get("candidate_name"),
                    "recommendation_state": item.get("recommendation_state"),
                    "reasons": list(item.get("reasons", [])),
                }
            )

    source_bundles = [bundle_lookup[bundle_id] for bundle_id in support_bundle_ids if bundle_id in bundle_lookup]
    answer = GroundedEngineeringAnswer(
        answer_id=generate_answer_id(request.request_id, retrieval_result.get("result_id", ""), outcome),
        request_id=request.request_id,
        original_user_query=request.original_user_query,
        outcome=outcome,
        answer_summary=_summary_for_outcome(outcome, selected_bundle=selected_bundle, original_query=request.original_user_query),
        selected_model=(
            {
                "bundle_id": selected_bundle.get("bundle_id"),
                "candidate_node_id": selected_bundle.get("candidate_node_id"),
                "candidate_name": selected_bundle.get("candidate_name"),
                "recommendation_state": selection["selected"][0]["recommendation_state"] if selection.get("selected") else selection.get("alternatives", [{}])[0].get("recommendation_state", ""),
                "selection_rationale": list(selection.get("selection_reasoning", [])) or (selection.get("selected", [{}])[0].get("reasons", []) if selection.get("selected") else selection.get("alternatives", [{}])[0].get("reasons", [])),
            }
            if selected_bundle is not None
            else None
        ),
        alternative_models=alternative_models,
        equation=selected_bundle.get("equation") if selected_bundle else None,
        what_it_predicts=", ".join(selected_bundle.get("target_quantities", [])) if selected_bundle else None,
        why_it_is_relevant=selected_bundle.get("purpose") if selected_bundle else None,
        physical_meaning=selected_bundle.get("physical_meaning") if selected_bundle else None,
        applicability_summary=applicability_summary,
        required_inputs=list(selected_bundle.get("required_inputs", [])) if selected_bundle else [],
        known_inputs=list(request.engineering_query.get("known_inputs", [])),
        missing_information=missing_information,
        variables=list(selected_bundle.get("variables", [])) if selected_bundle else [],
        parameters=list(selected_bundle.get("parameters", [])) if selected_bundle else [],
        units=list(selected_bundle.get("units", [])) if selected_bundle else [],
        assumptions=list(selected_bundle.get("assumptions", [])) if selected_bundle else [],
        initial_conditions=list(selected_bundle.get("initial_conditions", [])) if selected_bundle else [],
        boundary_conditions=list(selected_bundle.get("boundary_conditions", [])) if selected_bundle else [],
        validity_conditions=list(selected_bundle.get("validity_conditions", [])) if selected_bundle else [],
        invalidity_conditions=list(selected_bundle.get("invalidity_conditions", [])) if selected_bundle else [],
        implementation_plan=model_to_dict(implementation_plan) if implementation_plan else None,
        numerical_considerations=list(selected_bundle.get("numerical_considerations", [])) if selected_bundle else [],
        limitations=list(
            dict.fromkeys(
                [
                    "This answer uses only retrieved governed engineering support bundles.",
                    "No numerical prediction has been executed.",
                ]
                + (list(selected_bundle.get("approved_limitations", [])) if selected_bundle else [])
                + (list(selected_bundle.get("required_warnings", [])) if selected_bundle else [])
                + (list(selected_bundle.get("warnings", [])) if selected_bundle else [])
            )
        ),
        warnings=list(retrieval_result.get("global_warnings", [])) + ([] if request.execution_mode == REAL_EXECUTION_MODE else ["SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE"]),
        grounded_claims=grounded_claims,
        evidence=list(selected_bundle.get("evidence", [])) if selected_bundle else [],
        provenance=dict(selected_bundle.get("provenance", {})) if selected_bundle else {},
        verification_summary=dict(selected_bundle.get("verification_summary", {})) if selected_bundle else {},
        governance_summary=dict(selected_bundle.get("governance_summary", {})) if selected_bundle else {},
        graph_version=retrieval_result.get("graph_version"),
        retrieval_result_id=retrieval_result.get("result_id", ""),
        support_bundle_ids=support_bundle_ids,
        traceability=dict(selected_bundle.get("traceability", {})) if selected_bundle else {},
        synthetic_evaluation=request.execution_mode == SYNTHETIC_EXECUTION_MODE,
        deterministic_run_signature=_signature(
            {
                "request_id": request.request_id,
                "retrieval_result_id": retrieval_result.get("result_id"),
                "outcome": outcome,
                "support_bundle_ids": support_bundle_ids,
            }
        ),
        created_at=_now_timestamp(),
    )
    answer_dict = model_to_dict(answer)
    answer_dict["source_bundles"] = source_bundles
    claim_errors = validate_grounded_claims(answer_dict)
    if claim_errors:
        raise ValueError("Invalid grounded engineering claims:\n- " + "\n- ".join(claim_errors))
    return answer


def render_grounded_engineering_answer_markdown(answer: dict[str, Any]) -> str:
    lines = []
    if answer.get("synthetic_evaluation"):
        lines.extend(["# SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE", ""])
    lines.extend(
        [
            "# Grounded Engineering Answer",
            "",
            "## Answer status",
            answer.get("outcome", ""),
            "",
            "## Recommended model or equation",
            answer.get("selected_model", {}).get("candidate_name", "No recommended governed model.") if answer.get("selected_model") else "No recommended governed model.",
        ]
    )
    if answer.get("what_it_predicts"):
        lines.extend(["", "## What it predicts", answer["what_it_predicts"]])
    if answer.get("why_it_is_relevant"):
        lines.extend(["", "## Why it is relevant", answer["why_it_is_relevant"]])
    lines.extend(["", "## Applicability to the user's conditions", answer.get("applicability_summary", {}).get("overall_applicability", "insufficient_information")])
    if answer.get("required_inputs"):
        lines.extend(["", "## Required inputs"] + [f"- {item.get('label') or item.get('name') or item.get('symbol')}" for item in answer["required_inputs"]])
    if answer.get("missing_information"):
        lines.extend(["", "## Missing information"] + [f"- {item['name']}: {item['reason_required']}" for item in answer["missing_information"]])
    if answer.get("implementation_plan"):
        lines.extend(["", "## How to apply it", "Non-executable implementation guidance:"] + [f"- Step {step.get('order')}: {step.get('instruction')}" for step in answer["implementation_plan"].get("ordered_steps", [])])
    if answer.get("invalidity_conditions") or answer.get("validity_conditions"):
        lines.append("")
        lines.append("## Validity and invalidity conditions")
        for item in answer.get("validity_conditions", []):
            lines.append(f"- Valid when: {item.get('label') or item.get('description')}")
        for item in answer.get("invalidity_conditions", []):
            lines.append(f"- Invalid when: {item.get('label') or item.get('description')}")
    if answer.get("numerical_considerations"):
        lines.extend(["", "## Numerical and implementation cautions"] + [f"- {item}" for item in answer["numerical_considerations"]])
    if answer.get("alternative_models"):
        lines.extend(["", "## Alternatives"] + [f"- {item['candidate_name']}: {item['recommendation_state']}" for item in answer["alternative_models"]])
    if answer.get("evidence"):
        lines.extend(["", "## Evidence and provenance"] + [f"- {item.get('paper_id', '')} p.{item.get('page', '')}: {item.get('evidence_text') or item.get('label') or item.get('text')}" for item in answer["evidence"][:6]])
    lines.extend(
        [
            "",
            "## Verification and governance status",
            f"- Verification: {answer.get('verification_summary', {}).get('overall_status', '')}",
            f"- Governance: {answer.get('governance_summary', {}).get('lifecycle_status', '')}",
            "",
            "## Limitations",
        ]
    )
    for item in answer.get("limitations", []):
        lines.append(f"- {item}")
    return "\n".join(lines)


def _iter_result_paths(results_dir: Path, prefix: str) -> list[Path]:
    return sorted(results_dir.glob(f"{prefix}_*.json"))


def build_answer_from_retrieval_result(
    retrieval_result: dict[str, Any],
    *,
    retrieval_result_path: str | None = None,
    requested_answer_type: str = ANSWER_TYPE_ENGINEERING_ANSWER,
    execution_mode: str = REAL_EXECUTION_MODE,
    comparison_requested: bool = True,
) -> dict[str, Any]:
    request = build_engineering_answer_request(
        retrieval_result.get("query", {}).get("natural_language_query", ""),
        retrieval_result,
        retrieval_result_path=retrieval_result_path,
        requested_answer_type=requested_answer_type,
        implementation_requested=requested_answer_type == "implementation_guidance" or bool(retrieval_result.get("query", {}).get("implementation_requested", False)),
        comparison_requested=comparison_requested,
        execution_mode=execution_mode,
    )
    request_document = model_to_dict(request)
    request_errors = validate_engineering_answer_request(request_document)
    if request_errors:
        raise ValueError("Invalid engineering answer request:\n- " + "\n- ".join(request_errors))

    answer = build_grounded_engineering_answer(request, retrieval_result)
    answer_document = model_to_dict(answer)
    source_bundles = [
        bundle
        for bundle in retrieval_result.get("support_bundles", [])
        if bundle.get("bundle_id") in answer_document.get("support_bundle_ids", [])
    ]
    answer_document["source_bundles"] = source_bundles
    for claim in answer_document.get("grounded_claims", []):
        errors = validate_grounded_claim_document(claim)
        if errors:
            raise ValueError("Invalid grounded claim:\n- " + "\n- ".join(errors))
    if answer_document.get("implementation_plan"):
        errors = validate_implementation_plan_document(answer_document["implementation_plan"])
        if errors:
            raise ValueError("Invalid implementation plan:\n- " + "\n- ".join(errors))
    answer_errors = validate_grounded_engineering_answer_document(answer_document)
    if answer_errors:
        raise ValueError("Invalid grounded engineering answer:\n- " + "\n- ".join(answer_errors))
    return answer_document


def run_phase3b2_evaluation_suite(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or OUTPUT_ROOT
    for directory in ("requests", "answers", "comparisons", "diagnostics", "review_reports", "synthetic_evaluation"):
        (root / directory).mkdir(parents=True, exist_ok=True)

    retrieval_root = OUTPUT_ROOT.parents[0] / "engineering_graph_retrieval"
    results_dir = retrieval_root / "results"
    summaries: dict[str, Any] = {}
    for run_label, execution_mode, output_subdir in (
        (REAL_RUN_LABEL, REAL_EXECUTION_MODE, root),
        (SYNTHETIC_RUN_LABEL, SYNTHETIC_EXECUTION_MODE, root / "synthetic_evaluation"),
    ):
        for directory in ("requests", "answers", "comparisons", "review_reports"):
            (output_subdir / directory).mkdir(parents=True, exist_ok=True)
        answer_documents: list[dict[str, Any]] = []
        comparison_documents: list[dict[str, Any]] = []
        for result_path in _iter_result_paths(results_dir, run_label):
            retrieval_result = load_retrieval_result(result_path)
            request_document = build_answer_from_retrieval_result(
                retrieval_result,
                retrieval_result_path=str(result_path),
                execution_mode=execution_mode,
            )
            answer_documents.append(request_document)
            request_id = request_document["request_id"]
            base_name = result_path.stem
            write_grounded_engineering_answer(request_document, (output_subdir / "answers" / f"{base_name}_answer.json"))
            (output_subdir / "review_reports" / f"{base_name}_answer.md").write_text(
                render_grounded_engineering_answer_markdown(request_document),
                encoding="utf-8",
            )
            request_payload = model_to_dict(
                build_engineering_answer_request(
                    request_document["original_user_query"],
                    retrieval_result,
                    retrieval_result_path=str(result_path),
                    execution_mode=execution_mode,
                    comparison_requested=True,
                )
            )
            request_payload.pop("retrieval_result", None)
            (output_subdir / "requests" / f"{base_name}_request.json").write_text(
                json.dumps(request_payload, indent=2),
                encoding="utf-8",
            )
            comparison = compare_with_legacy_answer(
                build_engineering_answer_request(
                    request_document["original_user_query"],
                    retrieval_result,
                    retrieval_result_path=str(result_path),
                    execution_mode=execution_mode,
                    comparison_requested=True,
                ),
                request_document,
                retrieval_result,
            )
            comparison_documents.append(comparison)
            (output_subdir / "comparisons" / f"{base_name}_comparison.json").write_text(json.dumps(comparison, indent=2), encoding="utf-8")

        summary = summarize_answer_runs(answers=answer_documents, comparisons=comparison_documents, run_label=run_label)
        (root / "diagnostics" / f"{run_label}_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        (root / "diagnostics" / f"{run_label}_summary.md").write_text(build_diagnostics_markdown(summary), encoding="utf-8")
        (root / "review_reports" / f"{run_label}_review_report.md").write_text(build_review_report(answer_documents, comparison_documents, run_label), encoding="utf-8")
        summaries[run_label] = summary
    return summaries
