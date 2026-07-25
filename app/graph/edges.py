from langgraph.graph import END


def next_after_input(_):
    return "process"


def next_after_process(_):
    return "output"


def next_after_output(_):
    return END