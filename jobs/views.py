
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import JobExecution
from .serializers import JobExecutionSerializer

class TaskJobListView(generics.ListAPIView):
    serializer_class = JobExecutionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        task_id = self.kwargs["task_id"]
        return JobExecution.objects.filter(
            task_id=task_id,
            task__created_by=self.request.user
        ).order_by("-created_at")
