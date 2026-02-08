import streamlit as st


def render_chat_history(messages: list[dict]) -> None:
    """Render conversation history."""
    for msg in messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])


def render_chat_input() -> str | None:
    """Render chat input and return user message if submitted."""
    return st.chat_input("Type your message...")
