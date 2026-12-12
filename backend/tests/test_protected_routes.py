import pytest

PROTECTED = [
    ("GET", "/me"),
    ("GET", "/workflows"),
    ("POST", "/workflows"),
    ("GET", "/workflows/1"),
    ("PUT", "/workflows/1"),
    ("DELETE", "/workflows/1"),
]


@pytest.mark.parametrize("method,path", PROTECTED)
def test_protected_routes_reject_missing_token(client, method, path):
    r = client.request(method, path, json={"name": "x"})
    assert r.status_code == 401
    assert r.headers["www-authenticate"] == "Bearer"