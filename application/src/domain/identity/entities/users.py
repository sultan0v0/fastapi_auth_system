from pydantic import BaseModel, EmailStr

from src.domain.identity.entities.users_statuses import UserStatus


class UserBaseEntity(BaseModel):
    email: EmailStr


class UserRegisterEntity(UserBaseEntity):
    password: str


class UserLoginEntity(UserRegisterEntity):
    pass


class UserReadEntity(UserBaseEntity):
    status: UserStatus

    class Config:
        from_attributes = True


class UserSearchFiltersEntity(UserBaseEntity):
    last_seen_pk: int | None
    limit: int = 100
    like: bool = True
