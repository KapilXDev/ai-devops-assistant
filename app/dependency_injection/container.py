
from app.agents.planner_agent import PlannerAgent
from app.config.settings import settings
from app.config.llmconfig import LLMConfig
from app.llm.provider_factory import LLMProviderFactory
from app.services import llm_service
from app.services.llm_service import LLMService
from app.services.planner_service import PlannerService


class Container:

    def __init__(self):
        
        self.settings = settings

        self.llm_config = LLMConfig(
            provider=self.settings.llm_provider,
            api_key=self.settings.llm_api_key,
            base_url=self.settings.llm_base_url,
            model=self.settings.llm_model
        )

        self.llm_provider = LLMProviderFactory.create(self.llm_config);

        self.llm_service = LLMService(
            self.llm_provider
        )

        self.planner_service = PlannerService(
            self.llm_service
        )

        self.planner_agent = PlannerAgent(
            self.planner_service
        )


container = Container()