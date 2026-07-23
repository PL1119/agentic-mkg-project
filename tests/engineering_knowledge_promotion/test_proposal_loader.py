import unittest

from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles


class ProposalLoaderTests(unittest.TestCase):
    def test_loads_all_real_bundles_with_linkage(self):
        bundles = load_real_proposal_bundles()

        self.assertEqual(len(bundles), 12)
        self.assertTrue(all(bundle["proposal_id"] for bundle in bundles))
        self.assertTrue(all(bundle["record_id"] for bundle in bundles))
        self.assertTrue(all(bundle["controller_packet_id"] for bundle in bundles))
        self.assertTrue(all(bundle["controller_decision_id"] for bundle in bundles))
        self.assertTrue(all(bundle["verification_result_id"] for bundle in bundles))

    def test_pending_linkage_is_preserved(self):
        bundle = load_real_proposal_bundles()[0]

        self.assertIn("controller_decision_id", bundle["pending_item"])
        self.assertEqual(bundle["pending_item"]["source_record_id"], bundle["record_id"])
