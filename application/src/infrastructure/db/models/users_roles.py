from sqlalchemy import ForeignKey, BigInteger, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.models.base import Base, TimeStampMixin, PKMixin


class RolesUsersORM(Base, TimeStampMixin, PKMixin):
    __tablename__ = 'roles_users'
    __table_args__ = (
        UniqueConstraint("user_pk", "role_pk", name="unique_users_pk"),
    )
    role_pk: Mapped[int] = mapped_column(
        BigInteger(),
        ForeignKey(column='roles.pk', ondelete='CASCADE'),
    )
    user_pk: Mapped[int] = mapped_column(
        BigInteger(),
        ForeignKey(column='users.pk', ondelete='CASCADE'),
    )
