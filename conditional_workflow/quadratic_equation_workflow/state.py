from typing import TypedDict, Literal

class QuadState(TypedDict):

    a : int
    b : int
    c : int

    equation : str
    discriminant : str
    result : str
