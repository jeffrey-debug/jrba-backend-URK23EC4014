import pytest
from app import app, students


@pytest.fixture
def client():
    students.clear()
    return app.test_client()


def add(client, name="Priya"):
    return client.post("/students", json={"name": name})


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_list_starts_empty(client):
    assert client.get("/students").get_json() == []


def test_create_student(client):
    response = add(client)
    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "name": "Priya"}


def test_name_is_trimmed(client):
    assert add(client, "  Priya  ").get_json()["name"] == "Priya"


def test_missing_name(client):
    assert client.post("/students", json={}).status_code == 400


def test_blank_name(client):
    assert add(client, "   ").status_code == 400


def test_non_json_body(client):
    assert client.post("/students", data="hello").status_code == 400


def test_get_student(client):
    add(client)
    assert client.get("/students/1").get_json()["name"] == "Priya"


def test_get_unknown_student(client):
    assert client.get("/students/99").status_code == 404


def test_delete_student(client):
    add(client)
    assert client.delete("/students/1").status_code == 204
    assert client.get("/students/1").status_code == 404


def test_delete_unknown_student(client):
    assert client.delete("/students/99").status_code == 404
