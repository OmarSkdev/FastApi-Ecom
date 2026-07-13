from celery import Celery

celery_app = Celery(
    'worker',
     broker='redis://172.17.0.2:6379/0',
     backend='redis://172.17.0.2:6379/0'
)