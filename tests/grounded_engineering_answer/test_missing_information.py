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

    def test_find_equation_query_marks_required_inputs_nonblocking(self):
        result = load_result("synthetic_mode_pressure_equation")
        result["query"]["requested_task_type"] = "find_equation"
        result["query"]["implementation_requested"] = False
        result["query"]["known_inputs"] = []
        result["query"]["known_operating_conditions"] = []
        request = build_engineering_answer_request("How is recoil pressure modeled?", result, execution_mode="REAL_GOVERNED")
        items = analyze_missing_information(request, result["support_bundles"][0])
        input_items = [item for item in items if item["name"] != "units"]
        self.assertTrue(input_items)
        self.assertFalse(any(item["blocks_use"] for item in input_items))
