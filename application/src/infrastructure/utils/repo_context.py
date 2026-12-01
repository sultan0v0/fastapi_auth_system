from src.infrastructure.db.repositories import SQLAlchemyUsersRepository, SQLAlchemyProfileRepository
from src.infrastructure.db.utils.uow import UnitOfWork
from src.infrastructure.utils.holder import Holder
from src.infrastructure.db.utils.connection import DBConnectionHelper


class InfrastructureContext:
    def __init__(self, connection: DBConnectionHelper):
        self._connection = connection
        self._holder = Holder()
        self._users: SQLAlchemyUsersRepository | None = None
        self._profiles: SQLAlchemyProfileRepository | None = None

    @property
    def uow(self) -> UnitOfWork:
        return UnitOfWork(
            session_maker=self._connection.session_maker,
            holder=self._holder
        )

    @property
    def users(self):
        if self._users is None:
            self._users = SQLAlchemyUsersRepository(holder=self._holder)
        return self._users

    @property
    def profiles(self):
        if self._profiles is None:
            self._profiles = SQLAlchemyProfileRepository(
                holder=self._holder,
            )
        return self._profiles
