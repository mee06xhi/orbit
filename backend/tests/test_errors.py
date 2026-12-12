from app.db.session import get_db
from app.main import app


def test_404_uses_error_envelope(client):
    r = client.get("/nonexistent")
    assert r.status_code == 404
    assert r.json()["error"]["code"] == "http_404"


def test_401_keeps_www_authenticate_header(client):
    r = client.get("/me")
    assert r.status_code == 401
    assert r.headers["www-authenticate"] == "Bearer"
    assert "error" in r.json()


def test_validation_error_names_the_field(client, headers_a):
    r = client.post("/workflows", json={"name": ""}, headers=headers_a)
    assert r.status_code == 422
    body = r.json()["error"]
    assert body["code"] == "validation_error"
    assert any(d["field"] == "name" for d in body["details"])


def test_unhandled_error_hides_internals(client):
    def broken_db():
        raise RuntimeError("secret internal detail")
        yield  # makes this a generator, like the real get_db

    app.dependency_overrides[get_db] = broken_db
    try:
        r = client.get("/health/db")
    finally:
        app.dependency_overrides.clear()

    assert r.status_code == 500
    assert r.json() == {
        "error": {"code": "internal_error", "message": "Internal server error"}
    }
    assert "secret internal detail" not in r.text
    assert "Traceback" not in r.text