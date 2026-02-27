from celery import shared_task
from django.utils import timezone
from .models import Task
import time

@shared_task
def send_interview_notification(task_id):
    time.sleep(5)  # simulate heavy process

    try:
        task = Task.objects.get(id=task_id)
        print(f"Notification sent for interview: {task.title}")
    except Task.DoesNotExist:
        print("Task not found")


@shared_task
def mark_overdue_interviews():
    now = timezone.now()
    overdue_tasks = Task.objects.filter(
        due_date__lt=now,
        status='pending'
    )

    count = overdue_tasks.update(status='completed')

    print(f"{count} overdue interviews updated.")