from pydantic import BaseModel

class LeadScoreResponse(BaseModel):

    score: int

    category: str

    insights: str