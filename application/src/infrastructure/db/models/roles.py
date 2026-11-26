from sqlalchemy import String, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.models.base import Base, PKMixin, TimeStampMixin


class RolesORM(Base, PKMixin, TimeStampMixin):
    __tablename__ = 'roles'
    slug: Mapped[str] = mapped_column(
        String(),
    )
    name: Mapped[str] = mapped_column(
        String(),
    )
    description: Mapped[str] = mapped_column(
        Text()
    )
    is_system: Mapped[bool] = mapped_column(
        Boolean(), default=False
    )
