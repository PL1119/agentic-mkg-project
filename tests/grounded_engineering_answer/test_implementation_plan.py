import unittest

from src.grounded_engineering_answer.implementation_plan import build_engineering_implementation_plan
from src.grounded_engineering_answer.request_models import build_engineering_answer_request

from tests.grounded_engineering_answer.helpers import load_result


class ImplementationPlanTests(unittest.TestCase):
    def test_implementation_plan_is_non_executable(self):
        result = load_result("synthetic_mode_implementation")
        request = build_engineering_answer_request(
            result["query"]["natural_language_query"],
            result,
            execution_mode="SYNTHETIC_EVALUATION",
            requested_answer_type="implementation_guidance",
            implementation_requested=True,
        )
        plan = build_engineering_implementation_plan(request, result["support_bundles"][0], [])
        self.assertFalse(plan.executable)

    def test_implementation_steps_preserve_order(self):
        result = load_result("synthetic_mode_implementation")
        request = build_engineering_answer_request(
            result["query"]["natural_language_query"],
            result,
            execution_mode="SYNTHETIC_EVALUATION",
            requested_answer_type="implementation_guidance",
            implementation_requested=True,
        )
        plan = build_engineering_implementation_plan(request, result["support_bundles"][0], [])
        orders = [step["order"] for step in plan.ordered_steps]
        self.assertEqual(sorted(orders), orders)
