import datetime as dt
from typing import Dict, List
import feedparser
import httpx


ARXIV_URL = "http://export.arxiv.org/api/query"
ARXIV_CATEGORY_QUERY = "cat:cs.AI+OR+cat:cs.LG+OR+cat:cs.CL+OR+cat:cs.CV+OR+cat:cs.RO"


async def fetch_arxiv(max_results: int = 100) -> List[Dict]:
    params = {
        "search_query": ARXIV_CATEGORY_QUERY,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "start": 0,
        "max_results": max_results,
    }
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(ARXIV_URL, params=params)
        response.raise_for_status()

    feed = feedparser.parse(response.text)
    results: List[Dict] = []
    for entry in feed.entries:
        results.append(
            {
                "external_id": getattr(entry, "id", None),
                "title": entry.title.strip(),
                "authors": [a.name for a in entry.authors],
                "abstract": entry.summary.strip(),
                "full_text": None,
                "source": "arxiv",
                "url": entry.link,
                "publication_date": dt.datetime.fromisoformat(entry.published.replace("Z", "+00:00")),
            }
        )
    return results
