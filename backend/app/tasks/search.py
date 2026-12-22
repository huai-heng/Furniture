"""搜索索引同步任务（Celery）：产品/文章/案例变更后增量同步 Elasticsearch（M3 实现）。"""

from typing import Any

from app.core.celery import celery_app


@celery_app.task(name="app.tasks.search.sync_search_index")
def sync_search_index(entity_type: str, entity_id: int) -> dict[str, Any]:
    """占位：随 search 模块与 ES 接入（M3-02）替换。"""
    return {
        "task": "sync_search_index",
        "entity_type": entity_type,
        "entity_id": entity_id,
        "synced": False,
    }
