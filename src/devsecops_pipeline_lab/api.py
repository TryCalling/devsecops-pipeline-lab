from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

from devsecops_pipeline_lab.config import get_settings
from devsecops_pipeline_lab.logging_config import configure_logging
from devsecops_pipeline_lab.security import install_security_middleware


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    configure_logging()
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    docs_url = "/docs" if settings.enable_docs else None
    redoc_url = "/redoc" if settings.enable_docs else None

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url=docs_url,
        redoc_url=redoc_url,
        description="Secure sample service for a DevSecOps pipeline lab.",
        lifespan=lifespan,
    )
    install_security_middleware(app)

    @app.get("/")
    def root() -> dict[str, str]:
        return {"message": settings.app_name}

    @app.get("/api/v1/health/live")
    def live() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/v1/health/ready")
    def ready() -> dict[str, str]:
        return {"status": "ready"}

    @app.get("/api/v1/info")
    def info() -> dict[str, str]:
        return {
            "service": settings.app_name,
            "version": settings.app_version,
            "owner": settings.service_owner,
            "security_contact": settings.security_contact,
            "environment": settings.app_env,
        }

    if settings.enable_metrics:
        Instrumentator().instrument(app).expose(app, include_in_schema=False)

    return app


app = create_app()


def run() -> None:
    settings = get_settings()
    uvicorn.run(
        "devsecops_pipeline_lab.api:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=True,
    )
