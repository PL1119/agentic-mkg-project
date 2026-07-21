import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_builder import build_output_for_packet, build_pilot_packets, parse_builder_output


class ParserTests(unittest.TestCase):
    def test_valid_builder_output_parsing(self):
        packet = build_pilot_packets()[0]
        raw = json.dumps(model_to_dict(build_output_for_packet(packet)))
        parsed = parse_builder_output(raw, packet)
        self.assertEqual([], parsed.parser_errors)
        self.assertEqual(1, len(parsed.valid_records))

    def test_malformed_json_rejection(self):
        packet = build_pilot_packets()[0]
        parsed = parse_builder_output("{not-json", packet)
        self.assertTrue(any("malformed JSON" in error for error in parsed.parser_errors))

    def test_missing_provenance_rejection(self):
        packet = build_pilot_packets()[0]
        document = model_to_dict(build_output_for_packet(packet))
        del document["candidate_records"][0]["provenance"]
        parsed = parse_builder_output(json.dumps(document), packet)
        self.assertEqual(0, len(parsed.valid_records))
        self.assertEqual("missing required provenance", parsed.rejected_candidates[0].reason)

    def test_unsupported_verified_status_rejection(self):
        packet = build_pilot_packets()[0]
        document = model_to_dict(build_output_for_packet(packet))
        document["candidate_records"][0]["verification_status"] = "verified"
        parsed = parse_builder_output(json.dumps(document), packet)
        self.assertEqual(0, len(parsed.valid_records))
        self.assertEqual("unsupported verified status", parsed.rejected_candidates[0].reason)

    def test_deterministic_record_id_recomputation(self):
        packet = build_pilot_packets()[0]
        document = model_to_dict(build_output_for_packet(packet))
        document["candidate_records"][0]["record_id"] = "fabricated_record_id"
        parsed = parse_builder_output(json.dumps(document), packet)
        self.assertEqual(1, len(parsed.valid_records))
        self.assertTrue(any("recomputed" in note for note in parsed.valid_records[0].audit_notes))

    def test_invalid_candidate_rejection(self):
        packet = build_pilot_packets()[0]
        document = model_to_dict(build_output_for_packet(packet))
        document["candidate_records"][0]["name"] = ""
        parsed = parse_builder_output(json.dumps(document), packet)
        self.assertEqual(0, len(parsed.valid_records))
        self.assertEqual("validation failed", parsed.rejected_candidates[0].reason)


if __name__ == "__main__":
    unittest.main()
