import joblib

from app.config import settings

model = joblib.load(settings.MODEL_PATH)


def get_model():
    return model