
from django.contrib import admin
from jobs.models import JobExecution
from tasks.models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'status',
        'created_by',
        'created_at',
        'updated_at',
    )
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('id', 'created_at', 'updated_at')


@admin.register(JobExecution)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'task',
        'status',
        'retry_count',
        'started_at',
        'finished_at',
    )
    list_filter = ('status',)
    search_fields = ('task__title',)
    readonly_fields = ('id',)
