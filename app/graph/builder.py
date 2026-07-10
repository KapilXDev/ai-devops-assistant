from langgraph.graph import START
from langgraph.graph import END
from langgraph.graph import StateGraph

from app.graph.state import GraphState
from app.graph.nodes import llm_node


def build_graph():

    graph = StateGraph(GraphState)

    graph.add_node(
        "llm",
        llm_node,
    )

    graph.add_edge(
        START,
        "llm",
    )

    graph.add_edge(
        "llm",
        END,
    )

    return graph.compile()