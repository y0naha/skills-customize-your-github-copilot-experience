import pytest
from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def reset_tasks():
    main.tasks.clear()
    main.next_task_id = 1
    yield


def test_root_returns_200_and_message():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Task API is running"}


def test_list_tasks_starts_empty():
    pass


def test_create_task_returns_201_and_task():
    pass


def test_get_task_returns_task():
    pass


def test_update_task_changes_task():
    pass


def test_delete_task_returns_204():
    pass


def test_missing_task_returns_404():
    pass