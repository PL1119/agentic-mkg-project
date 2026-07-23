import copy
import unittest

from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result

from tests.grounded_engineering_answer.helpers import load_result


class LimitationPropagationTests(unittest.TestCase):
    def test_approved_limitations_reach_grounded_answer(self):
        result = load_result("synthetic_mode_pressure_equation")
        result = copy.deepcopy(result)
        bundle = result["support_bundles"][0]
        bundle["approved_limitations"] = ["Applicability remains bounded to the reviewed operating regime."]
        bundle["required_warnings"] = ["Units remain incomplete in the approved record."]
        bundle["warnings"] = list(dict.fromkeys(bundle.get("warnings", []) + bundle["required_warnings"]))

        answer = build_answer_from_retrieval_result(result, execution_mode="REAL_GOVERNED")

        self.assertIn(bundle["approved_limitations"][0], answer["limitations"])
        self.assertIn(bundle["required_warnings"][0], answer["limitations"])
