import tempfile
import unittest
from pathlib import Path

from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result, render_grounded_engineering_answer_markdown
from src.grounded_engineering_answer.serialization import load_grounded_engineering_answer, write_grounded_engineering_answer

from tests.grounded_engineering_answer.helpers import load_result


class SerializationTests(unittest.TestCase):
    def test_answer_round_trip(self):
        result = load_result("synthetic_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "answer.json"
            write_grounded_engineering_answer(answer, path)
            loaded = load_grounded_engineering_answer(path)
            self.assertEqual(answer["answer_id"], loaded["answer_id"])

    def test_markdown_rendering_contains_required_sections(self):
        result = load_result("synthetic_mode_pressure_equation")
        answer = build_answer_from_retrieval_result(result, execution_mode="SYNTHETIC_EVALUATION")
        markdown = render_grounded_engineering_answer_markdown(answer)
        self.assertIn("## Answer status", markdown)
        self.assertIn("## Limitations", markdown)
