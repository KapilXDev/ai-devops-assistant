from langgraph.graph import END, START, StateGraph

from app.graph.state import GraphState
from app.graph.nodes import (
    input_node,
    process_node,
    output_node,
)


workflow = StateGraph(GraphState)

workflow.add_node("input", input_node)
workflow.add_node("process", process_node)
workflow.add_node("output", output_node)

workflow.add_edge(START, "input")
workflow.add_edge("input", "process")
workflow.add_edge("process", "output")
workflow.add_edge("output", END)

graph = workflow.compile()