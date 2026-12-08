from graph import graph_workflow

initial_state = {
    "review": "The software is not so good to use."
}

result = graph_workflow(initial_state)

print("Sentiment:", result["sentiment"])
print("Response:", result["response"])