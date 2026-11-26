from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.models.base import Base, PKMixin, TimeStampMixin


class PermissionsORM(Base, PKMixin, TimeStampMixin):
    __tablename__ = 'permissions'
    code: Mapped[str] = mapped_column(
        String(length=64),
    )
    description: Mapped[str] = mapped_column(
        Text()
    )