from pathlib import Path

from fastapi.testclient import TestClient
from pytest import MonkeyPatch

from app.controllers import health
from app.core.config import Settings, settings
from app.main import app


def test_health_returns_application_metadata() -> None:
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "app": settings.app_name,
        "version": settings.app_version,
    }


def test_health_uses_configured_metadata(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text(
        "APP_NAME=ContractGuard Test\nAPP_VERSION=1.0.0\nDATABASE_URL=\n",
        encoding="utf-8",
    )
    monkeypatch.delenv("APP_NAME", raising=False)
    monkeypatch.setenv("APP_VERSION", "1.2.3")
    monkeypatch.setattr(health, "settings", Settings(_env_file=env_file))

    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "app": "ContractGuard Test",
        "version": "1.2.3",
    }
