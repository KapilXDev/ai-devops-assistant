from langchain_openai import ChatOpenAI

from llm.llm_provider import LLMProvider

from config.llmconfig import LLMConfig


class OpenAIProvider(LLMProvider):

    def __init__(self, config: LLMConfig):
        self._config = config



    def get_llm(self):

        return ChatOpenAI(
            api_key=self._config.api_key,
            model=self._config.model,
            base_url=self._config.base_url,
            temperature=self._config.temperature,
            max_tokens=self._config.max_tokens,
        )