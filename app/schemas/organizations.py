from typing import List, Optional
from pydantic import BaseModel, ConfigDict

from app.schemas.references import BuildingBrief
from app.schemas.phones import PhoneNumberBase, PhoneNumberRead
from app.schemas.activities import ActivityRead


class OrganizationCreate(BaseModel):
    name: str
    building_id: int
    phones: Optional[List[PhoneNumberBase]] = None
    activities_ids: Optional[List[int]] = None


class OrganizationRead(BaseModel):
    id: int
    name: str
    building: BuildingBrief
    phones: List[PhoneNumberRead] = []
    activities: List[ActivityRead] = []

    model_config = ConfigDict(from_attributes=True)
