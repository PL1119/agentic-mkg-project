import unittest

from src.grounded_engineering_answer.missing_information import analyze_missing_information
from src.grounded_engineering_answer.request_models import build_engineering_answer_request

from tests.grounded_engineering_answer.helpers import load_result


class MissingInformationTests(unittest.TestCase):
    def test_missing_input_detection(self):
        result = load_result("synthetic_mode_missing_inputs")
        request = build_engineering_answer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION")
        items = analyze_missing_information(request, result["support_bundles"][0])
        self.assertTrue(items)

    def test_no_invented_default_values(self):
        result = load_result("synthetic_mode_missing_inputs")
        request = build_engineering_answer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION")
        items = analyze_missing_information(request, result["support_bundles"][0])
        self.assertFalse(any("default" in json_item.get("reason_required", "").lower() for json_item in items))
