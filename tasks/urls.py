from django.urls import path
from .views import add_task, get_tasks, complete_task_view

urlpatterns = [
    path('tasks/', add_task),
    path('tasks/list/', get_tasks),
    path('tasks/<int:task_id>/complete/', complete_task_view),
]