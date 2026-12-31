from django.urls import path
from .views import todolist, task_create

urlpatterns = [
   path('tasks/', todolist),
   path('create/', task_create)
]