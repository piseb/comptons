from app.categories.constants import (
    NAME_MAX_LENGTH,
    NAME_MIN_LENGTH,
    NOTE_MAX_LENGTH,
)

NAME = "Voiture"
NAME_NEW = "Moto"
NOTE = "testa"
NOTE_NEW = "testb"


def test_create_category_only_name(client):
    r = client.post("/api/categories", json={"name": NAME})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME


def test_create_category_name_has_min_length(client):
    for i in range(NAME_MIN_LENGTH):
        r = client.post("/api/categories", json={"name": "a" * i})
        assert r.status_code == 400
    r = client.post("/api/categories", json={"name": "a" * NAME_MIN_LENGTH})
    assert r.status_code == 201


def test_create_category_name_has_max_length(client):
    r = client.post("/api/categories", json={"name": "a" * NAME_MAX_LENGTH})
    assert r.status_code == 201
    r = client.post("/api/categories", json={"name": "a" * (NAME_MAX_LENGTH + 1)})
    assert r.status_code == 400


def test_create_category_name_is_unique(client):
    r = client.post("/api/categories", json={"name": NAME})
    assert r.status_code == 201
    r = client.post("/api/categories", json={"name": NAME})
    assert r.status_code == 409


def test_create_category_has_note(client):
    r = client.post("/api/categories", json={"name": NAME, "note": NOTE})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME
    assert rj["note"] == NOTE


def test_create_category_note_has_max_length(client):
    r = client.post(
        "/api/categories", json={"name": "Compte", "note": "a" * NOTE_MAX_LENGTH}
    )
    assert r.status_code == 201
    r = client.post(
        "/api/categories", json={"name": "Autre", "note": "a" * (NOTE_MAX_LENGTH + 1)}
    )
    assert r.status_code == 400


def test_patch_category_one_field(client):
    r = client.post("/api/categories", json={"name": NAME, "note": NOTE})
    assert r.status_code == 201

    r = client.patch("/api/categories/1", json={"name": NAME_NEW})
    assert r.status_code == 200
    rj = r.get_json()
    assert rj["name"] == NAME_NEW

    r = client.patch("/api/categories/1", json={"note": NOTE_NEW})
    assert r.status_code == 200
    rj = r.get_json()
    assert rj["note"] == NOTE_NEW


def test_patch_category_all_fields(client):
    r = client.post(
        "/api/categories", json={"name": NAME, "note": NOTE}
    )
    assert r.status_code == 201

    r = client.patch(
        "/api/categories/1",
        json={"name": NAME_NEW, "note": NOTE_NEW},
    )
    assert r.status_code == 200
    rj = r.get_json()
    assert rj["name"] == NAME_NEW
    assert rj["note"] == NOTE_NEW


def test_delete_category(client):
    r = client.delete("/api/categories/1")
    assert r.status_code == 404

    r = client.post("/api/categories", json={"name": NAME})
    assert r.status_code == 201
    r = client.delete("/api/categories/1")
    assert r.status_code == 204


def test_all_category(client):
    r = client.get("/api/categories")
    rj = r.get_json()
    assert rj == []

    r = client.post("/api/categories", json={"name": NAME})
    assert r.status_code == 201
    r = client.post("/api/categories", json={"name": NAME_NEW})
    assert r.status_code == 201
    r = client.get("/api/categories")
    rj = r.get_json()
    assert rj[0]["name"] == NAME
    assert rj[1]["name"] == NAME_NEW


def test_search_category(client):
    r = client.post("api/categories/search", json={"name": NAME})
    assert r.status_code == 200
    rj = r.get_json()
    assert rj == []

    r = client.post("/api/categories", json={"name": NAME})
    assert r.status_code == 201
    r = client.post("api/categories/search", json={"name": NAME})
    assert r.status_code == 200
