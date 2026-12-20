"""Health endpoint with truthful dependency status."""
from fastapi import APIRouter
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from app.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health", summary="Check API and configured dependencies")
async def health() -> dict:
    settings = get_settings()
    result = {
        "service": "mea-boko-central-admin",
        "status": "ok",
        "environment": settings.app_env,
        "database": "not_configured",
    }

    if settings.database_url:
        engine = create_async_engine(settings.database_url, pool_pre_ping=True)
        try:
            async with engine.connect() as connection:
                await connection.execute(text("SELECT 1"))
            result["database"] = "ok"
        except Exception:
            result["database"] = "unavailable"
            result["status"] = "degraded"
        finally:
            await engine.dispose()

    return result
