# FastAPI Layered Template

A reusable starter template for building **FastAPI backend applications and REST APIs** with a clear, practical layered architecture.

This repository was created as part of my FastAPI learning journey after starting the FastAPI course at Maktabkhooneh with Mr. Ali Bigdeli. The goal is to have a clean starting point for future learning projects, portfolio projects, MVPs, and small-to-medium backend services—without rebuilding the same project setup every time.

> **Project status:** learning / starter template. The structure and example User API are provided as a foundation. Review and adapt the code, security requirements, database configuration, and tests before using it in production.

## Why use this template?

A new backend project usually needs the same initial setup: application entry point, configuration, database connection, ORM models, validation schemas, API routers, business logic, migrations, and tests.

This repository brings those pieces together so you can:
- Start a new FastAPI project with an existing folder structure.
- Keep HTTP handling, business rules, and database access separated.
- Add new features by following the included User feature as an example.
- Use SQLAlchemy 2 for database access and Alembic for schema migrations.
- Configure local development with `uv`.
- Run automated API tests and code-quality checks.
- Quickly look up common imports through the [Import Cheatsheet](docs/import-cheatsheet.md).

## When is it useful?

Use this template when:
- Starting a new FastAPI REST API or backend service.
- Building a learning or portfolio project and wanting to practice maintainable architecture.
- Creating an MVP that may grow beyond a single-file application.
- Prototyping an application that needs relational database persistence.
- You want a consistent baseline for multiple small-to-medium projects.

It is intentionally a **modular monolith**, not a microservices starter. For a very small one-endpoint experiment, this structure may be more than you need.

## Main features

- **Layered architecture:** separates Web, Service, and Data responsibilities.
- **FastAPI application factory:** creates the application through `create_app()`.
- **Environment-based settings:** reads configuration from environment variables and an optional `.env` file.
- **Database setup:** SQLAlchemy 2 engine, declarative base, and session dependency.
- **Example User API:** create a user, list users, and retrieve a user by ID.
- **Pydantic schemas:** request validation and response serialization, including ORM attribute support.
- **Repository implementation:** groups persistence operations for the User entity.
- **Service-layer errors:** business errors are translated into HTTP responses in the Web layer.
- **Database migrations:** Alembic is configured to discover SQLAlchemy metadata.
- **Automated API test setup:** pytest, HTTPX, and FastAPI TestClient with an isolated in-memory SQLite database.
- **Code quality:** Ruff linting and formatting configuration.
- **Import reference:** frequently used imports for FastAPI, Pydantic, SQLAlchemy, typing, and tests.

## Architecture

The main dependency direction is:

```text
Web  →  Service  →  Data
          ↑
       Models (shared schemas)
```

- **Web:** FastAPI routers, HTTP request/response handling, dependency injection, and mapping application errors to HTTP status codes.
- **Service:** application use cases and business rules. It should not depend on FastAPI or HTTP concepts.
- **Data:** SQLAlchemy ORM entities, database sessions, and repository implementations.
- **Model:** Pydantic schemas used to validate incoming data and serialize outgoing data.
- **Core:** application configuration and shared database setup.

The repository implementation is an architectural choice in this template to isolate persistence operations. It is an extension of the layered approach, not a claim that every project must use the Repository Pattern.

## Project structure

```text
fastapi-layered-template/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   ├── web/
│   │   ├── api.py
│   │   └── routers/
│   │       └── users.py
│   ├── service/
│   │   ├── exceptions.py
│   │   └── user.py
│   ├── data/
│   │   ├── models/
│   │   │   └── user.py
│   │   └── repositories/
│   │       └── user.py
│   └── model/
│       └── user.py
├── alembic/
│   ├── env.py
│   └── script.py.mako
├── docs/
│   └── import-cheatsheet.md
├── tests/
│   ├── conftest.py
│   └── unit/
│       └── service/
│           └── test_user.py
├── .env.example
├── .gitignore
├── alembic.ini
├── pyproject.toml
└── README.md
```

## Technology and package requirements

The project uses the following direct dependencies. The versions below are the **minimum version constraints declared in `pyproject.toml`**, not a claim that these exact versions have been installed and tested together. `uv` resolves compatible versions when you run `uv sync`. A generated `uv.lock` file can record the exact resolved versions for reproducible installs.

### Runtime dependencies

| Package | Version requirement | Purpose |
|---|---:|---|
| `fastapi[standard]` | `>=0.115` | API framework, ASGI server tooling and standard extras |
| `pydantic[email]` | `>=2.10` | Data validation, serialization and email validation |
| `pydantic-settings` | `>=2.7` | Application settings from environment variables and `.env` |
| `sqlalchemy` | `>=2.0` | ORM and database toolkit (typed SQLAlchemy 2 API) |
| `psycopg[binary]` | `>=3.2` | PostgreSQL driver |
| `alembic` | `>=1.14` | Database schema migrations |

