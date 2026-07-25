from langchain_core.messages import HumanMessage, SystemMessage
from app.services.llm_service import LLMService
from app.prompts.planner_prompt import PLANNER_SYSTEM_PROMPT
from app.output.planner_output import PlannerOutput


class PlannerService:

    def __init__(self, llm_service: LLMService):
        self._llm=llm_service.llm.with_structured_output(PlannerOutput)


    def plan(self, request: str):
        return self._llm.invoke(
            [
                SystemMessage(content=PLANNER_SYSTEM_PROMPT),
                HumanMessage(content=request)
            ]
        )
