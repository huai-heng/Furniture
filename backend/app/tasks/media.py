"""媒体处理任务（Celery）：上传图片/视频后压缩、生成 WebP 与缩略图（M3 实现）。"""

from typing import Any

from app.core.celery import celery_app


@celery_app.task(name="app.tasks.media.process_media")
def process_media(file_id: int) -> dict[str, Any]:
    """占位：随 files 模块与 OSS 接入（M2/M3）替换。"""
    return {"task": "process_media", "file_id": file_id, "processed": False}
