from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

# Unregister the default User admin so we can replace it with our own
admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """
    Extended User admin that shows how many tasks each user owns,
    and lets the admin search/filter by username and email.
    """

    # Add a task_count column to the user list
    list_display = (
        "username",
        "email",
        "is_staff",
        "is_superuser",
        "is_active",
        "task_count",
        "date_joined",
    )

    list_filter = (
        "is_staff",
        "is_superuser",
        "is_active",
    )

    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
    )

    ordering = ("username",)

    @admin.display(description="Tasks Owned")
    def task_count(self, user):
        """Show the number of tasks owned by this user."""
        return user.tasks.count()
