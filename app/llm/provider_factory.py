from llm.anthropic_provider import AnthropicProvider
from config.llmconfig import LLMConfig
from llm.llm_provider import LLMProvider
from llm.openai_provider import OpenAIProvider


class LLMProviderFactory:

    _providers = {
        "openai": OpenAIProvider,
        "openrouter": OpenAIProvider,
        "anthropic": AnthropicProvider
    }

    @classmethod
    def create(cls, config: LLMConfig) -> LLMProvider:

        provider = cls._providers.get(config.provider)

        if provider is None:
            raise ValueError(
                f"Unsupported provider '{config.provider}'."
            )

        return provider(config)