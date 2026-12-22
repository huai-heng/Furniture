"""统一响应封装（开发技术文档 4.1）：{code, message, data, trace_id, timestamp}。"""

from datetime import UTC, datetime
from typing import Any

from fastapi import Request


def utc_now() -> str:
    """ISO 8601 UTC 时间戳（全系统 UTC 存储，技术文档 1.5）。"""
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def ok(request: Request, data: Any = None, message: str = "success") -> dict[str, Any]:
    """成功响应体：code=0。"""
    return {
        "code": 0,
        "message": message,
        "data": data,
        "trace_id": getattr(request.state, "trace_id", ""),
        "timestamp": utc_now(),
    }
