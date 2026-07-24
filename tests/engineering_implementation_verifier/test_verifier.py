import copy
import unittest
from pathlib import Path

from src.engineering_implementation_verifier.input_packets import build_verification_packet_from_paths
from src.engineering_implementation_verifier.revision_requests import build_revision_request
from src.engineering_implementation_verifier.verifier import build_verification_result
from src.engineering_implementation_verifier.validation import validate_revision_request, validate_verification_result


class VerifierTests(unittest.TestCase):
    def test_real_mode_preserves_abstention(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/real_evaluation/proposals/real_mode_pressure_equation_proposal.json")
        )
        result = build_verification_result(packet)
        self.assertEqual("INSUFFICIENT_EVIDENCE", result["overall_status"])
        self.assertEqual("INSUFFICIENT_INFORMATION", result["suitability_status"])
        self.assertEqual([], validate_verification_result(result))

    def test_exact_equation_preservation_is_supported_when_available(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_pressure_equation_proposal.json")
        )
        result = build_verification_result(packet)
        texts = [item["text"] for item in result["supported_claims"]]
        self.assertTrue(any("exact equation text" in text.lower() for text in texts))

    def test_result_is_deterministic_for_same_packet(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_required_inputs_proposal.json")
        )
        result_a = build_verification_result(packet)
        result_b = build_verification_result(copy.deepcopy(packet))
        self.assertEqual(result_a["verification_result_id"], result_b["verification_result_id"])
        self.assertEqual(result_a["deterministic_signature"], result_b["deterministic_signature"])

    def test_revision_request_generated_for_revisional_result(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_required_inputs_proposal.json")
        )
        result = build_verification_result(packet)
        revision = build_revision_request(result)
        self.assertEqual(result["implementation_proposal_id"], revision["source_implementation_proposal_id"])
        self.assertEqual([], validate_revision_request(revision))

    def test_measurement_request_without_measurement_evidence_is_rejected(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_pressure_equation_proposal.json")
        )
        packet = copy.deepcopy(packet)
        packet["implementation_proposal"]["interpreted_intent"]["measurement_requested"] = True
        result = build_verification_result(packet)
        self.assertEqual("NOT_SUITABLE", result["suitability_status"])

    def test_verifier_does_not_mutate_packet(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_pressure_equation_proposal.json")
        )
        before = copy.deepcopy(packet)
        _ = build_verification_result(packet)
        self.assertEqual(before, packet)
