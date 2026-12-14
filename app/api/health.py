from fastapi import APIRouter

from app.config import get_settings

router = APIRouter(tags=["system"])


@router.get("/health", summary="Check API availability")
async def health() -> dict[str, object]:
    settings = get_settings()
    return {
        "status": "ok",
        "service": settings.app_name,
        "environment": settings.app_env,
        "integrations": {
            "openai": "configured" if settings.openai_api_key else "not_configured",
            "xai": "configured" if settings.xai_api_key else "not_configured",
            "supabase": "configured"
            if settings.supabase_url and settings.supabase_anon_key
            else "not_configured",
        },
    }
