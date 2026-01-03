from django.urls import path
from .views import TaskJobListView

urlpatterns = [
    path("tasks/<uuid:task_id>/jobs/", TaskJobListView.as_view()),
]
