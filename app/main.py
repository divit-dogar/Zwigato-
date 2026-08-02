from fastapi import FastAPI

from app.api.v1.api import api_router
from app.core.config import settings
from app.core.logger import configure_logging, get_logger
from app.middleware.logging_middleware import LoggingMiddleware


# Configure application logging
configure_logging()

logger = get_logger(__name__)


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


# Register middleware
app.add_middleware(LoggingMiddleware)


# Register API routes
app.include_router(
    api_router,
    prefix="/api/v1",
)


@app.get("/health")
def health():
    logger.info("Health endpoint accessed")

    return {
        "status": "healthy",
    }


@app.get("/")
def root():
    logger.info("Root endpoint accessed")

    return {
        "message": "Zwigato API is running through Nginx",
    }