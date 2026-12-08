from langgraph.graph import StateGraph, START, END
from state import QuadState
from node import calculate_discriminant, real_roots, no_real_roots, repeated_roots, check_condition

def graph_workflow(initial_state):

    graph = StateGraph(QuadState)

    graph.add_node('calculate_discriminant', calculate_discriminant)
    graph.add_node('real_roots', real_roots)
    graph.add_node('repeated_roots', repeated_roots)
    graph.add_node('no_real_roots', no_real_roots)


    graph.add_edge(START, 'calculate_discriminant')

    graph.add_conditional_edges('calculate_discriminant', check_condition)
    graph.add_edge('real_roots', END)
    graph.add_edge('repeated_roots', END)
    graph.add_edge('no_real_roots', END)

    workflow = graph.compile()
    return workflow.invoke(initial_state)
