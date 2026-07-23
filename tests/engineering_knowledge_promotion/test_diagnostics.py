import unittest

from src.engineering_knowledge_promotion.diagnostics import summarize_promotion_run
from src.engineering_knowledge_promotion.evidence_assessment import classify_hold_reasons
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles
from src.engineering_knowledge_promotion.readiness_scoring import assess_promotion_readiness


class DiagnosticsTests(unittest.TestCase):
    def test_summary_counts_real_review_only_inputs(self):
        bundles = load_real_proposal_bundles()
        audits = []
        readinesses = []
        for bundle in bundles:
            gaps = classify_hold_reasons(bundle)
            audits.append({"hold_reasons": gaps, "provenance_completeness": {"paper_id": True, "page": True}})
            readinesses.append(assess_promotion_readiness(bundle, gaps))

        summary = summarize_promotion_run(
            bundles=bundles,
            audits=audits,
            readinesses=readinesses,
            explicit_decisions_loaded=0,
            promotion_plans=[],
            graph_version_created=None,
        )

        self.assertEqual(summary["proposals_audited"], 12)
        self.assertEqual(summary["review_packets_generated"], 12)
        self.assertEqual(summary["explicit_decisions_loaded"], 0)
