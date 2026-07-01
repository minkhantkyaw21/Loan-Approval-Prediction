from app.schemas.request import LoanRequest
from app.services.model_service import get_model
from app.core.predictor import predict

def test_predictor():

    model = get_model()

    request = LoanRequest(
        Gender=1,
        Married=1,
        Dependents=0,
        Education=1,
        Self_Employed=0,
        ApplicantIncome=5000,
        CoapplicantIncome=2000,
        LoanAmount=150,
        Loan_Amount_Term=360,
        Credit_History=1,
        Property_Area=2
    )

    result = predict(request, model)

    assert "prediction" in result

    assert "confidence" in result

    assert "probability" in result