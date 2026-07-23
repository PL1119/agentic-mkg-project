import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_promotion.decision_models import build_promotion_decision
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles
from src.engineering_knowledge_promotion.promotion_plan import build_graph_promotion_plan


class PromotionPlanTests(unittest.TestCase):
    def test_approve_with_limitations_preserves_limitations_and_warnings(self):
        bundle = load_real_proposal_bundles()[0]
        with tempfile.TemporaryDirectory() as temp_dir:
            plan = build_graph_promotion_plan(
                bundle,
                model_to_dict(
                    build_promotion_decision(
                    proposal_id=bundle["proposal_id"],
                    record_id=bundle["record_id"],
                    reviewer="pi@example.org",
                    reviewer_role="PI",
                    decision="APPROVE_WITH_LIMITATIONS",
                    rationale="Pilot approval",
                    source_controller_decision_id=bundle["controller_decision_id"],
                    approved_with_limitations=True,
                    accepted_limitations=["Applicability remains bounded."],
                    required_warnings=["Units are incomplete in the source material."],
                    )
                ),
                graph_output_root=Path(temp_dir),
            )

        self.assertIn("Applicability remains bounded.", plan["required_limitations"])
        self.assertIn("Units are incomplete in the source material.", plan["required_retrieval_warnings"])
        self.assertTrue(plan["materialization_change_plan"])

    def test_promotion_plan_is_deterministic(self):
        bundle = load_real_proposal_bundles()[0]
        decision = build_promotion_decision(
            proposal_id=bundle["proposal_id"],
            record_id=bundle["record_id"],
            reviewer="pi@example.org",
            reviewer_role="PI",
            decision="APPROVE_WITH_LIMITATIONS",
            rationale="Pilot approval",
            source_controller_decision_id=bundle["controller_decision_id"],
            approved_with_limitations=True,
            accepted_limitations=["Applicability remains bounded."],
            required_warnings=["Units are incomplete in the source material."],
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            first = build_graph_promotion_plan(bundle, model_to_dict(decision), graph_output_root=Path(temp_dir))
            second = build_graph_promotion_plan(bundle, model_to_dict(decision), graph_output_root=Path(temp_dir))

        self.assertEqual(first["deterministic_plan_signature"], second["deterministic_plan_signature"])
