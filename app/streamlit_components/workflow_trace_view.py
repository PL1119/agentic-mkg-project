"""Workflow-trace helpers for pending-candidate transparency cards."""

from __future__ import annotations

from typing import Any


def build_workflow_trace_rows(candidate: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for item in candidate.get("workflow_trace", []):
        if isinstance(item, dict):
            rows.append(
                {
                    "stage": item.get("stage"),
                    "status": item.get("status"),
                    "detail": item.get("detail"),
                    "completed": bool(item.get("completed")),
                }
            )
        else:
            rows.append(
                {
                    "stage": getattr(item, "stage", ""),
                    "status": getattr(item, "status", ""),
                    "detail": getattr(item, "detail", ""),
                    "completed": bool(getattr(item, "completed", False)),
                }
            )
    return rows
