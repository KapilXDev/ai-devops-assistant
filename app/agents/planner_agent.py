from app.output.planner_output import PlannerOutput
from services.planner_service import PlannerService


class PlannerAgent:

    def __init__(self, planner_service: PlannerService):
        self._planner_service = planner_service

    def execute(self, request: str) -> PlannerOutput:
        return self._planner_service.plan(request)