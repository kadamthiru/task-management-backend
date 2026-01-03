
from rest_framework import viewsets
from .serializers import TaskSerializer
from .models import Task
from rest_framework.permissions import IsAuthenticated
from jobs.tasks import execute_task

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Task.objects.filter(created_by=self.request.user).order_by('-created_at')
    def perform_create(self, serializer):
        task = serializer.save(created_by=self.request.user)
        execute_task.delay(str(task.id))

