from fastapi import APIRouter

from app.schemas.request import LoanRequest
from app.core.predictor import predict

router = APIRouter()


@router.get("/")
def home():
    return {
        "success": True,
        "message": "Loan Prediction API is running."
    }


@router.post("/predict")
def predict_loan(data: LoanRequest):
    return predict(data)