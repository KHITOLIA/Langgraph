from graph import graph_workflow

input_dict = {
    "runs" : int(input("Enter the runs scored : ")),
    "balls" : int(input("Enter the number of balls played : ")),
    "fours" : int(input("Enter the fours scored : ")),
    "sixes" : int(input("Enter the sixes scored : "))

}

final_state = graph_workflow(initial_state = input_dict )
for item in final_state.items():
    if item[0] == "summary":
        print(f"{item[0]} : {item[1]}")