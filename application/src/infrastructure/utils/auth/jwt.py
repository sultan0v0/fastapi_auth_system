import secrets
from datetime import UTC, datetime, timedelta
from typing import Any

import jwt

from src.core.config import settings
from src.infrastructure.redis.di.set_session import SetSession

PRIVATE_KEY = settings.jwt.private_key.read_text()
PUBLIC_KEY = settings.jwt.public_key.read_text()


class JWTService:
    def __init__(
        self,
        private_key: str = PRIVATE_KEY,
        public_key: str = PUBLIC_KEY,
        algorithm: str = settings.jwt.algorithm,
        access_expire_minutes: timedelta = settings.jwt.token_expire_minutes,
        refresh_expire_days: timedelta = settings.jwt.refresh_expire_days,
    ) -> None:
        self._private_key = private_key
        self._public_key = public_key
        self._algorithm = algorithm
        self._access_expire = access_expire_minutes
        self._refresh_expire = refresh_expire_days

    def decode_token(self, token: str) -> dict[str, Any]:
        return jwt.decode(
            jwt=token, key=self._public_key, algorithms=[self._algorithm]
        )

    def _encode_token(self, payload: dict[str, Any]) -> str:
        to_encode = payload.copy()
        now = datetime.now(UTC)
        expire = now + self._access_expire
        to_encode.update(
            exp=expire,
            iat=now,
        )
        encoded = jwt.encode(
            payload=to_encode,
            key=self._private_key,
            algorithm=self._algorithm,
        )
        return encoded

    def _create_access_token(self, user_pk: int, user_role: str) -> str:
        jwt_payload = {
            "sub": str(user_pk),
            "role": user_role,
        }
        return self._encode_token(payload=jwt_payload)

    @staticmethod
    def _create_refresh_token():
        return secrets.token_hex(32)


    async def create_user_session(
        self,
        user_pk: int,
        role: str,
        _session_di: SetSession,
        session_pk: int,
    ) -> dict[str, Any]:
        access_token = self._create_access_token(
            user_pk=user_pk, user_role=role
        )
        refresh_token = self._create_refresh_token()
        refresh_token_expire = int(self._refresh_expire.total_seconds())
        await _session_di.execute(
            session_pk=session_pk,
            user_pk=user_pk,
            refresh_token=refresh_token,
            refresh_token_expire=refresh_token_expire
        )
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
        }

    def finger_print(self):
        return self._create_refresh_token()
