# FastAPI Cookiecutter Template

A clean, modern, and reusable project template for building FastAPI applications.

This repository provides a standardized starting point for new FastAPI projects, featuring a well-organized directory structure, environment configuration, database setup, Docker integration, and automatic dependency installation.

The template uses [Cookiecutter](https://cookiecutter.readthedocs.io/) to generate new projects and [UV](https://docs.astral.sh/uv/) to automatically create virtual environments and install dependencies.

## Features

- **Cookiecutter Integration:** Generate new FastAPI projects with a single command.
- **Minimal Configuration:** Only one input is required: the project name.
- **Automatic Setup:** Creates a virtual environment and installs dependencies automatically.
- **UV Integration:** Modern and fast Python dependency management.
- **Clean Architecture:** Organized directory structure with separation of concerns.
- **Pydantic:** Configuration and data validation.
- **Database Support:** Dedicated database layer and Alembic migration structure.
- **Docker Support:** Dockerfile and Docker Compose configuration.
- **Testing:** Ready-to-use testing structure.
- **CI/CD:** GitHub Actions workflow for continuous integration.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Programming language |
| FastAPI | Web framework |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| UV | Dependency and environment management |
| SQLAlchemy | ORM and database interaction |
| Alembic | Database migrations |
| Docker | Containerization |
| Pytest | Testing |
| Cookiecutter | Project generation |

## Project Structure

The generated project follows this structure:

```text
project-name/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── router.py
│   │   └── dependencies.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── security.py
│   │   └── logging.py
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── session.py
│   │   └── base.py
│   │
│   ├── models/
│   │   └── __init__.py
│   │
│   ├── schemas/
│   │   └── __init__.py
│   │
│   ├── services/
│   │   └── __init__.py
│   │
│   ├── repositories/
│   │   └── __init__.py
│   │
│   └── utils/
│       └── __init__.py
│
├── tests/
│   ├── __init__.py
│   └── conftest.py
│
├── alembic/
│   └── (migration files)
│
├── .github/
│   └── workflows/
│       
│
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── alembic.ini
├── pyproject.toml
└── README.md
```

### Directory Description

| Directory | Description |
|---|---|
| `app/` | Main application package containing the application source code. |
| `app/api/` | API layer containing route definitions, routers, and shared dependencies. |
| `app/core/` | Core application configuration, security utilities, and logging setup. |
| `app/db/` | Database connection, session management, and ORM base configuration. |
| `app/models/` | Database models and ORM entities. |
| `app/schemas/` | Pydantic schemas for request validation and response serialization. |
| `app/services/` | Business logic and application services. |
| `app/repositories/` | Data access layer responsible for database operations. |
| `app/utils/` | Shared utility functions and reusable helpers. |
| `tests/` | Application tests and shared pytest fixtures. |
| `alembic/` | Database migration scripts and migration environment. |
| `.github/workflows/` | GitHub Actions workflows for automated CI processes. |

### File Description

| File | Description |
|---|---|
| `app/__init__.py` | Marks the application directory as a Python package. |
| `app/main.py` | Application entry point. Creates the FastAPI application instance and registers API routers. |
| `app/api/__init__.py` | Initializes the API package. |
| `app/api/router.py` | Central API router for organizing and registering application endpoints. |
| `app/api/dependencies.py` | Shared FastAPI dependencies used across API endpoints. |
| `app/core/__init__.py` | Initializes the core package. |
| `app/core/config.py` | Application settings and environment variable configuration. |
| `app/core/security.py` | Security-related functionality and authentication utilities. |
| `app/core/logging.py` | Application logging configuration. |
| `app/db/__init__.py` | Initializes the database package. |
| `app/db/session.py` | Database engine and session management. |
| `app/db/base.py` | Base ORM configuration and model registration. |
| `app/models/__init__.py` | Database model package initialization. |
| `app/schemas/__init__.py` | Pydantic schema package initialization. |
| `app/services/__init__.py` | Service layer package initialization. |
| `app/repositories/__init__.py` | Repository layer package initialization. |
| `app/utils/__init__.py` | Utility package initialization. |
| `tests/__init__.py` | Initializes the tests package. |
| `tests/conftest.py` | Shared pytest fixtures and test configuration. |
| `.env.example` | Example environment variables required by the application. |
| `.gitignore` | Specifies files and directories Git should ignore. |
| `.dockerignore` | Specifies files and directories excluded from Docker build contexts. |
| `Dockerfile` | Defines the application Docker image. |
| `docker-compose.yml` | Defines and manages application services using Docker Compose. |
| `alembic.ini` | Alembic configuration file. |
| `pyproject.toml` | Project metadata, dependencies, build configuration, and Python tool settings. |
| `README.md` | Project documentation. |
| `.github/workflows/ci.yml` | GitHub Actions workflow for continuous integration. |

## Prerequisites

Make sure you have the following installed:

- Python 3.11 or higher
- Git
- Cookiecutter

## Installation & Usage

### 1. Install Cookiecutter

```bash
uv tool install cookiecutter
```

### 2. Clone the Repository

```bash
git clone https://github.com/abolfazlmirzaie/fastapi-temp.git
```

### 3. Generate a New Project

Run Cookiecutter from the directory containing the cloned repository:

```bash
cookiecutter ./fastapi-temp
```

Cookiecutter will ask for only one input:

```text
[1/1] project_name (fast_api):
```

Enter your desired project name:

```text
[1/1] project_name (fast_api): hello-world
```

That's it!

Your project will be generated automatically.

### Automatic Project Setup

After entering the project name, the template automatically:

1. Generates the project directory and files.
2. Creates a Python virtual environment using UV.
3. Installs all project dependencies using `uv sync`.

No additional setup commands are required after project generation.

Your new FastAPI project is ready!

## Customization

This template provides a minimal and extensible foundation.

You can extend your project with additional components depending on your application requirements, such as:

- Authentication and authorization
- Redis caching
- Celery background tasks
- Message brokers
- WebSockets
- Microservices
- Additional database integrations

These components are intentionally not included in the base template to keep generated projects lightweight.

## Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to open an issue or submit a pull request.

## Support

If you find this template useful, please consider giving this repository a ⭐ **Star** on GitHub.

Your support helps the project grow and motivates further improvements!

[⭐ Star this repository](https://github.com/abolfazlmirzaie/fastapi-temp)

## License

This project is licensed under the MIT License.
