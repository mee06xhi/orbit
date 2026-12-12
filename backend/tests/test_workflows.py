def create(client, headers, name="My workflow", **extra):
    return client.post("/workflows", json={"name": name, **extra}, headers=headers)


def test_requires_auth(client):
    assert client.get("/workflows").status_code == 401
    assert client.post("/workflows", json={"name": "x"}).status_code == 401


def test_create_workflow(client, headers_a):
    me = client.get("/me", headers=headers_a).json()
    r = create(client, headers_a, "First")
    assert r.status_code == 201
    body = r.json()
    assert body["name"] == "First"
    assert body["owner_id"] == me["id"]
    assert body["status"] == "draft"
    assert body["version"] == 1


def test_client_cannot_set_owner_id(client, headers_a):
    me = client.get("/me", headers=headers_a).json()
    r = create(client, headers_a, "Sneaky", owner_id=999)
    assert r.status_code == 201
    assert r.json()["owner_id"] == me["id"]


def test_create_rejects_empty_name(client, headers_a):
    assert create(client, headers_a, "").status_code == 422


def test_list_shows_only_own_workflows(client, headers_a, headers_b):
    create(client, headers_a, "A1")
    create(client, headers_a, "A2")
    create(client, headers_b, "B1")

    a_names = {w["name"] for w in client.get("/workflows", headers=headers_a).json()}
    b_names = {w["name"] for w in client.get("/workflows", headers=headers_b).json()}
    assert a_names == {"A1", "A2"}
    assert b_names == {"B1"}


def test_list_pagination(client, headers_a):
    for i in range(3):
        create(client, headers_a, f"W{i}")
    r = client.get("/workflows?limit=2", headers=headers_a)
    assert len(r.json()) == 2
    r = client.get("/workflows?skip=2&limit=2", headers=headers_a)
    assert len(r.json()) == 1
    assert client.get("/workflows?limit=0", headers=headers_a).status_code == 422
    assert client.get("/workflows?limit=1000", headers=headers_a).status_code == 422


def test_get_own_workflow(client, headers_a):
    wid = create(client, headers_a).json()["id"]
    r = client.get(f"/workflows/{wid}", headers=headers_a)
    assert r.status_code == 200


def test_get_nonexistent_workflow(client, headers_a):
    assert client.get("/workflows/999999", headers=headers_a).status_code == 404


def test_update_is_partial(client, headers_a):
    wid = create(client, headers_a, "Original", description="old").json()["id"]
    r = client.put(f"/workflows/{wid}", json={"description": "new"}, headers=headers_a)
    assert r.status_code == 200
    assert r.json()["name"] == "Original"      # untouched
    assert r.json()["description"] == "new"


def test_delete_workflow(client, headers_a):
    wid = create(client, headers_a).json()["id"]
    assert client.delete(f"/workflows/{wid}", headers=headers_a).status_code == 204
    assert client.get(f"/workflows/{wid}", headers=headers_a).status_code == 404


def test_user_b_cannot_touch_user_a_workflow(client, headers_a, headers_b):
    wid = create(client, headers_a, "Private").json()["id"]

    assert client.get(f"/workflows/{wid}", headers=headers_b).status_code == 404
    assert (
        client.put(f"/workflows/{wid}", json={"name": "hacked"}, headers=headers_b)
    ).status_code == 404
    assert client.delete(f"/workflows/{wid}", headers=headers_b).status_code == 404

    # ...and A's data is intact afterwards
    r = client.get(f"/workflows/{wid}", headers=headers_a)
    assert r.status_code == 200
    assert r.json()["name"] == "Private"