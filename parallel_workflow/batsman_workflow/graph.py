from langgraph.graph import StateGraph, START, END
from state import BatsmanState
from nodes import calculate_strike_rate, calculate_bpb, calculate_boundary_percent, summary

def graph_workflow(initial_state: dict) ->dict:
    graph = StateGraph(BatsmanState)

    graph.add_node("calculate_strike_rate", calculate_strike_rate)
    graph.add_node("calculate_bpb", calculate_bpb)
    graph.add_node("calculate_boundary_percent",calculate_boundary_percent)
    graph.add_node("summary", summary)

    graph.add_edge(START, "calculate_strike_rate")
    graph.add_edge(START, "calculate_bpb")
    graph.add_edge(START, "calculate_boundary_percent")

    graph.add_edge("calculate_strike_rate", "summary")
    graph.add_edge("calculate_bpb", "summary")
    graph.add_edge("calculate_boundary_percent", "summary")

    graph.add_edge("summary" ,END)

    workflow = graph.compile()
    return workflow.invoke(initial_state)