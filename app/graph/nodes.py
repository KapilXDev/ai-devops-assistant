from app.graph.state import GraphState
from app.llm.provider import get_llm

llm = get_llm()


async def llm_node(
    state: GraphState,
) -> GraphState:
    """
    Calls the LLM and stores the response.
    """

    response = await llm.ainvoke(
        state["message"]
    )

    return {
        "message": state["message"],
        "response": response.content,
    }