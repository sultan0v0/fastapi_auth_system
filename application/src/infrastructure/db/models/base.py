from datetime import datetime

from sqlalchemy import DateTime, BigInteger
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class TimeStampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
    )


class PKMixin:
    pk: Mapped[int] = mapped_column(
        BigInteger(),
        primary_key=True,
    )
