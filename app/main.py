import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.errors import AppError
from app.logger import setup_logging
from app.routes import router

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title="Interview Service")
app.include_router(router)


@app.exception_handler(AppError)
def handle_app_error(request: Request, exc: AppError):
    logger.warning("%s %s rejected: %s", request.method, request.url.path, exc.message)
    return JSONResponse(status_code=exc.status_code, content={"error": exc.message})


@app.exception_handler(RequestValidationError)
def handle_validation_error(request: Request, exc: RequestValidationError):
    details = [
        {"field": ".".join(str(p) for p in e["loc"]), "message": e["msg"]}
        for e in exc.errors()
    ]
    logger.warning("%s %s invalid input: %s", request.method, request.url.path, details)
    return JSONResponse(status_code=400, content={"error": "Invalid input", "details": details})


@app.exception_handler(Exception)
def handle_unexpected_error(request: Request, exc: Exception):
    logger.error("Unhandled error on %s %s", request.method, request.url.path, exc_info=exc)
    return JSONResponse(status_code=500, content={"error": "Internal server error"})