# define the state
from typing import TypedDict
import numpy as np
class QuadState(TypedDict):
    a : int
    b : int
    c : int

    # equation : str
    discriminant : float
    result : str
