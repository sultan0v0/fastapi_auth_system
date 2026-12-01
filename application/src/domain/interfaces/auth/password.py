from typing import Protocol


class IArgon2PasswordHasher(Protocol):

    def hash(self, plain_password: str) -> str:
        pass

    def verify(self, plain_password: str, password_hash: str) -> bool:
        pass

    def needs_rehash(self, password_hash: str) -> bool:
        pass
