from celery import Celery
from datetime import timedelta
import os

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'SHOP.settings')
celery_app = Celery('SHOP')
celery_app.config_from_object('django.conf:settings', namespace='CELERY')
celery_app.autodiscover_tasks()

celery_app.conf.broker_url = 'amqp://dani:dani@localhost:5672//'
celery_app.conf.result_backend = 'rpc://'
celery_app.conf.task_serializer = 'json'
celery_app.conf.result_serializer = 'json'
celery_app.conf.accept_content = ['json']
celery_app.conf.result_expires = timedelta(days=1)
celery_app.conf.worker_prefetch_multiplier = 4
celery_app.conf.task_always_eager = False