from llm.llm_provider import LLMProvider


class LLMService:
    def __init__(self, provider: LLMProvider):
        self._llm = provider.get_llm()
        

    @property
    def llm(self):
        return self._llm