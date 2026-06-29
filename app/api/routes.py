from fastapi import APIRouter

from app.core.predictor import predict
from app.schemas.request import LoanRequest
from app.schemas.response import ApiResponse

router = APIRouter(
    prefix="/api/v1",
    tags=["Loan Prediction"]
)


@router.get("/")
def home():
    return {
        "message": "Loan Prediction API v1"
    }


@router.post(
    "/predict",
    response_model=ApiResponse
)
def predict_loan(data: LoanRequest):

    result = predict(data)

    return {
        "success": True,
        "message": "Prediction successful",
        "data": result
    }