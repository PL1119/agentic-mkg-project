import unittest

from streamlit.testing.v1 import AppTest


class ReviewWorkbenchRuntimeTests(unittest.TestCase):
    def test_recoil_candidate_uses_repaired_inputs_and_keeps_human_form_available(self):
        app = AppTest.from_file("app/streamlit_app.py")
        app.session_state["active_mode"] = "HUMAN_REVIEW_WORKBENCH"
        app.run(timeout=20)

        app.selectbox[4].select_index(2)
        app.run(timeout=20)

        markdown_values = [item.value for item in app.markdown]
        info_values = [item.value for item in app.info]
        subheaders = [item.value for item in app.subheader]

        self.assertIn("Human Decision Form", subheaders)
        self.assertIn("The controller has marked this candidate as non-pending for governed promotion. Human review can still proceed when no prior human decision artifact exists.", info_values)
        self.assertNotIn("This candidate already has a non-pending lifecycle state. New duplicate active decisions are not supported.", info_values)

        for value in ["- T", "- T_v", "- P_a", "- H_v", "- M_m", "- R"]:
            self.assertIn(value, markdown_values)

        self.assertNotIn('- "The SPH kernel W is considered to be a Wendland quintic kernel [23] with"', markdown_values)
        self.assertNotIn("- surface temperature", markdown_values)
        self.assertNotIn("- boiling temperature", markdown_values)


if __name__ == "__main__":
    unittest.main()
