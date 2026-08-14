import unittest

from src.research_chat import build_engineering_query_from_chat, build_message, create_conversation
from src.research_chat.context import is_follow_up_message


class ResearchChatContextTests(unittest.TestCase):
    def test_follow_up_inherits_explicit_subject_material_and_condition(self):
        conversation = create_conversation("GOVERNED_ENGINEERING")
        conversation.active_context.current_subject = "How should recoil pressure be modeled in LPBF?"
        conversation.active_context.material = "Ti-6Al-4V"
        conversation.active_context.operating_condition = "laser powder bed fusion"
        conversation.active_context.known_inputs = ["laser power"]
        conversation.active_context.latest_user_message_id = "msg_previous"
        latest = build_message(conversation, role="user", content="What inputs does it require?", message_type="follow_up")

        result = build_engineering_query_from_chat(
            conversation=conversation,
            latest_user_message=latest,
            advanced_context={"known_inputs": [], "known_inputs_text": "", "material": "", "operating_condition": ""},
        )

        self.assertTrue(result.resolved_context.is_follow_up)
        self.assertIn("Conversation subject: How should recoil pressure be modeled in LPBF?.", result.contextualized_query_text)
        self.assertEqual("Ti-6Al-4V", result.form_state["material"])
        self.assertEqual("laser powder bed fusion", result.form_state["operating_condition"])
        self.assertEqual(["laser power"], result.form_state["known_inputs"])

    def test_advanced_context_overrides_only_when_explicitly_supplied(self):
        conversation = create_conversation("GOVERNED_ENGINEERING")
        conversation.active_context.current_subject = "How should recoil pressure be modeled in LPBF?"
        conversation.active_context.material = "Ti-6Al-4V"
        conversation.active_context.operating_condition = "laser powder bed fusion"
        latest = build_message(conversation, role="user", content="What inputs does it require?", message_type="follow_up")

        result = build_engineering_query_from_chat(
            conversation=conversation,
            latest_user_message=latest,
            advanced_context={"material": "IN718", "operating_condition": "", "known_inputs": [], "known_inputs_text": ""},
        )

        self.assertEqual("IN718", result.form_state["material"])
        self.assertEqual("laser powder bed fusion", result.form_state["operating_condition"])

    def test_blank_advanced_fields_do_not_erase_valid_inherited_context(self):
        conversation = create_conversation("GOVERNED_ENGINEERING")
        conversation.active_context.current_subject = "How should recoil pressure be modeled in LPBF?"
        conversation.active_context.material = "Ti-6Al-4V"
        conversation.active_context.latest_user_message_id = "msg_previous"
        latest = build_message(conversation, role="user", content="Show the source evidence.", message_type="follow_up")

        result = build_engineering_query_from_chat(
            conversation=conversation,
            latest_user_message=latest,
            advanced_context={"material": "", "operating_condition": "", "known_inputs": [], "known_inputs_text": ""},
        )

        self.assertEqual("Ti-6Al-4V", result.form_state["material"])

    def test_raw_message_is_preserved_exactly_and_contextualized_representation_is_separate(self):
        conversation = create_conversation("GOVERNED_ENGINEERING")
        conversation.active_context.current_subject = "How should recoil pressure be modeled in LPBF?"
        latest = build_message(conversation, role="user", content="What inputs does it require?", message_type="follow_up")

        result = build_engineering_query_from_chat(
            conversation=conversation,
            latest_user_message=latest,
            advanced_context={"material": "", "operating_condition": "", "known_inputs": [], "known_inputs_text": ""},
        )

        self.assertEqual("What inputs does it require?", result.form_state["raw_user_message"])
        self.assertEqual("What inputs does it require?", result.form_state["question"])
        self.assertNotEqual(result.form_state["question"], result.form_state["contextualized_question_override"])

    def test_no_unsupported_scientific_inference_occurs_without_active_subject(self):
        conversation = create_conversation("GOVERNED_ENGINEERING")
        latest = build_message(conversation, role="user", content="What inputs does it require?", message_type="user_query")
        self.assertFalse(is_follow_up_message(latest.content, conversation.active_context))
        result = build_engineering_query_from_chat(
            conversation=conversation,
            latest_user_message=latest,
            advanced_context={"material": "", "operating_condition": "", "known_inputs": [], "known_inputs_text": ""},
        )
        self.assertEqual("What inputs does it require?", result.resolved_context.context.current_subject)
        self.assertNotIn("Conversation subject:", result.contextualized_query_text)


if __name__ == "__main__":
    unittest.main()
