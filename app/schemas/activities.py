from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict

from app.schemas.references import OrganizationBrief


class ActivityBase(BaseModel):
    name: str = Field(..., max_length=100)
    parent_id: Optional[int] = Field(None, description="ID родительской активности")


class ActivityRead(ActivityBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class ActivityWithOrganizations(BaseModel):
    activity_id: int
    activity_name: str
    organizations: List[OrganizationBrief]
