"""
Serializers handle conversion between Django models
and JSON representations for API responses.
"""

import re

from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):  # pylint: disable=too-few-public-methods
    """Serializer for Task model."""

    resume_url = serializers.SerializerMethodField()

    class Meta:  # pylint: disable=too-few-public-methods
        """Meta configuration for TaskSerializer."""

        model = Task
        fields = "__all__"
        read_only_fields = ["user"]

    def get_resume_url(self, obj):
        """Return absolute URL for uploaded resume file."""
        request = self.context.get("request")
        if obj.resume and hasattr(obj.resume, "url"):
            return request.build_absolute_uri(obj.resume.url)
        return None

    def validate_phone_number(self, value):
        """Validate phone number format (10–15 digits)."""
        if value and not re.match(r"^\+?[0-9]{10,15}$", value):
            raise serializers.ValidationError(
                "Phone number must be 10-15 digits."
            )
        return value
