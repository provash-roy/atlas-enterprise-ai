# Atlas Enterprise AI

Atlas Enterprise AI is a monorepo containing the application backend and frontend.

## Repository structure

- `backend/` - FastAPI backend, database models, and AI integration.
- `frontend/` - Web application.

## Getting started

Copy the root environment template and configure the required values:

```powershell
Copy-Item .env.example .env
```

Backend setup instructions are available in [backend/README.md](backend/README.md).

## Development

Do not commit `.env` files or credentials. Environment files must be documented in `.env.example` with placeholder or blank values only.

