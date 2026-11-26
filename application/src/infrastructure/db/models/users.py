from sqlalchemy import String

from src.infrastructure.db.models.base import Base, PKMixin, TimeStampMixin

from sqlalchemy.orm import Mapped, mapped_column


class UsersORM(Base, PKMixin, TimeStampMixin):
    __tablename__ = 'users'
    email: Mapped[str] = mapped_column(
        String(),
        unique=True,
    )
    password: Mapped[str] = mapped_column(
        String(),
    )
    status: Mapped[str] = mapped_column(
        String(length=16)
    )

