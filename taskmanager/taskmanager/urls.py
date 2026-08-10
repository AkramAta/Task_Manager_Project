from django.contrib import admin
from django.urls import path, include

from accounts.views import (
    register,
    login_view,
    logout_view,
)


urlpatterns = [

    path("admin/", admin.site.urls),

    path("", include("tasks.urls")),

    path(
        "accounts/register/",
        register,
        name="register"
    ),

    path(
        "accounts/login/",
        login_view,
        name="login"
    ),

    path(
        "accounts/logout/",
        logout_view,
        name="logout"
    ),
]