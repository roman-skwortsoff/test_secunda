# ruff: noqa: F821
from geoalchemy2 import Geography
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class BuildingORM(Base):
    __tablename__ = "buildings"

    id: Mapped[int] = mapped_column(primary_key=True)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    location: Mapped[tuple[float, float]] = mapped_column(
        Geography(geometry_type="POINT", srid=4326), nullable=False
    )

    organizations: Mapped[list["OrganizationORM"]] = relationship(
        back_populates="building"
    )
