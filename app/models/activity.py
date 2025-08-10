# ruff: noqa: F821
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ActivityORM(Base):
    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("activities.id"), nullable=True
    )

    parent: Mapped["ActivityORM"] = relationship(
        remote_side=[id], back_populates="children", lazy="joined"
    )
    children: Mapped[list["ActivityORM"]] = relationship(back_populates="parent")

    organizations: Mapped[list["OrganizationORM"]] = relationship(
        secondary="organization_activities", back_populates="activities"
    )
