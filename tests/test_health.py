from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.main import app

settings = get_settings()



client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    json_response = response.json()
    assert json_response["status"] == "ok"
    assert json_response["app_name"] == settings.APP_NAME
    assert json_response["app_version"] == settings.APP_VERSION
    assert json_response["app_environment"] == settings.APP_ENVIRONMENT
    assert json_response["app_debug"] == str(settings.APP_DEBUG)
