from app.accounts.constants import (
    NAME_MAX_LENGTH,
    NAME_MIN_LENGTH,
    NUMBER_MAX_LENGTH,
    NUMBER_MIN_LENGTH,
    NOTE_MAX_LENGTH,
)

NAME = "Livret"
NAME_NEW = "new"
NUMBER = "1234"
NUMBER_NEW = "12345"
NOTE = "testa"
NOTE_NEW = "testb"


def test_create_account_only_name(client):
    r = client.post("/api/accounts", json={"name": NAME})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME


def test_create_account_name_has_min_length(client):
    for i in range(NAME_MIN_LENGTH):
        r = client.post("/api/accounts", json={"name": "a" * i})
        assert r.status_code == 400
    r = client.post("/api/accounts", json={"name": "a" * NAME_MIN_LENGTH})
    assert r.status_code == 201


def test_create_account_name_has_max_length(client):
    r = client.post("/api/accounts", json={"name": "a" * NAME_MAX_LENGTH})
    assert r.status_code == 201
    r = client.post("/api/accounts", json={"name": "a" * (NAME_MAX_LENGTH + 1)})
    assert r.status_code == 400


def test_create_account_name_is_unique(client):
    r = client.post("/api/accounts", json={"name": NAME})
    assert r.status_code == 201
    r = client.post("/api/accounts", json={"name": NAME})
    assert r.status_code == 409


def test_create_account_has_number(client):
    r = client.post("/api/accounts", json={"name": NAME, "number": NUMBER})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME
    assert rj["number"] == NUMBER


def test_create_account_number_has_min_length(client):
    for i in range(NUMBER_MIN_LENGTH):
        r = client.post("/api/accounts", json={"name": NAME, "number": "a" * i})
        assert r.status_code == 400
    r = client.post(
        "/api/accounts", json={"name": NAME, "number": "a" * NUMBER_MIN_LENGTH}
    )
    assert r.status_code == 201


def test_create_account_number_has_max_length(client):
    r = client.post(
        "/api/accounts", json={"name": "Compte", "number": "a" * NUMBER_MAX_LENGTH}
    )
    assert r.status_code == 201
    r = client.post(
        "/api/accounts", json={"name": "Autre", "number": "a" * (NUMBER_MAX_LENGTH + 1)}
    )
    assert r.status_code == 400


def test_create_account_has_note(client):
    r = client.post("/api/accounts", json={"name": NAME, "note": NOTE})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME
    assert rj["note"] == NOTE


def test_create_account_has_number_and_note(client):
    r = client.post(
        "/api/accounts", json={"name": NAME, "number": NUMBER, "note": NOTE}
    )
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME
    assert rj["number"] == NUMBER
    assert rj["note"] == NOTE


def test_create_account_note_has_max_length(client):
    r = client.post(
        "/api/accounts", json={"name": "Compte", "note": "a" * NOTE_MAX_LENGTH}
    )
    assert r.status_code == 201
    r = client.post(
        "/api/accounts", json={"name": "Autre", "note": "a" * (NOTE_MAX_LENGTH + 1)}
    )
    assert r.status_code == 400


def test_patch_account_one_field(client):
    r = client.post(
        "/api/accounts", json={"name": NAME, "number": NUMBER, "note": NOTE}
    )
    assert r.status_code == 201

    r = client.patch("/api/accounts/1", json={"name": NAME_NEW})
    assert r.status_code == 200
    rj = r.get_json()
    assert rj["name"] == NAME_NEW

    r = client.patch("/api/accounts/1", json={"number": NUMBER_NEW})
    assert r.status_code == 200
    rj = r.get_json()
    assert rj["number"] == NUMBER_NEW

    r = client.patch("/api/accounts/1", json={"note": NOTE_NEW})
    assert r.status_code == 200
    rj = r.get_json()
    assert rj["note"] == NOTE_NEW


def test_patch_account_all_fields(client):
    r = client.post(
        "/api/accounts", json={"name": NAME, "number": NUMBER, "note": NOTE}
    )
    assert r.status_code == 201

    r = client.patch(
        "/api/accounts/1",
        json={"name": NAME_NEW, "number": NUMBER_NEW, "note": NOTE_NEW},
    )
    assert r.status_code == 200
    rj = r.get_json()
    assert rj["name"] == NAME_NEW
    assert rj["number"] == NUMBER_NEW
    assert rj["note"] == NOTE_NEW


def test_delete_account(client):
    r = client.delete("/api/accounts/1")
    assert r.status_code == 404

    r = client.post("/api/accounts", json={"name": NAME})
    assert r.status_code == 201
    r = client.delete("/api/accounts/1")
    assert r.status_code == 204


def test_all_account(client):
    r = client.get("/api/accounts")
    rj = r.get_json()
    assert rj == []

    r = client.post("/api/accounts", json={"name": NAME})
    assert r.status_code == 201
    r = client.post("/api/accounts", json={"name": NAME_NEW})
    assert r.status_code == 201
    r = client.get("/api/accounts")
    rj = r.get_json()
    assert rj[0]["name"] == NAME
    assert rj[1]["name"] == NAME_NEW


def test_search_account(client):
    r = client.post("api/accounts/search", json={"name": NAME})
    assert r.status_code == 200
    rj = r.get_json()
    assert rj == []

    r = client.post("/api/accounts", json={"name": NAME})
    assert r.status_code == 201
    r = client.post("api/accounts/search", json={"name": NAME})
    assert r.status_code == 200
