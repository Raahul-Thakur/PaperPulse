import json
from typing import Any
import redis.asyncio as redis
from ..config import get_settings


settings = get_settings()
redis_client = redis.from_url(settings.redis_url, decode_responses=True)


async def cache_get(key: str) -> Any | None:
    raw = await redis_client.get(key)
    if raw is None:
        return None
    return json.loads(raw)


async def cache_set(key: str, value: Any, ttl_seconds: int = 300) -> None:
    await redis_client.set(key, json.dumps(value, default=str), ex=ttl_seconds)
