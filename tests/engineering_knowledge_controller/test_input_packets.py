import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_controller import (
    build_controller_packets,
    generate_controller_packet_id,
    inspect_phase3a3_outputs,
    validate_controller_input_packet_document,
)


class ControllerInputPacketTests(unittest.TestCase):
    def test_deterministic_controller_packet_id(self):
        packet_id_1 = generate_controller_packet_id(
            reviewed_proposal_id="proposal_1",
            verification_result_id="ver_1",
            subject_record_id="ekr_1",
        )
        packet_id_2 = generate_controller_packet_id(
            reviewed_proposal_id="proposal_1",
            verification_result_id="ver_1",
            subject_record_id="ekr_1",
        )
        self.assertEqual(packet_id_1, packet_id_2)

    def test_packet_serialization_round_trip(self):
        packet = build_controller_packets()[0]
        document = model_to_dict(packet)
        self.assertEqual([], validate_controller_input_packet_document(document))
        round_trip = json.loads(json.dumps(document))
        self.assertEqual(document["controller_packet_id"], round_trip["controller_packet_id"])

    def test_input_source_selection_uses_reviewed_proposals(self):
        audit = inspect_phase3a3_outputs()
        self.assertEqual("reviewed_proposal_plus_verification_result", audit["selected_input_unit"])
        self.assertEqual(12, audit["artifact_counts"]["reviewed_proposals"])


if __name__ == "__main__":
    unittest.main()
