# HomeHub

**A local-first household dashboard — pre-alpha architecture prototype.**

HomeHub explores a calmer way to bring daily household information together in one place, while keeping core data on the device. The goal is to reduce context switching and cognitive load, not replace every existing service.

## Current status

| Implemented scaffold | Planned, not yet implemented |
| --- | --- |
| React/TypeScript dashboard shell | Live calendar, tasks, notes, weather and transit integrations |
| FastAPI health and dashboard endpoints | Real household data workflows and plugin runtime |
| SQLite database initialization, schema version 1 | Credential management, migrations and backup/recovery |

The dashboard's six sections currently use placeholder content. This is not a production-ready application; use fictional or disposable data only. Development is focused on establishing a reliable foundation.

## Technology

- **Frontend:** React, TypeScript, Vite
- **Backend:** Python, FastAPI, Uvicorn
- **Local storage:** SQLite

## Run locally

The actual dependency manifests are in `backend/` and `frontend/`. Start both processes in separate terminals. A current Python 3 installation and Node.js 22.12+ (or 24 LTS) with npm are recommended.

**Backend (macOS/Linux):**

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

On Windows PowerShell, use `py -m venv .venv` and `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`, then `.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload` from the backend folder.

**Frontend (separate terminal from the repository root):**

```bash
cd frontend
npm ci
npm run dev -- --host 127.0.0.1
```

- Open [the dashboard](http://127.0.0.1:5173).
- Check [API health](http://127.0.0.1:8000/health) and [dashboard data](http://127.0.0.1:8000/api/dashboard/today).
- Run `npm run lint` and `npm run build` from `frontend/` before submitting frontend changes.

The backend smoke checks passed in an isolated local environment. The [pre-alpha maintenance branch](https://github.com/ops-by-amber/home_hub/tree/fix/pre-alpha-baseline) also passed [GitHub CI](https://github.com/ops-by-amber/home_hub/actions/runs/51955258065): isolated backend tests, clean frontend dependency installation, lint and production build. The maintenance branch is separate from main pending review. Keep both servers bound to localhost.

## Design priorities

Local-first · privacy-first · accessibility · modular architecture · progressive enhancement

The [vision](docs/Vision.md) and [architecture](docs/Architecture.md) describe the longer-term direction. See [project state](PROJECT_STATE.md) and [documentation](docs/README.md) for context; design documents may include future plans rather than implemented features.

## Feedback

This is an early development project by [Ops by Amber](https://github.com/ops-by-amber). Report reproducible issues via [GitHub Issues](https://github.com/ops-by-amber/home_hub/issues), using fictional data and omitting credentials, household records and private information.

## License

[MIT](LICENSE).
