
import pytest
import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Create a separate temporary database for testing
    test_db = tmp_path / "test_tasks.db"
    monkeypatch.setattr(app_module, "DB_PATH", str(test_db))

    app_module.app.config["TESTING"] = True

    with app_module.app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Docker Task Manager" in response.data


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_add_task(client):
    response = client.post(
        "/add",
        data={"task": "Complete Docker project"}
    )

    assert response.status_code == 302

    response = client.get("/")

    assert b"Complete Docker project" in response.data


def test_delete_task(client):
    # Add a task
    client.post(
        "/add",
        data={"task": "Task to delete"}
    )

    # Retrieve the task ID
    with app_module.connect() as db:
        task_id = db.execute(
            "SELECT id FROM tasks WHERE title = ?",
            ("Task to delete",)
        ).fetchone()[0]

    # Delete the task
    response = client.get(f"/delete/{task_id}")

    assert response.status_code == 302

    # Verify that the task is deleted
    response = client.get("/")

    assert b"Task to delete" not in response.data

import pytest
import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Create a separate temporary database for testing
    test_db = tmp_path / "test_tasks.db"
    monkeypatch.setattr(app_module, "DB_PATH", str(test_db))

    app_module.app.config["TESTING"] = True

    with app_module.app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Docker Task Manager" in response.data


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_add_task(client):
    response = client.post(
        "/add",
        data={"task": "Complete Docker project"}
    )

    assert response.status_code == 302

    response = client.get("/")

    assert b"Complete Docker project" in response.data


def test_delete_task(client):
    # Add a task
    client.post(
        "/add",
        data={"task": "Task to delete"}
    )

    # Retrieve the task ID
    with app_module.connect() as db:
        task_id = db.execute(
            "SELECT id FROM tasks WHERE title = ?",
            ("Task to delete",)
        ).fetchone()[0]

    # Delete the task
    response = client.get(f"/delete/{task_id}")

    assert response.status_code == 302

    # Verify that the task is deleted
    response = client.get("/")

    assert b"Task to delete" not in response.data
