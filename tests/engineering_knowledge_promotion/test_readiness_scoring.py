import unittest

from src.engineering_knowledge_promotion.evidence_assessment import classify_hold_reasons
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles
from src.engineering_knowledge_promotion.readiness_scoring import assess_promotion_readiness


class ReadinessScoringTests(unittest.TestCase):
    def test_blocking_rules_override_score(self):
        bundle = load_real_proposal_bundles()[0]
        readiness = assess_promotion_readiness(bundle, classify_hold_reasons(bundle))

        self.assertEqual(readiness["recommended_action"], "HOLD_FOR_MORE_EVIDENCE")
        self.assertEqual(readiness["readiness_class"], "MORE_EVIDENCE_REQUIRED")
        self.assertTrue(readiness["blocking_gaps"])

    def test_readiness_is_deterministic(self):
        bundle = load_real_proposal_bundles()[0]
        gaps = classify_hold_reasons(bundle)

        self.assertEqual(
            assess_promotion_readiness(bundle, gaps),
            assess_promotion_readiness(bundle, gaps),
        )
