from collections.abc import Sequence, Mapping
from typing import Any, Protocol

from src.infrastructure.db.models.users import UsersORM


class ISQLAlchemyUsersRepository(Protocol):

    async def get_users(self, filters: Mapping[str, Any]) -> Sequence[UsersORM]:
        ...

    async def create_user(self, data: Mapping[str, Any]) -> int:
        ...

    async def update_user(self, data: Mapping[str, Any], pk: int) -> None:
        ...

    async def delete_user(self, pk: int) -> bool:
        ...
