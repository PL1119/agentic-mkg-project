import copy
import unittest

from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result

from tests.grounded_engineering_answer.helpers import load_result


class AnswerBuilderTests(unittest.TestCase):
    def test_real_empty_graph_produces_no_approved_knowledge(self):
        result = load_result("real_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result)
        self.assertEqual("NO_APPROVED_KNOWLEDGE", answer["outcome"])

    def test_synthetic_mode_clearly_labeled(self):
        result = load_result("synthetic_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertTrue(answer["synthetic_evaluation"])
        self.assertIn("SYNTHETIC EVALUATION", " ".join(answer["warnings"]))

    def test_answer_generation_does_not_mutate_retrieval_result(self):
        result = load_result("synthetic_mode_pressure_equation")
        before = copy.deepcopy(result)
        _ = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertEqual(before, result)

    def test_out_of_domain_abstention(self):
        result = load_result("synthetic_mode_out_of_domain")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertIsNone(answer["selected_model"])

    def test_missing_input_scenario(self):
        result = load_result("synthetic_mode_missing_inputs")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertTrue(answer["missing_information"])

    def test_find_equation_query_allows_qualitative_governed_answer(self):
        result = copy.deepcopy(load_result("synthetic_mode_pressure_equation"))
        result["query"]["natural_language_query"] = "How is recoil pressure modeled?"
        result["query"]["requested_task_type"] = "find_equation"
        result["query"]["implementation_requested"] = False
        result["query"]["known_inputs"] = []
        result["query"]["known_materials"] = []
        result["query"]["known_operating_conditions"] = []
        result["query"]["known_regimes"] = []
        answer = build_answer_from_retrieval_result(result, execution_mode="REAL_GOVERNED")
        self.assertIn(answer["outcome"], {"PARTIAL_ANSWER", "ANSWER_AVAILABLE"})
        self.assertIsNotNone(answer["selected_model"])
        self.assertIsNotNone(answer["equation"])
