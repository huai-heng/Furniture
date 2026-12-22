"""M1-01 核心约定测试：统一响应体、AppException、参数校验错误码（附录 A）。"""

from types import SimpleNamespace

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.exceptions import AppException, register_exception_handlers
from app.core.middleware import TraceIdMiddleware
from app.core.response import ok


def _build_test_app() -> FastAPI:
    app = FastAPI()
    app.add_middleware(TraceIdMiddleware)
    register_exception_handlers(app)

    @app.get("/boom")
    async def boom() -> None:
        raise AppException(40301)

    @app.get("/need")
    async def need(q: str) -> dict[str, str]:
        return {"q": q}

    return app


def test_app_exception_returns_unified_envelope() -> None:
    client = TestClient(_build_test_app())
    resp = client.get("/boom", headers={"X-Request-ID": "tid-40301"})
    assert resp.status_code == 403
    body = resp.json()
    assert body["code"] == 40301
    assert body["message"] == "权限不足"
    assert body["trace_id"] == "tid-40301"
    assert body["data"] is None
    assert resp.headers["X-Request-ID"] == "tid-40301"


def test_validation_error_maps_to_40001() -> None:
    client = TestClient(_build_test_app())
    resp = client.get("/need")
    assert resp.status_code == 400
    body = resp.json()
    assert body["code"] == 40001
    assert body["message"] == "参数校验失败"
    assert body["data"]["errors"]


def test_ok_envelope_shape() -> None:
    stub_request = SimpleNamespace(state=SimpleNamespace(trace_id="tid-ok-1"))
    body = ok(stub_request, data={"k": "v"})  # type: ignore[arg-type]
    assert set(body) == {"code", "message", "data", "trace_id", "timestamp"}
    assert body["code"] == 0
    assert body["message"] == "success"
    assert body["data"] == {"k": "v"}
    assert body["trace_id"] == "tid-ok-1"
    assert body["timestamp"].endswith("Z")
