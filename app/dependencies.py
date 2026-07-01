from app.services.model_service import get_model

def get_prediction_model():
    """
    Dependency Injection
    """
    return get_model()