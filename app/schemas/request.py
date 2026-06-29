from pydantic import BaseModel, Field

class LoanRequest(BaseModel):

    Gender: int = Field(..., ge=0, le=1)

    Married: int = Field(..., ge=0, le=1)

    Dependents: int = Field(..., ge=0, le=3)

    Education: int = Field(..., ge=0, le=1)

    Self_Employed: int = Field(..., ge=0, le=1)

    ApplicantIncome: float = Field(..., gt=0)

    CoapplicantIncome: float = Field(..., ge=0)

    LoanAmount: float = Field(..., gt=0)

    Loan_Amount_Term: float = Field(..., gt=0)

    Credit_History: int = Field(..., ge=0, le=1)

    Property_Area: int = Field(..., ge=0, le=2)