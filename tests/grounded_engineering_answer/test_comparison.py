import hashlib
import unittest
from pathlib import Path

from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result
from src.grounded_engineering_answer.comparison import compare_with_legacy_answer
from src.grounded_engineering_answer.request_models import build_engineering_answer_request

from tests.grounded_engineering_answer.helpers import load_result


class ComparisonTests(unittest.TestCase):
    def test_comparison_does_not_mutate_legacy_answer_artifact(self):
        target = Path("outputs/answers/how_is_recoil_pressure_modeled_answer.json")
        before = hashlib.sha256(target.read_bytes()).hexdigest()
        result = load_result("synthetic_mode_pressure_equation")
        request = build_engineering_answer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION", comparison_requested=True)
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        _ = compare_with_legacy_answer(request, answer, result)
        after = hashlib.sha256(target.read_bytes()).hexdigest()
        self.assertEqual(before, after)

    def test_comparison_contract(self):
        result = load_result("synthetic_mode_pressure_equation")
        request = build_engineering_answer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION", comparison_requested=True)
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        comparison = compare_with_legacy_answer(request, answer, result)
        self.assertIn("engineering_outcome", comparison)
