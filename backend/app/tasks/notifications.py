"""通知任务（Celery）。

- send_lead_notification：新线索通知客服（邮件/站内信）→ M1-08 实现
- send_order_confirmation：支付成功通知买家 → M2 实现
"""

from typing import Any

from app.core.celery import celery_app


@celery_app.task(name="app.tasks.notifications.send_lead_notification")
def send_lead_notification(lead_id: int, lead_type: str) -> dict[str, Any]:
    """占位：M1-08 接入邮件/站内信派发后替换。"""
    return {
        "task": "send_lead_notification",
        "lead_id": lead_id,
        "lead_type": lead_type,
        "sent": False,
    }


@celery_app.task(name="app.tasks.notifications.send_order_confirmation")
def send_order_confirmation(order_id: int) -> dict[str, Any]:
    """占位：M2 支付成功回调后替换。"""
    return {"task": "send_order_confirmation", "order_id": order_id, "sent": False}
