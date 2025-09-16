

import os
from celery import Celery

BROKER_URL = os.environ.get('CELERY_BROKER_URL', 'redis://redis:6379/0')
BACKEND_URL = os.environ.get('CELERY_BACKEND_URL', 'redis://redis:6379/0')

celery_app = Celery(
    "tasks",
    broker=BROKER_URL,
    backend=BACKEND_URL
)

@celery_app.task
def send_welcome_email(email: str):
    """Mock task to send a welcome email."""
    print(f"Sending welcome email to {email}")
    return f"Welcome email sent to {email}"
