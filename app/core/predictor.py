import joblib
import numpy as np

from app.config import settings
from app.logger import logger
from app.schemas.request import LoanRequest

model = joblib.load(settings.MODEL_PATH)


def predict(data: LoanRequest):

    logger.info("Prediction request received.")

    features = np.array([[
        data.Gender,
        data.Married,
        data.Dependents,
        data.Education,
        data.Self_Employed,
        data.ApplicantIncome,
        data.CoapplicantIncome,
        data.LoanAmount,
        data.Loan_Amount_Term,
        data.Credit_History,
        data.Property_Area
    ]])

    prediction = model.predict(features)[0]

    probability = model.predict_proba(features)[0]

    confidence = max(probability) * 100

    logger.info(f"Prediction Result : {prediction}")

    return {
        "success": True,
        "message": "Prediction successful",
        "data": {
            "prediction": "Approved" if prediction == 1 else "Rejected",
            "confidence": round(confidence, 2),
            "probability": {
                "Rejected": round(probability[0] * 100, 2),
                "Approved": round(probability[1] * 100, 2)
            }
        }
    }