### Development dependencies

| Package | Version requirement | Purpose |
|---|---:|---|
| `pytest` | `>=8.3` | Automated tests |
| `httpx` | `>=0.28` | HTTP client used by FastAPI TestClient |
| `ruff` | `>=0.9` | Linting and code formatting |

### Other requirements

- **Python:** `>=3.12`
- **Package / environment manager:** [uv](https://docs.astral.sh/uv/)
- **Database:** SQLite is configured as the local default; PostgreSQL is supported through the included Psycopg driver and a database URL.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/aminattaei/fastapi-layered-template.git
cd fastapi-layered-template
```

### 2. Install uv

If you do not already have uv installed, follow the official [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

### 3. Install project dependencies

```bash
uv sync
```

This creates the project virtual environment and installs runtime and development dependencies.

### 4. Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

The current settings are:

| Variable | Default | Description |
|---|---|---|
| `APP_NAME` | `FastAPI Layered Template` | Application title shown in API documentation |
| `DEBUG` | `true` in the example file | FastAPI debug setting |
| `DATABASE_URL` | `sqlite:///./app.db` | SQLAlchemy database connection URL |

For PostgreSQL, replace `DATABASE_URL` with your own connection string, for example:

```text
postgresql+psycopg://username:password@localhost:5432/database_name
```

Use your own credentials and do not commit the real `.env` file.

### 5. Start the development server

```bash
uv run uvicorn app.main:app --reload
```

Open these endpoints in your browser:

- API documentation (Swagger UI): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Alternative API documentation (ReDoc): [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Example API

The template includes a small User feature to demonstrate how a request travels through the layers.

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/users/` | Create a user |
| `GET` | `/api/users/` | List users |
| `GET` | `/api/users/{user_id}` | Retrieve a user by ID |

### Create a user

```bash
curl -X POST "http://127.0.0.1:8000/api/users/" \
  -H "Content-Type: application/json" \
  -d '{"username":"amin","email":"amin@example.com"}'
```

Example request body:

```json
{
  "username": "amin",
  "email": "amin@example.com"
}
```

The username and email are validated by the Pydantic request schema. Duplicate usernames or email addresses return a conflict response.

## Database migrations with Alembic

Alembic is configured to load the SQLAlchemy metadata from the application's models.

**Create the first migration** after configuring your database:

```bash
uv run alembic revision --autogenerate -m "create users table"
```

Review the generated migration file, then apply it:

```bash
uv run alembic upgrade head
```

For future model changes, generate a new migration and review it before applying. Autogenerated migrations should always be checked manually.

## Running tests

Run the test suite:

```bash
uv run pytest
```

The test fixture configures an isolated in-memory SQLite database and overrides the application's database dependency for API tests.

Run Ruff:

```bash
uv run ruff check .
uv run ruff format .
```

## How to extend the template

When adding a new feature (for example, Products), follow the same separation used by the User feature:

1. Add the SQLAlchemy entity under `app/data/models/`.
2. Add Pydantic input/output schemas under `app/model/`.
3. Add database operations in a repository under `app/data/repositories/`.
4. Implement the use case and business rules under `app/service/`.
5. Add an API router under `app/web/routers/`.
6. Register the router in `app/web/api.py`.
7. Add or update tests.
8. Generate and review an Alembic migration if the database schema changed.

Keep HTTP-specific concerns in Web, business rules in Service, and persistence details in Data.

## Import Cheatsheet

The [Import Cheatsheet](docs/import-cheatsheet.md) collects common imports used by this stack, including:
- FastAPI routers, dependencies, application objects and status codes.
- Python typing helpers such as `Annotated`.
- Pydantic models, fields and settings.
- SQLAlchemy 2 declarative mappings, sessions, relationships and queries.
- pytest, TestClient and mocking utilities.

The cheatsheet is a quick reference, not a replacement for the official documentation. Always confirm an import against the installed package version and the feature you are implementing.

## Current scope and things to add

This is a starter template, not a complete production platform. Depending on your project, you may still need to add:
- Authentication, authorization, password hashing and user account lifecycle.
- Production database credentials, backups, connection-pool tuning and deployment configuration.
- Centralized logging, monitoring and structured error handling.
- More comprehensive unit, integration and end-to-end tests.
- Async database access if your workload and architecture require it.
- CI workflow, containerization and deployment files.

The example User API is intentionally small. It does not implement authentication or store passwords.

## License

This project is released under the [MIT License](LICENSE). You can use, modify, and distribute it under the terms of that license.
