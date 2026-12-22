"""线索超时提醒任务（Celery Beat：每 30 分钟，开发技术文档 6.5）。"""

from typing import Any

from app.core.celery import celery_app


@celery_app.task(name="app.tasks.leads.check_overdue_leads")
def check_overdue_leads() -> dict[str, Any]:
    """占位：扫描超时未跟进的 leads 并推送提醒（M2-01 实现，口径见 PRD 6.2.5）。"""
    return {"task": "check_overdue_leads", "reminded": 0}
