import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.config import settings
from app.core.security import hash_password, verify_password, create_access_token
from app.providers.schemas import ProviderRequest
from app.providers.errors import ProviderError
from app.providers.circuit_breaker import CircuitBreaker

client = TestClient(app)


def test_health_live():
    response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "alive"}


def test_settings_validation():
    assert settings.app_name == "ExplainBack AI"
    assert settings.access_token_expire_minutes == 30


def test_password_hashing():
    pwd = "SecurePassword123!"
    hashed = hash_password(pwd)
    assert verify_password(pwd, hashed)
    assert not verify_password("WrongPassword", hashed)


def test_circuit_breaker():
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout=1.0)
    assert cb.allow_request()
    cb.record_failure()
    assert cb.allow_request()
    cb.record_failure()
    assert not cb.allow_request()


def test_provider_request_schema():
    req = ProviderRequest(
        task_type="QUESTION_GENERATION",
        system_instruction="You are an AI teacher.",
        user_content="Explain variables.",
        request_id="12345678-1234-5678-1234-567812345678",
    )
    assert req.task_type == "QUESTION_GENERATION"
    assert req.maximum_output_tokens == 2048
