import time

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logger import get_logger


logger = get_logger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self,
        request: Request,
        call_next,
    ):
        start_time = time.perf_counter()

        logger.info(
            "Request started | method=%s | path=%s | client=%s",
            request.method,
            request.url.path,
            request.client.host if request.client else "unknown",
        )

        try:
            response = await call_next(request)

        except Exception:
            logger.exception(
                "Unhandled request error | method=%s | path=%s",
                request.method,
                request.url.path,
            )
            raise

        duration = time.perf_counter() - start_time

        logger.info(
            "Request completed | method=%s | path=%s | status=%s | duration=%.3fs",
            request.method,
            request.url.path,
            response.status_code,
            duration,
        )

        return response