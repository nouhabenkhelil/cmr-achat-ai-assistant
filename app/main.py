import logging
import time

from fastapi import FastAPI
from starlette.requests import Request

from app.api.routes import (
    chat,
    file_profiles,
    health,
    mapping,
    purchase_data,
    purchase_normalization,
    purchase_tools,
    tool_execution,
)
from app.core.config import get_settings
from app.core.logging_config import configure_logging


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level, settings.log_file_path)
    logger = logging.getLogger(__name__)

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Backend initial pour le Chatbot Assistant IA Achats.",
    )

    @app.middleware("http")
    async def log_http_requests(request: Request, call_next):
        start_time = time.perf_counter()
        try:
            response = await call_next(request)
        except Exception:
            duration_ms = int((time.perf_counter() - start_time) * 1000)
            logger.exception(
                "request_failed method=%s path=%s duration_ms=%s",
                request.method,
                request.url.path,
                duration_ms,
            )
            raise

        duration_ms = int((time.perf_counter() - start_time) * 1000)
        logger.info(
            "request_completed method=%s path=%s status_code=%s duration_ms=%s",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
        )
        return response

    app.include_router(health.router, prefix="/api", tags=["health"])
    app.include_router(chat.router, prefix="/api", tags=["chat"])
    app.include_router(purchase_data.router, prefix="/api", tags=["purchase-data"])
    app.include_router(file_profiles.router, prefix="/api", tags=["file-profiles"])
    app.include_router(mapping.router, prefix="/api", tags=["mapping"])
    app.include_router(purchase_tools.router, prefix="/api", tags=["purchase-tools"])
    app.include_router(
        purchase_normalization.router,
        prefix="/api",
        tags=["purchase-normalization"],
    )
    app.include_router(
        tool_execution.router,
        prefix="/api",
        tags=["purchase-tool-execution"],
    )

    return app


app = create_app()
