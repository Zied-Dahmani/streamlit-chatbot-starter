import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Application settings loaded from environment."""
    app_title: str = "Chatbot"
    # Add API keys here when integrating real LLM
    # api_key: str = os.getenv("ANTHROPIC_API_KEY", "")


settings = Settings()
