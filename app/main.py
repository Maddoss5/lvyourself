from fastapi import FastAPI

from app.core.config import get_settings
from app.core.exceptions import register_exception_handlers

settings = get_settings()
app = FastAPI(title=settings.APP_NAME,debug=settings.APP_DEBUG)

register_exception_handlers(app)


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
        "app_environment": settings.APP_ENVIRONMENT,
        "app_debug": str(settings.APP_DEBUG),
    }
