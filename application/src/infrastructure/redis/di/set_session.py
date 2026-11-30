from redis.asyncio import Redis


class SetSession:
    def __init__(self, redis: Redis):
        self._redis = redis

    async def execute(
        self,
        session_pk: int,
        user_pk: int,
        refresh_token: str,
        refresh_token_expire: int,
    ) -> None:
        payload = {
            "user_pk": user_pk,
            "session_pk": session_pk,
        }
        await self._redis.json().set(f"session:{refresh_token}", ".", payload)
        await self._redis.expire(
            f"session:{refresh_token}", refresh_token_expire
        )
        await self._redis.setex(
            f"session:{session_pk}", refresh_token_expire, refresh_token
        )
