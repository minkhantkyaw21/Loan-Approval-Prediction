import joblib

from app.config import settings
from app.exceptions import ModelNotLoadedException

try:

    model = joblib.load(settings.MODEL_PATH)

except Exception as e:

    raise ModelNotLoadedException() from e

def get_model():

    return model