from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import status

from app.core.exceptions import (
    AppException,
    NotFoundException,
    ValidationException,
)


def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": exc.message,
            "path": request.url.path,
        },
    )


def not_found_exception_handler(request: Request, exc: NotFoundException):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "error": exc.message,
            "path": request.url.path,
        },
    )


def validation_exception_handler(request: Request, exc: ValidationException):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": exc.message,
            "path": request.url.path,
        },
    )
