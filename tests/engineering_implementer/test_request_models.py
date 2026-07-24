import unittest

from src.engineering_implementer.request_models import build_implementer_request, generate_request_id

from tests.engineering_implementer.helpers import load_result


class RequestModelTests(unittest.TestCase):
    def test_request_id_is_deterministic(self):
        result = load_result("real_mode_pressure_equation")
        request_a = build_implementer_request(result["query"]["natural_language_query"], result)
        request_b = build_implementer_request(result["query"]["natural_language_query"], result)
        self.assertEqual(request_a.request_id, request_b.request_id)
        self.assertEqual(
            request_a.request_id,
            generate_request_id(result["query"]["natural_language_query"], result["result_id"], "REAL_GOVERNED"),
        )
