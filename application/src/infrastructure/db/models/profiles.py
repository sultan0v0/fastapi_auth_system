from sqlalchemy import BigInteger, ForeignKey, Text, String, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.models.base import Base, TimeStampMixin


class ProfilesORM(Base, TimeStampMixin):
    pk: Mapped[int] = mapped_column(
        BigInteger(),
        ForeignKey(column="users.pk", ondelete="CASCADE")
    )
    display_name: Mapped[str] = mapped_column(
        Text()
    )
    username: Mapped[str] = mapped_column(
        String(length=64),
        unique=True
    )
    bio: Mapped[str] = mapped_column(
        Text(), nullable=True
    )
    age: Mapped[int] = mapped_column(
        Integer(), nullable=True
    )
    locale: Mapped[str] = mapped_column(
        String(length=8), nullable=True
    )
    timezone: Mapped[str] = mapped_column(
        String(),
        nullable=True
    )
    is_public: Mapped[bool] = mapped_column(
        Boolean(), default=True
    )
