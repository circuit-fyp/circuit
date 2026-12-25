from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.core.database import get_session
from app.main import app

client = TestClient(app, raise_server_exceptions=False)


class WorkingSession:
    def execute(self, statement):
        return None


class BrokenSession:
    def execute(self, statement):
        raise ConnectionError("secret host name")


@pytest.fixture(autouse=True)
def reset_overrides() -> Iterator[None]:
    yield
    app.dependency_overrides.clear()


def test_database_health_returns_ok():
    app.dependency_overrides[get_session] = WorkingSession

    response = client.get("/health/database")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_database_failure_hides_the_real_error():
    app.dependency_overrides[get_session] = BrokenSession

    response = client.get("/health/database")

    assert response.status_code == 500
    assert response.json()["error"]["code"] == "INTERNAL_SERVER_ERROR"
    assert "secret host name" not in response.text
