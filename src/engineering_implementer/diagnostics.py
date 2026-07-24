"""Diagnostics for engineering implementer evaluation runs."""

from __future__ import annotations

from collections import Counter
from typing import Any


def summarize_runs(proposals: list[dict[str, Any]], *, run_label: str) -> dict[str, Any]:
    states = Counter(item.get("recommendation_state", "") for item in proposals)
    intents = Counter(item.get("interpreted_intent", {}).get("primary_intent", "") for item in proposals)
    return {
        "run_label": run_label,
        "proposal_count": len(proposals),
        "recommendation_distribution": dict(states),
        "intent_distribution": dict(intents),
        "synthetic_evaluation": any(item.get("synthetic_evaluation") for item in proposals),
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        f"# {summary.get('run_label', '')} implementer diagnostics",
        "",
        f"- Proposals: {summary.get('proposal_count', 0)}",
        f"- Synthetic evaluation: {summary.get('synthetic_evaluation', False)}",
        "",
        "## Recommendation distribution",
    ]
    for key, value in sorted(summary.get("recommendation_distribution", {}).items()):
        lines.append(f"- {key}: {value}")
    lines.extend(["", "## Intent distribution"])
    for key, value in sorted(summary.get("intent_distribution", {}).items()):
        lines.append(f"- {key}: {value}")
    return "\n".join(lines)
