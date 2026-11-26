from dataclasses import dataclass

from src.domain.identity.entities.users_statuses import UserStatus

@dataclass(frozen=True)
class UserBaseEntity:
    email: str
    status: UserStatus = UserStatus.PENDING
