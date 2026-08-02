from fastapi import FastAPI

from app.api.v1.api import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/")
def root():
    return {
        "message": "Zwigato API is running through Nginx"
    }