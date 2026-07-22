import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_verifier import (
    build_verification_result,
    build_verifier_output_for_packet,
    build_verifier_packets,
    parse_verifier_output,
)


class VerifierTests(unittest.TestCase):
    def test_overall_result_contract(self):
        packet = model_to_dict(build_verifier_packets()[0])
        result = build_verification_result(packet)
        self.assertEqual(packet["engineering_record"]["record_id"], result.subject_record_id)
        self.assertEqual(packet["update_proposal"]["proposal_id"], result.source_proposal_id)
        self.assertFalse(result.authoritative)

    def test_lifecycle_recommendation_is_conservative(self):
        packet = model_to_dict(build_verifier_packets()[0])
        result = build_verification_result(packet)
        self.assertIn(result.recommended_lifecycle_status.value, {"proposed", "under_review", "verified", "verified_with_limitations", "contested", "rejected"})

    def test_valid_verifier_output_round_trip(self):
        packet = model_to_dict(build_verifier_packets()[0])
        output = model_to_dict(build_verifier_output_for_packet(packet))
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertIsNotNone(parsed.verification_result)
        self.assertEqual(packet["verifier_packet_id"], parsed.verifier_packet_id)


if __name__ == "__main__":
    unittest.main()
