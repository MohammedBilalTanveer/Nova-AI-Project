# SEEKHSCAPE

**Speak. Explore. Understand.**

SEEKHSCAPE is a voice-first, immersive learning website for Indian students in Classes 6–10. The rules-first experience works without API keys or an `.env` file; optional AI and speech integrations are configured on the backend only.

## Requirements

- Python 3.12
- Node.js 22
- Docker Compose v2.24 or later (for container deployment)

## Local development

Backend (from the repository root):

```powershell
py -3.12 -m venv backend/.venv
backend/.venv/Scripts/python.exe -m pip install -r backend/requirements-dev.txt
backend/.venv/Scripts/python.exe -m pytest -c backend/pytest.ini
backend/.venv/Scripts/python.exe -m ruff check backend/app
```

Frontend:

```powershell
cd frontend
npm ci
npm run dev
```

Run the frontend checks with `npm run lint`, `npm run typecheck`, `npm run test`, and `npm run build` from `frontend/`. The Vite development server proxies `/api` to `http://localhost:8000` by default; run the API separately with `backend/.venv/Scripts/python.exe -m uvicorn app.main:app --app-dir backend --reload` from the repository root.

## Database and Render

SQLite is the default database for local runs, tests, and Docker Compose. On Render, you can attach a Render PostgreSQL instance and set `DATABASE_URL` to its Internal Database URL. Tables are created automatically at startup.

Run `docker compose config` to validate configuration, then `docker compose up --build` to start the stack. The site is served at <http://localhost:3000>; the API is proxied through Nginx. The API database is stored in the named `seekhscape_data` volume. See [deployment notes](docs/DEPLOYMENT.md).

## Optional model integrations

Copy `backend/.env.example` to `backend/.env` and set only the provider you intend to use. Example low-cost model selections used for configuration/testing are `OPENAI_MODEL=gpt-5.4-nano` and `GEMINI_MODEL=gemini-3.5-flash-lite`. These are model names, not credentials; omit API keys to retain the no-key rules experience. Never put secrets in frontend environment variables or commit real `.env` files.
