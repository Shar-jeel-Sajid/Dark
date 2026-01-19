# Campuserra Backend - AI Agent Instructions

## Architecture Overview

This is a FastAPI-based backend using SQLModel ORM with PostgreSQL (Supabase). The codebase follows a simple modular structure:

- **`src/campuserra_backend/main.py`**: FastAPI application and route definitions
- **`src/campuserra_backend/database.py`**: SQLModel engine setup and session management
- **`src/campuserra_backend/config.py`**: Pydantic Settings for environment configuration

Database connection uses dependency injection via `get_session()` generator pattern (see `health_check` endpoint example).

## Project Setup

**Package Manager**: Poetry (not pip)

```bash
# Install dependencies
poetry install

# Run development server
poetry run fastapi dev src/campuserra_backend/main.py

# Production server
poetry run fastapi run src/campuserra_backend/main.py
```

**Required Environment**: `.env` file with `DATABASE_URL` (PostgreSQL connection string)

## Key Conventions

### Database Patterns
- Use `SQLModel` for both Pydantic models and ORM (not separate schemas)
- Database engine has `echo=True` for SQL query logging in development
- Session dependency: Always use `session: Session = Depends(get_session)` for routes
- Tables auto-created via `create_db_and_tables()` - called manually, not on app startup

### Configuration
- All env vars go through `pydantic_settings` in `config.py`
- Settings use `.env` file via `SettingsConfigDict(env_file=".env")`
- Access via `settings = Settings()` singleton

### API Structure
- FastAPI app instance: `app = FastAPI()` in `main.py`
- Health check pattern: Execute `SELECT version()` using `session.exec(text("..."))`
- No async routes currently - synchronous database operations

## Dependencies
- `fastapi[standard]` (includes uvicorn)
- `sqlmodel` for ORM
- `psycopg2-binary` for PostgreSQL
- `pydantic-settings` for configuration

## Important Notes

- Python 3.13+ required (check `pyproject.toml`)
- Package structure uses `src/` layout with proper `tool.poetry.packages` config
- No models defined yet beyond base infrastructure
- Tests directory exists but currently empty

## When Adding New Features

1. **New routes**: Add to `main.py`, use dependency injection for database access
2. **New models**: Create SQLModel classes (table=True for DB tables)
3. **New settings**: Add to `Settings` class in `config.py`, add to `.env`
4. **Database migrations**: Currently using `create_db_and_tables()` - consider Alembic for production
