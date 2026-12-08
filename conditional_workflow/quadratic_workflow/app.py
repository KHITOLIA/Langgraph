from graph import graph_workflow

initial_state = {
    'a':-2, 
    'b': 4,
    'c': 2
}

response = graph_workflow(initial_state)
print(response)