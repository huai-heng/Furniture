"""M1-01 冒烟测试：应用可启动、健康检查、追踪头透传。"""

from fastapi.testclient import TestClient

from app.main import app


def test_health_ok() -> None:
    with TestClient(app) as client:
        resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "ok"
    assert body["service"] == "qimu-api"
    assert resp.headers.get("X-Request-ID")


def test_trace_id_passthrough() -> None:
    with TestClient(app) as client:
        resp = client.get("/health", headers={"X-Request-ID": "test-trace-001"})
    assert resp.status_code == 200
    assert resp.headers["X-Request-ID"] == "test-trace-001"


def test_openapi_available() -> None:
    with TestClient(app) as client:
        resp = client.get("/openapi.json")
    assert resp.status_code == 200
    assert resp.json()["info"]["title"] == "栖木 QIMU API"
