import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_promotion.constants import EXPLICIT_APPROVAL_MODE, REVIEW_ONLY_MODE
from src.engineering_knowledge_promotion.decision_models import build_promotion_decision
from src.engineering_knowledge_promotion.graph_promotion import run_real_promotion_workflow
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles


class GraphPromotionTests(unittest.TestCase):
    def test_review_only_does_not_mutate_graph(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_root = Path(temp_dir) / "promotion"
            graph_root = Path(temp_dir) / "graph"

            result = run_real_promotion_workflow(
                mode=REVIEW_ONLY_MODE,
                output_root=output_root,
                graph_output_root=graph_root,
            )

            self.assertEqual(result["mode"], REVIEW_ONLY_MODE)
            self.assertIsNone(result["graph_version_created"])
            self.assertFalse((graph_root / "current" / "snapshot.json").exists())

    def test_explicit_approval_requires_decisions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaisesRegex(ValueError, "requires decision artifacts"):
                run_real_promotion_workflow(
                    mode=EXPLICIT_APPROVAL_MODE,
                    output_root=Path(temp_dir) / "promotion",
                    graph_output_root=Path(temp_dir) / "graph",
                    decisions_root=Path(temp_dir) / "missing_decisions",
                )

    def test_explicit_approval_rejects_malformed_decision(self):
        bundle = load_real_proposal_bundles()[0]
        with tempfile.TemporaryDirectory() as temp_dir:
            decisions_root = Path(temp_dir) / "decisions"
            decisions_root.mkdir(parents=True, exist_ok=True)
            bad_decision = model_to_dict(
                build_promotion_decision(
                proposal_id=bundle["proposal_id"],
                record_id=bundle["record_id"],
                reviewer="",
                reviewer_role="PI",
                decision="APPROVE",
                rationale="Bad approval",
                source_controller_decision_id=bundle["controller_decision_id"],
                )
            )
            (decisions_root / "bad.json").write_text(json.dumps(bad_decision, indent=2), encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "Invalid explicit promotion decision"):
                run_real_promotion_workflow(
                    mode=EXPLICIT_APPROVAL_MODE,
                    output_root=Path(temp_dir) / "promotion",
                    graph_output_root=Path(temp_dir) / "graph",
                    decisions_root=decisions_root,
                )
