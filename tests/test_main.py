from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API works"}


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "okk"}


def test_version_default(monkeypatch):

    monkeypatch.delenv("APP_VERSION", raising=False)
    monkeypatch.delenv("APP_ENV", raising=False)

    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {
        "version": "dev",
        "environment": "local",
    }


def test_version_custom_env(monkeypatch):

    monkeypatch.setenv("APP_VERSION", "2.1.0")
    monkeypatch.setenv("APP_ENV", "prod")

    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {
        "version": "2.1.0",
        "environment": "prod",
    }
