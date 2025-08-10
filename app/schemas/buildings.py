from typing import List, Tuple
from pydantic import BaseModel, ConfigDict, field_validator
from geoalchemy2 import WKBElement
from geoalchemy2.shape import to_shape

from app.schemas.references import OrganizationBrief


class BuildingBase(BaseModel):
    address: str
    location: Tuple[float, float]

    @field_validator("location", mode="before")
    def convert_wkb_to_tuple(cls, value):
        if isinstance(value, WKBElement):
            point = to_shape(value)
            return (point.x, point.y)
        return value


class BuildingRead(BuildingBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class BuildingWithOrganizations(BuildingRead):
    organizations: List[OrganizationBrief] = []
