"""
Registers Task model in Django admin.
This allows quick manual data inspection and CRUD testing.
"""

from django.contrib import admin

from .models import Task


admin.site.register(Task)
