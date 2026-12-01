from src.infrastructure.utils.auth.password import Argon2PasswordHasher
from src.infrastructure.utils.repo_context import InfrastructureContext
from src.domain.identity.use_cases.register import RegisterUsersUseCase

class AuthContainer:
    def __init__(self, infrastructure: InfrastructureContext):
        self._infrastructure = infrastructure
        self._password = Argon2PasswordHasher

    def register_use_case(self):
        return RegisterUsersUseCase(
            uow=self._infrastructure.uow,
            repository=self._infrastructure.users,
            prof_repo=self._infrastructure.profiles,
            password=self._password
        )
