from celery import Celery
from ..config import get_settings


settings = get_settings()
celery_app = Celery("workers", broker=settings.celery_broker_url, backend=settings.celery_result_backend)

celery_app.conf.update(
    timezone="UTC",
    task_track_started=True,
    worker_hijack_root_logger=False,
    beat_schedule={
        "fetch-hourly": {"task": "backend.workers.tasks.fetch_new_research", "schedule": 3600.0},
        "summarize-unsummarized": {"task": "backend.workers.tasks.summarize_unsummarized", "schedule": 300.0},
        "notify-subscribers": {"task": "backend.workers.tasks.notify_subscribers", "schedule": 3600.0},
    },
)
