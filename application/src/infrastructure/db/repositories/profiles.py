from collections.abc import Mapping
from typing import Any

from sqlalchemy import delete, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession
from src.infrastructure.db.models import ProfilesORM


class SQLAlchemyProfileRepository:
    def __init__(self, session: AsyncSession):
        self._session = session
        self._model = ProfilesORM

    async def add_profile(self, data: Mapping[str, Any]) -> None:
        stmt = insert(self._model).values(**data)
        await self._session.execute(stmt)
        await self._session.flush()

    async def update_profile(self, data: Mapping[str, Any], pk: int) -> None:
        stmt = update(self._model).values(**data).where(self._model.pk == pk)
        await self._session.execute(stmt)
        await self._session.flush()
