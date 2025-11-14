from django.shortcuts import render
from django.http import HttpResponse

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