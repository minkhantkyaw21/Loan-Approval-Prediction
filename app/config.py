from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Loan Prediction API"
    VERSION: str = "1.0.0"
    MODEL_PATH: str = "app/models/loan_model.pkl"

    class Config:
        env_file = ".env"


settings = Settings()