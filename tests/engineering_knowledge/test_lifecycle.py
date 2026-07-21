import unittest

from src.engineering_knowledge.ids import generate_record_id
from src.engineering_knowledge.lifecycle import LifecycleTransitionError, apply_lifecycle_transition, current_lifecycle_status
from src.engineering_knowledge.models import (
    EngineeringKnowledgeRecord,
    ExtractionStatus,
    Provenance,
    RecordType,
    SourceScope,
    VerificationStatus,
)
from src.engineering_knowledge.validation import validate_engineering_knowledge_record


def build_record() -> EngineeringKnowledgeRecord:
    scope = SourceScope(
        paper_id="paper_04",
        source_file="paper_04.pdf",
        page=45,
        section_id="paper_04_section_laser",
        section_name="7.4 Modelling of laser energy",
    )
    return EngineeringKnowledgeRecord(
        record_id=generate_record_id(
            record_type=RecordType.MODEL,
            paper_id=scope.paper_id,
            page=scope.page,
            section_id=scope.section_id,
            name="Gaussian laser heat source",
        ),
        record_type=RecordType.MODEL,
        name="Gaussian laser heat source",
        source_scope=scope,
        provenance=Provenance(
            paper_id="paper_04",
            source_file="paper_04.pdf",
            page=45,
            section_id="paper_04_section_laser",
            section_name="7.4 Modelling of laser energy",
            source_artifact="outputs/codex_synthesized/synthesized_mkg.json",
            extracting_actor="phase3a1_prototype",
            created_at="2026-07-21T12:00:00Z",
        ),
        extraction_status=ExtractionStatus.EXTRACTED,
        verification_status=VerificationStatus.UNVERIFIED,
        created_by="phase3a1_prototype",
        created_at="2026-07-21T12:00:00Z",
    )


class LifecycleTests(unittest.TestCase):
    def test_allowed_lifecycle_transition(self):
        record = build_record()
        updated = apply_lifecycle_transition(
            record,
            new_status="proposed",
            actor="builder_prototype",
            timestamp="2026-07-21T12:05:00Z",
            reason="Evidence reviewed for proposal submission.",
            supporting_evidence_ids=["ev_1"],
        )
        self.assertEqual("proposed", updated.extraction_status.value)
        self.assertEqual(1, len(updated.transition_history))

    def test_prohibited_lifecycle_transition_fails(self):
        record = build_record()
        with self.assertRaises(LifecycleTransitionError):
            apply_lifecycle_transition(
                record,
                new_status="verified",
                actor="verifier_prototype",
                timestamp="2026-07-21T12:05:00Z",
                reason="Skipping review stage should fail.",
            )

    def test_transition_history_is_preserved(self):
        record = build_record()
        proposed = apply_lifecycle_transition(
            record,
            new_status="proposed",
            actor="builder_prototype",
            timestamp="2026-07-21T12:05:00Z",
            reason="Move to proposal.",
        )
        reviewed = apply_lifecycle_transition(
            proposed,
            new_status="under_review",
            actor="controller_prototype",
            timestamp="2026-07-21T12:06:00Z",
            reason="Review started.",
        )
        self.assertEqual(2, len(reviewed.transition_history))
        self.assertEqual("proposed", reviewed.transition_history[0].new_status.value)
        self.assertEqual("under_review", reviewed.transition_history[1].new_status.value)

    def test_verified_status_requires_evidence(self):
        record = build_record()
        record.extraction_status = ExtractionStatus.UNDER_REVIEW
        record.verification_status = VerificationStatus.VERIFIED
        errors = validate_engineering_knowledge_record(record)
        self.assertTrue(any("verified records require supporting evidence" in error for error in errors))

    def test_verified_with_limitations_requires_limitations(self):
        record = build_record()
        record.extraction_status = ExtractionStatus.UNDER_REVIEW
        record.verification_status = VerificationStatus.VERIFIED_WITH_LIMITATIONS
        errors = validate_engineering_knowledge_record(record)
        self.assertTrue(any("verified_with_limitations records require limitations" in error for error in errors))

    def test_contested_requires_rationale(self):
        record = build_record()
        record.extraction_status = ExtractionStatus.UNDER_REVIEW
        record.verification_status = VerificationStatus.CONTESTED
        errors = validate_engineering_knowledge_record(record)
        self.assertTrue(any("contested records require status_rationale" in error for error in errors))

    def test_rejected_requires_rationale(self):
        record = build_record()
        record.extraction_status = ExtractionStatus.UNDER_REVIEW
        record.verification_status = VerificationStatus.REJECTED
        errors = validate_engineering_knowledge_record(record)
        self.assertTrue(any("rejected records require status_rationale" in error for error in errors))

    def test_current_lifecycle_status_uses_verification_status_when_present(self):
        record = build_record()
        record.extraction_status = ExtractionStatus.UNDER_REVIEW
        record.verification_status = VerificationStatus.DEPRECATED
        self.assertEqual("deprecated", current_lifecycle_status(record).value)


if __name__ == "__main__":
    unittest.main()
