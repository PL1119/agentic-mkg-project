import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app.streamlit_app import (
    _format_confidence,
    _equation_text_for_display,
    _html_file_to_data_uri,
    render_result_summary,
)


class StreamlitAppHelperTests(unittest.TestCase):
    def test_render_result_summary_includes_key_fields(self):
        summary = render_result_summary(
            {
                "rank": 1,
                "display_label": "Temperature-dependent recoil pressure",
                "score": 0.8478243916,
                "node_id": "paper_03_eq_002",
                "node_type": "Equation",
                "paper_id": "paper_03",
                "page": 3,
                "section_name": "2. Numerical method",
            }
        )
        self.assertIn("Temperature-dependent recoil pressure", summary)
        self.assertIn("paper_03_eq_002", summary)
        self.assertIn("0.8478", summary)
        self.assertIn("2. Numerical method", summary)

    def test_format_confidence_formats_numeric_values(self):
        self.assertEqual("0.4200", _format_confidence(0.42))

    def test_html_file_to_data_uri_returns_html_data_uri(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "graph.html"
            path.write_text("<html><body>graph</body></html>", encoding="utf-8")
            data_uri = _html_file_to_data_uri(path)
            self.assertTrue(data_uri.startswith("data:text/html;base64,"))

    def test_equation_text_for_display_preserves_raw_equation_text(self):
        equation = r"\hat{p}(T)=0.54P_a\exp[-H_vM_m/R(1/T-1/T_v)]"
        self.assertEqual(equation, _equation_text_for_display(equation))

    def test_equation_text_for_display_does_not_normalize_delimiters(self):
        equation = r"$$\frac{a}{b}$$"
        self.assertEqual(equation, _equation_text_for_display(equation))

    def test_equation_text_for_display_safely_converts_non_string_values(self):
        self.assertEqual("42", _equation_text_for_display(42))
        self.assertEqual("", _equation_text_for_display(None))


if __name__ == "__main__":
    unittest.main()
