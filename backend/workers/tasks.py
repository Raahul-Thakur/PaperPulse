import asyncio
import datetime as dt
from sqlalchemy import select
from ..database import AsyncSessionLocal
from ..models import Paper, Subscriber
from ..services.ingestion import upsert_papers
from ..services.notifier import _paper_matches_subscriber, build_digest, send_email
from ..services.sources_arxiv import fetch_arxiv
from ..services.sources_blogs import fetch_all_blogs
from ..services.sources_github import fetch_github_releases
from ..services.summarizer import summarize_paper
from .celery_app import celery_app


async def _fetch_job() -> int:
    items = await fetch_arxiv(100)
    items.extend(await fetch_all_blogs())
    items.extend(await fetch_github_releases())

    async with AsyncSessionLocal() as db:
        return await upsert_papers(db, items)


@celery_app.task(name="backend.workers.tasks.fetch_new_research")
def fetch_new_research() -> int:
    return asyncio.run(_fetch_job())


async def _summarize_job() -> int:
    async with AsyncSessionLocal() as db:
        papers = (await db.execute(select(Paper).where(Paper.summary.is_(None)).limit(50))).scalars().all()
        for paper in papers:
            paper.summary = summarize_paper(paper.title, paper.abstract or "")
        await db.commit()
        return len(papers)


@celery_app.task(name="backend.workers.tasks.summarize_unsummarized")
def summarize_unsummarized() -> int:
    return asyncio.run(_summarize_job())


async def _notify_job() -> int:
    sent = 0
    now = dt.datetime.now(dt.timezone.utc)

    async with AsyncSessionLocal() as db:
        subscribers = (await db.execute(select(Subscriber).where(Subscriber.is_active.is_(True)))).scalars().all()

        for subscriber in subscribers:
            lookback = dt.timedelta(hours=1) if subscriber.frequency == "instant" else dt.timedelta(days=1)
            threshold = subscriber.last_notified_at or (now - lookback)

            papers = (
                await db.execute(
                    select(Paper)
                    .where(Paper.publication_date >= threshold)
                    .order_by(Paper.publication_date.desc())
                    .limit(100)
                )
            ).scalars().all()

            matched = [paper for paper in papers if _paper_matches_subscriber(paper, subscriber)]
            if not matched:
                continue

            subject = f"AI Research Updates ({len(matched)})"
            body = build_digest(subscriber, matched)
            delivered = send_email(subscriber.email, subject, body)
            if delivered:
                subscriber.last_notified_at = now
                sent += 1

        await db.commit()

    return sent


@celery_app.task(name="backend.workers.tasks.notify_subscribers")
def notify_subscribers() -> int:
    return asyncio.run(_notify_job())
