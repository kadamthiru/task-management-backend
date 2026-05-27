# Async Task Execution Engine

A production-oriented backend system built using Django, Celery, Redis, and PostgreSQL to handle asynchronous task execution, retry orchestration, transactional consistency, and execution auditability.

This project demonstrates backend reliability patterns commonly used in async processing systems, including retry handling, row-level locking, execution tracking, and failure recovery.

---

# Core Features

- Asynchronous task execution using Celery workers
- Redis-backed distributed job queue
- Execution audit trail with retry history
- Row-level locking for transactional consistency
- Retry orchestration with exponential backoff
- Failure recovery and retry exhaustion handling
- REST APIs for task management and execution monitoring
- Dockerized local development environment

---

# System Architecture

```text
                +----------------------+
                |      API Client      |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |    Django REST API   |
                +----------+-----------+
                           |
          +----------------+----------------+
          |                                 |
          v                                 v
+-------------------+          +----------------------+
|   PostgreSQL DB   |          |     Redis Queue      |
|  Tasks + Jobs     |          +-----------+----------+
+-------------------+                      |
                                           v
                               +----------------------+
                               |    Celery Workers    |
                               +-----------+----------+
                                           |
                                           v
                               +----------------------+
                               |   JobExecution Logs  |
                               +----------------------+
```

---

# Task Execution Lifecycle

```text
PENDING --> RUNNING --> SUCCESS
                |
                v
              RETRY
                |
                v
              FAILED
```

---

# Execution Workflow

1. Client creates a task through the REST API.
2. Task is stored in PostgreSQL with `PENDING` status.
3. Celery worker consumes the job from Redis queue.
4. Worker creates a `JobExecution` entry for the execution attempt.
5. Task status changes to `RUNNING`.
6. Failures trigger automatic retries using exponential backoff.
7. Every retry attempt creates a separate execution record.
8. Task is marked `SUCCESS` or `FAILED` after execution completion.

---

# Key Design Decisions

## Separation of Task and JobExecution

The system separates:
- `Task` -> Represents the final business state
- `JobExecution` -> Represents every async execution attempt

This design provides:
- Full retry auditability
- Failure diagnostics
- Historical execution tracking
- Easier debugging and observability

---

## Row-Level Locking

PostgreSQL row-level locking is used to prevent concurrent worker updates on the same task.

This avoids:
- Duplicate execution
- Race conditions
- Inconsistent task states

Transactional consistency is maintained during async state transitions.

---

## Retry Handling

Transient failures are automatically retried using Celery retry mechanisms with exponential backoff.

Retry strategy:
- Retry only recoverable failures
- Track all retry attempts
- Mark task `FAILED` only after retry exhaustion

---

# API Endpoints

## Create Task

```http
POST /api/tasks/
```

### Request

```json
{
  "name": "Generate Report",
  "payload": {
    "report_type": "monthly"
  }
}
```

### Response

```json
{
  "id": 1,
  "status": "PENDING"
}
```

---

## List Tasks

```http
GET /api/tasks/
```

---

## Retrieve Task

```http
GET /api/tasks/{id}/
```

---

## Retrieve Job Executions

```http
GET /api/tasks/{id}/jobs/
```

---

# Tech Stack

| Component | Technology |
|---|---|
| Backend Framework | Django, Django REST Framework |
| Async Processing | Celery |
| Queue Broker | Redis |
| Database | PostgreSQL |
| Containerization | Docker, Docker Compose |
| Language | Python |

---

# Project Structure

```text
task-management-backend/
│
├── base/
│   ├── __init__.py
│   ├── admin.py
│   ├── asgi.py
│   ├── celery.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── jobs/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tasks.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── tasks/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── docker-compose.yml
├── main.py
├── manage.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# Local Development Setup

## Prerequisites

- Docker
- Docker Compose

---

## Start Services

```bash
docker compose up --build
```

---

# Running Migrations

```bash
docker compose exec web python manage.py migrate
```

---

# Create Superuser

```bash
docker compose exec web python manage.py createsuperuser
```

---

# Services

| Service | Description |
|---|---|
| web | Django API server |
| postgres | PostgreSQL database |
| redis | Redis message broker |
| celery-worker | Background task workers |

---

# Example Environment Variables

```env
DEBUG=True

POSTGRES_DB=taskdb
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

REDIS_URL=redis://redis:6379/0
```

---

# Reliability Patterns Implemented

- Retry orchestration
- Transactional consistency
- Execution audit trails
- Failure recovery
- Async job queues
- Row-level locking
- Queue-based worker processing

---

# Future Improvements

- OpenAPI / Swagger documentation
- Prometheus metrics integration
- Distributed tracing
- Dead-letter queues
- Worker autoscaling
- Kubernetes deployment
- GitHub Actions CI pipeline

---

# Author

Kadam Thirumalesh

GitHub:
https://github.com/kadamthiru
