import unittest

from src.engineering_knowledge.ids import generate_evidence_id, generate_record_id, generate_update_proposal_id, generate_verification_id
from src.engineering_knowledge.models import (
    Condition,
    ConditionType,
    EngineeringKnowledgeRecord,
    Evidence,
    EvidenceStrength,
    EvidenceType,
    ExtractionStatus,
    ProposalOperation,
    ProposalStatus,
    Provenance,
    Quantity,
    RecordType,
    SourceScope,
    UnitDefinition,
    UpdateProposal,
    ValidityRange,
    VerificationResult,
    VerificationStatus,
)
from src.engineering_knowledge.serialization import model_to_dict
from src.engineering_knowledge.validation import (
    validate_engineering_knowledge_record,
    validate_json_document,
    validate_update_proposal,
    validate_verification_result,
)


def build_verified_record() -> EngineeringKnowledgeRecord:
    scope = SourceScope(
        paper_id="paper_03",
        source_file="paper_03.pdf",
        page=3,
        section_id="paper_03_section_model",
        section_name="2. Numerical method",
    )
    evidence = Evidence(
        evidence_id=generate_evidence_id(
            paper_id="paper_03",
            source_file="paper_03.pdf",
            page=3,
            section_id="paper_03_section_model",
            evidence_text="An additional force per unit mass associated with recoil pressure is included in the momentum equation.",
        ),
        paper_id="paper_03",
        source_file="paper_03.pdf",
        page=3,
        section_id="paper_03_section_model",
        section_name="2. Numerical method",
        evidence_text="An additional force per unit mass associated with recoil pressure is included in the momentum equation.",
        evidence_type=EvidenceType.TEXT,
        direct_quotation=False,
        extraction_agent="codex_extractor",
        verification_agent="prototype_verifier",
        evidence_strength=EvidenceStrength.STRONG,
    )
    return EngineeringKnowledgeRecord(
        record_id=generate_record_id(
            record_type=RecordType.MODEL,
            paper_id=scope.paper_id,
            page=scope.page,
            section_id=scope.section_id,
            name="Evaporation recoil force",
        ),
        record_type=RecordType.MODEL,
        name="Evaporation recoil force",
        source_scope=scope,
        provenance=Provenance(
            paper_id="paper_03",
            source_file="paper_03.pdf",
            page=3,
            section_id="paper_03_section_model",
            section_name="2. Numerical method",
            source_artifact="outputs/codex_synthesized/synthesized_mkg.json",
            extracting_actor="phase3a1_prototype",
            created_at="2026-07-21T12:00:00Z",
        ),
        extraction_status=ExtractionStatus.UNDER_REVIEW,
        verification_status=VerificationStatus.VERIFIED_WITH_LIMITATIONS,
        created_by="phase3a1_prototype",
        created_at="2026-07-21T12:00:00Z",
        target_quantities=["Evaporation recoil force"],
        inputs=[Quantity(name="surface temperature", role="input")],
        outputs=[Quantity(name="Evaporation recoil force", role="output")],
        evidence=[evidence],
        evidence_strength=EvidenceStrength.STRONG,
        limitations=["Units are not yet normalized in this prototype record."],
        status_rationale="Evidence is strong, but some engineering metadata remains incomplete.",
    )


class ValidationTests(unittest.TestCase):
    def test_valid_range(self):
        record = build_verified_record()
        record.validity_ranges = [
            ValidityRange(
                quantity="surface temperature",
                lower_bound=300.0,
                upper_bound=3500.0,
                unit=UnitDefinition(unit_text="K"),
                source_evidence=[record.evidence[0].evidence_id],
            )
        ]
        self.assertEqual([], validate_engineering_knowledge_record(record))

    def test_invalid_reversed_range(self):
        record = build_verified_record()
        record.validity_ranges = [
            ValidityRange(quantity="surface temperature", lower_bound=3500.0, upper_bound=300.0)
        ]
        errors = validate_engineering_knowledge_record(record)
        self.assertTrue(any("lower_bound must not exceed upper_bound" in error for error in errors))

    def test_json_schema_validation(self):
        record = build_verified_record()
        errors = validate_json_document(model_to_dict(record), "engineering_knowledge_record.schema.json")
        self.assertEqual([], errors)

    def test_verification_result_validation(self):
        result = VerificationResult(
            verification_id=generate_verification_id(
                subject_record_id="ekr_model_123",
                verifier="prototype_verifier",
                verification_categories=["transcription", "applicability"],
                overall_status="verified_with_limitations",
                findings=["Source equation text matches artifact."],
                evidence=["ev_123"],
            ),
            subject_record_id="ekr_model_123",
            verifier="prototype_verifier",
            verification_categories=["transcription", "applicability"],
            overall_status=VerificationStatus.VERIFIED_WITH_LIMITATIONS,
            findings=["Source equation text matches artifact."],
            limitations=["Need manual unit normalization later."],
            evidence=["ev_123"],
            timestamp="2026-07-21T12:10:00Z",
            rationale="Strong source support with incomplete normalized units.",
        )
        self.assertEqual([], validate_verification_result(result))

    def test_update_proposal_does_not_modify_graph(self):
        proposal = UpdateProposal(
            proposal_id=generate_update_proposal_id(
                operation=ProposalOperation.CONTEST_RECORD,
                proposer="verifier_prototype",
                target_record_id="ekr_model_123",
                rationale="Applicability claim needs review.",
            ),
            operation=ProposalOperation.CONTEST_RECORD,
            proposer="verifier_prototype",
            target_record_id="ekr_model_123",
            rationale="Applicability claim needs review.",
            evidence=["ev_123"],
            status=ProposalStatus.SUBMITTED,
            created_at="2026-07-21T12:11:00Z",
        )
        self.assertEqual([], validate_update_proposal(proposal))

    def test_invalid_verification_result_requires_rationale_for_rejection(self):
        result = VerificationResult(
            verification_id=generate_verification_id(
                subject_record_id="ekr_model_123",
                verifier="prototype_verifier",
                verification_categories=["transcription"],
                overall_status="rejected",
                findings=["Evidence mismatch."],
                evidence=["ev_123"],
            ),
            subject_record_id="ekr_model_123",
            verifier="prototype_verifier",
            verification_categories=["transcription"],
            overall_status=VerificationStatus.REJECTED,
            findings=["Evidence mismatch."],
            evidence=["ev_123"],
            limitations=[],
            timestamp="2026-07-21T12:12:00Z",
        )
        errors = validate_verification_result(result)
        self.assertTrue(any("rejected verification results require rationale" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
