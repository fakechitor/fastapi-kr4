from fastapi import Request
from fastapi.responses import JSONResponse
from app.schemas import ErrorResponse


class CustomExceptionA(Exception):
    """Raised when a required condition is not met (400)."""

    def __init__(self, detail: str = "Condition not met"):
        self.detail = detail
        self.status_code = 400


class CustomExceptionB(Exception):
    """Raised when a requested resource does not exist (404)."""

    def __init__(self, detail: str = "Resource not found"):
        self.detail = detail
        self.status_code = 404


async def custom_exception_a_handler(request: Request, exc: CustomExceptionA) -> JSONResponse:
    print(f"[ERROR] CustomExceptionA at {request.url}: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error="CustomExceptionA",
            detail=exc.detail,
            status_code=exc.status_code,
        ).model_dump(),
    )


async def custom_exception_b_handler(request: Request, exc: CustomExceptionB) -> JSONResponse:
    print(f"[ERROR] CustomExceptionB at {request.url}: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error="CustomExceptionB",
            detail=exc.detail,
            status_code=exc.status_code,
        ).model_dump(),
    )
