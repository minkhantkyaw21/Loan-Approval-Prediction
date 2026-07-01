from fastapi import APIRouter
from fastapi import Depends

from app.schemas.request import LoanRequest
from app.schemas.response import ApiResponse

from app.dependencies import get_prediction_model

from app.core.predictor import predict

router = APIRouter(
    prefix="/api/v1",
    tags=["Loan Prediction"]
)


@router.get("/")
def home():
    return {
        "success": True,
        "message": "Loan Prediction API v1"
    }


@router.post(
    "/predict",
    response_model=ApiResponse
)
def predict_loan(

    data: LoanRequest,

    model=Depends(get_prediction_model)

):

    result = predict(data, model)

    return {

        "success": True,

        "message": "Prediction successful",

        "data": result

    }
