from fastapi.testclient import TestClient

import app as todo_app


def _client_with_temp_db(monkeypatch, tmp_path) -> TestClient:
    monkeypatch.setattr(todo_app, "DB_PATH", tmp_path / "todos.json")
    return TestClient(todo_app.app)


def test_list_todos_starts_empty(monkeypatch, tmp_path):
    client = _client_with_temp_db(monkeypatch, tmp_path)

    response = client.get("/todos")

    assert response.status_code == 200
    assert response.json() == []


def test_create_todo_persists_new_item(monkeypatch, tmp_path):
    client = _client_with_temp_db(monkeypatch, tmp_path)

    response = client.post("/todos", json={"title": "Write tests"})

    assert response.status_code == 201
    created = response.json()
    assert created["id"]
    assert created["title"] == "Write tests"
    assert created["done"] is False

    list_response = client.get("/todos")
    assert list_response.status_code == 200
    assert list_response.json() == [created]


def test_complete_todo_marks_existing_item_done(monkeypatch, tmp_path):
    client = _client_with_temp_db(monkeypatch, tmp_path)
    created = client.post("/todos", json={"title": "Ship route tests"}).json()

    response = client.post(f"/todos/{created['id']}/complete")

    assert response.status_code == 200
    completed = response.json()
    assert completed == {**created, "done": True}

    assert client.get("/todos").json() == [completed]


def test_complete_todo_returns_404_for_unknown_id(monkeypatch, tmp_path):
    client = _client_with_temp_db(monkeypatch, tmp_path)

    response = client.post("/todos/missing-id/complete")

    assert response.status_code == 404
    assert response.json() == {"detail": "todo not found"}


def test_delete_todo_removes_existing_item(monkeypatch, tmp_path):
    client = _client_with_temp_db(monkeypatch, tmp_path)
    created = client.post("/todos", json={"title": "Delete me"}).json()

    response = client.delete(f"/todos/{created['id']}")

    assert response.status_code == 204
    assert response.content == b""
    assert client.get("/todos").json() == []


def test_delete_todo_returns_404_for_unknown_id(monkeypatch, tmp_path):
    client = _client_with_temp_db(monkeypatch, tmp_path)

    response = client.delete("/todos/missing-id")

    assert response.status_code == 404
    assert response.json() == {"detail": "todo not found"}
