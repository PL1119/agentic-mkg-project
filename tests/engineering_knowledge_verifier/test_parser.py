import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_verifier import build_verifier_output_for_packet, build_verifier_packets, parse_verifier_output


class ParserTests(unittest.TestCase):
    def _base_packet_and_output(self):
        packet = model_to_dict(build_verifier_packets()[0])
        output = model_to_dict(build_verifier_output_for_packet(packet))
        return packet, output

    def test_valid_verifier_output_parsing(self):
        packet, output = self._base_packet_and_output()
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertEqual([], parsed.parser_errors)
        self.assertIsNotNone(parsed.verification_result)

    def test_malformed_json_rejection(self):
        packet = model_to_dict(build_verifier_packets()[0])
        parsed = parse_verifier_output("{bad-json", packet, raw_output_path="raw.json")
        self.assertTrue(any("malformed JSON" in error for error in parsed.parser_errors))
        self.assertEqual("raw.json", parsed.raw_output_path)

    def test_missing_provenance_rejection(self):
        packet, output = self._base_packet_and_output()
        del output["verification_result"]["source_proposal_id"]
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertTrue(parsed.parser_errors)

    def test_unsupported_authoritative_output_rejection(self):
        packet, output = self._base_packet_and_output()
        output["authoritative"] = True
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertTrue(any("non-authoritative" in error for error in parsed.parser_errors))

    def test_evidence_id_validation(self):
        packet, output = self._base_packet_and_output()
        output["verification_result"]["evidence"] = ["ev_missing"]
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertTrue(any("unknown evidence ids" in error for error in parsed.parser_errors))

    def test_verified_recommendation_requires_adequate_evidence(self):
        packet, output = self._base_packet_and_output()
        output["verification_result"]["overall_status"] = "verified"
        output["verification_result"]["recommended_lifecycle_status"] = "verified"
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertTrue(any("verified recommendation requires" in error for error in parsed.parser_errors))

    def test_verified_with_limitations_requires_limitations(self):
        packet, output = self._base_packet_and_output()
        output["verification_result"]["overall_status"] = "verified_with_limitations"
        output["verification_result"]["limitations"] = []
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertTrue(any("verified_with_limitations requires limitations" in error for error in parsed.parser_errors))

    def test_contradicted_major_claim_requires_contested_or_rejected(self):
        packet, output = self._base_packet_and_output()
        output["verification_result"]["category_results"][0]["status"] = "contradicted"
        output["verification_result"]["category_results"][0]["severity"] = "major"
        output["verification_result"]["recommended_lifecycle_status"] = "under_review"
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertTrue(any("contradicted major claims" in error for error in parsed.parser_errors))

    def test_incomplete_evidence_recommends_under_review(self):
        packet, output = self._base_packet_and_output()
        output["verification_result"]["recommended_lifecycle_status"] = "verified"
        for item in output["verification_result"]["category_results"]:
            if item["status"] == "insufficient_information":
                break
        parsed = parse_verifier_output(json.dumps(output), packet)
        self.assertTrue(any("incomplete evidence" in error for error in parsed.parser_errors))


if __name__ == "__main__":
    unittest.main()
