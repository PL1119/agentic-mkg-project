import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_graph_retrieval.retrieval import retrieve_engineering_knowledge
from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_approval.review_workbench import (
    PENDING_FILTER_ALL,
    SORT_REVIEW_READINESS,
    build_candidate_detail,
    candidate_accepts_new_human_decision,
    load_review_queue,
    preview_human_decision,
    submit_review_workbench_decision,
)
from src.engineering_knowledge_approval.workflow import generate_real_review_artifacts
from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result

from tests.grounded_engineering_answer.helpers import sha256_tree


class ReviewWorkbenchTests(unittest.TestCase):
    def _packet_by_slug(self, generated: dict, slug: str) -> dict:
        return next(item["packet"] for item in generated["artifacts"] if item["slug"] == slug)

    def test_workbench_loads_multiple_pending_candidates(self):
        queue = load_review_queue(graph_output_root=Path("outputs/engineering_knowledge_graph"))
        self.assertEqual(3, len(queue["queue"]))
        self.assertEqual(PENDING_FILTER_ALL, PENDING_FILTER_ALL)
        self.assertIn("Temperature-dependent recoil pressure", [item["model_name"] for item in queue["queue"]])

    def test_candidate_selection_displays_matching_packet(self):
        queue = load_review_queue(graph_output_root=Path("outputs/engineering_knowledge_graph"))
        selected = queue["queue"][0]["candidate_id"]
        detail = build_candidate_detail(selected, graph_output_root=Path("outputs/engineering_knowledge_graph"))
        self.assertEqual(selected, detail["identity"]["record_id"])
        self.assertEqual(selected, detail["packet"]["candidate_record_id"])

    def test_recoil_packet_uses_repaired_structured_inputs(self):
        detail = build_candidate_detail("ekr_eq_d7bc51d39e69", graph_output_root=Path("outputs/engineering_knowledge_graph"))
        required_inputs = set(detail["packet"]["required_inputs"])
        self.assertIn("T", required_inputs)
        self.assertIn("T_v", required_inputs)
        self.assertIn("P_a", required_inputs)
        self.assertIn("H_v", required_inputs)
        self.assertIn("M_m", required_inputs)
        self.assertIn("R", required_inputs)
        self.assertNotIn("The SPH kernel W is considered to be a Wendland quintic kernel [23] with", required_inputs)

        symbols = {row["symbol"] for row in detail["mathematical_representation"]["variables"]}
        self.assertTrue({"T", "T_v", "P_a", "H_v", "M_m", "R"}.issubset(symbols))

    def test_pending_human_review_remains_submittable_without_prior_decision(self):
        queue = load_review_queue(graph_output_root=Path("outputs/engineering_knowledge_graph"))
        recoil = next(item for item in queue["queue"] if item["candidate_id"] == "ekr_eq_d7bc51d39e69")
        self.assertEqual("HOLD_FOR_MORE_EVIDENCE", recoil["lifecycle_status"])
        self.assertTrue(candidate_accepts_new_human_decision(recoil["candidate"]))

    def test_no_candidate_name_is_hard_coded_in_production_ui_logic(self):
        targets = [
            Path("app/streamlit_app.py"),
            Path("app/streamlit_review_workbench.py"),
            Path("src/engineering_knowledge_approval/review_workbench.py"),
        ]
        forbidden = [
            "Temperature-dependent recoil pressure",
            "Effective absorptivity model",
            "Porosity response surface",
        ]
        for path in targets:
            text = path.read_text(encoding="utf-8")
            for token in forbidden:
                self.assertNotIn(token, text, f"{token} leaked into {path}")

    def test_opening_workbench_does_not_modify_artifacts(self):
        approval_before = sha256_tree(Path("outputs/engineering_knowledge_approval"))
        graph_before = sha256_tree(Path("outputs/engineering_knowledge_graph"))
        queue = load_review_queue(graph_output_root=Path("outputs/engineering_knowledge_graph"))
        build_candidate_detail(queue["queue"][0]["candidate_id"], graph_output_root=Path("outputs/engineering_knowledge_graph"))
        self.assertEqual(approval_before, sha256_tree(Path("outputs/engineering_knowledge_approval")))
        self.assertEqual(graph_before, sha256_tree(Path("outputs/engineering_knowledge_graph")))

    def test_required_reviewer_fields_and_confirmation_are_enforced(self):
        generated = generate_real_review_artifacts(output_root=Path(tempfile.mkdtemp()) / "approval", graph_output_root=Path(tempfile.mkdtemp()) / "graph")
        packet = generated["packet"]
        preview = preview_human_decision(
            packet,
            reviewer_name="",
            reviewer_role="",
            review_date="2026-07-29",
            decision="REJECT",
            rationale="",
            confirmed=False,
        )
        joined = "\n".join(preview.validation_errors)
        self.assertIn("reviewer_name", joined)
        self.assertIn("reviewer_role", joined)
        self.assertIn("rationale", joined)
        self.assertIn("Explicit human confirmation is required", joined)

    def test_automated_reviewer_identities_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            graph_root = Path(tmpdir) / "graph"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=graph_root)
            packet = generated["packet"]
            preview = preview_human_decision(
                packet,
                reviewer_name="AI reviewer",
                reviewer_role="system",
                review_date="2026-07-29",
                decision="REJECT",
                rationale="Synthetic rejection for test only.",
                confirmed=True,
            )
            joined = "\n".join(preview.validation_errors)
            self.assertIn("explicit human reviewer", joined)

    def test_decision_specific_validation_is_enforced(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            graph_root = Path(tmpdir) / "graph"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=graph_root)
            packet = generated["packet"]

            limited = preview_human_decision(
                packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="APPROVE_WITH_LIMITATIONS",
                rationale="Limited approval test.",
                confirmed=True,
            )
            self.assertTrue(any("APPROVE_WITH_LIMITATIONS requires approved_limitations" in item for item in limited.validation_errors))

            revision = preview_human_decision(
                packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="REQUEST_REVISION",
                rationale="Revision test.",
                confirmed=True,
            )
            self.assertTrue(any("REQUEST_REVISION requires at least one requested_revisions entry" in item for item in revision.validation_errors))

    def test_invalid_decisions_do_not_write_final_decision_artifacts(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            graph_root = Path(tmpdir) / "graph"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=graph_root)
            packet = generated["packet"]
            with self.assertRaises(ValueError):
                submit_review_workbench_decision(
                    packet,
                    reviewer_name="Synthetic Reviewer",
                    reviewer_role="synthetic_test_only",
                    review_date="2026-07-29",
                    decision="APPROVE_WITH_LIMITATIONS",
                    rationale="Missing explicit limitations should fail.",
                    confirmed=True,
                    output_root=root,
                    graph_output_root=graph_root,
                )
            self.assertEqual([], list((root / "real_review" / "decisions").glob("*.json")))
            self.assertEqual([], list((root / "real_review" / "submitted_decisions").glob("*.json")))

    def test_valid_decisions_use_existing_workflow_and_duplicate_submission_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            graph_root = Path(tmpdir) / "graph"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=graph_root)
            packet = self._packet_by_slug(generated, "temperature_dependent_recoil_pressure")
            result = submit_review_workbench_decision(
                packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="APPROVE_WITH_LIMITATIONS",
                rationale="Synthetic limited approval for workflow testing only.",
                accepted_limitations=[
                    "Use only as a source-scoped engineering relation tied to the cited LPBF SPH context.",
                    "Do not generalize to uncited materials, operating windows, or alternate physics regimes.",
                    "Do not execute a numerical prediction until units, boundary conditions, initial conditions, and validity ranges are explicitly completed.",
                ],
                confirmed=True,
                output_root=root,
                graph_output_root=graph_root,
            )
            self.assertTrue(Path(result["decision_path"]).exists())
            self.assertTrue(Path(result["submission_path"]).exists())
            self.assertEqual("APPROVED", result["resulting_lifecycle_status"])
            with self.assertRaises(ValueError):
                submit_review_workbench_decision(
                    packet,
                    reviewer_name="Synthetic Reviewer",
                    reviewer_role="synthetic_test_only",
                    review_date="2026-07-29",
                    decision="APPROVE_WITH_LIMITATIONS",
                    rationale="Duplicate submission.",
                    accepted_limitations=["Use only as originally limited."],
                    confirmed=True,
                    output_root=root,
                    graph_output_root=graph_root,
                )

    def test_candidate_lifecycle_is_isolated_across_approve_reject_and_revision(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            graph_root = Path(tmpdir) / "graph"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=graph_root)

            approve_packet = self._packet_by_slug(generated, "temperature_dependent_recoil_pressure")
            reject_packet = self._packet_by_slug(generated, "effective_absorptivity_model")
            revision_packet = self._packet_by_slug(generated, "porosity_response_surface")

            approve_result = submit_review_workbench_decision(
                approve_packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="APPROVE_WITH_LIMITATIONS",
                rationale="Synthetic limited approval for isolation testing.",
                accepted_limitations=[
                    "Use only as a source-scoped engineering relation tied to the cited LPBF SPH context.",
                    "Do not generalize to uncited materials, operating windows, or alternate physics regimes.",
                    "Do not execute a numerical prediction until units, boundary conditions, initial conditions, and validity ranges are explicitly completed.",
                ],
                confirmed=True,
                output_root=root,
                graph_output_root=graph_root,
            )
            reject_result = submit_review_workbench_decision(
                reject_packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="REJECT",
                rationale="Synthetic rejection for isolation testing.",
                confirmed=True,
                output_root=root,
                graph_output_root=graph_root,
            )
            revision_result = submit_review_workbench_decision(
                revision_packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="REQUEST_REVISION",
                rationale="Synthetic revision request for isolation testing.",
                requested_revisions=["Provide the missing operating envelope before resubmission."],
                confirmed=True,
                output_root=root,
                graph_output_root=graph_root,
            )

            self.assertIsNotNone(approve_result["graph_version"])
            self.assertIsNone(reject_result["graph_version"])
            self.assertIsNone(revision_result["graph_version"])

            summary = json.loads((root / "real_review" / "summaries" / "approval_status_summary.json").read_text(encoding="utf-8"))
            self.assertEqual(1, summary["approved_count"])
            self.assertEqual(1, summary["rejected_count"])
            self.assertEqual(1, summary["revision_requested_count"])
            self.assertEqual(1, summary["materialized_count"])

            retrieval_result = model_to_dict(
                retrieve_engineering_knowledge(
                    "How is recoil pressure modeled?",
                    output_root=graph_root,
                    data_mode="REAL",
                )
            )
            self.assertTrue(
                all(bundle["candidate_record_id"] == approve_packet["candidate_record_id"] for bundle in retrieval_result.get("support_bundles", []))
            )

    def test_approved_model_becomes_retrieval_eligible_and_limitations_survive(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            graph_root = Path(tmpdir) / "graph"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=graph_root)
            packet = self._packet_by_slug(generated, "temperature_dependent_recoil_pressure")
            accepted_limitations = [
                "Use only as a source-scoped engineering relation tied to the cited LPBF SPH context.",
                "Do not generalize to uncited materials, operating windows, or alternate physics regimes.",
                "Do not execute a numerical prediction until units, boundary conditions, initial conditions, and validity ranges are explicitly completed.",
            ]
            submit_review_workbench_decision(
                packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="APPROVE_WITH_LIMITATIONS",
                rationale="Synthetic limited approval for retrieval testing.",
                accepted_limitations=accepted_limitations,
                confirmed=True,
                output_root=root,
                graph_output_root=graph_root,
            )
            retrieval_result = model_to_dict(
                retrieve_engineering_knowledge(
                    "How is recoil pressure modeled?",
                    output_root=graph_root,
                    data_mode="REAL",
                )
            )
            self.assertGreaterEqual(retrieval_result.get("eligible_candidate_count", 0), 1)
            support_bundle = retrieval_result["support_bundles"][0]
            self.assertEqual(accepted_limitations, support_bundle["approved_limitations"])

            answer = build_answer_from_retrieval_result(
                retrieval_result,
                retrieval_result_path=str(root / "retrieval_result.json"),
                execution_mode="REAL_GOVERNED",
            )
            self.assertTrue(all(item in answer["limitations"] for item in accepted_limitations))

    def test_audit_events_are_appended(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            graph_root = Path(tmpdir) / "graph"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=graph_root)
            packet = self._packet_by_slug(generated, "effective_absorptivity_model")
            result = submit_review_workbench_decision(
                packet,
                reviewer_name="Synthetic Reviewer",
                reviewer_role="synthetic_test_only",
                review_date="2026-07-29",
                decision="REJECT",
                rationale="Synthetic rejection for audit testing.",
                confirmed=True,
                output_root=root,
                graph_output_root=graph_root,
            )
            audit_path = Path(result["audit_log_path"])
            self.assertTrue(audit_path.exists())
            lines = [json.loads(line) for line in audit_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(1, len(lines))
            self.assertEqual(packet["candidate_record_id"], lines[0]["candidate_id"])
            self.assertEqual("REJECT", lines[0]["decision"])
            self.assertTrue(lines[0]["success"])


if __name__ == "__main__":
    unittest.main()
