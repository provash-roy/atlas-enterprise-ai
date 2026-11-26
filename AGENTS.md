# AGENTS.md

## Repository overview

- `backend/` contains the FastAPI application and Python dependencies.
- `frontend/` contains the web application.
- Keep root configuration and repository-wide documentation at the repository root.

## Engineering guidelines

- Follow existing project structure and naming conventions.
- Keep secrets in `.env`; never commit credentials.
- Make focused changes and preserve existing behavior.
- Add or update documentation when setup or behavior changes.
- Run the smallest relevant test or validation command after code changes.
- Do not modify generated dependency environments such as `.venv/`.

## Backend

Use the backend virtual environment and project tooling from `backend/`:

```powershell
Set-Location backend
uv sync
uv run backend
```
