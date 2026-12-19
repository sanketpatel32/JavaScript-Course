import pytest
from fastapi.testclient import TestClient

import study_app as study


@pytest.fixture
def client():
    with TestClient(study.app) as session:
        yield session


def test_response_and_timing(client):
    response = client.get("/lessons/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "Dependency injection"}
    assert response.headers["server-timing"].startswith("app;dur=")


def test_validation_precedes_lookup(client):
    assert client.get("/lessons/0").status_code == 422


def test_missing_lesson(client):
    response = client.get("/lessons/42")
    assert response.status_code == 404
    assert response.json() == {"code": "lesson_missing"}


def test_override_catalog(client, monkeypatch):
    monkeypatch.setitem(study.app.dependency_overrides, study.get_lessons, lambda: {})
    assert client.get("/lessons/1").status_code == 404


def test_plain_text(client):
    response = client.get("/titles")
    assert response.headers["content-type"].startswith("text/plain")
    assert response.text == "Dependency injection"


def test_only_valid_views_schedule_work(client, monkeypatch):
    seen = []
    monkeypatch.setattr(study, "record_view", seen.append)
    assert client.post("/lessons/42/views").status_code == 404
    assert client.post("/lessons/1/views").status_code == 202
    assert seen == [1]


def test_socket(client):
    with client.websocket_connect("/echo") as socket:
        for text in ["hello", "again"]:
            socket.send_text(text)
            assert socket.receive_text() == text
