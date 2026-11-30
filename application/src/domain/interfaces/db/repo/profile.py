from collections.abc import Mapping
from typing import Any, Protocol


class ISQLAlchemyProfileRepository(Protocol):
    async def add_profile(self, data: Mapping[str, Any]) -> None:
        pass

    async def update_profile(self, data: Mapping[str, Any], pk: int) -> None:
        pass
