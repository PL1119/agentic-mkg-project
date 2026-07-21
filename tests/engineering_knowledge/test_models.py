import unittest

from src.engineering_knowledge.ids import generate_evidence_id, generate_record_id, generate_update_proposal_id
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
    UpdateProposal,
    VerificationStatus,
)
from src.engineering_knowledge.serialization import model_to_dict
from src.engineering_knowledge.validation import validate_engineering_knowledge_record, validate_update_proposal


class EngineeringKnowledgeModelTests(unittest.TestCase):
    def _minimum_record(self) -> EngineeringKnowledgeRecord:
        scope = SourceScope(
            paper_id="paper_03",
            source_file="paper_03.pdf",
            page=3,
            section_id="paper_03_section_model",
            section_name="2. Numerical method",
        )
        provenance = Provenance(
            paper_id="paper_03",
            source_file="paper_03.pdf",
            page=3,
            section_id="paper_03_section_model",
            section_name="2. Numerical method",
            source_artifact="outputs/codex_synthesized/synthesized_mkg.json",
            extracting_actor="phase3a1_prototype",
            created_at="2026-07-21T12:00:00Z",
        )
        return EngineeringKnowledgeRecord(
            record_id=generate_record_id(
                record_type=RecordType.EQUATION,
                paper_id=scope.paper_id,
                page=scope.page,
                section_id=scope.section_id,
                normalized_equation="p_hat(T)=0.54*P_a*exp((-H_v*M_m/R)*(1/T-1/T_v))",
                name="Temperature-dependent recoil pressure",
            ),
            record_type=RecordType.EQUATION,
            name="Temperature-dependent recoil pressure",
            source_scope=scope,
            provenance=provenance,
            extraction_status=ExtractionStatus.EXTRACTED,
            verification_status=VerificationStatus.UNVERIFIED,
            created_by="phase3a1_prototype",
            created_at="2026-07-21T12:00:00Z",
            original_equation="\\hat{p}(T)=0.54P_a\\exp[-H_vM_m/R(1/T-1/T_v)]",
            normalized_equation="p_hat(T)=0.54*P_a*exp((-H_v*M_m/R)*(1/T-1/T_v))",
        )

    def test_valid_minimum_record(self):
        record = self._minimum_record()
        self.assertEqual([], validate_engineering_knowledge_record(record))

    def test_valid_rich_record(self):
        record = self._minimum_record()
        evidence = Evidence(
            evidence_id=generate_evidence_id(
                paper_id="paper_03",
                source_file="paper_03.pdf",
                page=3,
                section_id="paper_03_section_model",
                evidence_text="The recoil pressure term is an exponential function of temperature and acts on melt-pool surface particles."
            ),
            paper_id="paper_03",
            source_file="paper_03.pdf",
            page=3,
            section_id="paper_03_section_model",
            section_name="2. Numerical method",
            evidence_text="The recoil pressure term is an exponential function of temperature and acts on melt-pool surface particles.",
            evidence_type=EvidenceType.TEXT,
            direct_quotation=False,
            extraction_agent="codex_extractor",
            evidence_strength=EvidenceStrength.MODERATE,
        )
        record.extraction_status = ExtractionStatus.PROPOSED
        record.target_quantities = ["recoil pressure"]
        record.inputs = [Quantity(name="surface temperature", symbol="T", role="input")]
        record.outputs = [Quantity(name="recoil pressure", role="output")]
        record.assumptions = [Condition(condition_type=ConditionType.ASSUMPTION, description="surface particle exposed to evaporation", evidence=[evidence.evidence_id])]
        record.applicable_materials = ["metal melt"]
        record.evidence = [evidence]
        self.assertEqual([], validate_engineering_knowledge_record(record))

    def test_missing_required_structural_field_fails_schema_validation(self):
        record = model_to_dict(self._minimum_record())
        del record["name"]
        errors = validate_engineering_knowledge_record(record)
        self.assertTrue(any("missing required property 'name'" in error for error in errors))

    def test_invalid_enum_value_fails(self):
        record = model_to_dict(self._minimum_record())
        record["record_type"] = "not_a_record_type"
        errors = validate_engineering_knowledge_record(record)
        self.assertTrue(any("record_type" in error for error in errors))

    def test_valid_update_proposal(self):
        proposal = UpdateProposal(
            proposal_id=generate_update_proposal_id(
                operation=ProposalOperation.ADD_RECORD,
                proposer="builder_prototype",
                proposed_payload={"record_id": self._minimum_record().record_id},
                rationale="Submit extracted record for review.",
            ),
            operation=ProposalOperation.ADD_RECORD,
            proposer="builder_prototype",
            rationale="Submit extracted record for review.",
            evidence=["ev_example"],
            status=ProposalStatus.SUBMITTED,
            created_at="2026-07-21T12:00:00Z",
            proposed_payload={"record_id": self._minimum_record().record_id},
        )
        self.assertEqual([], validate_update_proposal(proposal))

    def test_invalid_proposal_payload_fails(self):
        proposal = UpdateProposal(
            proposal_id=generate_update_proposal_id(
                operation=ProposalOperation.ADD_RELATION,
                proposer="builder_prototype",
                target_record_id="ekr_eq_123",
                rationale="Need relation.",
            ),
            operation=ProposalOperation.ADD_RELATION,
            proposer="builder_prototype",
            rationale="Need relation.",
            evidence=["ev_example"],
            status=ProposalStatus.DRAFT,
            created_at="2026-07-21T12:00:00Z",
            target_record_id="ekr_eq_123",
        )
        errors = validate_update_proposal(proposal)
        self.assertTrue(any("ADD_RELATION requires target_relation" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
