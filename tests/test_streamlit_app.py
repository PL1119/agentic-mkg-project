import unittest

from app.streamlit_app import render_result_summary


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


if __name__ == "__main__":
    unittest.main()
