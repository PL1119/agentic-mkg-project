import unittest

from src.engineering_knowledge_promotion.evidence_assessment import classify_hold_reasons
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles


class EvidenceAssessmentTests(unittest.TestCase):
    def test_hold_reason_classification_is_deterministic(self):
        bundle = load_real_proposal_bundles()[0]

        first = classify_hold_reasons(bundle)
        second = classify_hold_reasons(bundle)

        self.assertEqual(first, second)
        self.assertTrue(any(item["category"] == "MISSING_INVALIDITY_INFORMATION" for item in first))
        self.assertTrue(any(item["category"] == "INSUFFICIENT_EVIDENCE" for item in first))

    def test_blocking_and_non_blocking_gaps_are_both_possible(self):
        bundle = load_real_proposal_bundles()[0]
        gaps = classify_hold_reasons(bundle)

        self.assertTrue(any(item["blocking"] for item in gaps))
        self.assertTrue(any(not item["blocking"] for item in gaps))
