from collections.abc import Sequence, Mapping
from typing import Any

from sqlalchemy import select, insert, update, delete

from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.db.models.users import UsersORM
from src.infrastructure.utils.holder import Holder


class SQLAlchemyUsersRepository:
    def __init__(self, holder: Holder):
        self._holder = holder
        self._model = UsersORM

    async def get_users(self, filters: Mapping[str, Any]) -> Sequence[UsersORM]:
        stmt = select(self._model).limit(filters["filters"])

        if filters["last_seen_pk"]:
            stmt = stmt.where(self._model.pk > filters["last_seen_pk"])

        if filters["email"] and filters["like"] == False:
            stmt = stmt.where(self._model.email == filters["email"].lower())
        elif filters["email"] and filters["like"] == True:
            stmt = stmt.where(self._model.email.like(filters["email"].lower() + "%"))

        stmt = stmt.order_by(self._model.pk.desc())
        result = await self._holder.session.execute(stmt)
        return result.scalars().all()

    async def create_user(self, data: Mapping[str, Any]) -> int:
        stmt = insert(self._model).values(**data).returning(self._model.pk)
        result = await self._holder.session.execute(stmt)
        return result.scalar_one_or_none() or 0

    async def update_user(self, data: Mapping[str, Any], pk: int) -> None:
        stmt = (
            update(self._model)
            .where(self._model.pk == pk)
            .values(**data)
        )
        await self._holder.session.execute(stmt)

    async def delete_user(self, pk: int) -> bool:
        stmt = delete(self._model).where(self._model.pk == pk)
        result = await self._holder.session.execute(stmt)
        return result.rowcount>0
