import datetime as dt
from typing import Dict, List
import feedparser
import httpx


BLOG_SOURCES = {
    "openai_blog": "https://openai.com/news/rss.xml",
    "anthropic_blog": "https://www.anthropic.com/news/rss.xml",
    "meta_fair_blog": "https://ai.meta.com/blog/rss/",
    "deepmind_blog": "https://deepmind.google/blog/rss.xml",
}


async def fetch_rss(source: str, rss_url: str) -> List[Dict]:
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(rss_url)
        response.raise_for_status()

    feed = feedparser.parse(response.text)
    items: List[Dict] = []
    for entry in feed.entries:
        published = getattr(entry, "published", None) or getattr(entry, "updated", None)
        publication_date = dt.datetime.now(dt.timezone.utc)
        if published and hasattr(entry, "published_parsed") and entry.published_parsed:
            publication_date = dt.datetime(*entry.published_parsed[:6], tzinfo=dt.timezone.utc)

        items.append(
            {
                "external_id": getattr(entry, "id", None) or entry.link,
                "title": entry.title.strip(),
                "authors": [source],
                "abstract": getattr(entry, "summary", "").strip(),
                "full_text": None,
                "source": source,
                "url": entry.link,
                "publication_date": publication_date,
            }
        )
    return items


async def fetch_all_blogs() -> List[Dict]:
    results: List[Dict] = []
    for source, url in BLOG_SOURCES.items():
        try:
            results.extend(await fetch_rss(source, url))
        except Exception:
            continue
    return results
