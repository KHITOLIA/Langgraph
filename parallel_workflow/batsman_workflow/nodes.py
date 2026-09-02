from state import BatsmanState

def calculate_strike_rate(state : BatsmanState):
    strike_rate = round((state['runs']/state['balls'])*100, 2)
    state['sr'] = strike_rate
    return {"sr" : strike_rate}

def calculate_bpb(state:BatsmanState):
    bpb = round((state['balls'] / (state['fours'] + state['sixes'])), 2)
    state['bpb'] = bpb
    return {"bpb" : bpb}

def calculate_boundary_percent(state:BatsmanState):
    boundary_percent = round((((state['fours'] * 4) + (state['sixes'] * 6))/state['runs']) * 100, 2)
    state['boundary_percent']  = boundary_percent
    return {"boundary_percent" : boundary_percent}

def summary(state: BatsmanState):
    summary = f'''
Strike rate : {state['sr']}
BPB : {state['bpb']}
Boundary Percent(%) : {state['boundary_percent']}'''
    state['summary'] = summary
    return {"summary" : summary}
