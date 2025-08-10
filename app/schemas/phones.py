from pydantic import BaseModel, ConfigDict


class PhoneNumberBase(BaseModel):
    number: str


class PhoneNumberRead(PhoneNumberBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
