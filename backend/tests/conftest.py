import os

# MUST come before any `app` import: settings are read (and cached) on import,
# and real environment variables override the .env file.
os.environ["DB_NAME"] = "orbit_test"

import pytest
from fastapi.testclient import TestClient

import app.db.models  # noqa: F401  (registers tables on Base.metadata)
from app.core.config import get_settings
from app.db.base import Base
from app.db.session import engine
from app.main import app

if not get_settings().db_name.endswith("_test"):
    raise RuntimeError("Refusing to run tests against a non-test database")

PASSWORD = "password123"


@pytest.fixture(scope="session", autouse=True)
def test_schema():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture(autouse=True)
def clean_tables():
    yield
    with engine.begin() as conn:
        for table in reversed(Base.metadata.sorted_tables):  # children first
            conn.execute(table.delete())


@pytest.fixture
def client():
    # raise_server_exceptions=False lets our 500 handler respond like in production
    with TestClient(app, raise_server_exceptions=False) as c:
        yield c


def register_and_login(client, email):
    r = client.post("/auth/register", json={"email": email, "password": PASSWORD})
    assert r.status_code == 201, r.text
    r = client.post("/auth/login", data={"username": email, "password": PASSWORD})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


@pytest.fixture
def headers_a(client):
    return register_and_login(client, "a@example.com")


@pytest.fixture
def headers_b(client):
    return register_and_login(client, "b@example.com")