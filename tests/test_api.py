from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_home():

    response = client.get("/api/v1/")

    assert response.status_code == 200

def test_prediction():

    payload = {
        "Gender": 1,
        "Married": 1,
        "Dependents": 0,
        "Education": 1,
        "Self_Employed": 0,
        "ApplicantIncome": 5000,
        "CoapplicantIncome": 2000,
        "LoanAmount": 150,
        "Loan_Amount_Term": 360,
        "Credit_History": 1,
        "Property_Area": 2
    }

    response = client.post(
        "/api/v1/predict",
        json=payload
    )

    assert response.status_code == 200

    body = response.json()

    assert body["success"] is True

    assert "prediction" in body["data"]