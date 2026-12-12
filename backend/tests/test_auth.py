import base64
import json
from datetime import datetime, timedelta, timezone

import jwt

from app.core.config import get_settings
from app.core.security import create_access_token
from app.db.models import User
from app.db.session import SessionLocal

CREDS = {"email": "user@example.com", "password": "password123"}


def _b64(data: dict) -> str:
    return base64.urlsafe_b64encode(json.dumps(data).encode()).rstrip(b"=").decode()


def test_register_success(client):
    r = client.post("/auth/register", json=CREDS)
    assert r.status_code == 201
    body = r.json()
    assert body["email"] == CREDS["email"]
    assert "password_hash" not in body
    assert "password" not in body


def test_register_duplicate_email(client):
    client.post("/auth/register", json=CREDS)
    r = client.post("/auth/register", json=CREDS)
    assert r.status_code == 409


def test_register_duplicate_email_different_case(client):
    client.post("/auth/register", json=CREDS)
    r = client.post(
        "/auth/register", json={**CREDS, "email": "USER@Example.com"}
    )
    assert r.status_code == 409


def test_register_short_password(client):
    r = client.post("/auth/register", json={**CREDS, "password": "short"})
    assert r.status_code == 422


def test_register_invalid_email(client):
    r = client.post("/auth/register", json={**CREDS, "email": "not-an-email"})
    assert r.status_code == 422


def test_login_success(client):
    client.post("/auth/register", json=CREDS)
    r = client.post(
        "/auth/login",
        data={"username": CREDS["email"], "password": CREDS["password"]},
    )
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"
    assert r.json()["access_token"]


def test_login_wrong_password_and_unknown_email_look_identical(client):
    client.post("/auth/register", json=CREDS)
    wrong_pw = client.post(
        "/auth/login", data={"username": CREDS["email"], "password": "wrongpass1"}
    )
    unknown = client.post(
        "/auth/login", data={"username": "nobody@example.com", "password": "wrongpass1"}
    )
    assert wrong_pw.status_code == unknown.status_code == 401
    assert wrong_pw.json() == unknown.json()  # no user enumeration


def test_me_requires_token(client):
    r = client.get("/me")
    assert r.status_code == 401


def test_me_with_valid_token(client, headers_a):
    r = client.get("/me", headers=headers_a)
    assert r.status_code == 200
    assert r.json()["email"] == "a@example.com"
    assert "password_hash" not in r.json()


def test_me_garbage_token(client):
    r = client.get("/me", headers={"Authorization": "Bearer not.a.token"})
    assert r.status_code == 401


def test_me_tampered_token(client, headers_a):
    token = headers_a["Authorization"].split()[1]
    header, _payload, signature = token.split(".")
    forged_payload = _b64({"sub": "999", "exp": 4102444800})  # year 2100
    forged = f"{header}.{forged_payload}.{signature}"  # old signature, new payload
    r = client.get("/me", headers={"Authorization": f"Bearer {forged}"})
    assert r.status_code == 401


def test_me_expired_token(client):
    user_id = client.post("/auth/register", json=CREDS).json()["id"]
    s = get_settings()
    expired = jwt.encode(
        {"sub": str(user_id), "exp": datetime.now(timezone.utc) - timedelta(minutes=5)},
        s.secret_key.get_secret_value(),
        algorithm=s.jwt_algorithm,
    )
    r = client.get("/me", headers={"Authorization": f"Bearer {expired}"})
    assert r.status_code == 401


def test_me_valid_token_but_user_deleted(client):
    user_id = client.post("/auth/register", json=CREDS).json()["id"]
    token = create_access_token(user_id)
    with SessionLocal() as db:
        db.delete(db.get(User, user_id))
        db.commit()
    r = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 401