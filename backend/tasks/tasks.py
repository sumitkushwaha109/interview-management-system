"""
Celery tasks for background processing of interview tasks.
Handles notifications and overdue task updates.
"""

import time

from celery import shared_task
from django.utils import timezone

from .models import Task


@shared_task
def send_interview_notification(task_id):
    """Send notification for interview task asynchronously."""
    time.sleep(5)  # simulate heavy process

    try:
        task = Task.objects.get(id=task_id)  # pylint: disable=no-member
        print(f"Notification sent for interview: {task.title}")
    except Task.DoesNotExist:  # pylint: disable=no-member
        print("Task not found")


@shared_task
def mark_overdue_interviews():
    """Mark overdue interview tasks as completed."""
    now = timezone.now()

    overdue_tasks = Task.objects.filter(  # pylint: disable=no-member
        due_date__lt=now,
        status="pending",
    )

    count = overdue_tasks.update(status="completed")

    print(f"{count} overdue interviews updated.")
