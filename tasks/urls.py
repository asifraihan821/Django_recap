from django.urls import path
from . import views

urlpatterns = [
    path('manager-dashboard/', views.manager_dashboard),
    path('user-dashboard/', views.user_dashboard),
    path('base', views.base),
    path('task-form/', views.task_form),
    path('view-task/', views.view_task,),
]