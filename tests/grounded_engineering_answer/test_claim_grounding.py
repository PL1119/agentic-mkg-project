import unittest

from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result
from src.grounded_engineering_answer.claim_grounding import validate_grounded_claims

from tests.grounded_engineering_answer.helpers import load_result


class ClaimGroundingTests(unittest.TestCase):
    def test_grounded_claim_requires_valid_bundle_support(self):
        result = load_result("synthetic_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertEqual([], validate_grounded_claims(answer))

    def test_invalid_claim_reference_detected(self):
        result = load_result("synthetic_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        answer["grounded_claims"][0]["evidence_ids"] = ["missing_evidence"]
        errors = validate_grounded_claims(answer)
        self.assertTrue(any("nonexistent evidence id" in error for error in errors))
