"""Celery 应用与 Beat 定时计划（开发技术文档 6.5 / 数据库设计文档 5.1）。

任务清单（占位实现于 app/tasks/*，随 M1-08 / M2 / M3 补齐）：
- send_lead_notification / send_order_confirmation → notifications
- process_media → media
- sync_search_index → search
- check_overdue_leads（每 30 分钟）→ leads
- close_unpaid_orders（每 5 分钟）→ orders
- daily_payment_reconcile（每日 02:00 UTC）→ payments
"""

from celery import Celery
from celery.schedules import crontab

from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "qimu_worker",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=[
        "app.tasks.notifications",
        "app.tasks.media",
        "app.tasks.search",
        "app.tasks.leads",
        "app.tasks.orders",
        "app.tasks.payments",
    ],
)

celery_app.conf.update(
    timezone="UTC",
    enable_utc=True,
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_default_queue="qimu",
    broker_connection_retry_on_startup=True,
    beat_schedule={
        "check-overdue-leads": {
            "task": "app.tasks.leads.check_overdue_leads",
            "schedule": 30 * 60.0,
        },
        "close-unpaid-orders": {
            "task": "app.tasks.orders.close_unpaid_orders",
            "schedule": 5 * 60.0,
        },
        "daily-payment-reconcile": {
            "task": "app.tasks.payments.daily_payment_reconcile",
            "schedule": crontab(hour=2, minute=0),
        },
    },
)
