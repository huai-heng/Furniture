"""订单超时关单任务（Celery Beat：每 5 分钟，开发技术文档 6.5）。"""

from typing import Any

from app.core.celery import celery_app


@celery_app.task(name="app.tasks.orders.close_unpaid_orders")
def close_unpaid_orders() -> dict[str, Any]:
    """占位：将超时未支付的 pending_payment 订单置为 cancelled（M2-01 实现）。"""
    return {"task": "close_unpaid_orders", "closed": 0}
