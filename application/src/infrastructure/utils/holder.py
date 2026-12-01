from sqlalchemy.ext.asyncio import AsyncSession


class Holder:
    def __init__(self) -> None:
        self._session: AsyncSession | None = None

    @property
    def session(self) -> AsyncSession:
        if self._session is None:
            raise RuntimeError('Session has not been initialized')
        return self._session

    def set_session(self, session: AsyncSession) -> None:
        self._session = session

    def reset_session(self) -> None:
        self._session = None
