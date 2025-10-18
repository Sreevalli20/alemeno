import os
from celery import Celery
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'credit_system.settings')
app = Celery('credit_system', broker=f"redis://{os.environ.get('REDIS_HOST','redis')}:{os.environ.get('REDIS_PORT','6379')}/0")
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
