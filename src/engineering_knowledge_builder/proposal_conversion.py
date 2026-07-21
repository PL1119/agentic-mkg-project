"""Convert valid Builder records into non-authoritative UpdateProposal objects."""

from __future__ import annotations

from datetime import datetime, UTC

from src.engineering_knowledge import (
    ProposalOperation,
    ProposalStatus,
    UpdateProposal,
    generate_update_proposal_id,
    model_to_dict,
)

from .constants import BUILDER_VERSION
from .input_packets import BuilderInputPacket
from .parser import ParsedCandidate


def _now_timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def convert_records_to_add_record_proposals(
    candidates: list[ParsedCandidate],
    packet: BuilderInputPacket,
    *,
    raw_output_path: str | Path | None = None,
) -> list[UpdateProposal]:
    proposals: list[UpdateProposal] = []
    for candidate in candidates:
        payload = {
            "record": model_to_dict(candidate.record),
            "source_packet": model_to_dict(packet),
            "builder_identity": BUILDER_VERSION,
            "field_support_annotations": [model_to_dict(item) for item in candidate.field_support_annotations],
            "authoritative": False,
        }
        rationale = (
            f"Add non-authoritative EngineeringKnowledgeRecord proposed from packet {packet.packet_id} "
            "for later review."
        )
        proposal = UpdateProposal(
            proposal_id=generate_update_proposal_id(
                operation=ProposalOperation.ADD_RECORD,
                proposer=BUILDER_VERSION,
                proposed_payload=payload,
                rationale=rationale,
            ),
            operation=ProposalOperation.ADD_RECORD,
            proposer=BUILDER_VERSION,
            rationale=rationale,
            evidence=[item.evidence_id for item in candidate.record.evidence],
            status=ProposalStatus.DRAFT,
            created_at=_now_timestamp(),
            proposed_payload=payload,
        )
        proposals.append(proposal)
    return proposals
