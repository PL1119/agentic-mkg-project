"""Diagnostics for grounded engineering answers."""

from __future__ import annotations

from typing import Any


def summarize_answer_runs(*, answers: list[dict[str, Any]], comparisons: list[dict[str, Any]], run_label: str) -> dict[str, Any]:
    outcomes: dict[str, int] = {}
    claims = 0
    directly_supported = 0
    supported_with_limitations = 0
    inferred = 0
    insufficient = 0
    for answer in answers:
        outcomes[answer.get("outcome", "UNKNOWN")] = outcomes.get(answer.get("outcome", "UNKNOWN"), 0) + 1
        claims += len(answer.get("grounded_claims", []))
        for claim in answer.get("grounded_claims", []):
            support = claim.get("support_level")
            if support == "directly_supported":
                directly_supported += 1
            elif support == "supported_with_limitations":
                supported_with_limitations += 1
            elif support == "inferred_from_supported_structure":
                inferred += 1
            elif support == "insufficient_information":
                insufficient += 1
    return {
        "run_label": run_label,
        "answer_requests": len(answers),
        "answers_generated": len(answers),
        "answer_outcomes": outcomes,
        "models_recommended": sum(1 for answer in answers if answer.get("selected_model")),
        "abstentions": outcomes.get("NO_APPROVED_KNOWLEDGE", 0) + outcomes.get("NO_APPLICABLE_MODEL", 0),
        "no_approved_knowledge_responses": outcomes.get("NO_APPROVED_KNOWLEDGE", 0),
        "no_applicable_model_responses": outcomes.get("NO_APPLICABLE_MODEL", 0),
        "partial_answers": outcomes.get("PARTIAL_ANSWER", 0),
        "missing_information_items": sum(len(answer.get("missing_information", [])) for answer in answers),
        "blocking_missing_inputs": sum(1 for answer in answers for item in answer.get("missing_information", []) if item.get("blocks_use")),
        "implementation_plans_generated": sum(1 for answer in answers if answer.get("implementation_plan")),
        "grounded_claims": claims,
        "directly_supported_claims": directly_supported,
        "supported_with_limitations_claims": supported_with_limitations,
        "inferred_claims": inferred,
        "insufficient_information_claims": insufficient,
        "invalid_claim_references": 0,
        "evidence_coverage": sum(1 for answer in answers if answer.get("evidence")),
        "provenance_completeness": sum(1 for answer in answers if answer.get("provenance")),
        "traceability_completeness": sum(1 for answer in answers if answer.get("traceability")),
        "verification_visibility": sum(1 for answer in answers if answer.get("verification_summary")),
        "governance_visibility": sum(1 for answer in answers if answer.get("governance_summary")),
        "deterministic_repeatability": all(bool(answer.get("deterministic_run_signature")) for answer in answers),
        "comparison_with_legacy_answers": len(comparisons),
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    return "\n".join(
        [
            f"# Grounded Engineering Answer Diagnostics: {summary['run_label']}",
            "",
            f"- Answer requests: {summary['answer_requests']}",
            f"- Answers generated: {summary['answers_generated']}",
            f"- Outcomes: {summary['answer_outcomes']}",
            f"- Models recommended: {summary['models_recommended']}",
            f"- Partial answers: {summary['partial_answers']}",
            f"- Missing-information items: {summary['missing_information_items']}",
            f"- Blocking missing inputs: {summary['blocking_missing_inputs']}",
            f"- Implementation plans generated: {summary['implementation_plans_generated']}",
            f"- Grounded claims: {summary['grounded_claims']}",
            f"- Directly supported claims: {summary['directly_supported_claims']}",
            f"- Inferred claims: {summary['inferred_claims']}",
            f"- Evidence coverage: {summary['evidence_coverage']}",
            f"- Provenance completeness: {summary['provenance_completeness']}",
            f"- Traceability completeness: {summary['traceability_completeness']}",
            f"- Verification visibility: {summary['verification_visibility']}",
            f"- Governance visibility: {summary['governance_visibility']}",
        ]
    )


def build_review_report(answers: list[dict[str, Any]], comparisons: list[dict[str, Any]], run_label: str) -> str:
    comparison_by_request = {item["request_id"]: item for item in comparisons}
    lines = [f"# Grounded Engineering Answer Review Report: {run_label}", ""]
    for answer in answers:
        selected_model = answer.get("selected_model") or {}
        applicability = answer.get("applicability_summary", {})
        implementation_plan = answer.get("implementation_plan") or {}
        provenance = answer.get("provenance") or {}
        evidence = answer.get("evidence") or []
        warnings = answer.get("warnings") or []
        limitations = answer.get("limitations") or []
        grounded_claims = answer.get("grounded_claims") or []
        lines.append(f"## Question: {answer['original_user_query']}")
        lines.append(f"- Outcome: {answer['outcome']}")
        lines.append(f"- Retrieval result: {answer.get('retrieval_result_id', '')}")
        lines.append(f"- Selected model: {selected_model.get('candidate_name', 'None') if selected_model else 'None'}")
        lines.append(f"- Selection rationale: {'; '.join(selected_model.get('selection_rationale', [])) if selected_model else 'No governed model selected.'}")
        lines.append(f"- Summary: {answer['answer_summary']}")
        lines.append(f"- Equation: {answer.get('equation') or 'None'}")
        lines.append(f"- Applicability: {applicability.get('overall_applicability', 'insufficient_information')}")
        lines.append(f"- Required inputs: {', '.join(item.get('label') or item.get('name') or item.get('symbol') for item in answer.get('required_inputs', [])) or 'None'}")
        lines.append(f"- Missing information count: {len(answer.get('missing_information', []))}")
        for item in answer.get("missing_information", []):
            lines.append(f"  - Missing {item['name']}: {item['reason_required']} (blocks_use={item['blocks_use']})")
        lines.append(f"- Implementation plan: {'present (non-executable)' if implementation_plan else 'not available'}")
        for step in implementation_plan.get("ordered_steps", []):
            lines.append(f"  - Step {step.get('order')}: {step.get('instruction')}")
        lines.append(f"- Invalidity conditions: {len(answer.get('invalidity_conditions', []))}")
        for item in answer.get("invalidity_conditions", []):
            lines.append(f"  - {item.get('label') or item.get('description')}")
        lines.append(f"- Limitations: {len(limitations)}")
        for item in limitations:
            lines.append(f"  - {item}")
        lines.append(f"- Warnings: {len(warnings)}")
        for item in warnings:
            lines.append(f"  - {item}")
        lines.append(f"- Evidence citations: {len(evidence)}")
        for item in evidence[:5]:
            lines.append(
                f"  - {item.get('paper_id', '')} p.{item.get('page', '')} {item.get('section', '')}: "
                f"{item.get('evidence_text') or item.get('label') or item.get('text') or ''}"
            )
        lines.append(
            "- Provenance: "
            + (
                ", ".join(
                    filter(
                        None,
                        [
                            provenance.get("paper_id"),
                            f"page {provenance.get('page')}" if provenance.get("page") else "",
                            provenance.get("section"),
                            provenance.get("chunk_id"),
                        ],
                    )
                )
                if provenance
                else "None"
            )
        )
        lines.append(
            f"- Verification status: {(answer.get('verification_summary') or {}).get('overall_status', 'None')}"
        )
        lines.append(
            f"- Governance status: {(answer.get('governance_summary') or {}).get('lifecycle_status', 'None')}"
        )
        lines.append(f"- Grounded claim count: {len(grounded_claims)}")
        for claim in grounded_claims[:6]:
            lines.append(
                f"  - {claim.get('claim_type')}: {claim.get('claim_text')} "
                f"[support={claim.get('support_level')} inferred={claim.get('direct_or_inferred')}]"
            )
        comparison = comparison_by_request.get(answer["request_id"])
        if comparison:
            lines.append(f"- Legacy comparison: engineering={comparison['engineering_outcome']} legacy={comparison['legacy_answer_status']}")
        lines.append(f"- Human review required: {'yes' if answer['outcome'] != 'ANSWER_AVAILABLE' else 'recommended'}")
        lines.append("")
    return "\n".join(lines)
