"""Bundle interpretation helpers for the engineering implementer."""

from __future__ import annotations

import hashlib
import json
from typing import Any

from src.engineering_knowledge import model_to_dict

from .constants import SUPPORT_DIRECT, SUPPORT_INFERENCE, SUPPORT_MISSING, SUPPORT_PARAPHRASE
from .output_models import ImplementationStatement


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


def _statement(category: str, text: str, *, support: str, evidence_ids: list[str] | None = None, rationale: str | None = None, confidence: float | None = None, warning: str | None = None) -> ImplementationStatement:
    return ImplementationStatement(
        statement_id=f"engr_impl_stmt_{_stable_hash([category, text, support, evidence_ids or []])}",
        category=category,
        text=text,
        support=support,
        evidence_ids=list(evidence_ids or []),
        rationale=rationale,
        confidence=confidence,
        warning=warning,
    )


def evidence_ids(bundle: dict[str, Any]) -> list[str]:
    return [item.get("node_id") for item in bundle.get("evidence", []) if item.get("node_id")]


def support_label_for_item(item: dict[str, Any] | None) -> str:
    annotation = (item or {}).get("support_annotation") or {}
    label = annotation.get("label")
    if label in {SUPPORT_DIRECT, SUPPORT_PARAPHRASE, SUPPORT_INFERENCE}:
        return label
    return SUPPORT_DIRECT if item else SUPPORT_MISSING


def ordered_implementation_steps(bundle: dict[str, Any], missing_required_inputs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = []
    procedure = bundle.get("implementation_procedure", [])
    for index, item in enumerate(procedure, start=1):
        steps.append(
            {
                "order": index,
                "instruction": item.get("instruction") or item.get("label") or item.get("description") or "Review the documented implementation procedure.",
                "support": support_label_for_item(item),
                "supporting_evidence_ids": ((item.get("support_annotation") or {}).get("supporting_evidence_ids") or []),
                "warning": ((item.get("support_annotation") or {}).get("warning") or None),
            }
        )
    next_order = len(steps) + 1
    if bundle.get("equation"):
        steps.append(
            {
                "order": next_order,
                "instruction": f"Arrange the exact supported governing relation without altering its form: {bundle['equation']}",
                "support": SUPPORT_DIRECT,
                "supporting_evidence_ids": evidence_ids(bundle),
                "warning": None,
            }
        )
        next_order += 1
    if missing_required_inputs:
        steps.append(
            {
                "order": next_order,
                "instruction": "Obtain or justify every missing required input before attempting a calculation or simulation run.",
                "support": SUPPORT_INFERENCE,
                "supporting_evidence_ids": evidence_ids(bundle),
                "warning": "This planning step is inferred from the required-input structure and still needs user confirmation.",
            }
        )
        next_order += 1
    steps.append(
        {
            "order": next_order,
            "instruction": "Perform validation checks against supported applicability, warnings, and invalidity conditions before trusting any result.",
            "support": SUPPORT_INFERENCE,
            "supporting_evidence_ids": evidence_ids(bundle),
            "warning": "Validation sequencing is planning guidance derived from the support bundle and requires verification.",
        }
    )
    return steps


def validation_checks(bundle: dict[str, Any]) -> list[str]:
    checks: list[str] = []
    for item in bundle.get("validity_conditions", []):
        label = item.get("label") or item.get("description")
        if label:
            checks.append(f"Confirm validity condition: {label}")
    for item in bundle.get("invalidity_conditions", []):
        label = item.get("label") or item.get("description")
        if label:
            checks.append(f"Reject use if invalidity condition is present: {label}")
    if not checks:
        checks.append("No explicit supported validation checklist is available; treat applicability as incomplete.")
    return checks


def implementation_statements(bundle: dict[str, Any], intent: dict[str, Any], missing_required_inputs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    statements: list[ImplementationStatement] = []
    if bundle.get("equation"):
        statements.append(
            _statement(
                "equation",
                bundle["equation"],
                support=SUPPORT_DIRECT,
                evidence_ids=evidence_ids(bundle),
            )
        )
    if bundle.get("purpose"):
        statements.append(
            _statement(
                "purpose",
                bundle["purpose"],
                support=SUPPORT_PARAPHRASE,
                evidence_ids=evidence_ids(bundle),
            )
        )
    if intent.get("measurement_requested"):
        statements.append(
            _statement(
                "measurement_guardrail",
                "No explicit measurement procedure is present in the selected support bundle.",
                support=SUPPORT_DIRECT,
                evidence_ids=evidence_ids(bundle),
            )
        )
    if missing_required_inputs:
        missing_labels = ", ".join(item["label"] for item in missing_required_inputs)
        statements.append(
            _statement(
                "missing_inputs",
                f"Missing required inputs prevent a complete implementation workflow: {missing_labels}.",
                support=SUPPORT_INFERENCE,
                evidence_ids=evidence_ids(bundle),
                rationale="The required-input list is explicit, but the absence of user-supplied values is inferred from the request payload.",
                confidence=0.8,
                warning="Input completeness still requires user confirmation.",
            )
        )
    return [model_to_dict(statement) for statement in statements]
