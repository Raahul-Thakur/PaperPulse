# AI Research Aggregator Platform

Production-grade scaffold for aggregating, deduplicating, summarizing, and serving AI research from multiple sources.

## Project Structure

```
/backend
  main.py
  models.py
  database.py
  routes/
  services/
  workers/
  utils/
  Dockerfile
  requirements.txt
/frontend
  pages/
  components/
  lib/
  package.json
schema.sql
docker-compose.yml
.env.example
```

## Features Implemented

- Source ingestion:
  - arXiv API (`cs.AI`, `cs.LG`, `cs.CL`, `cs.CV`, `cs.RO`)
  - OpenAI blog RSS
  - Anthropic blog RSS
  - Meta FAIR blog RSS
  - Google DeepMind RSS
  - GitHub releases (tracked repos)
- Data normalization + storage fields:
  - `title`, `authors`, `abstract`, `full_text`, `source`, `url`, `publication_date`, `tags`, `summary`, `created_at`, `updated_at`
- Deduplication:
  - Content hash uniqueness + source/url + source/external_id constraints
- Summarization:
  - OpenAI Responses API with structured JSON output
- REST API:
  - `GET /papers`
  - `GET /papers/{id}`
  - `GET /papers?source=`
  - `GET /papers?tag=`
  - `GET /papers?date_from=&date_to=`
  - `POST /subscribe`
  - `GET /trending`
- Operational concerns:
  - Pagination
  - Filtering
  - Rate limiting (SlowAPI)
  - Logging
  - Error middleware
  - Redis caching for `GET /papers`, `GET /papers/{id}`, `GET /trending`
- Background jobs (Celery beat):
  - Hourly fetch
  - Unsummarized paper summarization
  - Subscriber notifications (`daily` and `instant`)
- Email notifications:
  - SMTP integration in `backend/services/notifier.py`
  - Topic/company filtering and per-subscriber `last_notified_at` state

## Backend Setup (Local)

1. Create env file:

```bash
cp .env.example .env
```

2. Start PostgreSQL + Redis (Docker):

```bash
docker compose up -d postgres redis
```

3. Install backend dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
```

4. Run API:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

5. Run worker and scheduler in separate shells:

```bash
celery -A backend.workers.celery_app.celery_app worker --loglevel=info
celery -A backend.workers.celery_app.celery_app beat --loglevel=info
```

## Frontend Setup (Local)

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:3000` and expects backend at `NEXT_PUBLIC_API_BASE_URL`.

## Docker

Bring up infra + backend:

```bash
docker compose up --build
```

## API Examples

```bash
curl "http://localhost:8000/papers?page=1&page_size=20"
curl "http://localhost:8000/papers?source=arxiv&tag=LLM"
curl "http://localhost:8000/papers/<paper-id>"
curl "http://localhost:8000/trending"
curl -X POST "http://localhost:8000/subscribe" -H "Content-Type: application/json" -d '{"email":"user@example.com","topics":["LLM"],"companies":["openai_blog"],"frequency":"daily"}'
```

## Notes

- `backend.main` auto-creates tables at startup via SQLAlchemy metadata.
- `schema.sql` is included for explicit database schema review.
- SMTP credentials are required in `.env` for actual email delivery.
- For production scale (millions of users), run multiple API instances behind a load balancer, dedicated Celery workers per queue, partitioned PostgreSQL strategy, and managed Redis.
