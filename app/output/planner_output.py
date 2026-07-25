from pydantic import BaseModel
from typing import List, Optional


class ToolCall(BaseModel):
    tool_name: str
    purpose: str
    input_required: List[str]


class PlanStep(BaseModel):
    step_number: int
    description: str
    objective: str
    required_tools: List[str]
    expected_output: str


class PlannerOutput(BaseModel):
    request_summary: str

    domain: str

    problem_type: str

    requires_tools: bool

    tools: List[ToolCall]

    execution_plan: List[PlanStep]

    dependencies: List[str]

    risks: List[str]

    missing_information: List[str]

    final_expected_result: str