"""Missing-information analysis for grounded engineering answers."""

from __future__ import annotations


def _required_inputs_block_use(request) -> bool:
    query = request.engineering_query
    task_type = query.get("requested_task_type", "")
    if request.implementation_requested or request.requested_answer_type == "implementation_guidance":
        return True
    if task_type in {"retrieve_implementation", "identify_missing_inputs", "determine_applicability"}:
        return True
    if query.get("known_inputs") or query.get("known_operating_conditions"):
        return True
    return False


def analyze_missing_information(request, bundle: dict) -> list[dict]:
    query = request.engineering_query
    score_breakdown = bundle.get("score_breakdown", {})
    matched_inputs = set(score_breakdown.get("matched_fields", {}).get("inputs", []))
    known_inputs = set(query.get("known_inputs", []))
    known_conditions = query.get("known_operating_conditions", [])
    blocks_use_for_inputs = _required_inputs_block_use(request)
    items: list[dict] = []

    for item in bundle.get("required_inputs", []):
        name = item.get("label") or item.get("name") or item.get("symbol") or "unknown input"
        if name in matched_inputs or name in known_inputs:
            continue
        items.append(
            {
                "name": name,
                "reason_required": f"Required to evaluate {bundle.get('candidate_name')}.",
                "source_model": bundle.get("candidate_name"),
                "graph_basis": item.get("node_id"),
                "blocks_use": blocks_use_for_inputs,
                "user_suppliable": True,
                "requires_external_source": False,
                "suggested_follow_up_question": f"Can you provide the value or definition for {name}?",
            }
        )

    if not bundle.get("units"):
        items.append(
            {
                "name": "units",
                "reason_required": "No explicit units were preserved for one or more relevant quantities.",
                "source_model": bundle.get("candidate_name"),
                "graph_basis": bundle.get("candidate_node_id"),
                "blocks_use": False,
                "user_suppliable": False,
                "requires_external_source": True,
                "suggested_follow_up_question": "Which source-confirmed units should be used for the required inputs and outputs?",
            }
        )
    if not known_conditions and not bundle.get("validity_ranges"):
        items.append(
            {
                "name": "operating conditions",
                "reason_required": "Applicability to specific operating conditions remains incomplete.",
                "source_model": bundle.get("candidate_name"),
                "graph_basis": bundle.get("candidate_node_id"),
                "blocks_use": False,
                "user_suppliable": True,
                "requires_external_source": False,
                "suggested_follow_up_question": "What temperature or operating conditions should this model be assessed against?",
            }
        )
    for raw in bundle.get("missing_information", []):
        items.append(
            {
                "name": raw.split(":", 1)[0].lower(),
                "reason_required": raw,
                "source_model": bundle.get("candidate_name"),
                "graph_basis": bundle.get("candidate_node_id"),
                "blocks_use": False,
                "user_suppliable": False,
                "requires_external_source": True,
                "suggested_follow_up_question": f"What additional source-backed information is available for {raw.split(':', 1)[0].lower()}?",
            }
        )
    deduped = []
    seen = set()
    for item in items:
        key = (item["name"], item["source_model"])
        if key in seen:
            continue
        seen.add(key)
        deduped.append(item)
    return deduped
