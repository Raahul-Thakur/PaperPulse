from collections import Counter
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models import Paper
from ..services.cache import cache_get, cache_set


router = APIRouter(prefix="/trending", tags=["trending"])


@router.get("")
async def get_trending(db: AsyncSession = Depends(get_db)):
    cache_key = "trending:top"
    cached = await cache_get(cache_key)
    if cached:
        return cached

    stmt = select(Paper.tags).order_by(Paper.publication_date.desc()).limit(200)
    rows = (await db.execute(stmt)).all()
    tag_counter = Counter()
    for row in rows:
        for tag in row[0] or []:
            tag_counter[tag] += 1

    result = [{"tag": tag, "count": count} for tag, count in tag_counter.most_common(20)]
    await cache_set(cache_key, result, ttl_seconds=300)
    return result
