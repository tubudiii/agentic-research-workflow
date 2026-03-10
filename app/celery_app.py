import os

if os.path.exists("/opt/homebrew/lib"):
    os.environ.setdefault("DYLD_FALLBACK_LIBRARY_PATH",
                          f"/opt/homebrew/lib:/usr/local/lib:{os.environ.get('DYLD_FALLBACK_LIBRARY_PATH', '')}")
    os.environ.setdefault("DYLD_LIBRARY_PATH",
                          f"/opt/homebrew/lib:{os.environ.get('DYLD_LIBRARY_PATH', '')}")

from celery import Celery

celery_app = Celery(
    "tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery_app.autodiscover_tasks([
    "app.modules.research.tasks"
])