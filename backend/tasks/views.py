"""
Task API Views

Uses ModelViewSet for rapid CRUD implementation.
Includes filtering and search functionality.
"""

from rest_framework import viewsets, permissions
from .models import Task
from .serializers import TaskSerializer
from django.utils import timezone
from rest_framework.pagination import PageNumberPagination
from .tasks import send_interview_notification
from rest_framework.parsers import MultiPartParser, FormParser


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user)

        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(title__icontains=search)

        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

def perform_create(self, serializer):
    task = serializer.save(user=self.request.user)

    # trigger background task
    send_interview_notification.delay(task.id)

class TaskPagination(PageNumberPagination):
    page_size = 5