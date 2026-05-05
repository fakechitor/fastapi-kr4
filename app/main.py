from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.exceptions import (
    CustomExceptionA,
    CustomExceptionB,
    custom_exception_a_handler,
    custom_exception_b_handler,
)
from app.routers import errors, products, users

app = FastAPI(
    title="FastAPI КР4",
    description="Контрольная работа №4 — Alembic, кастомные исключения, валидация, тесты",
    version="1.0.0",
)

# ---------- Task 10.1: Register custom exception handlers ----------
app.add_exception_handler(CustomExceptionA, custom_exception_a_handler)
app.add_exception_handler(CustomExceptionB, custom_exception_b_handler)


# ---------- Task 10.2: Custom validation error handler ----------
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    error_details = [
        {
            "field": " -> ".join(str(loc) for loc in err["loc"]),
            "message": err["msg"],
            "type": err["type"],
        }
        for err in exc.errors()
    ]
    print(f"[VALIDATION ERROR] {request.url}: {error_details}")
    return JSONResponse(
        status_code=422,
        content={"error": "Validation failed", "details": error_details},
    )


# ---------- Routers ----------
app.include_router(products.router)
app.include_router(errors.router)
app.include_router(users.router)
