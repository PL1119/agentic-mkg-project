import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_verifier import (
    build_verifier_packets,
    generate_verifier_packet_id,
    inspect_phase3a2_outputs,
    validate_verifier_input_packet_document,
)


class VerifierInputPacketTests(unittest.TestCase):
    def test_deterministic_verifier_input_packet_id(self):
        packet_id_1 = generate_verifier_packet_id(
            source_builder_packet_id="builder_packet_1",
            proposal_id="proposal_1",
            subject_record_id="ekr_1",
        )
        packet_id_2 = generate_verifier_packet_id(
            source_builder_packet_id="builder_packet_1",
            proposal_id="proposal_1",
            subject_record_id="ekr_1",
        )
        self.assertEqual(packet_id_1, packet_id_2)

    def test_packet_serialization_round_trip(self):
        packet = build_verifier_packets()[0]
        document = model_to_dict(packet)
        self.assertEqual([], validate_verifier_input_packet_document(document))
        round_trip = json.loads(json.dumps(document))
        self.assertEqual(document["verifier_packet_id"], round_trip["verifier_packet_id"])

    def test_input_source_selection_prefers_proposal_anchored_join(self):
        audit = inspect_phase3a2_outputs()
        self.assertEqual("proposal_anchored_join", audit["selected_input_unit"])
        self.assertEqual(12, audit["artifact_counts"]["validated_records"])


if __name__ == "__main__":
    unittest.main()
