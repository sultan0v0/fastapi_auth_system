from typing import Protocol


class IArgon2PasswordHasher(Protocol):
    def __init__(
        self,
        *,
        time_cost: int = 3,
        memory_cost: int = 65536,
        parallelism: int = 2,
        hash_len: int = 32,
        salt_len: int = 16,
    ) -> None:
        pass

    def hash(self, plain_password: str) -> str:
        pass

    def verify(self, plain_password: str, password_hash: str) -> bool:
        pass

    def needs_rehash(self, password_hash: str) -> bool:
        pass
