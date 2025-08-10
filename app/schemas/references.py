from pydantic import BaseModel, ConfigDict


class OrganizationBrief(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


class BuildingBrief(BaseModel):
    id: int
    address: str

    model_config = ConfigDict(from_attributes=True)
