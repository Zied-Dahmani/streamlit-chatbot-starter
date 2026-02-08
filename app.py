import streamlit as st
from config import settings
from services import ChatService
from components import render_chat_history, render_chat_input


def init_session_state() -> None:
    """Initialize session state for conversation history."""
    if "messages" not in st.session_state:
        st.session_state.messages = []


def render_sidebar() -> None:
    """Render sidebar with controls."""
    with st.sidebar:
        st.title("Your chats")


def main() -> None:
    st.set_page_config(page_title=settings.app_title, page_icon="💬")

    init_session_state()
    render_sidebar()
    chat_service = ChatService()

    # Display conversation history
    render_chat_history(st.session_state.messages)

    # Handle user input
    if user_input := render_chat_input():
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)

        # Get and display assistant response
        response = chat_service.get_response(user_input, st.session_state.messages)
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.write(response)


if __name__ == "__main__":
    main()
