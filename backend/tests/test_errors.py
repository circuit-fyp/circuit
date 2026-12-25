from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.errors import register_error_handlers

app = FastAPI()
register_error_handlers(app)


@app.get("/items/{item_id}")
def get_item(item_id: int) -> int:
    return item_id


@app.get("/crash")
def crash() -> None:
    raise RuntimeError("secret detail")


client = TestClient(app, raise_server_exceptions=False)


def test_unknown_route_returns_not_found():
    response = client.get("/nope")

    assert response.status_code == 404
    assert response.json() == {"error": {"code": "NOT_FOUND", "message": "Not Found"}}


def test_invalid_input_names_the_field():
    response = client.get("/items/abc")

    assert response.status_code == 422
    error = response.json()["error"]
    assert error["code"] == "VALIDATION_ERROR"
    assert "item_id" in error["message"]


def test_crash_hides_the_real_error():
    response = client.get("/crash")

    assert response.status_code == 500
    assert response.json()["error"]["code"] == "INTERNAL_SERVER_ERROR"
    assert "secret detail" not in response.text
