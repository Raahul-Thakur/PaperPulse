1. Open PowerShell in `d:\Rahul\Other\research`.

2. Create `.env`:
```powershell
Copy-Item .env.example .env
```

3. Edit `.env` and set at least:
- `OPENAI_API_KEY=your_key`
- If using email alerts, set `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM_EMAIL`

4. Start Postgres + Redis:
```powershell
docker compose up -d postgres redis
```

5. Create Python venv and install backend deps:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

6. Start backend API (terminal 1):
```powershell
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

7. Start Celery worker (terminal 2, same venv):
```powershell
.\.venv\Scripts\Activate.ps1
celery -A backend.workers.celery_app.celery_app worker --loglevel=info
```

8. Start Celery beat scheduler (terminal 3, same venv):
```powershell
.\.venv\Scripts\Activate.ps1
celery -A backend.workers.celery_app.celery_app beat --loglevel=info
```

9. Install/start frontend (terminal 4):
```powershell
cd frontend
npm install
npm run dev
```

10. Open app:
- Frontend: `http://localhost:3000`
- Backend docs: `http://localhost:8000/docs`

11. Quick API checks:
```powershell
curl http://localhost:8000/health
curl "http://localhost:8000/papers?page=1&page_size=5"
curl http://localhost:8000/trending
```

12. Trigger first fetch immediately (optional, instead of waiting hourly):
```powershell
.\.venv\Scripts\Activate.ps1
python -c "from backend.workers.tasks import fetch_new_research; print(fetch_new_research())"
python -c "from backend.workers.tasks import summarize_unsummarized; print(summarize_unsummarized())"
```

If you want, I can give you a “copy-paste exact commands” version for all 4 terminals with no explanation.