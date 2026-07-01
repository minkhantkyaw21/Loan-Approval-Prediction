from fastapi import Request
from fastapi.responses import JSONResponse

from app.logger import logger


class ModelNotLoadedException(Exception):
    pass


class PredictionException(Exception):
    pass


async def global_exception_handler(
    request: Request,
    exc: Exception
):

    logger.exception(exc)

    if isinstance(exc, ModelNotLoadedException):

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": "Machine Learning model could not be loaded."
            }
        )

    if isinstance(exc, PredictionException):

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": "Prediction failed."
            }
        )

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal Server Error"
        }
    )