from celery import shared_task
from django.db import transaction
from django.utils import timezone
from tasks.models import Task
from .models import JobExecution


@shared_task(bind=True, max_retries=3)
def execute_task(self, task_id):
    
     # Guard against duplicate execution
    if JobExecution.objects.filter(
    task_id=task_id,
    status__in=[JobExecution.Status.QUEUED, JobExecution.Status.RUNNING]
    ).exists() and self.request.retries == 0:
        return

    print(self.request.retries)
    job = JobExecution.objects.create(
        task_id=task_id,
        status=JobExecution.Status.QUEUED,
        retry_count=self.request.retries,
    )

    try:
        with transaction.atomic():
            task = Task.objects.select_for_update().get(id=task_id)

            # Only mark IN_PROGRESS on first attempt
            if self.request.retries == 0:
                task.status = Task.Status.IN_PROGRESS
                task.save()

            job.status = JobExecution.Status.RUNNING
            job.started_at = timezone.now()
            job.save()

        import time

        time.sleep(5)

        task.status = Task.Status.COMPLETED
        task.save()

        job.status = JobExecution.Status.SUCCESS

    except Exception as exc:
        job.status = JobExecution.Status.FAILED
        job.error_message = str(exc)
        job.retry_count = self.request.retries
        job.save()

        # Only mark task FAILED when retries are exhausted
        if self.request.retries >= self.max_retries:
            task.status = Task.Status.FAILED
            task.save()
            return

        raise self.retry(exc=exc, countdown=5)

    finally:
        job.finished_at = timezone.now()
        job.save()
