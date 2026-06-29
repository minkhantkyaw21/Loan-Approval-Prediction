from pydantic import BaseModel


class Probability(BaseModel):
    Approved: float
    Rejected: float


class PredictionData(BaseModel):
    prediction: str
    confidence: float
    probability: Probability


class ApiResponse(BaseModel):
    success: bool
    message: str
    data: PredictionData