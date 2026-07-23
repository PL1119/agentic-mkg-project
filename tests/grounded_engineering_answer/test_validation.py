import unittest

from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result
from src.grounded_engineering_answer.validation import (
    validate_grounded_claim_document,
    validate_grounded_engineering_answer_document,
    validate_implementation_plan_document,
)

from tests.grounded_engineering_answer.helpers import load_result


class ValidationTests(unittest.TestCase):
    def test_answer_document_validation(self):
        result = load_result("synthetic_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertEqual([], validate_grounded_engineering_answer_document(answer))

    def test_claim_document_validation(self):
        result = load_result("synthetic_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertEqual([], validate_grounded_claim_document(answer["grounded_claims"][0]))

    def test_implementation_plan_validation(self):
        result = load_result("synthetic_mode_implementation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertEqual([], validate_implementation_plan_document(answer["implementation_plan"]))
