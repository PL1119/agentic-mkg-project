import unittest

from src.grounded_engineering_answer.answer_models import generate_answer_id, generate_claim_id, generate_plan_id


class AnswerModelTests(unittest.TestCase):
    def test_answer_outcome_id_generation(self):
        self.assertEqual(generate_answer_id("r1", "x1", "NO_APPROVED_KNOWLEDGE"), generate_answer_id("r1", "x1", "NO_APPROVED_KNOWLEDGE"))

    def test_claim_id_generation(self):
        self.assertTrue(generate_claim_id("equation_identity", "a", "b", "c", ["bundle"]).startswith("engr_claim_"))

    def test_plan_id_generation(self):
        self.assertTrue(generate_plan_id("model_1", "request_1").startswith("engr_plan_"))
