class ChatService:
    """
    Chat service abstraction.
    Replace the mock response with real LLM integration later.
    """

    def get_response(self, user_message: str, history: list[dict]) -> str:
        """Generate a response. Currently returns a mock reply."""
        # TODO: Integrate real LLM (Anthropic, OpenAI, etc.)
        return f"Echo: {user_message}"
