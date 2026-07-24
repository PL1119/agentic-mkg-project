import unittest
from pathlib import Path

from app.streamlit_components import (
    build_pending_candidate_card,
    build_pending_candidate_sections,
    build_pending_candidate_summary,
    build_workflow_trace_rows,
)
from app.streamlit_engineering import _select_pending_candidates
from src.governed_transparency import load_pending_candidates, rank_pending_candidates


class GovernedTransparencyTests(unittest.TestCase):
    def test_real_loader_returns_non_authoritative_real_candidates(self):
        candidates = load_pending_candidates(
            graph_output_root=Path("outputs/engineering_knowledge_graph"),
            data_mode="REAL",
        )
        self.assertGreaterEqual(len(candidates), 1)
        self.assertTrue(all(candidate["authoritative"] is False for candidate in candidates))
        self.assertTrue(all("Pending" in candidate["labels"] for candidate in candidates))
        self.assertTrue(all("Not approved" in candidate["labels"] for candidate in candidates))
        self.assertTrue(all(candidate["source_hierarchy_level"] != "synthetic" for candidate in candidates))
        self.assertTrue(all(candidate["candidate_id"] for candidate in candidates))

    def test_loader_excludes_candidates_outside_real_mode(self):
        candidates = load_pending_candidates(
            graph_output_root=Path("outputs/engineering_knowledge_graph"),
            data_mode="SYNTHETIC",
        )
        self.assertEqual([], candidates)

    def test_candidate_ranking_is_deterministic(self):
        candidates = load_pending_candidates(
            graph_output_root=Path("outputs/engineering_knowledge_graph"),
            data_mode="REAL",
        )
        ranked_once = rank_pending_candidates(candidates, "How is recoil pressure modeled?")
        ranked_twice = rank_pending_candidates(candidates, "How is recoil pressure modeled?")
        self.assertEqual(
            [item["candidate_id"] for item in ranked_once],
            [item["candidate_id"] for item in ranked_twice],
        )
        self.assertEqual(
            [item["ranking_score"] for item in ranked_once],
            [item["ranking_score"] for item in ranked_twice],
        )
        self.assertEqual(
            [item["ranking_explanation"] for item in ranked_once],
            [item["ranking_explanation"] for item in ranked_twice],
        )

    def test_workflow_trace_rows_preserve_expected_stage_order(self):
        candidates = load_pending_candidates(
            graph_output_root=Path("outputs/engineering_knowledge_graph"),
            data_mode="REAL",
        )
        rows = build_workflow_trace_rows(candidates[0])
        self.assertEqual(
            [
                "Builder",
                "Engineering Knowledge Verifier",
                "Controller",
                "Repair",
                "Implementer",
                "Implementation Verifier",
                "Human Approval",
            ],
            [row["stage"] for row in rows],
        )

    def test_pending_candidate_sections_omit_empty_values(self):
        sections = build_pending_candidate_sections(
            {
                "labels": ["Pending", "Not approved"],
                "candidate_id": "demo_candidate",
                "paper_title": "Example Paper",
                "page": 3,
                "section_title": None,
                "chunk_id": None,
                "suitability_assessment": None,
                "purpose": "",
                "inputs": [],
                "recommended_next_steps": ["Request human review."],
            }
        )
        titles = [section["title"] for section in sections]
        self.assertIn("Status", titles)
        self.assertIn("Source", titles)
        self.assertIn("Suggested next steps", titles)
        self.assertNotIn("Potential suitability", titles)
        self.assertNotIn("Inputs", titles)

    def test_pending_candidate_card_prefers_human_readable_metadata(self):
        candidate = next(
            item
            for item in load_pending_candidates(
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                data_mode="REAL",
            )
            if item["candidate_id"] == "ekr_eq_d7bc51d39e69"
        )
        card = build_pending_candidate_card(candidate, ordinal=1)
        self.assertEqual("Pending Candidate #1", card["heading"])
        self.assertEqual("Temperature-dependent recoil pressure", card["proposal_title"])
        self.assertEqual("Temperature-dependent recoil pressure", card["engineering_model_name"])
        self.assertNotIn("ekr_", card["proposal_title"])
        self.assertNotEqual("Not available", card["paper_title"])
        self.assertNotEqual("Not available", card["section_title"])
        self.assertEqual("Awaiting Human Approval", card["review_status"])
        self.assertGreaterEqual(card["supporting_evidence_count"], 1)

    def test_pending_candidate_summary_reports_non_authoritative_state(self):
        lines = build_pending_candidate_summary(
            total_candidates=12,
            shown_candidates=3,
            approved_count=0,
        )
        self.assertIn("No controller-approved engineering models currently exist.", lines[0])
        self.assertTrue(any("12 engineering candidates" in line for line in lines))
        self.assertTrue(any("NOT been promoted" in line for line in lines))

    def test_transparency_selection_is_suppressed_when_approved_models_exist(self):
        selection = _select_pending_candidates(
            query_text="How is recoil pressure modeled?",
            graph_output_root=Path("outputs/engineering_knowledge_graph"),
            state={
                "show_pending_knowledge": True,
                "maximum_pending_candidates": 3,
                "pending_status_filter": "all",
            },
            graph_status={"accepted_model_count": 1},
            data_mode="REAL",
        )
        self.assertIsNone(selection)
