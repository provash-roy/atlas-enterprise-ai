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