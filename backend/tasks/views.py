"""
Task API Views

Uses ModelViewSet for rapid CRUD implementation.
Includes filtering and search functionality.
"""

from rest_framework import permissions, viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import FormParser, MultiPartParser

from .models import Task
from .serializers import TaskSerializer
from .tasks import send_interview_notification


class TaskViewSet(viewsets.ModelViewSet):  # pylint: disable=too-many-ancestors
    """ViewSet for managing Task objects."""

    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        """Return tasks belonging to the authenticated user."""
        queryset = Task.objects.filter(user=self.request.user)  # pylint: disable=no-member

        search = self.request.query_params.get("search")
        if search:
            queryset = queryset.filter(title__icontains=search)

        return queryset

    def perform_create(self, serializer):
        """Create task and trigger background notification."""
        task = serializer.save(user=self.request.user)

        # trigger background task
        send_interview_notification.delay(task.id)


class TaskPagination(PageNumberPagination):
    """Pagination configuration for Task API."""

    page_size = 5
