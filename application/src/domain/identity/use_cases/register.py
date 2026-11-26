from src.domain.identity.entities.users import UserRegisterEntity
from src.domain.interfaces.db.uow import IUnitOfWork
from src.domain.interfaces.db.repo.users import ISQLAlchemyUsersRepository

class RegisterUsersUseCase:
    def __init__(self, uow: IUnitOfWork, repository: ISQLAlchemyUsersRepository):
        self._uow = uow
        self._repository = repository

    async def execute(self, data: UserRegisterEntity):
        pass
