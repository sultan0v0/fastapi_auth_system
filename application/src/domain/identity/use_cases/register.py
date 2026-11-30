from src.domain.identity.entities.users import UserRegisterEntity
from src.domain.interfaces.auth.password import IArgon2PasswordHasher
from src.domain.interfaces.db.repo.profile import ISQLAlchemyProfileRepository
from src.domain.interfaces.db.repo.users import ISQLAlchemyUsersRepository
from src.domain.interfaces.db.uow import IUnitOfWork


class RegisterUsersUseCase:
    def __init__(
        self,
        uow: IUnitOfWork,
        repository: ISQLAlchemyUsersRepository,
        prof_repo: ISQLAlchemyProfileRepository,
        password: IArgon2PasswordHasher,
    ):
        self._uow = uow
        self._repository = repository
        self._prof = prof_repo
        self._password = password

    async def execute(self, data: UserRegisterEntity):
        async with self._uow:
            username = data.email.split("@")[0].lower()
            email = data.email.lower()
            password = self._password.hash(data.password)
            await self._repository.create_user(
                data={"email": email, "password": password}
            )
            await self._prof.add_profile(data={"username": username})
            await self._uow.commit()
