import datetime as dt
from typing import Dict, List
import httpx


WATCHED_REPOS = [
    "huggingface/transformers",
    "vllm-project/vllm",
    "langchain-ai/langchain",
]


async def fetch_github_releases() -> List[Dict]:
    results: List[Dict] = []
    async with httpx.AsyncClient(timeout=30.0, headers={"Accept": "application/vnd.github+json"}) as client:
        for repo in WATCHED_REPOS:
            response = await client.get(f"https://api.github.com/repos/{repo}/releases")
            if response.status_code != 200:
                continue

            for release in response.json()[:10]:
                published_at = release.get("published_at")
                if not published_at:
                    continue
                results.append(
                    {
                        "external_id": str(release.get("id")),
                        "title": release.get("name") or release.get("tag_name") or "Release",
                        "authors": [repo],
                        "abstract": release.get("body") or "",
                        "full_text": release.get("body") or "",
                        "source": "github_releases",
                        "url": release.get("html_url"),
                        "publication_date": dt.datetime.fromisoformat(published_at.replace("Z", "+00:00")),
                    }
                )
    return results
