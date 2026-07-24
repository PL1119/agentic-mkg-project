import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_implementer.parser import parse_implementation_proposal_json
from src.engineering_implementer.serialization import load_implementation_document, write_implementation_document

from tests.engineering_implementer.helpers import load_result
from src.engineering_implementer.implementer import build_proposal_from_retrieval_result


class ParserAndSerializationTests(unittest.TestCase):
    def test_parser_accepts_valid_proposal_json(self):
        result = load_result("synthetic_mode_pressure_equation")
        _, _, renderables = build_proposal_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        proposal = parse_implementation_proposal_json(renderables["proposal"])
        self.assertEqual("SYNTHETIC_EVALUATION_ONLY", proposal["recommendation_state"])

    def test_parser_rejects_invalid_executable_flag(self):
        result = load_result("synthetic_mode_pressure_equation")
        _, _, renderables = build_proposal_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        proposal = json.loads(renderables["proposal"])
        proposal["executable"] = True
        with self.assertRaises(ValueError):
            parse_implementation_proposal_json(json.dumps(proposal))

    def test_round_trip_serialization(self):
        result = load_result("synthetic_mode_compare_models")
        _, _, renderables = build_proposal_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        proposal = json.loads(renderables["proposal"])
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "proposal.json"
            write_implementation_document(proposal, path)
            loaded = load_implementation_document(path)
            self.assertEqual(proposal["proposal_id"], loaded["proposal_id"])
