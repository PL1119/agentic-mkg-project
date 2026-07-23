import unittest

from src.engineering_graph_retrieval.query_understanding import parse_engineering_query


class QueryUnderstandingTests(unittest.TestCase):
    def test_deterministic_query_parsing(self):
        left = parse_engineering_query("Find a pressure equation for SYNTHETIC_ALLOY_A at 1200 K.")
        right = parse_engineering_query("Find a pressure equation for SYNTHETIC_ALLOY_A at 1200 K.")
        self.assertEqual(left.query_id, right.query_id)
        self.assertEqual(left.known_materials, right.known_materials)

    def test_no_invented_material_or_conditions(self):
        query = parse_engineering_query("Explain the pressure model.")
        self.assertEqual([], query.known_materials)
        self.assertEqual([], query.known_operating_conditions)
