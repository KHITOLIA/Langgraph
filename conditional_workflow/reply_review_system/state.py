from typing import TypedDict, Literal
from pydantic import BaseModel, Field

class SentimentSchema(BaseModel):
    sentiment : Literal["positive", "negative"]


class DiagnosisSchema(BaseModel):
    issue_type : Literal["UX", "performance", "bug", "support", "other"] = Field(description= "the category of issue mentioned in the review")
    tone : Literal["angry", "frustrated", "disappointed", "calm"] = Field(description = "The emotion of the customer shown in the review")
    urgency : Literal["low", "medium", "high"] = Field(description = "How urgenct or critical the issue is to be resolved")

class ReviewState(TypedDict):
    review : str
    sentiment : Literal['positive', 'negative']
    diagnosis  : dict
    response : str
