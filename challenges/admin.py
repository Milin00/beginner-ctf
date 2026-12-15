
from django.contrib import admin

from .models import Challenge


@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "category",
        "difficulty",
        "is_published",
        "created_at",
    )

    list_filter = (
        "category",
        "difficulty",
        "is_published",
    )

    search_fields = (
        "id",
        "title",
    )

    ordering = (
        "category",
        "id",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )
