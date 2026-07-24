import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_implementation_verifier.parser import parse_revision_request_json, parse_verification_result_json
from src.engineering_implementation_verifier.serialization import load_verification_document, write_verification_document
from src.engineering_implementation_verifier.input_packets import build_verification_packet_from_paths
from src.engineering_implementation_verifier.revision_requests import build_revision_request
from src.engineering_implementation_verifier.verifier import build_verification_result


class ParserAndSerializationTests(unittest.TestCase):
    def test_verification_result_round_trip(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/real_evaluation/proposals/real_mode_pressure_equation_proposal.json")
        )
        result = build_verification_result(packet)
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "result.json"
            write_verification_document(result, path)
            loaded = load_verification_document(path)
            self.assertEqual(result["verification_result_id"], loaded["verification_result_id"])

    def test_parser_rejects_authoritative_result(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/real_evaluation/proposals/real_mode_pressure_equation_proposal.json")
        )
        result = build_verification_result(packet)
        result["authoritative"] = True
        with self.assertRaises(ValueError):
            parse_verification_result_json(json.dumps(result))

    def test_revision_request_parser_accepts_valid_json(self):
        packet = build_verification_packet_from_paths(
            Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_required_inputs_proposal.json")
        )
        revision = build_revision_request(build_verification_result(packet))
        parsed = parse_revision_request_json(json.dumps(revision))
        self.assertEqual(revision["revision_request_id"], parsed["revision_request_id"])
