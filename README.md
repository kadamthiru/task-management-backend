# task-management-backend
# Scalable Task & Job Management Backend

## Overview
A backend system built with Django and Celery to handle asynchronous task execution with retry support, transactional consistency, and execution auditability.

## Architecture
- Django REST API for synchronous operations
- Celery + Redis for background processing
- PostgreSQL for persistence

## Key Design Decisions
- Tasks represent final execution state
- JobExecution tracks individual async attempts
- Row-level locking prevents concurrent updates
- Retries handled via Celery with backoff

## Failure Handling
- Transient failures retried automatically
- Task marked FAILED only after retries exhausted
- All attempts recorded for debugging and audits

## APIs
- POST /api/tasks/
- GET /api/tasks/
- GET /api/tasks/{id}/
- GET /api/tasks/{id}/jobs/

## Tech Stack
Python, Django, Django REST Framework, PostgreSQL, Celery, Redis, Docker
