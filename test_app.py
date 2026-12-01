import pytest
import app as backend


@pytest.fixture
def client():
    backend.tasks.clear()
    backend.next_id = 1

    backend.app.config["TESTING"] = True

    with backend.app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_get_tasks_empty(client):
    response = client.get("/api/tasks")

    assert response.status_code == 200
    assert response.get_json() == []


def test_create_task(client):
    response = client.post(
        "/api/tasks",
        json={"title": "Estudiar DevOps"}
    )

    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "title": "Estudiar DevOps",
        "completed": False
    }


@pytest.mark.parametrize("title", ["", "   ", None, 123])
def test_create_invalid_task(client, title):
    response = client.post(
        "/api/tasks",
        json={"title": title}
    )

    assert response.status_code == 400


def test_create_task_without_body(client):
    response = client.post("/api/tasks")

    assert response.status_code == 400


def test_get_tasks_with_data(client):
    client.post("/api/tasks", json={"title": "Tarea de prueba"})

    response = client.get("/api/tasks")

    assert response.status_code == 200
    assert len(response.get_json()) == 1


def test_complete_task(client):
    client.post("/api/tasks", json={"title": "Tarea de prueba"})

    response = client.patch("/api/tasks/1")

    assert response.status_code == 200
    assert response.get_json()["completed"] is True


def test_complete_nonexistent_task(client):
    response = client.patch("/api/tasks/999")

    assert response.status_code == 404


def test_delete_task(client):
    client.post("/api/tasks", json={"title": "Tarea de prueba"})

    response = client.delete("/api/tasks/1")

    assert response.status_code == 200
    assert client.get("/api/tasks").get_json() == []


def test_delete_nonexistent_task(client):
    response = client.delete("/api/tasks/999")

    assert response.status_code == 404