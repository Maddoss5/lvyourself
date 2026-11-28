from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.exceptions import ConflictError, DomainError, NotFoundError, register_exception_handlers


def create_test_app() -> FastAPI:
    test_app= FastAPI()
    register_exception_handlers(test_app)

    @test_app.get("/not_found")
    def trigger_not_found()-> None:
        raise NotFoundError()

    @test_app.get("/conflict")
    def trigger_conflict()-> None:
        raise ConflictError()

    @test_app.get("/domain_error")
    def trigger_domain_error()-> None:
        raise DomainError("Custom domain error")
    
    return test_app


client = TestClient(create_test_app())


def test_not_found_error_returns_problem_detail()-> None:
    response = client.get("/not_found")
    assert response.status_code == 404
    assert response.json() == {
        "type": "https://example.com/probs/not_found",
        "title": "RESOURCE NOT HERE MARIO",
        "status": 404,
        "error_type": "errors/not_found",
        "detail": "Resource not found"
    }

def test_conflict_error_returns_problem_detail()-> None:
    response = client.get("/conflict")
    assert response.status_code == 409
    assert response.json() == {
        "type": "CONFLICT ERROR",
        "title": "Conflict",
        "status": 409,
        "error_type": "errors/conflict",
        "detail": "Resource conflict"
    }

def test_domain_error_returns_problem_detail()-> None:
    response = client.get("/domain_error")
    assert response.status_code == 500
    assert response.json() == {
        "type": "https://example.com/probs/domain_error",
        "title": "Internal error",
        "status": 500,
        "error_type": "errors/internal",
        "detail": "Custom domain error"
    }


