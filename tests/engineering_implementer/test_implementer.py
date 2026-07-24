import copy
import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_implementer.implementer import (
    build_engineering_implementation_proposal,
    build_implementer_input_packet,
    build_proposal_from_retrieval_result,
    render_implementation_proposal_markdown,
    run_phase3c1_evaluation_suite,
)
from src.engineering_implementer.request_models import build_implementer_request
from src.engineering_implementer.serialization import load_implementation_document
from src.engineering_implementer.validation import (
    validate_implementation_proposal_document,
    validate_implementer_input_packet,
    validate_implementer_request,
)

from tests.engineering_implementer.helpers import load_result, sha256_file


class ImplementerTests(unittest.TestCase):
    def test_real_mode_honestly_abstains_when_no_approved_model_exists(self):
        result = load_result("real_mode_pressure_equation")
        _, _, renderables = build_proposal_from_retrieval_result(result)
        proposal = json.loads(renderables["proposal"])
        self.assertEqual("NO_APPROVED_MODEL", proposal["recommendation_state"])
        self.assertFalse(proposal["selected_model_ids"])
        self.assertIn("Controller-approved", " ".join(proposal["recommendation_reasoning"]))

    def test_prediction_bundle_preserves_exact_equation(self):
        result = load_result("synthetic_mode_pressure_equation")
        _, _, renderables = build_proposal_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        proposal = json.loads(renderables["proposal"])
        self.assertEqual(result["support_bundles"][0]["equation"], proposal["equation"])
        self.assertTrue(proposal["synthetic_evaluation"])

    def test_measurement_request_does_not_mislabel_predictive_model(self):
        result = load_result("synthetic_mode_pressure_equation")
        request = build_implementer_request("How can recoil pressure be measured?", result, execution_mode="SYNTHETIC_EVALUATION")
        proposal = build_engineering_implementation_proposal(request, result)
        self.assertEqual("NOT_A_MEASUREMENT_METHOD", proposal["recommendation_state"])
        self.assertIn("measurement procedure", " ".join(proposal["recommendation_reasoning"]).lower())

    def test_missing_required_inputs_are_reported(self):
        result = load_result("synthetic_mode_required_inputs")
        request = build_implementer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION")
        proposal = build_engineering_implementation_proposal(request, result)
        self.assertTrue(proposal["missing_required_inputs"])
        self.assertTrue(any(item.get("label") for item in proposal["missing_required_inputs"]))

    def test_input_packet_and_proposal_validate(self):
        result = load_result("synthetic_mode_compare_models")
        request = build_implementer_request(result["query"]["natural_language_query"], result, execution_mode="SYNTHETIC_EVALUATION")
        request_document = request.__class__(**request.__dict__) if hasattr(request, "__dict__") else None
        packet = build_implementer_input_packet(request)
        proposal = build_engineering_implementation_proposal(request, result)
        self.assertEqual([], validate_implementer_request({
            "request_id": request.request_id,
            "original_query": request.original_query,
            "engineering_query": request.engineering_query,
            "retrieval_result_id": request.retrieval_result_id,
            "retrieval_result_path": request.retrieval_result_path,
            "retrieval_result": request.retrieval_result,
            "requested_detail_level": request.requested_detail_level,
            "allow_pending_information_display": request.allow_pending_information_display,
            "maximum_models_to_discuss": request.maximum_models_to_discuss,
            "execution_mode": request.execution_mode,
            "schema_version": request.schema_version,
        }))
        self.assertEqual([], validate_implementer_input_packet(packet))
        self.assertEqual([], validate_implementation_proposal_document(proposal))
        self.assertIsNone(request_document)

    def test_proposal_generation_does_not_mutate_result(self):
        result = load_result("synthetic_mode_pressure_equation")
        before = copy.deepcopy(result)
        _ = build_proposal_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        self.assertEqual(before, result)

    def test_phase3c1_evaluation_suite_writes_isolated_outputs(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = run_phase3c1_evaluation_suite(Path(tmpdir))
            self.assertIn("real_mode", summary)
            self.assertIn("synthetic_mode", summary)
            proposal_path = Path(tmpdir) / "synthetic_evaluation" / "proposals" / "synthetic_mode_pressure_equation_proposal.json"
            self.assertTrue(proposal_path.exists())
            loaded = load_implementation_document(proposal_path)
            self.assertEqual("SYNTHETIC_EVALUATION_ONLY", loaded["recommendation_state"])

    def test_protected_legacy_artifacts_remain_unchanged(self):
        protected = [
            Path("outputs/retrieval/how_is_recoil_pressure_modeled_top5.json"),
            Path("outputs/answers/how_is_recoil_pressure_modeled_answer.json"),
        ]
        before = {str(path): sha256_file(path) for path in protected}
        with tempfile.TemporaryDirectory() as tmpdir:
            _ = run_phase3c1_evaluation_suite(Path(tmpdir))
        after = {str(path): sha256_file(path) for path in protected}
        self.assertEqual(before, after)

    def test_markdown_rendering_contains_core_sections(self):
        result = load_result("synthetic_mode_pressure_equation")
        _, _, renderables = build_proposal_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        proposal = json.loads(renderables["proposal"])
        markdown = render_implementation_proposal_markdown(proposal)
        self.assertIn("## Recommendation state", markdown)
        self.assertIn("## Ordered implementation steps", markdown)
