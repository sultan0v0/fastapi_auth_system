import re
from typing import Annotated
from pydantic import AfterValidator

USERNAME_RE = re.compile(r"^[a-zA-Z0-9_]{3,32}$")

def check_username(v: str) -> str:
    if not USERNAME_RE.match(v):
        raise ValueError("Юзернейм должен быть от 3 до 32 символов: только латиница, цифры и _")
    return v

CleanUsername = Annotated[str, AfterValidator(check_username)]
