from django.contrib import admin
from .models import Task, Category, Tag


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Admin configuration for Task.
    Superusers see ALL tasks from ALL users.
    The owner column is always visible for clear attribution.
    """

    # Columns shown in the task list table
    list_display = (
        "title",
        "owner",
        "category",
        "priority",
        "completed",
        "due_date",
    )

    # Right-hand filter sidebar
    list_filter = (
        "owner",
        "category",
        "priority",
        "completed",
    )

    # Top search bar — searches title, description, and owner's username
    search_fields = (
        "title",
        "description",
        "owner__username",
    )

    # Pre-fetch owner and category in a single query to avoid N+1
    list_select_related = ("owner", "category")

    # Allow clicking on the owner column to filter by that user
    list_display_links = ("title",)

    # Fields shown when opening/editing a task in the admin
    fields = (
        "title",
        "description",
        "owner",
        "category",
        "tags",
        "priority",
        "due_date",
        "completed",
    )

    def get_queryset(self, request):
        """
        Return ALL tasks regardless of who is logged into the admin.
        Superusers must never be restricted to their own tasks here.
        """
        return super().get_queryset(request).select_related("owner", "category")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)