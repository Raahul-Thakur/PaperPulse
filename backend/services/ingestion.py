import logging
from typing import Dict, Iterable, List
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession
from ..models import Paper
from ..utils.hashing import compute_content_hash
from ..utils.taxonomy import infer_tags


logger = logging.getLogger(__name__)


async def upsert_papers(db: AsyncSession, papers: Iterable[Dict]) -> int:
    rows: List[Dict] = []
    for paper in papers:
        item = dict(paper)
        item["tags"] = item.get("tags") or infer_tags(item.get("title", ""), item.get("abstract", ""))
        item["content_hash"] = compute_content_hash(item.get("title", ""), item.get("abstract", ""), item.get("authors", []))
        rows.append(item)

    if not rows:
        return 0

    stmt = insert(Paper).values(rows)
    stmt = stmt.on_conflict_do_nothing(index_elements=["content_hash"])
    result = await db.execute(stmt)
    await db.commit()

    inserted = result.rowcount or 0
    logger.info("Inserted %s new papers", inserted)
    return inserted
