from state import QuadState


def calculate_discriminant(state : QuadState):
    d = state['b'] ** 2 - (4 * state['a'] * state['c'])
    return {"discriminant" : d}

def real_roots(state : QuadState):
    root1 = (-state['b'] + state['discriminant']**0.5)/(2 * state['a'])
    root2 = (-state['b'] + state['discriminant']**0.5)/(2 * state['a'])
    result = f"The roots are {root1} and {root2}"
    return {"result" : result}

def no_real_roots(state : QuadState):
    result = 'No real roots'
    return {"result" : result}

def repeated_roots(state : QuadState):
    root = (-state['b'])/(2 * state['a'])
    result = f'Only repeating root is {root}'
    return {"result" : result}

def check_condition(state : QuadState):
    if state['discriminant'] == 0:
        return "repeated_roots"
    elif state['discriminant'] > 0:
        return "real_repeated_roots"
    else:
        return "no_real_roots"