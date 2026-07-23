import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.grounded_engineering_answer.request_models import build_engineering_answer_request, generate_request_id

from tests.grounded_engineering_answer.helpers import load_result


class RequestModelTests(unittest.TestCase):
    def test_deterministic_answer_request_id(self):
        result = load_result("real_mode_pressure_equation")
        left = generate_request_id("Find a pressure equation for SYNTHETIC_ALLOY_A.", result["result_id"], "engineering_answer", "REAL_GOVERNED")
        right = generate_request_id("Find a pressure equation for SYNTHETIC_ALLOY_A.", result["result_id"], "engineering_answer", "REAL_GOVERNED")
        self.assertEqual(left, right)

    def test_request_serialization_round_trip(self):
        result = load_result("real_mode_pressure_equation")
        request = build_engineering_answer_request("Find a pressure equation for SYNTHETIC_ALLOY_A.", result)
        payload = json.loads(json.dumps(model_to_dict(request)))
        self.assertEqual(request.original_user_query, payload["original_user_query"])

    def test_original_query_preserved(self):
        result = load_result("real_mode_pressure_equation")
        request = build_engineering_answer_request("Find a pressure equation for SYNTHETIC_ALLOY_A.", result)
        self.assertEqual("Find a pressure equation for SYNTHETIC_ALLOY_A.", request.original_user_query)
