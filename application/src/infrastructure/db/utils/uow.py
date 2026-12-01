from typing import Self

from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

from src.infrastructure.utils.holder import Holder


class UnitOfWork:
    def __init__(
            self,
            session_maker: async_sessionmaker[AsyncSession],
            holder: Holder
    ):
        self.session_maker = session_maker
        self.session: AsyncSession | None = None
        self._holder = holder

    async def __aenter__(self) -> Self:
        self.session = self.session_maker()
        self._holder.set_session(self.session)
        await self.session.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        try:
            if exc_type is not None:
                await self.rollback()
        finally:
            await self._holder.session.__aexit__(exc_type, exc_val, exc_tb)
            self._holder.reset_session()
            self.session = None

    async def commit(self):
        await self._holder.session.commit()

    async def rollback(self):
        await self._holder.session.rollback()
