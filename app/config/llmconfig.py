from typing import Literal
from pydantic import BaseModel

class LLMConfig(BaseModel):
    provider: Literal[
        "openai",
        "openrouter",
        "anthropic",
        "gemini",
        "groq",
    ]

    api_key: str
    model: str

    base_url: str | None = None

    temperature: float = 0
    max_tokens: int | None = None