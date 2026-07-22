"""Generate reviewed non-authoritative proposal copies for Phase 3A3."""

from __future__ import annotations

from src.engineering_knowledge import generate_update_proposal_id, model_to_dict

from .output_models import EngineeringKnowledgeVerificationResult, ReviewedProposal


def build_reviewed_proposal(packet: dict, verification_result: EngineeringKnowledgeVerificationResult) -> ReviewedProposal:
    original_proposal = packet["update_proposal"]
    recommendation = verification_result.recommended_lifecycle_status.value
    return ReviewedProposal(
        proposal_id=generate_update_proposal_id(
            operation="UPDATE_RECORD",
            proposer=verification_result.verifier_identity,
            target_record_id=verification_result.subject_record_id,
            proposed_payload={
                "verification_result_id": verification_result.verification_id,
                "review_status": "reviewed_non_authoritative",
            },
            rationale=f"Non-authoritative review for {original_proposal.get('proposal_id')}",
        ),
        original_proposal_id=str(original_proposal.get("proposal_id", "")),
        subject_record_id=verification_result.subject_record_id,
        source_builder_packet_id=packet["source_builder_packet_id"],
        verification_result_id=verification_result.verification_id,
        verifier_recommendation=recommendation,
        requested_revisions=list(verification_result.requested_revisions),
        limitations=list(verification_result.limitations),
        evidence_references=list(verification_result.evidence),
        original_proposal=model_to_dict(original_proposal),
    )
