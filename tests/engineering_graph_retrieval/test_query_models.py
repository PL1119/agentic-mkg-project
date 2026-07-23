import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_graph_retrieval.query_models import generate_query_id, make_engineering_query


class QueryModelTests(unittest.TestCase):
    def test_deterministic_query_id(self):
        left = generate_query_id("Find a pressure equation.", requested_task_type="find_equation", retrieval_mode="ENGINEERING_HYBRID_RULED")
        right = generate_query_id("Find a pressure equation.", requested_task_type="find_equation", retrieval_mode="ENGINEERING_HYBRID_RULED")
        self.assertEqual(left, right)

    def test_query_serialization_round_trip(self):
        query = make_engineering_query("Find a pressure equation.", requested_target_quantities=["pressure"])
        payload = json.loads(json.dumps(model_to_dict(query)))
        self.assertEqual("Find a pressure equation.", payload["natural_language_query"])

    def test_original_query_preserved(self):
        query = make_engineering_query("How can I predict pressure for material X at temperature Y?")
        self.assertEqual("How can I predict pressure for material X at temperature Y?", query.natural_language_query)
