from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Task, Category
from .forms import TaskForm


def get_task_or_404(task_id, user):
    """
    Helper: return a Task by id.
    - Superusers can access ANY task.
    - Regular users can only access tasks they own.
    """
    if user.is_superuser:
        return get_object_or_404(Task, id=task_id)
    return get_object_or_404(Task, id=task_id, owner=user)


@login_required
def task_list(request):

    search = request.GET.get("search", "")
    category_id = request.GET.get("category")

    # Superusers see ALL tasks; regular users see only their own
    if request.user.is_superuser:
        tasks = Task.objects.select_related("owner").all()
    else:
        tasks = Task.objects.filter(owner=request.user)

    categories = Category.objects.all()

    if search:
        tasks = tasks.filter(
            title__icontains=search
        )

    if category_id:
        tasks = tasks.filter(
            category_id=category_id
        )

    return render(
        request,
        "tasks/task_list.html",
        {
            "tasks": tasks,
            "categories": categories,
            "search_query": search,
        }
    )


@login_required
def task_detail(request, task_id):

    task = get_task_or_404(task_id, request.user)

    return render(
        request,
        "tasks/task_detail.html",
        {
            "task": task
        }
    )


@login_required
def task_create(request):

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)

            # Always assign the task to the currently logged-in user
            task.owner = request.user

            task.save()

            form.save_m2m()

            return redirect("task_list")

    else:

        form = TaskForm()

    return render(
        request,
        "tasks/task_form.html",
        {
            "form": form,
            "page_title": "Add Task"
        }
    )


@login_required
def task_update(request, task_id):

    task = get_task_or_404(task_id, request.user)

    if request.method == "POST":

        form = TaskForm(
            request.POST,
            instance=task
        )

        if form.is_valid():

            form.save()

            return redirect("task_list")

    else:

        form = TaskForm(
            instance=task
        )

    return render(
        request,
        "tasks/task_form.html",
        {
            "form": form,
            "page_title": "Edit Task"
        }
    )


@login_required
def task_delete(request, task_id):

    task = get_task_or_404(task_id, request.user)

    if request.method == "POST":

        task.delete()

        return redirect("task_list")

    return render(
        request,
        "tasks/task_confirm_delete.html",
        {
            "task": task
        }
    )