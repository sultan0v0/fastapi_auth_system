from pydantic import BaseModel, Field

from src.domain.profile.entities.username import CleanUsername

class ProfileBaseEntity(BaseModel):
    display_name: str
    username: CleanUsername
    bio: str | None = None
    age: int | None = Field(
        default=None,
        gt=0,
    )
    locale: str | None = None
    timezone: str | None = None
    is_public: bool = True



class ProfileCreateEntity(ProfileBaseEntity):
    pass


class ProfileUpdateEntity(ProfileBaseEntity):
    display_name: str | None = None
    username: CleanUsername | None = None


class ProfileReadEntity(ProfileBaseEntity):
    pk: int

    class Config:
        from_attributes = True
