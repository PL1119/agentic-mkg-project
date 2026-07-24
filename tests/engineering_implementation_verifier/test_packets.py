import unittest
from pathlib import Path

from src.engineering_implementation_verifier.input_packets import build_verification_packet_from_paths
from src.engineering_implementation_verifier.validation import validate_verification_packet


class PacketTests(unittest.TestCase):
    def test_real_packet_builds_and_validates(self):
        path = Path("outputs/engineering_implementer/real_evaluation/proposals/real_mode_pressure_equation_proposal.json")
        packet = build_verification_packet_from_paths(path)
        self.assertEqual("REAL_GOVERNED", packet["execution_mode"])
        self.assertEqual([], validate_verification_packet(packet))

    def test_synthetic_packet_preserves_traceability(self):
        path = Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_pressure_equation_proposal.json")
        packet = build_verification_packet_from_paths(path)
        self.assertTrue(packet["synthetic_evaluation"])
        self.assertTrue(packet["implementation_proposal"]["proposal_id"].startswith("engr_impl_"))
        self.assertIn("synthetic_mode_pressure_equation.json", packet["source_artifacts"]["retrieval_result_path"])
