from sqlalchemy import ForeignKey, BigInteger, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.models.base import Base, PKMixin


class RolesPermissionsORM(Base, PKMixin):
    __tablename__ = 'roles_permissions'
    __table_args__ = (
        UniqueConstraint("role_pk", "permission_pk", name="unique_permission_pk"),
    )
    role_pk: Mapped[int] = mapped_column(
        BigInteger(),
        ForeignKey(column='roles.pk', ondelete='CASCADE'),
    )
    permission_pk: Mapped[int] = mapped_column(
        BigInteger(),
        ForeignKey(column='permissions.pk', ondelete='CASCADE'),
    )
