# Backend

FastAPI service: API, AI assistant, Supabase access.

## Setup

Needs Python 3.12. From the `backend/` folder:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
```

On Windows, activate with `.venv\Scripts\activate` instead.
Activate the environment again in every new terminal.

### Database

The server starts with the placeholder `DATABASE_URL`, and the tests pass, but anything that reads data needs the real one:

1. In Supabase, open the `circuit` project and click **Connect**.
2. Choose **Direct**, then **Session pooler**, and copy the URI.
3. In `.env`, set `DATABASE_URL` to it. Change `postgresql://` to `postgresql+psycopg://`, and replace `[YOUR-PASSWORD]`, including the brackets, with the database password.

Check it at http://127.0.0.1:8000/health/database. Ask Sherif for access. Never post the password in a chat or commit it.

## Run

```
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

## Test

```
pytest
```

## Structure

| Path                 | Purpose                                 |
| -------------------- | --------------------------------------- |
| `app/main.py`        | Creates the app and connects everything |
| `app/core/config.py` | Settings, read from `.env`              |
| `app/core/database.py` | Database connection and the session each request uses |
| `app/core/errors.py` | Error format from the API contract      |
| `app/api/v1/`        | Routes under `/api/v1`                  |
| `tests/`             | Tests                                   |

## Adding a setting

Add it to `Settings` in `app/core/config.py` and to `.env.example`. Never commit `.env`.
