import redis.asyncio as aioredis
from redis import Redis

from src.core.config import settings

a_redis_client = aioredis.Redis.from_url(
    url=settings.REDIS_URL,
    max_connections=20,
    socket_timeout=5.0,
    decode_responses=True,
)

s_redis_client = Redis.from_url(
    url=settings.REDIS_URL,
    max_connections=20,
    socket_timeout=5.0,
    decode_responses=True,
)
