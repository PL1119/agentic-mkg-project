"""Deterministic hold-reason and evidence-gap classification."""

from __future__ import annotations

from typing import Any

from src.engineering_knowledge import model_to_dict

from .audit_models import EvidenceGap, HoldReasonCategory


_CATEGORY_REASON_MAP = {
    "INVALIDITY": HoldReasonCategory.MISSING_INVALIDITY_INFORMATION.value,
    "VALIDITY_RANGE": HoldReasonCategory.MISSING_VALIDITY_RANGE.value,
    "UNIT": HoldReasonCategory.MISSING_UNITS.value,
    "VARIABLE_DEFINITION": HoldReasonCategory.MISSING_VARIABLE_DEFINITION.value,
    "MATERIAL_APPLICABILITY": HoldReasonCategory.MISSING_APPLICABILITY_EVIDENCE.value,
    "IMPLEMENTATION": HoldReasonCategory.MISSING_IMPLEMENTATION_DETAIL.value,
    "EVIDENCE": HoldReasonCategory.INSUFFICIENT_EVIDENCE.value,
    "TRANSCRIPTION": HoldReasonCategory.TRANSCRIPTION_UNCERTAINTY.value,
    "DIMENSIONAL": HoldReasonCategory.DIMENSIONAL_UNCERTAINTY.value,
    "INFERENCE": HoldReasonCategory.INFERRED_FIELD_TOO_STRONG.value,
}


def _is_blocking(reason: str, affected_fields: list[str], status: str) -> bool:
    if reason in {
        HoldReasonCategory.CONTRADICTION.value,
        HoldReasonCategory.INSUFFICIENT_PROVENANCE.value,
        HoldReasonCategory.INSUFFICIENT_EVIDENCE.value,
        HoldReasonCategory.TRANSCRIPTION_UNCERTAINTY.value,
    }:
        return True
    if reason == HoldReasonCategory.MISSING_VARIABLE_DEFINITION.value and any(
        field in {"variables", "inputs", "outputs"} for field in affected_fields
    ):
        return True
    if status == "contradicted":
        return True
    return False


def classify_hold_reasons(bundle: dict[str, Any]) -> list[dict[str, Any]]:
    verification = bundle["verification_result"]
    controller = bundle["controller_decision"]
    record = bundle["record"]
    gaps: list[dict[str, Any]] = []

    provenance = record.get("provenance", {})
    if not (provenance.get("paper_id") and provenance.get("source_file")):
        gaps.append(
            model_to_dict(
                EvidenceGap(
                category=HoldReasonCategory.INSUFFICIENT_PROVENANCE.value,
                detail="Record provenance is incomplete.",
                blocking=True,
                source="record.provenance",
                affects_fields=["provenance"],
                )
            )
        )

    for category_result in verification.get("category_results", []):
        status = category_result.get("status")
        category = category_result.get("category")
        reason = _CATEGORY_REASON_MAP.get(category, HoldReasonCategory.OTHER.value)
        if status not in {"insufficient_information", "supported_with_limitations", "unsupported", "contradicted", "not_checked"}:
            continue
        if status == "contradicted":
            reason = HoldReasonCategory.CONTRADICTION.value
        gap = EvidenceGap(
            category=reason,
            detail=category_result.get("summary", ""),
            blocking=_is_blocking(reason, category_result.get("affected_fields", []), status),
            source=f"verification_result.category_results.{category}",
            affects_fields=list(category_result.get("affected_fields", [])),
            present_but_unlinked=bool(category_result.get("evidence_ids")) and status in {"insufficient_information", "not_checked"},
            policy_gap=reason == HoldReasonCategory.GOVERNANCE_POLICY_UNRESOLVED.value,
        )
        gaps.append(model_to_dict(gap))

    for revision in controller.get("requested_revisions", []):
        lowered = revision.lower()
        if "unsupported regimes" in lowered or "invalidity" in lowered:
            category = HoldReasonCategory.MISSING_INVALIDITY_INFORMATION.value
        elif "numerical" in lowered or "singularity" in lowered:
            category = HoldReasonCategory.MISSING_IMPLEMENTATION_DETAIL.value
        else:
            category = HoldReasonCategory.OTHER.value
        gaps.append(
            model_to_dict(
                EvidenceGap(
                category=category,
                detail=revision,
                blocking=False,
                source="controller_decision.requested_revisions",
                affects_fields=[],
                )
            )
        )

    # Deduplicate exact repeats while preserving order.
    seen: set[tuple[str, str, str]] = set()
    deduped: list[dict[str, Any]] = []
    for gap in gaps:
        key = (gap["category"], gap["detail"], gap["source"])
        if key in seen:
            continue
        seen.add(key)
        deduped.append(gap)
    return deduped


def split_gaps(gaps: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    blocking = [gap for gap in gaps if gap.get("blocking")]
    non_blocking = [gap for gap in gaps if not gap.get("blocking")]
    return blocking, non_blocking
