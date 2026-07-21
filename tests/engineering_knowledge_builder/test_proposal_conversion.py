import json
import unittest

from src.engineering_knowledge import model_to_dict, validate_update_proposal
from src.engineering_knowledge_builder import (
    build_output_for_packet,
    build_pilot_packets,
    convert_records_to_add_record_proposals,
    parse_builder_output,
)


class ProposalConversionTests(unittest.TestCase):
    def test_valid_add_record_proposal_conversion(self):
        packet = build_pilot_packets()[0]
        parsed = parse_builder_output(json.dumps(model_to_dict(build_output_for_packet(packet))), packet)
        proposals = convert_records_to_add_record_proposals(parsed.valid_records, packet)
        self.assertEqual(1, len(proposals))
        self.assertEqual("ADD_RECORD", proposals[0].operation.value)
        self.assertEqual([], validate_update_proposal(proposals[0]))

    def test_proposal_remains_non_authoritative(self):
        packet = build_pilot_packets()[0]
        parsed = parse_builder_output(json.dumps(model_to_dict(build_output_for_packet(packet))), packet)
        proposal = convert_records_to_add_record_proposals(parsed.valid_records, packet)[0]
        payload = proposal.proposed_payload or {}
        self.assertFalse(payload["authoritative"])
        self.assertEqual(packet.packet_id, payload["source_packet"]["packet_id"])


if __name__ == "__main__":
    unittest.main()
