from state import QuadState
from typing import Literal

def show_equation(state: QuadState):

    equation = f"{state['a']}x^2{state['b']}x{state['c']}"

    return {"equation" : equation}

def find_discriminant(state : QuadState):
    d = state['b']**2 - 4 * state['a'] * state['c'] 
    return {"discriminant" : d}

def real_roots(state: QuadState):
    root1 = (-state['b'] + state['discriminant']**0.5)/(2 * state['a'])
    root2 = (-state['b'] - state['discriminant']**0.5)/(2 * state['a'])

    result = f"The roots are {root1} and {root2}"
    return {"result" : result}

def repeated_roots(state : QuadState):
    root = -state['b']/(2 * state['a'])

    result = f"Only repeating roots {root}"

    return {"result" : result}

def no_real_roots(state : QuadState):

    return {"result" : "No real roots"}

def check_condition(state : QuadState) -> Literal["real_roots", "repeated_roots", "no_real_roots"]:

    if state['discriminant'] == 0:
        return "repeated_roots"
    elif state['discriminant'] > 0:
        return "real_roots"
    else:
        return "no_real_roots"
    