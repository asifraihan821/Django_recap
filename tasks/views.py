from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskModelForm
from tasks.models import *
from datetime import date
from django.db.models import Q,Count

# Create your views here.


def manager_dashboard(request):
    return render(request, 'Dashboard/manager_dashboard.html')

def user_dashboard(request):
    return render(request, 'Dashboard/User_dashboard.html')


def base(request):
    context = {
        'names': ['asif', 'rakib', 'huma'],
        'age': 23,
        'address':'meherpur'
    }
    return render(request, 'base.html',context)

def task_form(request):
    employees = Employee.objects.all()
    form = TaskModelForm()
    if request.method == 'POST':
        form = TaskModelForm(request.POST)
        if form.is_valid():
            form.save()

            return render(request,'task_form.html', {"form": form, "message": "Task Added Successfully. "})

    context = {"form" : form}
    return render(request, "task_form.html", context)


def view_task(request):
    tasks = TaskDetail.objects.filter(priority__in=['H','M'])
    return render(request, 'view_task.html',{'tasks':tasks})