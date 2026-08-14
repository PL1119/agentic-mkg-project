"""Conversation header helpers."""

from __future__ import annotations

import streamlit as st


def render_conversation_header(*, title: str, conversation_id: str, context_summary: str) -> tuple[bool, bool]:
    left, right = st.columns([4, 2])
    with left:
        st.subheader(title or "New Chat")
        st.caption(f"Conversation ID: `{conversation_id}`")
        if context_summary:
            st.caption(context_summary)
    with right:
        new_chat = st.button("New Chat", key="governed_new_chat", type="primary")
        clear_chat = st.button("Clear Conversation", key="governed_clear_chat")
    return new_chat, clear_chat
