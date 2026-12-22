"""支付对账任务（Celery Beat：每日 02:00 UTC，开发技术文档 6.5）。"""

from typing import Any

from app.core.celery import celery_app


@celery_app.task(name="app.tasks.payments.daily_payment_reconcile")
def daily_payment_reconcile() -> dict[str, Any]:
    """占位：拉取渠道账单与 payments 对账并输出差异清单（M2-02 实现）。"""
    return {"task": "daily_payment_reconcile", "diffs": 0}
