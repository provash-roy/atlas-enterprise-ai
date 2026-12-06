## Database migrations

Configure `DATABASE_URL` in `backend/.env`, then create and apply migrations:

```powershell
uv run alembic revision --autogenerate -m "describe your change"
uv run alembic upgrade head
```

Rollback the latest migration:

```powershell
uv run alembic downgrade -1
```

## Authentication

Set a private `JWT_SECRET_KEY` in `backend/.env`. Generate one with:

```powershell
uv run python -c "import secrets; print(secrets.token_urlsafe(32))"
```

The API exposes these endpoints:

- `POST /api/v1/auth/register` with `name`, `email`, and `password` (minimum 8 characters).
- `POST /api/v1/auth/login` with `email` and `password`; returns a bearer access token.

Registration returns `409 Conflict` if the email is already in use. Login returns `401 Unauthorized` for invalid credentials.