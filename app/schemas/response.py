from pydantic import BaseModel

class LoanResponse(BaseModel):

    prediction: str

    confidence: float

    probability: dict