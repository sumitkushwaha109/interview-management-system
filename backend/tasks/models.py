"""
Task Model

This model represents a task entity in the system.
It includes status tracking and deadline management.
"""

from django.contrib.auth.models import User
from django.db import models


class Task(models.Model):
    """Represents a task assigned to a user with deadline and status."""

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("completed", "Completed"),
    ]

    name = models.CharField(max_length=255, default="unknown", null=True, blank=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )
    due_date = models.DateTimeField()
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        """Return string representation of the task."""
        return str(self.title)
