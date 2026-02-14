from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from ..config import get_settings
from ..database import get_db
from ..models import Paper
from ..services.cache import cache_get, cache_set
from .schemas import PaginatedPapers, PaperResponse


router = APIRouter(prefix="/papers", tags=["papers"])
settings = get_settings()


@router.get("", response_model=PaginatedPapers)
async def list_papers(
    source: str | None = Query(default=None),
    tag: str | None = Query(default=None),
    date_from: datetime | None = Query(default=None),
    date_to: datetime | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=settings.default_page_size, ge=1, le=settings.max_page_size),
    db: AsyncSession = Depends(get_db),
):
    cache_key = f"papers:{source}:{tag}:{date_from}:{date_to}:{page}:{page_size}"
    cached = await cache_get(cache_key)
    if cached:
        return cached

    filters = []
    if source:
        filters.append(Paper.source == source)
    if tag:
        filters.append(Paper.tags.any(tag))
    if date_from:
        filters.append(Paper.publication_date >= date_from)
    if date_to:
        filters.append(Paper.publication_date <= date_to)

    total_stmt = select(func.count()).select_from(Paper).where(*filters)
    total = (await db.execute(total_stmt)).scalar_one()

    stmt = (
        select(Paper)
        .where(*filters)
        .order_by(Paper.publication_date.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    rows = (await db.execute(stmt)).scalars().all()
    payload = PaginatedPapers(items=[PaperResponse.from_orm(r) for r in rows], page=page, page_size=page_size, total=total)
    response_data = payload.dict()
    await cache_set(cache_key, response_data, ttl_seconds=120)
    return response_data


@router.get("/{paper_id}", response_model=PaperResponse)
async def get_paper(paper_id: str, db: AsyncSession = Depends(get_db)):
    cache_key = f"paper:{paper_id}"
    cached = await cache_get(cache_key)
    if cached:
        return cached

    paper = await db.get(Paper, paper_id)
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    payload = PaperResponse.from_orm(paper).dict()
    await cache_set(cache_key, payload, ttl_seconds=300)
    return payload
