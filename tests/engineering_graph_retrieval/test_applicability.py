import unittest
from types import SimpleNamespace

from src.engineering_graph_retrieval.applicability import evaluate_candidate_applicability
from src.engineering_graph_retrieval.indexing import EngineeringCandidateRecord


class ApplicabilityTests(unittest.TestCase):
    def test_missing_evidence_yields_insufficient_information(self):
        query = SimpleNamespace(known_materials=["SYNTHETIC_ALLOY_A"], known_operating_conditions=[], known_regimes=[])
        candidate = EngineeringCandidateRecord(
            candidate_node_id="n1",
            candidate_record_id="r1",
            candidate_name="Model",
            equation=None,
            normalized_equation=None,
            model_family=None,
            purpose=None,
            physical_meaning=None,
        )
        result = evaluate_candidate_applicability(query, candidate)
        self.assertEqual("insufficient_information", result.classification)

    def test_explicit_invalidity_disqualifies_candidate(self):
        query = SimpleNamespace(known_materials=[], known_operating_conditions=[], known_regimes=["keyhole"])
        candidate = EngineeringCandidateRecord(
            candidate_node_id="n1",
            candidate_record_id="r1",
            candidate_name="Model",
            equation=None,
            normalized_equation=None,
            model_family=None,
            purpose=None,
            physical_meaning=None,
            invalidity_conditions=[{"label": "invalid in keyhole regime"}],
        )
        result = evaluate_candidate_applicability(query, candidate)
        self.assertEqual("not_applicable", result.classification)
