import numpy as np

from app.logger import logger
from app.schemas.request import LoanRequest
from app.exceptions import PredictionException

def predict(
    data: LoanRequest,
    model
):

    try:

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

        logger.info("Prediction completed.")

        return {

            "prediction":
            "Approved" if prediction else "Rejected",

            "confidence":
            round(confidence, 2),

            "probability": {

                "Approved":
                round(probability[1] * 100, 2),

                "Rejected":
                round(probability[0] * 100, 2)

            }
        }

    except Exception as e:

        logger.exception(e)

        raise PredictionException() from e