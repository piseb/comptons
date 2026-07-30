from app.accounts.constants import (
    NAME_MAX_LENGTH,
    NAME_MIN_LENGTH,
    NUMBER_MAX_LENGTH,
    NUMBER_MIN_LENGTH,
    NOTE_MAX_LENGTH,
)

NAME_BASIC = "Livret"


def test_create_account_only_name(client):
    r = client.post("/api/accounts", json={"name": NAME_BASIC})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME_BASIC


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
    r = client.post("/api/accounts", json={"name": NAME_BASIC})
    assert r.status_code == 201
    r = client.post("/api/accounts", json={"name": NAME_BASIC})
    assert r.status_code == 409


def test_create_account_has_number(client):
    r = client.post("/api/accounts", json={"name": NAME_BASIC, "number": "1234"})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME_BASIC
    assert rj["number"] == "1234"


def test_create_account_number_has_min_length(client):
    for i in range(NUMBER_MIN_LENGTH):
        r = client.post("/api/accounts", json={"name": NAME_BASIC, "number": "a" * i})
        assert r.status_code == 400
    r = client.post(
        "/api/accounts", json={"name": NAME_BASIC, "number": "a" * NUMBER_MIN_LENGTH}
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
    r = client.post("/api/accounts", json={"name": NAME_BASIC, "note": "1234"})
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME_BASIC
    assert rj["note"] == "1234"


def test_create_account_has_number_and_note(client):
    r = client.post(
        "/api/accounts", json={"name": NAME_BASIC, "number": "1234", "note": "12345"}
    )
    assert r.status_code == 201
    rj = r.get_json()
    assert rj["name"] == NAME_BASIC
    assert rj["number"] == "1234"
    assert rj["note"] == "12345"


def test_create_account_note_has_max_length(client):
    r = client.post(
        "/api/accounts", json={"name": "Compte", "note": "a" * NOTE_MAX_LENGTH}
    )
    assert r.status_code == 201
    r = client.post(
        "/api/accounts", json={"name": "Autre", "note": "a" * (NOTE_MAX_LENGTH + 1)}
    )
    assert r.status_code == 400


def test_delete_account(client):
    r = client.delete("/api/accounts/1")
    assert r.status_code == 404

    r = client.post("/api/accounts", json={"name": NAME_BASIC})
    assert r.status_code == 201
    r = client.delete("/api/accounts/1")
    assert r.status_code == 204


def test_all_account(client):
    r = client.get("/api/accounts")
    rj = r.get_json()
    assert rj == []

    r = client.post("/api/accounts", json={"name": NAME_BASIC})
    assert r.status_code == 201
    NAMEB = NAME_BASIC + "B"
    r = client.post("/api/accounts", json={"name": NAMEB})
    assert r.status_code == 201
    r = client.get("/api/accounts")
    rj = r.get_json()
    assert rj[0]["name"] == NAME_BASIC
    assert rj[1]["name"] == NAMEB


def test_search_account(client):
    r = client.post("api/accounts/search", json={"name": NAME_BASIC})
    assert r.status_code == 404
    r = client.post("/api/accounts", json={"name": NAME_BASIC})
    assert r.status_code == 201
    r = client.post("api/accounts/search", json={"name": NAME_BASIC})
    assert r.status_code == 200
