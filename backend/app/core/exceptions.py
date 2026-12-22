"""业务异常与全局异常处理（开发技术文档 2.4.3 / 附录 A 错误码）。

统一错误响应体与成功体同构：{code, message, data, trace_id, timestamp}。
"""

import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.response import utc_now

logger = logging.getLogger(__name__)

# 错误码 → HTTP 状态码（附录 A：错误码总表）
ERROR_HTTP_STATUS: dict[int, int] = {
    40001: 400,  # 参数校验失败
    40002: 400,  # 业务状态不允许（状态机冲突）
    40101: 401,  # 未登录或 Token 无效/过期
    40102: 401,  # 验证码错误或失效
    40301: 403,  # 权限不足（Casbin 拒绝）
    40302: 403,  # 数据权限越权
    40401: 404,  # 资源不存在或已删除
    40901: 409,  # 唯一键冲突（SKU/编号重复）
    40902: 409,  # 幂等键冲突（重复提交）
    42901: 429,  # 请求过于频繁（限流）
    50001: 500,  # 系统内部错误
    50002: 500,  # 第三方服务异常（支付/OSS/ES）
}

DEFAULT_MESSAGES: dict[int, str] = {
    40001: "参数校验失败",
    40002: "当前业务状态不允许该操作",
    40101: "未登录或令牌无效/过期",
    40102: "验证码错误或已失效",
    40301: "权限不足",
    40302: "数据访问越权",
    40401: "资源不存在或已删除",
    40901: "唯一键冲突",
    40902: "重复提交，已返回首次处理结果",
    42901: "请求过于频繁，请稍后重试",
    50001: "系统内部错误",
    50002: "第三方服务异常",
}


class AppException(Exception):
    """业务异常：由 Service 层抛出，全局处理器转为统一响应体。"""

    def __init__(self, code: int, message: str | None = None, data: Any = None) -> None:
        self.code = code
        self.message = message or DEFAULT_MESSAGES.get(code, "业务处理失败")
        self.data = data
        self.http_status = ERROR_HTTP_STATUS.get(code, 400)
        super().__init__(self.message)


def _error_content(request: Request, code: int, message: str, data: Any = None) -> dict[str, Any]:
    return {
        "code": code,
        "message": message,
        "data": data,
        "trace_id": getattr(request.state, "trace_id", ""),
        "timestamp": utc_now(),
    }


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppException)
    async def _app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
        return JSONResponse(
            status_code=exc.http_status,
            content=_error_content(request, exc.code, exc.message, exc.data),
        )

    @app.exception_handler(RequestValidationError)
    async def _validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=ERROR_HTTP_STATUS[40001],
            content=_error_content(
                request, 40001, DEFAULT_MESSAGES[40001], {"errors": jsonable_encoder(exc.errors())}
            ),
        )

    @app.exception_handler(StarletteHTTPException)
    async def _http_exception_handler(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        code_by_status = {401: 40101, 403: 40301, 404: 40401, 429: 42901}
        code = code_by_status.get(exc.status_code, 40001 if exc.status_code < 500 else 50001)
        message = DEFAULT_MESSAGES[code]
        return JSONResponse(
            status_code=exc.status_code,
            content=_error_content(request, code, message),
            headers=getattr(exc, "headers", None),
        )

    @app.exception_handler(Exception)
    async def _unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.exception("unhandled exception: %s", exc)
        return JSONResponse(
            status_code=500,
            content=_error_content(request, 50001, DEFAULT_MESSAGES[50001]),
        )
