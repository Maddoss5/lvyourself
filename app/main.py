import fastapi

from app.core.config import get_settings

app = fastapi.FastAPI()


settings = get_settings()


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
        "app_environment": settings.APP_ENVIRONMENT,
        "app_debug": str(settings.APP_DEBUG),
    }
