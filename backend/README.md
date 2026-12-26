# HomeHub backend

Local FastAPI API and SQLite database scaffold. The dashboard endpoint currently returns placeholder data; live integrations are planned.

From `backend/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

See the [root README](../README.md) for Windows setup. Check `/health`, `/health/database` and `/api/dashboard/today` locally. Keep the backend bound to localhost; do not use real household information in this pre-alpha scaffold.
