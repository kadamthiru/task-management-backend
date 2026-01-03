from rest_framework import serializers
from .models import JobExecution

class JobExecutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobExecution
        fields = "__all__"

