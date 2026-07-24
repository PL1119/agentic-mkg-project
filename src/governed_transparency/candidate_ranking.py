"""Deterministic conservative ranking for pending transparency candidates."""

from __future__ import annotations

import re
from typing import Any


_STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "for",
    "how",
    "i",
    "in",
    "is",
    "it",
    "modeled",
    "model",
    "of",
    "or",
    "pressure",
    "the",
    "this",
    "to",
    "what",
}


def _tokens(text: str) -> list[str]:
    return [token for token in re.findall(r"[a-z0-9_]+", text.lower()) if len(token) > 2 and token not in _STOPWORDS]


def _search_blob(candidate: dict[str, Any]) -> str:
    parts = [
        candidate.get("candidate_name", ""),
        candidate.get("equation_or_model_text", ""),
        candidate.get("purpose", ""),
        candidate.get("physical_meaning", ""),
        " ".join(candidate.get("operating_regimes", [])),
        " ".join(str(item) for item in candidate.get("material_applicability", [])),
        " ".join(candidate.get("missing_information", [])),
        " ".join(candidate.get("blocking_issues", [])),
    ]
    return " ".join(str(part or "") for part in parts).lower()


def rank_pending_candidates(candidates: list[dict[str, Any]], query_text: str) -> list[dict[str, Any]]:
    query_tokens = _tokens(query_text)
    ranked: list[dict[str, Any]] = []
    for item in candidates:
        searchable = _search_blob(item)
        relevance = 0.0
        signals: list[str] = []
        for token in query_tokens:
            if token in searchable:
                relevance += 1.0
                signals.append(f"query token '{token}' matched candidate content")
        if item.get("candidate_name") and str(item["candidate_name"]).lower() in query_text.lower():
            relevance += 2.0
            signals.append("exact candidate-name phrase appears in the query")
        stage_score = 0.0
        if item.get("approval_packet"):
            stage_score += 3.0
            signals.append("real human-approval packet exists")
        if item.get("repair_packet"):
            stage_score += 2.0
            signals.append("evidence-repair packet exists")
        if item.get("candidate_decision"):
            stage_score += 1.5
            signals.append("promotion-readiness assessment exists")
        evidence_score = min(len(item.get("evidence_ids", [])), 5) * 0.2
        if evidence_score:
            signals.append(f"{len(item.get('evidence_ids', []))} evidence IDs are available")
        provenance_score = 0.5 if item.get("paper_id") and item.get("page") is not None else 0.0
        if provenance_score:
            signals.append("paper/page provenance is complete enough for display")
        suitability_score = 0.5 if str(item.get("suitability_assessment", "")).lower().startswith("potential") else 0.0
        if suitability_score:
            signals.append("upstream artifacts suggest potential suitability")
        total_score = relevance + stage_score + evidence_score + provenance_score + suitability_score
        item = dict(item)
        item["ranking_score"] = round(total_score, 4)
        item["ranking_explanation"] = signals
        item["query_relevance_signals"] = [signal for signal in signals if signal.startswith("query token") or "exact candidate-name" in signal]
        ranked.append(item)
    ranked.sort(
        key=lambda item: (
            -float(item.get("ranking_score", 0.0)),
            str(item.get("controller_decision") or ""),
            str(item.get("candidate_name") or ""),
            str(item.get("candidate_id") or ""),
        )
    )
    return ranked
