import pytest
from fastapi.testclient import TestClient

from app import storage
from app.colors import DEFAULT_COLOR_CODE
from app.main import app
from .conftest import TestingSessionLocal

client = TestClient(app)


# ---------------------------------------------------------------------------
# GET /todos
# ---------------------------------------------------------------------------


def test_list_todos_empty():
    r = client.get("/todos")
    assert r.status_code == 200
    assert r.json() == []


def test_list_todos_returns_all():
    session = TestingSessionLocal()
    storage.create(session, "Task A")
    storage.create(session, "Task B")
    session.close()
    
    r = client.get("/todos")
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task A"
    assert data[1]["title"] == "Task B"


# ---------------------------------------------------------------------------
# POST /todos
# ---------------------------------------------------------------------------


def test_create_todo_valid():
    r = client.post("/todos", json={"title": "Buy milk"})
    assert r.status_code == 201
    body = r.json()
    assert body["title"] == "Buy milk"
    assert body["completed"] is False
    assert body["color_code"] == DEFAULT_COLOR_CODE
    assert isinstance(body["id"], int)


def test_create_todo_missing_title():
    r = client.post("/todos", json={})
    assert r.status_code == 422


def test_create_todo_empty_title():
    r = client.post("/todos", json={"title": ""})
    assert r.status_code == 422


def test_create_todo_whitespace_title():
    r = client.post("/todos", json={"title": "   "})
    assert r.status_code == 422


# ---------------------------------------------------------------------------
# GET /todos/{id}
# ---------------------------------------------------------------------------


def test_get_todo_existing():
    session = TestingSessionLocal()
    created = storage.create(session, "Read book")
    session.close()
    
    r = client.get(f"/todos/{created['id']}")
    assert r.status_code == 200
    body = r.json()
    assert body["id"] == created["id"]
    assert body["title"] == "Read book"
    assert body["completed"] is False
    assert body["color_code"] == DEFAULT_COLOR_CODE


def test_get_todo_missing():
    r = client.get("/todos/9999")
    assert r.status_code == 404


# ---------------------------------------------------------------------------
# PUT /todos/{id}
# ---------------------------------------------------------------------------


def test_put_todo_valid():
    session = TestingSessionLocal()
    created = storage.create(session, "Old title")
    session.close()
    
    r = client.put(f"/todos/{created['id']}", json={"title": "New title", "completed": True})
    assert r.status_code == 200
    body = r.json()
    assert body["title"] == "New title"
    assert body["completed"] is True


def test_put_todo_missing():
    r = client.put("/todos/9999", json={"title": "X", "completed": False})
    assert r.status_code == 404


def test_put_todo_missing_completed_field():
    session = TestingSessionLocal()
    created = storage.create(session, "Foo")
    session.close()
    
    r = client.put(f"/todos/{created['id']}", json={"title": "Bar"})
    assert r.status_code == 422


def test_put_todo_missing_title_field():
    session = TestingSessionLocal()
    created = storage.create(session, "Foo")
    session.close()

    r = client.put(f"/todos/{created['id']}", json={"completed": True})
    assert r.status_code == 422


def test_put_todo_whitespace_title():
    session = TestingSessionLocal()
    created = storage.create(session, "Foo")
    session.close()

    r = client.put(f"/todos/{created['id']}", json={"title": "   ", "completed": True})
    assert r.status_code == 422


# ---------------------------------------------------------------------------
# PATCH /todos/{id}
# ---------------------------------------------------------------------------


def test_patch_todo_title_only():
    session = TestingSessionLocal()
    created = storage.create(session, "Initial")
    session.close()
    
    r = client.patch(f"/todos/{created['id']}", json={"title": "Updated"})
    assert r.status_code == 200
    body = r.json()
    assert body["title"] == "Updated"
    assert body["completed"] is False  # unchanged


def test_patch_todo_completed_only():
    session = TestingSessionLocal()
    created = storage.create(session, "Task")
    session.close()
    
    r = client.patch(f"/todos/{created['id']}", json={"completed": True})
    assert r.status_code == 200
    body = r.json()
    assert body["completed"] is True
    assert body["title"] == "Task"  # unchanged


def test_patch_todo_missing():
    r = client.patch("/todos/9999", json={"title": "Nope"})
    assert r.status_code == 404


def test_patch_todo_whitespace_title():
    session = TestingSessionLocal()
    created = storage.create(session, "Initial")
    session.close()

    r = client.patch(f"/todos/{created['id']}", json={"title": "   "})
    assert r.status_code == 422


# ---------------------------------------------------------------------------
# DELETE /todos/{id}
# ---------------------------------------------------------------------------


def test_delete_todo_existing():
    session = TestingSessionLocal()
    created = storage.create(session, "To delete")
    session.close()
    
    r = client.delete(f"/todos/{created['id']}")
    assert r.status_code == 204
    assert r.content == b""


def test_delete_todo_missing():
    r = client.delete("/todos/9999")
    assert r.status_code == 404


def test_create_todo_with_color_code():
    r = client.post(
        "/todos", json={"title": "Buy milk", "color_code": "  #FF0066  "}
    )
    assert r.status_code == 201
    assert r.json()["color_code"] == "#FF0066"


def test_create_todo_with_short_hex_color_code():
    r = client.post("/todos", json={"title": "Buy milk", "color_code": "#0a5"})
    assert r.status_code == 201
    assert r.json()["color_code"] == "#0a5"


@pytest.mark.parametrize(
    "color_code",
    ["red", "#12345", "123456", "#gggggg", "#1234567", None, 123456],
)
def test_create_todo_rejects_invalid_color_code(color_code):
    r = client.post("/todos", json={"title": "Buy milk", "color_code": color_code})
    assert r.status_code == 422


def test_patch_todo_color_code_only():
    session = TestingSessionLocal()
    created = storage.create(session, "Initial", "#ff0066")
    session.close()

    r = client.patch(f"/todos/{created['id']}", json={"color_code": "#00ff00"})

    assert r.status_code == 200
    body = r.json()
    assert body["color_code"] == "#00ff00"
    assert body["title"] == "Initial"
    assert body["completed"] is False


def test_patch_todo_rejects_invalid_color_code():
    session = TestingSessionLocal()
    created = storage.create(session, "Initial")
    session.close()

    r = client.patch(f"/todos/{created['id']}", json={"color_code": "not-a-color"})

    assert r.status_code == 422
    stored = client.get(f"/todos/{created['id']}").json()
    assert stored["color_code"] == DEFAULT_COLOR_CODE


def test_put_todo_with_color_code():
    session = TestingSessionLocal()
    created = storage.create(session, "Old title")
    session.close()

    r = client.put(
        f"/todos/{created['id']}",
        json={"title": "New title", "completed": True, "color_code": "#123abc"},
    )

    assert r.status_code == 200
    assert r.json()["color_code"] == "#123abc"


def test_put_todo_without_color_code_keeps_existing_color():
    session = TestingSessionLocal()
    created = storage.create(session, "Old title", "#ff0066")
    session.close()

    r = client.put(
        f"/todos/{created['id']}", json={"title": "New title", "completed": True}
    )

    assert r.status_code == 200
    assert r.json()["color_code"] == "#ff0066"


def test_list_todos_includes_color_codes():
    session = TestingSessionLocal()
    storage.create(session, "Task A", "#111111")
    storage.create(session, "Task B", "#222222")
    session.close()

    r = client.get("/todos")

    assert r.status_code == 200
    assert [todo["color_code"] for todo in r.json()] == ["#111111", "#222222"]
