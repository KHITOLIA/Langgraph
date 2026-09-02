from typing import TypedDict, Annotated
import operator
from pydantic import BaseModel, Field

class UPSCState(TypedDict):
    essay : str
    language_feedback : str
    analysis_feedback : str
    clarity_feedback : str
    overall_feedback : str
    individual_scores : Annotated[list[int], operator.add]
    avg_score : float

class EvaluationSchema(BaseModel):
    feedback : str = Field(description = "Detailed Feedback from the essay ")
    score : int = Field(description = "Score of the essay out of 10")

