from langgraph.graph import StateGraph, START, END
from state import QuadState
from nodes import show_equation, find_discriminant, real_roots, repeated_roots, no_real_roots, check_condition

def create_workflow(input_data):
    graph = StateGraph(QuadState)

    # add nodes functions
    graph.add_node("show_equation", show_equation)
    graph.add_node("find_discriminant",find_discriminant)
    graph.add_node("real_roots", real_roots)
    graph.add_node("repeated_roots", repeated_roots)
    graph.add_node("no_real_roots", no_real_roots)

    # connections by edges
    graph.add_edge(START, "show_equation")
    graph.add_edge("show_equation", "find_discriminant")

    graph.add_conditional_edges("find_discriminant", check_condition)

    graph.add_edge("real_roots", END)
    graph.add_edge("repeated_roots" , END)
    graph.add_edge("no_real_roots", END)

    workflow = graph.compile()
    output = workflow.invoke(input_data)
    return output