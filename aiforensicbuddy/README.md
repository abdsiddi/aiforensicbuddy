# AiForensicbuddy

CCTV tamper detection web app — drag & drop a video, get a forensic report. Built on your existing Random Forest pipeline (`main.py`, `processing.py`, `rf_cctv_model.pkl`).

**Display rule:** the report shows the model’s **second-best guess as primary** and the **top guess as secondary** (swapped vs. CLI `--exreport` output).

## Stack

- **Frontend:** React + Vite (`#0b1121` background, red accent buttons)
- **Backend:** FastAPI + OpenCV + your custom RF model

## Local development

### 1. Backend (from project root)

```powershell
pip install -r aiforensicbuddy/requirements.txt
uvicorn aiforensicbuddy.backend.api:app --reload --port 8000
```

### 2. Frontend

```powershell
cd aiforensicbuddy/frontend
npm install
npm run dev
```

Open http://localhost:5173 — Vite proxies `/api` to port 8000.

## Deploy on Railway (recommended — full app)

1. Push this repo to GitHub.
2. [Railway](https://railway.app) → New Project → Deploy from repo.
3. Root directory: project root (where `Dockerfile` and `railway.toml` live).
4. Railway builds the Docker image (frontend + API + model) and exposes one URL.
5. Open the Railway URL — UI and API are served together.

**Note:** Ensure `rf_cctv_model.pkl` is committed or uploaded; the Docker image copies it from the repo root.

## Deploy on Vercel (frontend) + Railway (API)

Vercel cannot run OpenCV/video processing serverlessly. Use a **split deploy**:

1. Deploy the **full backend** on Railway (steps above). Copy your Railway URL, e.g. `https://aiforensicbuddy-production.up.railway.app`.
2. In `aiforensicbuddy/vercel.json`, replace `YOUR_RAILWAY_APP` in the API rewrite with your Railway hostname.
3. Vercel project root: `aiforensicbuddy` (or set root + `vercel.json` path).
4. Deploy — static UI on Vercel, `/api/*` proxied to Railway.

Alternatively set `VITE_API_URL=https://your-railway-url` at build time and use same-origin rewrites only when needed.

## Environment variables

| Variable | Where | Purpose |
|----------|--------|---------|
| `PORT` | Railway | HTTP port (set automatically) |
| `VITE_API_URL` | Vercel build | API base URL if not using rewrites (e.g. `https://xxx.up.railway.app`) |

## API

- `GET /api/health` — service status
- `POST /api/analyze` — `multipart/form-data`: `video` (file), `chunk` (float, default 0.5), `parallel` (bool)

Response includes `merged_intervals`, `chunks` (with `primary_label` / `secondary_label`), and `summary`.
