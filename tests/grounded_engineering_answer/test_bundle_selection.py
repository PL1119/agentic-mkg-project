import unittest

from src.grounded_engineering_answer.bundle_selection import select_engineering_support_bundles
from src.grounded_engineering_answer.request_models import build_engineering_answer_request

from tests.grounded_engineering_answer.helpers import load_result


class BundleSelectionTests(unittest.TestCase):
    def test_real_empty_graph_produces_no_selection(self):
        result = load_result("real_mode_pressure_equation")
        request = build_engineering_answer_request(result["query"]["natural_language_query"], result)
        selection = select_engineering_support_bundles(request, result)
        self.assertEqual([], selection["selected"])

    def test_incompatible_candidate_cannot_be_recommended(self):
        result = load_result("synthetic_mode_incompatible_material")
        request = build_engineering_answer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION")
        selection = select_engineering_support_bundles(request, result)
        self.assertEqual([], selection["selected"])

    def test_out_of_domain_bundle_not_selected(self):
        result = load_result("synthetic_mode_out_of_domain")
        request = build_engineering_answer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION")
        selection = select_engineering_support_bundles(request, result)
        self.assertEqual([], selection["selected"])
