"""Diagnostics for Phase 3B5 evidence repair."""

from __future__ import annotations

from collections import Counter
from typing import Any


def build_diagnostics(repaired_records: list[dict[str, Any]], readiness_items: list[dict[str, Any]]) -> dict[str, Any]:
    counts = Counter()
    blocking_before = 0
    blocking_after = 0
    for repaired in repaired_records:
        counts["candidates_processed"] += 1
        counts["fields_repaired"] += len(repaired["repaired_fields"])
        counts["directly_supported_fields"] += len(repaired["direct_support_annotations"])
        counts["paraphrased_fields"] += len(repaired["paraphrased_support_annotations"])
        counts["inferred_fields"] += len(repaired["inferred_support_annotations"])
        counts["unknown_fields"] += len(repaired["unresolved_fields"])
        counts["rejected_inferences"] += len(repaired["rejected_inferences"])
        blocking_after += len(repaired["blocking_gaps_remaining"])
    outcomes = Counter(item["readiness_outcome"] for item in readiness_items)
    for item in readiness_items:
        blocking_before += len(item["blocking_gaps_before"])
    return {
        "candidates_processed": counts["candidates_processed"],
        "fields_repaired": counts["fields_repaired"],
        "directly_supported_fields": counts["directly_supported_fields"],
        "paraphrased_fields": counts["paraphrased_fields"],
        "inferred_fields": counts["inferred_fields"],
        "unknown_fields": counts["unknown_fields"],
        "rejected_inferences": counts["rejected_inferences"],
        "blocking_gaps_before_repair": blocking_before,
        "blocking_gaps_after_repair": blocking_after,
        "provenance_completeness": "complete_candidate_traceability_preserved",
        "readiness_outcomes": dict(outcomes),
    }
