"""
Serializers handle conversion between Django models
and JSON representations for API responses.
"""

from rest_framework import serializers
from .models import Task
import re

class TaskSerializer(serializers.ModelSerializer):
    resume_url = serializers.SerializerMethodField()
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ['user']

    def get_resume_url(self, obj):
        request = self.context.get("request")
        if obj.resume and hasattr(obj.resume, 'url'):
            return request.build_absolute_uri(obj.resume.url)
        return None

    def validate_phone_number(self, value):
        if value:
            if not re.match(r'^\+?[0-9]{10,15}$', value):
                raise serializers.ValidationError(
                    "Phone number must be 10-15 digits."
                )
        return value