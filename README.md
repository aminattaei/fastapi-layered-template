# FastAPI Layered Template

A small, extensible FastAPI starter template based on a **Web → Service → Data** layered architecture. This repository is also part of my FastAPI learning journey.

## Stack
- Python 3.12+
- FastAPI, Pydantic v2, pydantic-settings
- SQLAlchemy 2 (synchronous sessions), Alembic
- PostgreSQL driver; SQLite for local experiments
- uv, pytest, HTTPX and Ruff

## Architecture
```text
app/
├── main.py
├── core/       # Configuration and database setup
├── web/        # HTTP routers and request/response handling
├── service/    # Application and business rules
├── data/       # SQLAlchemy entities and repositories
└── model/      # Pydantic schemas shared between layers
```

Dependency direction: **Web → Service → Data**. Pydantic schemas are shared between layers; ORM entities remain inside Data. Service code should not need to know about HTTP.

The repository abstraction is an implementation choice added to isolate persistence details. It extends the book's layered approach; it is not presented as an exact implementation from the book.

## Run locally
```bash
uv sync
cp .env.example .env
uv run uvicorn app.main:app --reload
```
Interactive docs: `/docs`.

## Migrations
```bash
uv run alembic upgrade head
uv run alembic revision --autogenerate -m "describe change"
```

## Tests and quality
```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

See [docs/import-cheatsheet.md](docs/import-cheatsheet.md) for common imports. Licensed under MIT; see [LICENSE](LICENSE).
