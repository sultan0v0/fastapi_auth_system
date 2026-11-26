from enum import Enum


class UserStatus(Enum):
    ACTIVE = "active"
    PENDING = "pending"
    SUSPENDED = "suspended"
    BANNED= "banned"
    DELETED = "deleted"
