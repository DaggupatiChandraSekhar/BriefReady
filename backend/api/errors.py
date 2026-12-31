
"""
BriefReady API Error Handling
"""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException


def create_error_response(
    status_code: int,
    code: str,
    message: str,
) -> JSONResponse:

    return JSONResponse(
        status_code=status_code,
        content={
            "error": {
                "code": code,
                "message": message,
            }
        },
    )


def register_error_handlers(app: FastAPI) -> None:

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request,
        exc: StarletteHTTPException,
    ):

        error_map = {
            400: (
                "EMPTY_REQUEST",
                "Please enter a project request before analyzing.",
            ),
            413: (
                "REQUEST_TOO_LONG",
                "Project request cannot exceed 10,000 characters.",
            ),
            429: (
                "RATE_LIMIT_EXCEEDED",
                "Too many requests. Please try again later.",
            ),
            500: (
                "ANALYSIS_FAILED",
                "Project analysis could not be completed.",
            ),
        }

        code, message = error_map.get(
            exc.status_code,
            (
                "HTTP_ERROR",
                "The request could not be processed.",
            ),
        )

        return create_error_response(
            exc.status_code,
            code,
            message,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ):

        return create_error_response(
            422,
            "INVALID_BODY",
            "The request body is invalid.",
        )

    @app.exception_handler(Exception)
    async def unexpected_exception_handler(
        request: Request,
        exc: Exception,
    ):

        return create_error_response(
            500,
            "ANALYSIS_FAILED",
            "An unexpected server error occurred.",
        )
