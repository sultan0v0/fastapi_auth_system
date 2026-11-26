from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from src.core.config import settings


class DBConnectionHelper:
    def __init__(self, db_url: str) -> None:
        self.db_url = db_url
        self._engine = create_async_engine(self.db_url)

    @property
    def session_maker(self) -> async_sessionmaker[AsyncSession]:
        return async_sessionmaker(self._engine)


def db_connection_di() -> DBConnectionHelper:
    return DBConnectionHelper(db_url=settings.DB_URL)
