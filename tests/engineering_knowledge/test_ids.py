import unittest

from src.engineering_knowledge.ids import (
    generate_evidence_id,
    generate_record_id,
    generate_update_proposal_id,
    generate_verification_id,
)
from src.engineering_knowledge.models import ProposalOperation, RecordType


class EngineeringKnowledgeIdTests(unittest.TestCase):
    def test_record_id_is_repeatable_for_identical_source_data(self):
        left = generate_record_id(
            record_type=RecordType.EQUATION,
            paper_id="paper_03",
            page=3,
            section_id="paper_03_section_model",
            normalized_equation="p_hat(T)=0.54*P_a*exp(...)",
            name="Temperature-dependent recoil pressure",
        )
        right = generate_record_id(
            record_type=RecordType.EQUATION,
            paper_id="paper_03",
            page=3,
            section_id="paper_03_section_model",
            normalized_equation="p_hat(T)=0.54*P_a*exp(...)",
            name="Temperature-dependent recoil pressure",
        )
        self.assertEqual(left, right)

    def test_record_id_changes_when_source_scope_changes(self):
        left = generate_record_id(
            record_type=RecordType.EQUATION,
            paper_id="paper_03",
            page=3,
            section_id="paper_03_section_model",
            normalized_equation="p_hat(T)=0.54*P_a*exp(...)",
            name="Temperature-dependent recoil pressure",
        )
        right = generate_record_id(
            record_type=RecordType.EQUATION,
            paper_id="paper_04",
            page=45,
            section_id="paper_04_section_laser",
            normalized_equation="p_hat(T)=0.54*P_a*exp(...)",
            name="Temperature-dependent recoil pressure",
        )
        self.assertNotEqual(left, right)

    def test_similar_equations_from_different_papers_remain_source_scoped(self):
        left = generate_record_id(
            record_type=RecordType.MODEL,
            paper_id="paper_02",
            page=4,
            section_id="paper_02_section_model",
            normalized_equation="temperature_field=f(power,speed,absorptivity)",
            name="Point moving heat source model",
        )
        right = generate_record_id(
            record_type=RecordType.MODEL,
            paper_id="paper_04",
            page=45,
            section_id="paper_04_section_laser",
            normalized_equation="temperature_field=f(power,speed,absorptivity)",
            name="Point moving heat source model",
        )
        self.assertNotEqual(left, right)

    def test_evidence_id_is_deterministic(self):
        left = generate_evidence_id(
            paper_id="paper_03",
            source_file="paper_03.pdf",
            page=3,
            section_id="paper_03_section_model",
            evidence_text="The recoil pressure term is an exponential function of temperature.",
        )
        right = generate_evidence_id(
            paper_id="paper_03",
            source_file="paper_03.pdf",
            page=3,
            section_id="paper_03_section_model",
            evidence_text="The recoil pressure term is an exponential function of temperature.",
        )
        self.assertEqual(left, right)

    def test_verification_id_is_deterministic(self):
        left = generate_verification_id(
            subject_record_id="ekr_eq_123",
            verifier="prototype_verifier",
            verification_categories=["transcription", "applicability"],
            overall_status="verified_with_limitations",
            findings=["Equation text matches source."],
            evidence=["ev_123"],
        )
        right = generate_verification_id(
            subject_record_id="ekr_eq_123",
            verifier="prototype_verifier",
            verification_categories=["transcription", "applicability"],
            overall_status="verified_with_limitations",
            findings=["Equation text matches source."],
            evidence=["ev_123"],
        )
        self.assertEqual(left, right)

    def test_proposal_id_is_deterministic(self):
        left = generate_update_proposal_id(
            operation=ProposalOperation.ADD_RECORD,
            proposer="builder_prototype",
            proposed_payload={"record_id": "ekr_eq_123"},
            rationale="Add extracted record for review.",
        )
        right = generate_update_proposal_id(
            operation=ProposalOperation.ADD_RECORD,
            proposer="builder_prototype",
            proposed_payload={"record_id": "ekr_eq_123"},
            rationale="Add extracted record for review.",
        )
        self.assertEqual(left, right)


if __name__ == "__main__":
    unittest.main()
