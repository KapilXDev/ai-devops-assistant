from langchain_anthropic import ChatAnthropic

from config.llmconfig import LLMConfig
from llm.llm_provider import LLMProvider


class AnthropicProvider(LLMProvider):

    def __init__(self, config: LLMConfig):
        self._config = config

    def get_llm(self):
        return ChatAnthropic(
            api_key=self._config.api_key,
            model=self._config.model,
            temperature=self._config.temperature,
            max_tokens=self._config.max_tokens
        )