from django.shortcuts import render

from .models import Task


def task_list(request):
    tasks = Task.objects.filter(done=False).order_by("due_date")
    return render(request, "tasks/task_list.html", {"tasks": tasks})
