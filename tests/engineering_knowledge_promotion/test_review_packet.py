import unittest

from src.engineering_knowledge_promotion.evidence_assessment import classify_hold_reasons
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles
from src.engineering_knowledge_promotion.readiness_scoring import assess_promotion_readiness
from src.engineering_knowledge_promotion.review_packet import build_review_packet


class ReviewPacketTests(unittest.TestCase):
    def test_packet_preserves_evidence_and_controller_rationale(self):
        bundle = load_real_proposal_bundles()[0]
        gaps = classify_hold_reasons(bundle)
        readiness = assess_promotion_readiness(bundle, gaps)
        packet = build_review_packet(bundle, readiness, gaps)

        self.assertTrue(packet.packet["evidence_excerpts"])
        self.assertEqual(
            packet.packet["controller_decision"]["action"],
            bundle["controller_decision"]["action"],
        )
        self.assertIn(bundle["proposal_id"], packet.markdown)
