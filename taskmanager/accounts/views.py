# pyrefly: ignore [missing-import]
from django.shortcuts import render, redirect
# pyrefly: ignore [missing-import]
from django.contrib.auth import login
# pyrefly: ignore [missing-import]
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import logout

from .forms import RegisterForm


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect("task_list")

    else:

        form = RegisterForm()

    return render(request, "accounts/register.html", {
        "form": form
    })


def login_view(request):

    if request.method == "POST":

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect("task_list")

    else:

        form = AuthenticationForm()

    return render(request, "accounts/login.html", {
        "form": form
    })


def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")
    # On GET: show a logout confirmation page so the session
    # is only cleared on an explicit user action (POST).
    return render(request, "accounts/logout_confirm.html")