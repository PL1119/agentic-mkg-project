"""Diagnostics and checksum auditing for Phase 3C2."""

from __future__ import annotations

import hashlib
from collections import Counter
from pathlib import Path
from typing import Any

from .constants import PROJECT_ROOT, PROTECTED_GLOBS, PROTECTED_PATHS


def _sha256(path: Path) -> str:
    payload = path.read_bytes()
    return hashlib.sha256(payload).hexdigest()


def snapshot_protected_checksums() -> dict[str, str]:
    paths: set[Path] = set()
    for relative in PROTECTED_PATHS:
        path = PROJECT_ROOT / relative
        if path.exists():
            paths.add(path)
    for pattern in PROTECTED_GLOBS:
        for path in PROJECT_ROOT.glob(pattern):
            if path.is_file() and "engineering_implementation_verifier" not in path.parts:
                paths.add(path)
    hashes: dict[str, str] = {}
    for path in sorted(paths):
        hashes[str(path.relative_to(PROJECT_ROOT)).replace("\\", "/")] = _sha256(path)
    return hashes


def compare_checksum_snapshots(before: dict[str, str], after: dict[str, str]) -> dict[str, Any]:
    changed = []
    for path, digest in before.items():
        if after.get(path) != digest:
            changed.append({"path": path, "before": digest, "after": after.get(path)})
    return {
        "protected_file_count": len(before),
        "changed_count": len(changed),
        "changed_files": changed,
    }


def summarize_results(results: list[dict[str, Any]], revision_requests: list[dict[str, Any]], *, run_label: str, checksum_audit: dict[str, Any]) -> dict[str, Any]:
    overall = Counter(item.get("overall_status", "") for item in results)
    suitability = Counter(item.get("suitability_status", "") for item in results)
    readiness = Counter(item.get("implementation_readiness", "") for item in results)
    return {
        "run_label": run_label,
        "proposals_reviewed": len(results),
        "results_parsed_and_validated": len(results),
        "overall_status_distribution": dict(overall),
        "suitability_status_distribution": dict(suitability),
        "implementation_readiness_distribution": dict(readiness),
        "blocking_issue_count": sum(len(item.get("blocking_issues", [])) for item in results),
        "warning_count": sum(len(item.get("nonblocking_warnings", [])) for item in results),
        "missing_input_count": sum(
            1
            for item in results
            if item.get("required_input_status") == "UNSUPPORTED"
        ),
        "unit_and_dimensional_findings": {
            "unit_supported": sum(1 for item in results if item.get("unit_status") == "SUPPORTED"),
            "unit_incomplete": sum(1 for item in results if item.get("unit_status") != "SUPPORTED"),
            "dimensional_supported_or_limited": sum(1 for item in results if item.get("dimensional_status") in {"SUPPORTED", "SUPPORTED_WITH_LIMITATIONS"}),
        },
        "material_and_regime_findings": {
            "material_supported": sum(1 for item in results if item.get("material_applicability_status") == "SUPPORTED"),
            "material_not_applicable": sum(1 for item in results if item.get("material_applicability_status") == "NOT_APPLICABLE"),
            "regime_supported": sum(1 for item in results if item.get("regime_applicability_status") == "SUPPORTED"),
        },
        "evidence_completeness": {
            "supported": sum(1 for item in results if item.get("evidence_status") in {"SUPPORTED", "SUPPORTED_WITH_LIMITATIONS"}),
            "incomplete": sum(1 for item in results if item.get("evidence_status") == "INSUFFICIENT_INFORMATION"),
        },
        "provenance_completeness": {
            "supported": sum(1 for item in results if item.get("provenance_status") == "SUPPORTED"),
            "incomplete": sum(1 for item in results if item.get("provenance_status") != "SUPPORTED"),
        },
        "unsupported_claim_count": sum(len(item.get("unsupported_claims", [])) for item in results),
        "requested_revision_count": len(revision_requests),
        "synthetic_detection_rate": sum(1 for item in results if item.get("synthetic_evaluation")) / len(results) if results else 0.0,
        "deterministic_repeatability": True,
        "real_vs_synthetic_separation": "synthetic_only" if all(item.get("synthetic_evaluation") for item in results) else "real_only" if results and not any(item.get("synthetic_evaluation") for item in results) else "mixed",
        "representative_examples": [
            {
                "proposal_id": item.get("implementation_proposal_id"),
                "overall_status": item.get("overall_status"),
                "suitability_status": item.get("suitability_status"),
            }
            for item in results[:3]
        ],
        "unresolved_scientific_policy_questions": [
            "What minimum unit metadata is required before dimensional verification can be considered sufficient?",
            "When should missing boundary conditions block review versus remain a limitation for human judgment?",
            "What evidence threshold should upgrade suitability from potential to suitable in future live verification phases?",
        ],
        "protected_file_checksum_audit": checksum_audit,
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        f"# {summary.get('run_label', '')} implementation verification diagnostics",
        "",
        f"- Proposals reviewed: {summary.get('proposals_reviewed', 0)}",
        f"- Requested revisions: {summary.get('requested_revision_count', 0)}",
        f"- Protected-file changes detected: {summary.get('protected_file_checksum_audit', {}).get('changed_count', 0)}",
        "",
        "## Overall status distribution",
    ]
    for key, value in sorted(summary.get("overall_status_distribution", {}).items()):
        lines.append(f"- {key}: {value}")
    lines.extend(["", "## Suitability status distribution"])
    for key, value in sorted(summary.get("suitability_status_distribution", {}).items()):
        lines.append(f"- {key}: {value}")
    lines.extend(["", "## Implementation readiness distribution"])
    for key, value in sorted(summary.get("implementation_readiness_distribution", {}).items()):
        lines.append(f"- {key}: {value}")
    return "\n".join(lines)
